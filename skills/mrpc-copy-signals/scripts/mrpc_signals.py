#!/usr/bin/env python3
# Copyright (c) 2026 Meta RPC LLC. MIT License (see ../LICENSE).
"""Send the user's own trading signals to their mrpc.pro signal source, for AI agents.

Every subscriber MT4/MT5 account of the source copies each signal through its own copier on copy.mrpc.pro.

Signal commands: `open`, `partial`, `modify`, `close`, `signal`, `results`.
Source commands: `sources`, `source`, `create-source`, `update-source`, `equity`.
Subscriber commands: `subscribe`, `copiers`, `close-only`, `pause`, `resume`.

Signal calls are idempotent by design (the same signal id and body, or the same operation id, are applied once), so a
call that hit a network error or a retryable answer is sent again UNCHANGED, at most 3 times. Copier calls (subscribe,
close-only, pause, resume) and create-source are never sent again automatically. `--preview` prints the request that
would be sent and makes no network call.

Configuration comes ONLY from environment variables:
  MRPC_API_KEY                 your own API key from https://mrpc.pro/my (required)
  MRPC_SIGNAL_SOURCE           optional default source id (sig_ + 24 hex); --source overrides it
  MRPC_SUBSCRIBER_TERMINAL_ID  the subscriber's MetaRPC terminal id, for `subscribe` only; never printed
  MRPC_MAX_SIGNAL_LOTS         optional cap in lots for `open` (unset: no cap)
  MRPC_BASE_URL                optional, for testing only; must be https:// and a host ending in ".mrpc.pro"

Network: HTTPS GET/POST/PUT requests to https://copy.mrpc.pro only (or the MRPC_BASE_URL host, which must also be a
*.mrpc.pro host), through the proxy that urllib finds (HTTPS_PROXY / https_proxy, or the Windows / macOS system proxy)
if there is one. The key goes in the ApiKey header only. Redirects are refused. Nothing is written to disk. The API key
and terminal ids are removed from all output.

Python 3.8+, standard library only.
"""

import argparse
import datetime
import http.client
import json
import os
import re
import secrets
import shlex
import socket
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

VERSION = "1.0.0"
USER_AGENT = "mrpc-copy-signals-skill/" + VERSION
DEFAULT_BASE_URL = "https://copy.mrpc.pro"
HTTP_TIMEOUT_SECONDS = 30
# Resends of an idempotent signal call after a network error or a retryable answer: 3 more tries.
RETRY_DELAYS_SECONDS = (1, 2, 4)
RETRYABLE_CODES = ("SIGNAL_STORE_UNAVAILABLE", "ACCESS_CHECK_UNAVAILABLE", "SIGNAL_BUSY", "SIGNAL_API_FAILED")
SCRIPT = "python scripts/mrpc_signals.py"

ID_RE = re.compile(r"^[A-Za-z0-9._:-]{1,64}$")              # signal ids and operation ids
SOURCE_RE = re.compile(r"^sig_[0-9a-fA-F]{24}$")
COPIER_RE = re.compile(r"^[A-Za-z0-9-]{8,64}$")
SYMBOL_RE = re.compile(r"^\S{1,32}$")
COMMENT_MARK_RE = re.compile(r"^__\d+_")
CURRENCY_RE = re.compile(r"^[A-Za-z]{3}$")
RISK_TYPES = ("LotMultiplier", "FixedLot", "BalanceMultiplier", "EquityMultiplier", "FixedBalanceMultiplier")

# Result row fields that are printed. slaveApiId (the subscriber's terminal id, a credential) and the legacy duplicates
# slaveLots / slavePrice / timeUtc are dropped.
RESULT_FIELDS = ("action", "copierId", "slaveLogin", "slaveServer", "slaveType", "success", "code", "message",
                 "slaveTicket", "masterLots", "calculatedLots", "executedLots", "price", "attempts", "actionTimeUtc",
                 "fillTimeUtc", "executionMs")
# Copier fields that are printed. Keys, passwords and terminal ids are never printed.
COPIER_FIELDS = ("id", "masterType", "masterApiId", "slaveType", "slaveUser", "slaveServer", "paused", "pauseReason",
                 "closeOnly", "riskType", "riskValue", "copySL", "copyTP")

ERROR_HINTS = {
    "SIGNAL_NOT_FOUND": "The open of this signal was never stored. Send the same open again, then the change.",
    "SIGNAL_ID_IN_USE": "This signal id is already open with another body. Use a new id, or resend the original open.",
    "SIGNAL_CLOSED": "This signal is closed; a signal id is never reused. Open a new id.",
    "SCALE_IN_NOT_SUPPORTED": "Volume is never added to a signal. Open a new signal id for the added volume.",
    "SYMBOL_NOT_DECLARED": "The symbol is not declared on the source (names are case-sensitive). Check `source`.",
    "SOURCE_DISABLED": "The source takes no new opens (it is disabled or deleted). `update-source --enable` enables it.",
    "SOURCE_NOT_FOUND": "No such source for this API key. Check MRPC_SIGNAL_SOURCE / --source with `sources`.",
    "IDEMPOTENCY_KEY_REUSED": "That operation id was used for another request. Use a new one (omit --operation-id).",
    "API_KEY_REQUIRED": "Set MRPC_API_KEY to the account's own API key from https://mrpc.pro/my.",
    "API_KEY_INVALID": "The key is not an owner key. Copy the API key again from https://mrpc.pro/my.",
    "ACCESS_DENIED": "This copier id is not one of this API key's copiers. Check it with `copiers`.",
    "SIGNAL_SETTING_REFUSED": "A signal source cannot serve this copier setting (see the message).",
    "SIGNAL_API_OFF": "The signal API is not enabled on this host. Unset MRPC_BASE_URL to use https://copy.mrpc.pro.",
}

# Values that must never appear in any output: the API key and every terminal id seen. Filled at run time.
_SECRETS = []
# MetaRPC terminal ids of the "mt5_live_<hex>" shape are masked wherever they appear.
_TERMINAL_RE = re.compile(r"(?<![0-9A-Za-z])(?:mt[45]|MT[45])_[A-Za-z0-9]+_[0-9a-fA-F]{16,}")


# ----------------------------------------------------------------------------------------------- output

def _secret(value):
    if isinstance(value, str) and len(value.strip()) >= 4 and value.strip() not in _SECRETS:
        _SECRETS.append(value.strip())


def _scrub(text):
    text = "" if text is None else str(text)
    for s in _SECRETS:
        text = text.replace(s, "***")
    return _TERMINAL_RE.sub("***", text)


def _scrub_obj(obj):
    if isinstance(obj, dict):
        return dict((k, _scrub_obj(v)) for k, v in obj.items())
    if isinstance(obj, list):
        return [_scrub_obj(v) for v in obj]
    if isinstance(obj, str):
        return _scrub(obj)
    return obj


def emit(obj):
    sys.stdout.write(json.dumps(_scrub_obj(obj), separators=(",", ":"), ensure_ascii=True) + "\n")
    sys.stdout.flush()


class SkillError(Exception):
    def __init__(self, code, message, extra=None):
        Exception.__init__(self, code)
        self.code = code
        self.message = message
        self.extra = extra or {}


def fail(code, message, extra=None):
    raise SkillError(code, message, extra)


def shell_command(argv):
    """The command to run again, with every argument quoted where needed (bash, zsh and PowerShell read it alike)."""
    return SCRIPT + " " + " ".join(shlex.quote(str(a)) for a in argv)


# ----------------------------------------------------------------------------------------------- configuration

def resolve_base_url():
    """The API host. MRPC_BASE_URL (testing only) is accepted only as https://<host>.mrpc.pro."""
    raw = (os.environ.get("MRPC_BASE_URL") or "").strip()
    if not raw:
        return DEFAULT_BASE_URL
    try:
        parts = urllib.parse.urlsplit(raw)
        host = (parts.hostname or "").lower()
        port = parts.port
    except ValueError:
        fail("BASE_URL_REFUSED", "MRPC_BASE_URL is not a valid URL; unset it to use https://copy.mrpc.pro.")
    host_re = re.compile(r"^([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+mrpc\.pro$")
    if (parts.scheme.lower() != "https"
            or parts.username is not None or parts.password is not None
            or not host_re.match(host)
            or port not in (None, 443)
            or parts.path not in ("", "/") or parts.query or parts.fragment):
        fail("BASE_URL_REFUSED",
             "MRPC_BASE_URL must be https://<name>.mrpc.pro with no path, port, query or user info. "
             "The API key is only ever sent to mrpc.pro; unset MRPC_BASE_URL to use the default host.")
    return "https://" + host


class Config(object):
    pass


def load_config():
    cfg = Config()
    cfg.base_url = resolve_base_url()
    cfg.api_key = (os.environ.get("MRPC_API_KEY") or "").strip()
    if not cfg.api_key:
        fail("MRPC_API_KEY_MISSING",
             "Set MRPC_API_KEY to your own mrpc.pro API key (sign up and copy it at https://mrpc.pro/my).")
    if not all(33 <= ord(c) < 127 for c in cfg.api_key):
        fail("CONFIG_INVALID",
             "MRPC_API_KEY contains spaces, line breaks or non-ASCII characters. Copy it again from "
             "https://mrpc.pro/my as one line.")
    _secret(cfg.api_key)

    terminal = (os.environ.get("MRPC_SUBSCRIBER_TERMINAL_ID") or "").strip()
    cfg.terminal_id = terminal or None
    if terminal:
        _secret(terminal)

    cfg.default_source = (os.environ.get("MRPC_SIGNAL_SOURCE") or "").strip() or None

    raw_max = (os.environ.get("MRPC_MAX_SIGNAL_LOTS") or "").strip()
    cfg.max_lots = None
    if raw_max:
        try:
            cfg.max_lots = float(raw_max)
        except ValueError:
            cfg.max_lots = float("nan")
        if not (cfg.max_lots > 0) or cfg.max_lots == float("inf"):
            fail("CONFIG_INVALID", "MRPC_MAX_SIGNAL_LOTS must be a positive number of lots, e.g. 1 (or unset for no cap).")
    return cfg


def source_of(cfg, args):
    src = (getattr(args, "source", None) or cfg.default_source or "").strip()
    if not src:
        fail("SOURCE_MISSING", "No signal source: pass --source sig_... or set MRPC_SIGNAL_SOURCE. `sources` lists them.")
    if not SOURCE_RE.match(src):
        fail("USAGE", "A source id is sig_ followed by 24 hex digits.")
    return src


# ----------------------------------------------------------------------------------------------- HTTP

class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Refuses every redirect, so the API key can never be forwarded to another host."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


_OPENER = urllib.request.build_opener(_NoRedirect(),
                                      urllib.request.HTTPSHandler(context=ssl.create_default_context()))


class Transient(Exception):
    """A network failure: the request may or may not have reached the API."""

    def __init__(self, code, message):
        Exception.__init__(self, code)
        self.code = code
        self.message = message


def send(cfg, method, path, body=None, query=None, headers=None):
    """One HTTPS request. Returns (status, parsed JSON or text). Raises Transient on a network failure."""
    url = cfg.base_url + path
    if query:
        url += "?" + urllib.parse.urlencode([(k, v) for k, v in query.items() if v is not None])
    h = {"ApiKey": cfg.api_key, "Accept": "application/json", "User-Agent": USER_AGENT}
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        h["Content-Type"] = "application/json"
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    host = urllib.parse.urlsplit(cfg.base_url).hostname
    try:
        with _OPENER.open(req, timeout=HTTP_TIMEOUT_SECONDS) as resp:
            status, raw = resp.status, resp.read()
    except urllib.error.HTTPError as e:
        status = e.code
        try:
            raw = e.read()
        except Exception:
            raw = b""
        if 300 <= status < 400:
            fail("REDIRECT_REFUSED", "The API answered with a redirect (HTTP %d); redirects are refused." % status)
    except urllib.error.URLError as e:
        reason = getattr(e, "reason", e)
        if isinstance(reason, socket.timeout):
            raise Transient("NETWORK_TIMEOUT", "No answer from %s within %d s." % (host, HTTP_TIMEOUT_SECONDS))
        raise Transient("NETWORK_ERROR", "Could not reach %s: %s" % (host, _scrub(reason)))
    except (socket.timeout, TimeoutError):
        raise Transient("NETWORK_TIMEOUT", "No answer from %s within %d s." % (host, HTTP_TIMEOUT_SECONDS))
    except http.client.HTTPException as e:
        raise Transient("NETWORK_ERROR", "The reply from %s was cut off or malformed (%s)." % (host, type(e).__name__))
    except OSError as e:
        raise Transient("NETWORK_ERROR", "Connection to %s failed: %s" % (host, type(e).__name__))
    text = raw.decode("utf-8", "replace") if raw else ""
    try:
        parsed = json.loads(text) if text else None
    except ValueError:
        parsed = text
    return status, parsed


def _refusal(parsed):
    """(code, message) of a {message, code} refusal body, else (None, None)."""
    if isinstance(parsed, dict):
        code = parsed.get("code") or parsed.get("Code")
        message = parsed.get("message") or parsed.get("Message") or ""
        if code:
            prefix = str(code) + ": "
            message = str(message)
            if message.startswith(prefix):
                message = message[len(prefix):]
            return str(code), message
    return None, None


def signal_call(cfg, method, path, body=None, headers=None, retry=True, repeat=None):
    """A call to the signal API (/Signals...). 200 = success; anything else is a refusal with a real status.

    With retry, a network failure or a retryable answer is sent again unchanged (the call is idempotent). If it still
    fails, the error says the outcome is unknown and gives the exact command to repeat (`repeat`).
    """
    delays = list(RETRY_DELAYS_SECONDS) if retry else []
    attempt = 0
    while True:
        attempt += 1
        try:
            status, parsed = send(cfg, method, path, body=body, headers=headers)
        except Transient as t:
            if delays:
                time.sleep(delays.pop(0))
                continue
            extra = {"attempts": attempt}
            if method != "GET":
                extra["status"] = "unknown"
                if repeat:
                    extra["repeat_command"] = shell_command(repeat)
                if retry:
                    message = t.message + " The outcome is unknown. Sending the same command again is safe."
                else:
                    message = t.message + " The outcome is unknown and it was NOT sent again. Check before repeating."
                fail(t.code, message, extra)
            fail(t.code, t.message, extra)
        if status == 200:
            return parsed
        code, message = _refusal(parsed)
        if code is None:
            if status == 404:
                fail("SIGNAL_API_OFF", "The API answered a bare 404: " + ERROR_HINTS["SIGNAL_API_OFF"])
            code, message = "HTTP_%d" % status, "The API answered HTTP %d." % status
        if (code in RETRYABLE_CODES or status >= 500) and delays:
            time.sleep(delays.pop(0))
            continue
        extra = {"http_status": status}
        if code in ERROR_HINTS:
            extra["hint"] = ERROR_HINTS[code]
        if method != "GET" and (code in RETRYABLE_CODES or status >= 500):
            extra["status"] = "unknown"
            extra["attempts"] = attempt
            if repeat:
                extra["repeat_command"] = shell_command(repeat)
        fail(code, message, extra)


def copier_call(cfg, method, path, query=None, body=None):
    """A call to the copier API. 200 = success. A refusal is HTTP 201 {message, code}; the owner check answers
    401 / 403 / 503 with real statuses. Never sent again automatically."""
    try:
        status, parsed = send(cfg, method, path, body=body, query=query)
    except Transient as t:
        fail(t.code, t.message + " The outcome is unknown and it was NOT sent again. Check with `copiers` before "
                                 "repeating.", {"status": "unknown"})
    if status == 200:
        return parsed
    code, message = _refusal(parsed)
    if code is None:
        text = None
        if isinstance(parsed, dict):
            text = parsed.get("message") or parsed.get("Message")
        elif isinstance(parsed, str) and parsed:
            text = parsed
        # A refusal of the copier API is HTTP 201; some carry a message but no code (e.g. "Copier already exists ...").
        code = "COPIER_REFUSED" if status == 201 else "HTTP_%d" % status
        message = str(text) if text else "The API answered HTTP %d." % status
    extra = {"http_status": status}
    if code in ERROR_HINTS:
        extra["hint"] = ERROR_HINTS[code]
    fail(code, message, extra)


# ----------------------------------------------------------------------------------------------- validation

def _num(name, text, low=None, low_inclusive=False, high=None):
    try:
        v = float(text)
    except (TypeError, ValueError):
        fail("USAGE", "%s must be a number." % name)
    if v != v or v in (float("inf"), float("-inf")):
        fail("USAGE", "%s must be a finite number." % name)
    if low is not None and (v < low or (v == low and not low_inclusive)):
        fail("USAGE", "%s must be %s %s." % (name, "at least" if low_inclusive else "above", _fmt(low)))
    if high is not None and v > high:
        fail("USAGE", "%s must be at most %s." % (name, _fmt(high)))
    return v


def _fmt(v):
    return ("%.10f" % v).rstrip("0").rstrip(".") if isinstance(v, float) else str(v)


def _signal_id(text, what="signal id"):
    if not text or not ID_RE.match(text):
        fail("USAGE", "A %s is 1-64 characters of A-Z a-z 0-9 . _ : -" % what)
    return text


def _copier_id(text):
    if not text or not COPIER_RE.match(text):
        fail("USAGE", "A copier id looks like 2b7c565f-53cc-47c4-b1ee-0c7ad08fcc36 (see `copiers`).")
    return text


def new_signal_id():
    return "ai-%s-%s" % (datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S"), secrets.token_hex(3))


# ----------------------------------------------------------------------------------------------- views

def results_view(rows):
    out, summary = [], {}
    for r in rows if isinstance(rows, list) else []:
        if not isinstance(r, dict):
            continue
        _secret(r.get("slaveApiId"))
        out.append(dict((k, r.get(k)) for k in RESULT_FIELDS if k in r))
        s = summary.setdefault(r.get("action") or "?", {"ok": 0, "failed": 0, "codes": {}})
        s["ok" if r.get("success") else "failed"] += 1
        if r.get("code"):
            s["codes"][r["code"]] = s["codes"].get(r["code"], 0) + 1
    return out, summary


def copier_view(c):
    for k in ("slaveApiId", "apiKey", "userKey", "managerKey", "slavePassword", "masterPassword"):
        _secret(c.get(k))
    view = dict((k, c.get(k)) for k in COPIER_FIELDS if k in c)
    master = str(c.get("masterApiId") or "")
    if not master.startswith("sig_"):
        # Another master's id is a terminal id: never printed.
        _secret(master)
        view.pop("masterApiId", None)
    return view


def preview(method, path, body, headers, argv):
    out = {"preview": True, "nothing_sent": True, "method": method, "path": path}
    if body is not None:
        out["body"] = body
    if headers:
        out["headers"] = headers
    out["command"] = shell_command([a for a in argv if a != "--preview"])
    return out


# ----------------------------------------------------------------------------------------------- source commands

def cmd_sources(cfg, args):
    rows = signal_call(cfg, "GET", "/Signals/Sources") or []
    return {"sources": [dict((k, s.get(k)) for k in ("sourceId", "name", "enabled", "deletedUtc", "referenceBalance",
                                                      "currency", "requireRefPrice", "createdUtc"))
                        for s in rows if isinstance(s, dict)]}


def cmd_source(cfg, args):
    return signal_call(cfg, "GET", "/Signals/" + source_of(cfg, args))


def _symbol_spec(text):
    parts = text.split(":")
    if len(parts) < 2 or len(parts) > 5:
        fail("USAGE", "--symbol is NAME:CONTRACT_SIZE[:DIGITS[:LOT_MIN[:LOT_STEP]]], e.g. EURUSD:100000:5:0.01:0.01")
    name = parts[0]
    if not SYMBOL_RE.match(name):
        fail("USAGE", "A symbol name is 1-32 characters with no spaces.")
    spec = {"name": name, "contractSize": _num("contract size of " + name, parts[1], low=0)}
    if len(parts) > 2 and parts[2] != "":
        d = _num("digits of " + name, parts[2], low=0, low_inclusive=True, high=10)
        if d != int(d):
            fail("USAGE", "digits of %s must be a whole number." % name)
        spec["digits"] = int(d)
    if len(parts) > 3 and parts[3] != "":
        spec["lotMin"] = _num("lotMin of " + name, parts[3], low=0)
    if len(parts) > 4 and parts[4] != "":
        spec["lotStep"] = _num("lotStep of " + name, parts[4], low=0)
    return spec


def cmd_create_source(cfg, args):
    if not CURRENCY_RE.match(args.currency or ""):
        fail("USAGE", "--currency is a 3-letter code, e.g. USD.")
    symbols = [_symbol_spec(s) for s in args.symbol]
    if not symbols or len(symbols) > 500:
        fail("USAGE", "Give 1-500 --symbol options.")
    if len(set(s["name"].lower() for s in symbols)) != len(symbols):
        fail("USAGE", "Symbol names must be unique (ignoring case).")
    body = {"referenceBalance": _num("--balance", args.balance, low=0), "currency": args.currency.upper(),
            "symbols": symbols}
    if args.name is not None:
        if len(args.name) > 100:
            fail("USAGE", "--name is at most 100 characters.")
        body["name"] = args.name
    if args.leverage is not None:
        if args.leverage < 0:
            fail("USAGE", "--leverage must be 0 or more.")
        body["leverage"] = args.leverage
    if args.require_ref_price:
        body["requireRefPrice"] = True
    if args.preview:
        return preview("POST", "/Signals/Source", body, None, args.argv)
    # Not idempotent (each call creates a new source): never sent again automatically.
    src = signal_call(cfg, "POST", "/Signals/Source", body=body, retry=False)
    return {"status": "created", "source": src,
            "next": "Set MRPC_SIGNAL_SOURCE=%s (or pass --source) for the signal commands." % (src or {}).get("sourceId")}


def cmd_update_source(cfg, args):
    src = source_of(cfg, args)
    body = {}
    if args.name is not None:
        if len(args.name) > 100:
            fail("USAGE", "--name is at most 100 characters.")
        body["name"] = args.name
    if args.balance is not None:
        body["referenceBalance"] = _num("--balance", args.balance, low=0)
    if args.currency is not None:
        if not CURRENCY_RE.match(args.currency):
            fail("USAGE", "--currency is a 3-letter code, e.g. USD.")
        body["currency"] = args.currency.upper()
    if args.enable:
        body["enabled"] = True
    if args.disable:
        body["enabled"] = False
    if not body:
        fail("USAGE", "Nothing to change: give --name, --balance, --currency, --enable or --disable.")
    path = "/Signals/" + src
    if args.preview:
        return preview("PUT", path, body, None, args.argv)
    return {"status": "updated", "source": signal_call(cfg, "PUT", path, body=body, repeat=args.argv)}


def cmd_equity(cfg, args):
    src = source_of(cfg, args)
    body = {"equity": _num("equity", args.value, low=0)}
    path = "/Signals/%s/Equity" % src
    if args.preview:
        return preview("PUT", path, body, None, args.argv)
    s = signal_call(cfg, "PUT", path, body=body, repeat=args.argv) or {}
    return {"status": "updated", "sourceId": s.get("sourceId"), "referenceEquity": s.get("referenceEquity")}


# ----------------------------------------------------------------------------------------------- signal commands

def cmd_open(cfg, args):
    src = source_of(cfg, args)
    side = (args.side or "").upper()
    if side not in ("BUY", "SELL"):
        fail("USAGE", "SIDE is buy or sell.")
    if not SYMBOL_RE.match(args.symbol or ""):
        fail("USAGE", "SYMBOL is the name declared on the source, 1-32 characters, no spaces (case-sensitive).")
    lots = _num("LOTS", args.lots, low=0, high=1000000)
    if cfg.max_lots is not None and lots > cfg.max_lots:
        fail("LOTS_ABOVE_LIMIT", "%s lots is above MRPC_MAX_SIGNAL_LOTS (%s). Nothing was sent." % (_fmt(lots), _fmt(cfg.max_lots)),
             {"nothing_sent": True})
    signal_id = _signal_id(args.id) if args.id else new_signal_id()
    body = {"signalId": signal_id, "symbol": args.symbol, "side": side, "lots": lots}
    if args.sl is not None:
        body["sl"] = _num("--sl", args.sl, low=0, low_inclusive=True)
    if args.tp is not None:
        body["tp"] = _num("--tp", args.tp, low=0, low_inclusive=True)
    if args.ref_price is not None:
        body["refPrice"] = _num("--ref-price", args.ref_price, low=0)
    if args.magic is not None:
        if args.magic < 0:
            fail("USAGE", "--magic must be 0 or more.")
        body["magic"] = args.magic
    if args.comment is not None:
        if len(args.comment) > 31 or COMMENT_MARK_RE.match(args.comment):
            fail("USAGE", "--comment is at most 31 characters and must not start with __<digits>_.")
        body["comment"] = args.comment
    if args.max_delay is not None:
        if not 1 <= args.max_delay <= 60:
            fail("USAGE", "--max-delay is 1-60 seconds.")
        body["maxDelaySec"] = args.max_delay
    # The exact repeat: the same id and the same body.
    argv = [a for a in args.argv if a != "--preview"]
    if not args.id:
        argv = argv + ["--id", signal_id]
    path = "/Signals/%s/Open" % src
    if args.preview:
        return preview("POST", path, body, None, argv)
    sig = signal_call(cfg, "POST", path, body=body, repeat=argv)
    return {"status": "stored", "signal": sig, "signalId": signal_id, "repeat_command": shell_command(argv),
            "next": "Run `results %s` in a few seconds to see every subscriber's outcome." % signal_id}


def cmd_partial(cfg, args):
    src = source_of(cfg, args)
    sid = _signal_id(args.signal_id)
    if (args.remaining is None) == (args.lots is None):
        fail("USAGE", "Give exactly one of --remaining (lots to keep) or --lots (lots to close).")
    body, headers = {}, None
    argv = [a for a in args.argv if a != "--preview"]
    if args.remaining is not None:
        body["remainingLots"] = _num("--remaining", args.remaining, low=0, low_inclusive=True, high=1000000)
    else:
        body["lots"] = _num("--lots", args.lots, low=0, high=1000000)
        op = _signal_id(args.operation_id, "operation id") if args.operation_id else str(uuid.uuid4())
        headers = {"Idempotency-Key": op}
        if not args.operation_id:
            argv = argv + ["--operation-id", op]
    if args.ref_price is not None:
        body["refPrice"] = _num("--ref-price", args.ref_price, low=0)
    path = "/Signals/%s/%s/PartialClose" % (src, sid)
    if args.preview:
        return preview("POST", path, body, headers, argv)
    sig = signal_call(cfg, "POST", path, body=body, headers=headers, repeat=argv)
    out = {"status": "stored", "signal": sig, "repeat_command": shell_command(argv)}
    if headers:
        out["operationId"] = headers["Idempotency-Key"]
    return out


def cmd_modify(cfg, args):
    src = source_of(cfg, args)
    sid = _signal_id(args.signal_id)
    if args.sl is None and args.tp is None:
        fail("USAGE", "Give --sl and/or --tp (0 removes a level).")
    sl = _num("--sl", args.sl, low=0, low_inclusive=True) if args.sl is not None else None
    tp = _num("--tp", args.tp, low=0, low_inclusive=True) if args.tp is not None else None
    path = "/Signals/%s/%s/Modify" % (src, sid)
    if args.preview:
        body = {"sl": sl if sl is not None else "(current value, read when sent)",
                "tp": tp if tp is not None else "(current value, read when sent)"}
        return preview("POST", path, body, None, args.argv)
    if sl is None or tp is None:
        # The API sets both at once: a level the user did not give is read and kept as it is.
        current = signal_call(cfg, "GET", "/Signals/%s/%s" % (src, sid)) or {}
        if sl is None:
            sl = float(current.get("sl") or 0)
        if tp is None:
            tp = float(current.get("tp") or 0)
    body = {"sl": sl, "tp": tp}
    argv = ["modify", sid, "--source", src, "--sl", _fmt(sl), "--tp", _fmt(tp)]
    sig = signal_call(cfg, "POST", path, body=body, repeat=argv)
    return {"status": "stored", "signal": sig, "repeat_command": shell_command(argv)}


def cmd_close(cfg, args):
    src = source_of(cfg, args)
    sid = _signal_id(args.signal_id)
    body = None
    if args.ref_price is not None:
        body = {"refPrice": _num("--ref-price", args.ref_price, low=0)}
    path = "/Signals/%s/%s/Close" % (src, sid)
    if args.preview:
        return preview("POST", path, body, None, args.argv)
    sig = signal_call(cfg, "POST", path, body=body, repeat=args.argv)
    return {"status": "stored", "signal": sig,
            "next": "Run `results %s` in a few seconds to see every subscriber's close." % sid}


def cmd_signal(cfg, args):
    src = source_of(cfg, args)
    return signal_call(cfg, "GET", "/Signals/%s/%s" % (src, _signal_id(args.signal_id)))


def cmd_results(cfg, args):
    src = source_of(cfg, args)
    sid = _signal_id(args.signal_id)
    rows, summary = results_view(signal_call(cfg, "GET", "/Signals/%s/%s/Results" % (src, sid)))
    return {"signalId": sid, "rows": rows, "summary": summary,
            "note": "Rows hold subscribers' accounts and fills: private data. Failed subscribers retry by themselves."}


# ----------------------------------------------------------------------------------------------- subscriber commands

def cmd_subscribe(cfg, args):
    src = source_of(cfg, args)
    if args.risk_type not in RISK_TYPES:
        fail("USAGE", "--risk-type is one of " + ", ".join(RISK_TYPES) + ".")
    body = {"masterPlatform": "SIGNAL", "masterApiId": src,
            "slavePlatform": "MT4_MRPC" if args.platform == "mt4" else "MT5_MRPC",
            "slaveApiId": "***",
            "riskType": args.risk_type, "riskValue": _num("--risk-value", args.risk_value, low=0),
            "copySL": bool(args.copy_sl), "copyTP": bool(args.copy_tp)}
    if args.fixed_master_balance is not None:
        body["fixedMasterBalance"] = _num("--fixed-master-balance", args.fixed_master_balance, low=0)
    elif args.risk_type == "FixedBalanceMultiplier":
        fail("USAGE", "FixedBalanceMultiplier needs --fixed-master-balance.")
    if args.no_force_min_lot:
        body["forceMinLot"] = False
    if args.close_only:
        body["closeOnly"] = True
    if args.copy_existing:
        body["copyExistingTrades"] = True
    if args.preview:
        return preview("POST", "/StartCopier", body, None, args.argv)
    if not cfg.terminal_id:
        fail("SUBSCRIBER_TERMINAL_MISSING",
             "Set MRPC_SUBSCRIBER_TERMINAL_ID to the subscriber's MetaRPC terminal id (not in chat). Nothing was sent.",
             {"nothing_sent": True})
    body["slaveApiId"] = cfg.terminal_id
    res = copier_call(cfg, "POST", "/StartCopier", body=body) or {}
    if isinstance(res, dict):
        for k in ("dstId", "slaveAccountId", "masterAccountId"):
            _secret(res.get(k))
    copier_id = res.get("copierId") if isinstance(res, dict) else None
    return {"status": "started", "copierId": copier_id, "sourceId": src, "slavePlatform": body["slavePlatform"],
            "riskType": body["riskType"], "riskValue": body["riskValue"], "copySL": body["copySL"],
            "copyTP": body["copyTP"], "closeOnly": bool(args.close_only),
            "billing": "The copier costs $1 per 720 hours while it runs (charged per minute; nothing while paused)."}


def cmd_copiers(cfg, args):
    rows = copier_call(cfg, "GET", "/CopiersByApiKey") or []
    views = [copier_view(c) for c in rows if isinstance(c, dict)] if isinstance(rows, list) else []
    if args.source:
        if not SOURCE_RE.match(args.source):
            fail("USAGE", "A source id is sig_ followed by 24 hex digits.")
        views = [v for v in views if v.get("masterApiId") == args.source]
    return {"copiers": views}


def cmd_close_only(cfg, args):
    cid = _copier_id(args.copier_id)
    on = args.state == "on"
    query = {"id": cid, "closeOnly": "true" if on else "false"}
    if args.preview:
        return preview("GET", "/UpdateCopier?" + urllib.parse.urlencode(query), None, None, args.argv)
    copier_call(cfg, "GET", "/UpdateCopier", query=query)
    return {"status": "updated", "copierId": cid, "closeOnly": on,
            "note": ("No new signals are opened by this copier; its copies keep following closes, partial closes and "
                     "SL/TP. Signals refused while close-only are never opened by it later.") if on else
                    "The copier opens new signals again (signals refused while it was close-only stay refused)."}


def cmd_pause(cfg, args, paused):
    cid = _copier_id(args.copier_id)
    query = {"id": cid, "paused": "true" if paused else "false"}
    if args.preview:
        return preview("GET", "/CopierPause?" + urllib.parse.urlencode(query), None, None, args.argv)
    res = copier_call(cfg, "GET", "/CopierPause", query=query)
    out = {"status": "paused" if paused else "resumed", "copierId": cid}
    if isinstance(res, str) and res.strip('"') == "SKIPPED":
        out["status"] = "skipped"
    out["note"] = ("A paused copier changes nothing on its account (closes included) until it is resumed; it is not "
                   "billed while paused.") if paused else "Changes sent while it was paused are applied now."
    return out


# ----------------------------------------------------------------------------------------------- CLI

class JsonArgumentParser(argparse.ArgumentParser):
    """argparse that reports usage errors as JSON on stdout with exit code 1."""

    def error(self, message):
        emit({"error": "USAGE", "message": message + " (run with --help)"})
        sys.exit(1)


ENV_HELP = """environment variables:
  MRPC_API_KEY                 your own mrpc.pro API key (https://mrpc.pro/my) - required
  MRPC_SIGNAL_SOURCE           default source id (sig_...); --source overrides it
  MRPC_SUBSCRIBER_TERMINAL_ID  subscriber's MetaRPC terminal id, for `subscribe` only (never printed)
  MRPC_MAX_SIGNAL_LOTS         optional cap in lots for `open` (unset: no cap)
  MRPC_BASE_URL                testing only; must be https://<name>.mrpc.pro

A signal goes to EVERY subscriber of the source at once. Signal calls are idempotent and are resent unchanged
(at most 3 times) after a network error or a retryable answer. --preview shows the request without sending it.
Output is JSON on stdout; errors are {"error": CODE, "message": ...} with exit code 1."""


def build_parser():
    parser = JsonArgumentParser(
        prog="mrpc_signals.py",
        description="Send your own trading signals to your mrpc.pro signal source; every subscriber MT4/MT5 account "
                    "copies them.",
        epilog=ENV_HELP, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--version", action="version", version="%(prog)s " + VERSION)
    sub = parser.add_subparsers(dest="command", metavar="COMMAND")

    def add(name, help_text, func, source=True):
        p = sub.add_parser(name, help=help_text, description=help_text, epilog=ENV_HELP,
                           formatter_class=argparse.RawDescriptionHelpFormatter)
        p.set_defaults(func=func)
        if source:
            p.add_argument("--source", help="signal source id, sig_... (default: MRPC_SIGNAL_SOURCE)")
        return p

    preview_help = "only show the request that would be sent; nothing is sent"

    add("sources", "List your signal sources.", cmd_sources, source=False)
    add("source", "One source: its settings, symbols and open signals.", cmd_source)

    p = add("create-source", "Create a signal source (requireRefPrice is fixed at creation).", cmd_create_source,
            source=False)
    p.add_argument("--name", help="display name, at most 100 characters")
    p.add_argument("--balance", required=True, help="reference balance that balance-based sizing compares to")
    p.add_argument("--currency", required=True, help="3-letter currency, e.g. USD")
    p.add_argument("--symbol", action="append", default=[], required=True,
                   help="NAME:CONTRACT_SIZE[:DIGITS[:LOT_MIN[:LOT_STEP]]], repeat per symbol, e.g. EURUSD:100000:5:0.01:0.01")
    p.add_argument("--leverage", type=int, help="informational leverage, 0 or more")
    p.add_argument("--require-ref-price", action="store_true",
                   help="every open must carry --ref-price (allows subscribers' fixed SL/TP pips and slippage guard)")
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("update-source", "Change a source's name, reference balance or currency, or enable/disable it.",
            cmd_update_source)
    p.add_argument("--name")
    p.add_argument("--balance", help="new reference balance")
    p.add_argument("--currency", help="3-letter currency")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--enable", action="store_true", help="take new opens again")
    g.add_argument("--disable", action="store_true",
                   help="no new opens and no new subscribers; open signals still reach every subscriber")
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("equity", "Push the strategy's equity (EquityMultiplier subscribers size against it).", cmd_equity)
    p.add_argument("value", help="equity, above 0")
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("open", "Open a signal (a market position) for every subscriber.", cmd_open)
    p.add_argument("side", help="buy or sell")
    p.add_argument("symbol", help="symbol exactly as declared on the source, e.g. EURUSD")
    p.add_argument("lots", help="the signal's lots (each subscriber sizes its own copy)")
    p.add_argument("--id", help="your signal id (default: a new ai-<UTC time>-<hex> id)")
    p.add_argument("--sl", help="stop loss price (omit for none)")
    p.add_argument("--tp", help="take profit price (omit for none)")
    p.add_argument("--ref-price", dest="ref_price", help="your reference entry price")
    p.add_argument("--magic", type=int, help="magic number, 0 or more")
    p.add_argument("--comment", help="comment, at most 31 characters")
    p.add_argument("--max-delay", dest="max_delay", type=int,
                   help="1-60: a subscriber that cannot start its order within this many seconds skips it")
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("partial", "Partially close a signal: --remaining (lots to keep, preferred) or --lots (lots to close).",
            cmd_partial)
    p.add_argument("signal_id")
    p.add_argument("--remaining", help="lots to keep open (absolute; 0 closes the signal)")
    p.add_argument("--lots", help="lots to close (sent with an operation id)")
    p.add_argument("--operation-id", dest="operation_id",
                   help="operation id for --lots; give the printed one only to repeat the same partial close")
    p.add_argument("--ref-price", dest="ref_price", help="your reference close price")
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("modify", "Set a signal's SL/TP (absolute prices; 0 removes; a level not given is kept).", cmd_modify)
    p.add_argument("signal_id")
    p.add_argument("--sl", help="new stop loss price, 0 removes it")
    p.add_argument("--tp", help="new take profit price, 0 removes it")
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("close", "Close a signal for every subscriber.", cmd_close)
    p.add_argument("signal_id")
    p.add_argument("--ref-price", dest="ref_price", help="your reference close price")
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("signal", "A signal as it is now.", cmd_signal)
    p.add_argument("signal_id")

    p = add("results", "What every subscriber did with a signal, plus a summary per action.", cmd_results)
    p.add_argument("signal_id")

    p = add("subscribe", "Start a copier: the account in MRPC_SUBSCRIBER_TERMINAL_ID follows the source "
                         "($1 per 720 h while it runs).", cmd_subscribe)
    p.add_argument("--platform", required=True, choices=["mt4", "mt5"], help="the subscriber terminal's platform")
    p.add_argument("--risk-type", dest="risk_type", required=True, help=" | ".join(RISK_TYPES))
    p.add_argument("--risk-value", dest="risk_value", required=True, help="multiplier, or the lots for FixedLot")
    p.add_argument("--fixed-master-balance", dest="fixed_master_balance", help="for FixedBalanceMultiplier")
    p.add_argument("--copy-sl", dest="copy_sl", action="store_true", help="copy the signals' stop loss (default off)")
    p.add_argument("--copy-tp", dest="copy_tp", action="store_true", help="copy the signals' take profit (default off)")
    p.add_argument("--no-force-min-lot", dest="no_force_min_lot", action="store_true",
                   help="refuse opens below the broker's minimum lot instead of opening the minimum")
    p.add_argument("--close-only", dest="close_only", action="store_true", help="start close-only")
    p.add_argument("--copy-existing", dest="copy_existing", action="store_true",
                   help="also copy the signals already open")
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("copiers", "Your copiers (with --source: only those following that source).", cmd_copiers, source=False)
    p.add_argument("--source", help="only copiers following this source")

    p = add("close-only", "Switch a copier's close-only on or off.", cmd_close_only, source=False)
    p.add_argument("copier_id")
    p.add_argument("state", choices=["on", "off"])
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("pause", "Pause a copier: it changes nothing until resumed.", lambda c, a: cmd_pause(c, a, True),
            source=False)
    p.add_argument("copier_id")
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("resume", "Resume a paused copier.", lambda c, a: cmd_pause(c, a, False), source=False)
    p.add_argument("copier_id")
    p.add_argument("--preview", action="store_true", help=preview_help)
    return parser


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        parser.print_help()
        return 1
    args.argv = argv
    try:
        cfg = load_config()
        emit(args.func(cfg, args))
        return 0
    except SkillError as e:
        out = {"error": e.code, "message": e.message}
        out.update(e.extra)
        emit(out)
        return 1
    except KeyboardInterrupt:
        emit({"error": "INTERRUPTED", "message": "Stopped by the user. If a change was being sent, check it with "
                                                 "`signal` / `copiers` before sending it again."})
        return 1
    except Exception as e:  # never print a traceback
        emit({"error": "INTERNAL_ERROR", "message": "%s: %s" % (type(e).__name__, e)})
        return 1


if __name__ == "__main__":
    sys.exit(main())
