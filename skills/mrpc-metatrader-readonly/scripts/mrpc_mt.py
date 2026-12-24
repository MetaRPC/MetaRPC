#!/usr/bin/env python3
# Copyright (c) 2026 Meta RPC LLC. MIT License (see ../LICENSE).
"""Read-only MetaTrader 4/5 account reader for AI agents, on top of the mrpc.pro cloud API.

The script only READS an account: summary, open positions and pending orders, closed-trade history,
the current quote of a symbol, recent price bars and trade statistics. It contains no trading call
at all (no OrderSend / OrderModify / OrderClose). The single state-changing call is `stop`, which
stops the cloud terminal and runs only with an explicit `--yes`.

Configuration comes ONLY from environment variables:
  MRPC_API_KEY   your own API key from https://mrpc.pro/my (required)
  MT_PLATFORM    mt5 (default) or mt4
  MT_LOGIN       MetaTrader account number (required)
  MT_PASSWORD    MetaTrader password; the INVESTOR (read-only) password is recommended (required)
  MT_SERVER      broker server name exactly as MetaTrader shows it, e.g. "MetaQuotes-Demo" (required)
  MRPC_BASE_URL  optional, for testing only; must be https:// and a host ending in ".mrpc.pro"

Network: HTTPS GET requests to https://mt5.mrpc.pro or https://mt4.mrpc.pro only (or the
MRPC_BASE_URL host, which must also be a *.mrpc.pro host). Redirects are refused. Nothing is written
to disk; the cloud terminal id is kept in memory for the run and never printed.

Python 3.8+, standard library only.
"""

import argparse
import datetime
import json
import os
import re
import socket
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

VERSION = "1.0.0"
USER_AGENT = "mrpc-metatrader-readonly-skill/" + VERSION
DEFAULT_BASE_URLS = {"mt5": "https://mt5.mrpc.pro", "mt4": "https://mt4.mrpc.pro"}
ALLOWED_HOST_SUFFIX = ".mrpc.pro"

# ConnectEx: the server waits up to this long for a cold terminal start (its default is 120 s);
# the HTTP read timeout adds a margin on top.
CONNECT_TIMEOUT_SECONDS = 120
CONNECT_HTTP_TIMEOUT_SECONDS = 150
# Every other call: the server answers within 15-30 s (90 s for trades, which this script never sends).
CALL_HTTP_TIMEOUT_SECONDS = 60
# TradeStats runs five terminal reads one after another (each with its own 15-30 s limit plus queue
# time), so it gets the same long HTTP timeout as ConnectEx.
STATS_HTTP_TIMEOUT_SECONDS = 150

MT5_TIMEFRAMES = ["M1", "M2", "M3", "M4", "M5", "M6", "M10", "M12", "M15", "M20", "M30",
                  "H1", "H2", "H3", "H4", "H6", "H8", "H12", "D1", "W1", "MN1"]
MT4_TIMEFRAMES = ["M1", "M5", "M15", "M30", "H1", "H4", "D1", "W1", "MN1"]
TIMEFRAME_MINUTES = {"M1": 1, "M2": 2, "M3": 3, "M4": 4, "M5": 5, "M6": 6, "M10": 10, "M12": 12, "M15": 15,
                     "M20": 20, "M30": 30, "H1": 60, "H2": 120, "H3": 180, "H4": 240, "H6": 360, "H8": 480,
                     "H12": 720, "D1": 1440, "W1": 10080, "MN1": 43200}

MT4_ORDER_TYPES = {0: "buy", 1: "sell", 2: "buy_limit", 3: "sell_limit", 4: "buy_stop", 5: "sell_stop",
                   6: "balance", 7: "credit",
                   "OO_OP_BUY": "buy", "OO_OP_SELL": "sell", "OO_OP_BUYLIMIT": "buy_limit",
                   "OO_OP_SELLLIMIT": "sell_limit", "OO_OP_BUYSTOP": "buy_stop", "OO_OP_SELLSTOP": "sell_stop",
                   "OO_OP_BALANCE": "balance", "OO_OP_CREDIT": "credit"}
MT5_ORDER_TYPES_BY_NUMBER = {0: "buy", 1: "sell", 2: "buy_limit", 3: "sell_limit", 4: "buy_stop", 5: "sell_stop",
                             6: "buy_stop_limit", 7: "sell_stop_limit", 8: "close_by"}

# Values that must never appear in any output: API key, password, terminal id. Filled at run time.
_SECRETS = []
# Any GUID-shaped text is masked too: the server puts the terminal id into some error messages (for
# example CONNECT_TIMEOUT) before the script knows the id.
# Terminal ids look like a GUID or like "mt5_live_<32 hex>"; both shapes are masked, plus any bare 32-hex run.
_GUID_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}"
                      r"|(?<![0-9A-Za-z])(?:mt[45]|MT[45])_[A-Za-z0-9]+_[0-9a-fA-F]{16,}"
                      r"|(?<![0-9a-fA-F])[0-9a-fA-F]{32}(?![0-9a-fA-F])")


# ----------------------------------------------------------------------------------------------- output

def _scrub(text):
    """Removes every known secret from a text that goes to the output."""
    text = "" if text is None else str(text)
    for secret in _SECRETS:
        if not secret:
            continue
        if len(secret) >= 4:
            text = text.replace(secret, "***")
        else:
            # A very short password is masked where it stands as a whole token, so ordinary words survive.
            text = re.sub(r"(?<![0-9A-Za-z])" + re.escape(secret) + r"(?![0-9A-Za-z])", "***", text)
    return _GUID_RE.sub("***", text)


def emit(obj):
    sys.stdout.write(json.dumps(obj, separators=(",", ":"), ensure_ascii=True) + "\n")
    sys.stdout.flush()


class SkillError(Exception):
    def __init__(self, code, message, extra=None):
        Exception.__init__(self, code)
        self.code = code
        self.message = message
        self.extra = extra or {}


def fail(code, message, extra=None):
    raise SkillError(code, message, extra)


# ----------------------------------------------------------------------------------------------- configuration

def resolve_base_url(platform):
    """The API host. MRPC_BASE_URL (testing only) is accepted only as https://<host>.mrpc.pro."""
    raw = (os.environ.get("MRPC_BASE_URL") or "").strip()
    if not raw:
        return DEFAULT_BASE_URLS[platform]
    try:
        parts = urllib.parse.urlsplit(raw)
        host = (parts.hostname or "").lower()
        port = parts.port
    except ValueError:
        fail("BASE_URL_REFUSED", "MRPC_BASE_URL is not a valid URL; unset it to use the default mrpc.pro host.")
    host_re = re.compile(r"^([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+mrpc\.pro$")
    if (parts.scheme.lower() != "https"
            or parts.username is not None or parts.password is not None
            or not host_re.match(host)
            or port not in (None, 443)
            or parts.path not in ("", "/") or parts.query or parts.fragment):
        fail("BASE_URL_REFUSED",
             "MRPC_BASE_URL must be https://<name>.mrpc.pro with no path, port, query or user info. "
             "Credentials are only ever sent to mrpc.pro; unset MRPC_BASE_URL to use the default host.")
    return "https://" + host


class Config(object):
    pass


def load_config():
    cfg = Config()
    cfg.platform = (os.environ.get("MT_PLATFORM") or "mt5").strip().lower()
    if cfg.platform not in ("mt4", "mt5"):
        fail("CONFIG_INVALID", "MT_PLATFORM must be mt5 or mt4.")
    # The host is checked first, so a refused MRPC_BASE_URL stops the run before anything else.
    cfg.base_url = resolve_base_url(cfg.platform)

    cfg.api_key = (os.environ.get("MRPC_API_KEY") or "").strip()
    if not cfg.api_key:
        fail("MRPC_API_KEY_MISSING",
             "Set MRPC_API_KEY to your own mrpc.pro API key (sign up and copy it at https://mrpc.pro/my).")
    if not all(33 <= ord(c) < 127 for c in cfg.api_key):
        # The value is never echoed: a key pasted with a line break would otherwise surface in a header error.
        fail("CONFIG_INVALID",
             "MRPC_API_KEY contains spaces, line breaks or non-ASCII characters. Copy it again from "
             "https://mrpc.pro/my as one line.")
    _SECRETS.append(cfg.api_key)

    login = (os.environ.get("MT_LOGIN") or "").strip()
    if not login:
        fail("MT_LOGIN_MISSING", "Set MT_LOGIN to the MetaTrader account number.")
    if not login.isdigit():
        fail("CONFIG_INVALID", "MT_LOGIN must be the numeric MetaTrader account number.")
    cfg.login = int(login)

    cfg.password = os.environ.get("MT_PASSWORD") or ""
    if not cfg.password:
        fail("MT_PASSWORD_MISSING",
             "Set MT_PASSWORD to the account password; the broker INVESTOR (read-only) password is recommended.")
    _SECRETS.append(cfg.password)
    _SECRETS.append(urllib.parse.quote_plus(cfg.password))
    _SECRETS.append(urllib.parse.quote(cfg.password, safe=""))
    _SECRETS.append(urllib.parse.quote(cfg.password))

    cfg.server = (os.environ.get("MT_SERVER") or "").strip()
    if not cfg.server:
        fail("MT_SERVER_MISSING", "Set MT_SERVER to the broker server name exactly as MetaTrader shows it.")
    return cfg


# ----------------------------------------------------------------------------------------------- HTTP

class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Refuses every redirect, so the API key and credentials can never be forwarded to another host."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


_OPENER = urllib.request.build_opener(_NoRedirect(),
                                      urllib.request.HTTPSHandler(context=ssl.create_default_context()))


def _error_from_reply(err):
    code = err.get("errorCode") or err.get("type") or "API_ERROR"
    parts = [err.get("errorMessage") or ""]
    for key in ("mqlErrorDescription", "mqlErrorTradeDescription"):
        if err.get(key):
            parts.append(str(err[key]))
    extra = {}
    for prop in err.get("properties") or []:
        name = str(prop.get("errorArgKey") or "")
        if name.lower() in ("retryafterseconds", "retry_after_seconds"):
            extra["retry_after_seconds"] = prop.get("errorArgValue")
    message = "; ".join(p for p in parts if p) or code
    if code == "REQUESTED_TERMINAL_ID_IS_ALREADY_EXISTED_BUT_CREDENTIALS_HASH_IS_DIFFERENT":
        message = ("A cloud terminal for this login is already running with a different password (for example the "
                   "master password while MT_PASSWORD now holds the investor one). Nothing was changed. To switch: "
                   "with the user's OK, stop that terminal at https://mrpc.pro/my, or run `stop --yes` with the "
                   "password it was started with, then retry. Check first that no copier or other app uses it.")
    return SkillError(_scrub(code), _scrub(message), extra)


def http_get(cfg, path, params=None, terminal_id=None, timeout=CALL_HTTP_TIMEOUT_SECONDS):
    """One GET to the mrpc.pro REST API. Returns the reply's `data` object or raises SkillError."""
    query = ""
    if params:
        query = "?" + urllib.parse.urlencode([(k, v) for k, v in params.items() if v is not None], doseq=True)
    headers = {"APIKey": cfg.api_key, "Accept": "application/json", "User-Agent": USER_AGENT}
    if terminal_id:
        headers["id"] = terminal_id
    req = urllib.request.Request(cfg.base_url + path + query, headers=headers, method="GET")
    # The URL can carry the password (ConnectEx); it is never put into any message.
    try:
        with _OPENER.open(req, timeout=timeout) as resp:
            body = resp.read()
    except urllib.error.HTTPError as e:
        body = b""
        try:
            body = e.read()
        except Exception:
            pass
        try:
            parsed = json.loads(body.decode("utf-8"))
            if isinstance(parsed, dict) and isinstance(parsed.get("error"), dict):
                raise _error_from_reply(parsed["error"])
        except (ValueError, UnicodeDecodeError):
            pass
        if 300 <= e.code < 400:
            fail("REDIRECT_REFUSED", "The API answered with a redirect (HTTP %d); redirects are refused." % e.code)
        if e.code in (401, 403):
            fail("HTTP_%d" % e.code, "The API refused the request (HTTP %d). Check MRPC_API_KEY." % e.code)
        fail("HTTP_%d" % e.code, "The API answered HTTP %d for %s." % (e.code, path))
    except urllib.error.URLError as e:
        reason = getattr(e, "reason", e)
        if isinstance(reason, socket.timeout):
            fail("NETWORK_TIMEOUT", "No answer from %s within %d s (%s)." % (urllib.parse.urlsplit(cfg.base_url).hostname, timeout, path))
        fail("NETWORK_ERROR", "Could not reach %s: %s" % (urllib.parse.urlsplit(cfg.base_url).hostname, _scrub(reason)))
    except (socket.timeout, TimeoutError):
        fail("NETWORK_TIMEOUT", "No answer from %s within %d s (%s)." % (urllib.parse.urlsplit(cfg.base_url).hostname, timeout, path))
    except OSError as e:  # TLS failures, connection resets
        fail("NETWORK_ERROR", "Connection to %s failed: %s" % (urllib.parse.urlsplit(cfg.base_url).hostname, _scrub(type(e).__name__)))

    try:
        parsed = json.loads(body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        fail("BAD_REPLY", "The API reply to %s was not JSON." % path)
    if not isinstance(parsed, dict):
        fail("BAD_REPLY", "Unexpected API reply to %s." % path)
    if parsed.get("error"):
        if isinstance(parsed["error"], dict):
            raise _error_from_reply(parsed["error"])
        fail("API_ERROR", _scrub(parsed["error"]))
    data = parsed.get("data")
    return data if isinstance(data, dict) else {}


class Session(object):
    """Holds the cloud terminal id in memory for this run only (never written, never printed)."""

    def __init__(self, cfg):
        self.cfg = cfg
        self._terminal_id = None

    def connect(self):
        # No `name` and no `id`: ConnectEx then returns the terminal already running for this
        # API key + login + server, so repeated commands do not start new terminals.
        params = {"user": self.cfg.login, "password": self.cfg.password,
                  "mtClusterName": self.cfg.server, "timeoutSeconds": CONNECT_TIMEOUT_SECONDS}
        data = http_get(self.cfg, "/ConnectEx", params, timeout=CONNECT_HTTP_TIMEOUT_SECONDS)
        terminal_id = data.get("terminalInstanceGuid")
        if not terminal_id:
            fail("CONNECT_FAILED", "ConnectEx returned no terminal.")
        _SECRETS.append(str(terminal_id))
        self._terminal_id = str(terminal_id)

    def get(self, path, params=None, not_ready_retries=0, timeout=CALL_HTTP_TIMEOUT_SECONDS):
        if not self._terminal_id:
            self.connect()
        attempt = 0
        while True:
            try:
                return http_get(self.cfg, path, params, terminal_id=self._terminal_id, timeout=timeout)
            except SkillError as e:
                if e.code == "QUOTE_HISTORY_NOT_READY" and attempt < not_ready_retries:
                    attempt += 1
                    time.sleep(3)
                    continue
                raise


# ----------------------------------------------------------------------------------------------- helpers

def compact(d):
    """Drops None and empty-string values."""
    return dict((k, v) for k, v in d.items() if v is not None and v != "")


def num(v, digits=None):
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return round(f, digits) if digits is not None else f


def _whole_seconds(ts):
    """Drops fractional seconds, so MT4 and MT5 both give YYYY-MM-DDTHH:MM:SS."""
    if len(ts) > 19 and ts[19] == ".":
        ts = ts[:19] + ("Z" if ts.endswith("Z") else "")
    return ts


def server_time(ts):
    """A broker-clock Timestamp ("...Z" on the wire) as plain server time, or None when unset."""
    if not ts or not isinstance(ts, str) or ts.startswith("0001-") or ts.startswith("1970-01-01T00:00:00"):
        return None
    ts = _whole_seconds(ts)
    return ts[:-1] if ts.endswith("Z") else ts


def utc_time(ts):
    if not ts or not isinstance(ts, str) or ts.startswith("0001-") or ts.startswith("1970-01-01T00:00:00"):
        return None
    return _whole_seconds(ts)


def symbol_error(e, symbol):
    """Turns the terminal's raw unknown-symbol error into SYMBOL_NOT_FOUND; other errors pass through."""
    text = "%s %s" % (e.code, e.message)
    if ("UnknownSymbol" in text or "4301" in text
            or (e.code == "MQL4_EXECUTION_FAILED" and "SymbolSelect" in text)):
        return SkillError("SYMBOL_NOT_FOUND",
                          "Symbol %s is not known at this broker. Check the exact name in Market Watch: brokers "
                          "add suffixes or use other names (EURUSD.m, EURUSDm, GOLD for XAUUSD)." % _scrub(symbol))
    return e


def epoch_to_iso(v, utc):
    try:
        seconds = int(v)
    except (TypeError, ValueError):
        return None
    if seconds <= 0:
        return None
    text = datetime.datetime(1970, 1, 1) + datetime.timedelta(seconds=seconds)
    return text.strftime("%Y-%m-%dT%H:%M:%S") + ("Z" if utc else "")


def enum_tail(v, prefix):
    """"BMT5_POSITION_TYPE_BUY" -> "buy"."""
    if isinstance(v, str):
        return (v[len(prefix):] if v.startswith(prefix) else v).lower()
    return v


def mt5_order_type(v, prefix):
    if isinstance(v, int):
        return MT5_ORDER_TYPES_BY_NUMBER.get(v, v)
    return enum_tail(v, prefix)


def mt4_order_type(v):
    return MT4_ORDER_TYPES.get(v, v)


def parse_when(text, end_of_day=False):
    """YYYY-MM-DD or YYYY-MM-DDTHH:MM[:SS] -> YYYY-MM-DDTHH:MM:SS."""
    text = text.strip().replace(" ", "T")
    if text.endswith("Z"):
        text = text[:-1]
    for fmt in ("%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M", "%Y-%m-%d"):
        try:
            dt = datetime.datetime.strptime(text, fmt)
        except ValueError:
            continue
        if fmt == "%Y-%m-%d" and end_of_day:
            dt = dt.replace(hour=23, minute=59, second=59)
        return dt.strftime("%Y-%m-%dT%H:%M:%S")
    fail("USAGE", "Dates must look like 2026-10-01 or 2026-10-01T14:30:00.")


# ----------------------------------------------------------------------------------------------- views

def account_view(cfg, d):
    leverage = d.get("accountLeverage") or 0
    balance = num(d.get("accountBalance"))
    equity = num(d.get("accountEquity"))
    trade_allowed = d.get("accountTradeAllowed")
    if cfg.platform == "mt4":
        connected = bool(leverage) and bool(d.get("accountLogin"))
        is_investor = d.get("isInvestor")
        read_only = bool(is_investor) if connected else None
        basis = "isInvestor" if connected else "not connected yet"
    else:
        connected = d.get("terminalConnected") if "terminalConnected" in d else bool(leverage)
        is_investor = None
        read_only = (not trade_allowed) if connected else None
        basis = ("accountTradeAllowed=false: investor login, or trading disabled by the broker"
                 if read_only else ("accountTradeAllowed" if connected else "not connected yet"))
    trade_mode_prefix = "ACCOUNT_TRADE_MODE_" if cfg.platform == "mt4" else "MRPC_ACCOUNT_TRADE_MODE_"
    margin_mode_prefix = "ACCOUNT_MARGIN_MODE_" if cfg.platform == "mt4" else "MRPC_ACCOUNT_MARGIN_MODE_"
    return compact({
        "platform": cfg.platform,
        "login": d.get("accountLogin"),
        "name": d.get("accountUserName"),
        "broker": d.get("accountCompanyName"),
        "server": cfg.server,
        "account_type": enum_tail(d.get("accountTradeMode"), trade_mode_prefix),
        "currency": d.get("accountCurrency"),
        "balance": balance,
        "equity": equity,
        "floating_profit": round(equity - balance, 2) if balance is not None and equity is not None else None,
        "credit": num(d.get("accountCredit")),
        "margin": num(d.get("accountMargin")),
        "free_margin": num(d.get("accountMarginFree")),
        "margin_level_pct": num(d.get("accountMarginLevel"), 2),
        "leverage": leverage,
        "margin_mode": enum_tail(d.get("accountMarginMode"), margin_mode_prefix),
        "connected_to_broker": connected,
        "trade_allowed": trade_allowed,
        "is_investor": is_investor,
        "read_only": read_only,
        "read_only_basis": basis,
        "server_time": server_time(d.get("serverTime")),
        "server_time_utc": utc_time(d.get("serverTimeUtc")),
        "server_utc_offset_seconds": d.get("serverUtcOffsetSeconds"),
    })


def read_account(session):
    return account_view(session.cfg, session.get("/AccountSummary"))


def cmd_status(session, args):
    acc = read_account(session)
    out = {"connected": True, "platform": acc.get("platform"), "server": acc.get("server"),
           "login": acc.get("login"), "account_type": acc.get("account_type"),
           "connected_to_broker": acc.get("connected_to_broker"),
           "read_only": acc.get("read_only"), "read_only_basis": acc.get("read_only_basis")}
    if acc.get("read_only") is False:
        out["advice"] = ("This login can trade. For read-only access use the broker INVESTOR password in MT_PASSWORD "
                         "(stop this terminal first, with the user's OK, or the switch is refused); "
                         "this tool never trades either way.")
    elif acc.get("read_only") is None:
        out["advice"] = "The terminal is not connected to the broker yet; run the command again in a minute."
    return compact(out)


def cmd_account(session, args):
    return read_account(session)


def cmd_positions(session, args):
    cfg = session.cfg
    positions, pending = [], []
    if cfg.platform == "mt5":
        d = session.get("/OpenedOrders", {"inputSortMode": "BMT5_OPENED_ORDER_SORT_BY_OPEN_TIME_ASC"})
        for p in d.get("positionInfos") or []:
            positions.append(compact({
                "ticket": p.get("ticket"), "symbol": p.get("symbol"),
                "type": enum_tail(p.get("type"), "BMT5_POSITION_TYPE_"),
                "volume": num(p.get("volume")), "open_price": num(p.get("priceOpen")),
                "current_price": num(p.get("priceCurrent")), "sl": num(p.get("stopLoss")),
                "tp": num(p.get("takeProfit")), "profit": num(p.get("profit")), "swap": num(p.get("swap")),
                "commission": num(p.get("positionCommission")),
                "open_time": server_time(p.get("openTime")), "open_time_utc": utc_time(p.get("openTimeUtc")),
                "magic": p.get("magicNumber") or None, "comment": p.get("comment")}))
        for o in d.get("openedOrders") or []:
            pending.append(compact({
                "ticket": o.get("ticket"), "symbol": o.get("symbol"),
                "type": mt5_order_type(o.get("type"), "BMT5_ORDER_TYPE_"),
                "volume": num(o.get("volumeCurrent")), "price": num(o.get("priceOpen")),
                "stop_limit_price": num(o.get("stopLimit")) or None, "current_price": num(o.get("priceCurrent")),
                "sl": num(o.get("stopLoss")), "tp": num(o.get("takeProfit")),
                "setup_time": server_time(o.get("timeSetup")), "setup_time_utc": utc_time(o.get("timeSetupUtc")),
                "expiration": server_time(o.get("timeExpiration")),
                "magic": o.get("magicNumber") or None, "comment": o.get("comment")}))
    else:
        d = session.get("/OpenedOrders", {"sortType": "SORT_BY_OPEN_TIME_ASC"})
        for o in d.get("orderInfos") or []:
            kind = mt4_order_type(o.get("orderType"))
            row = compact({
                "ticket": o.get("ticket"), "symbol": o.get("symbol"), "type": kind,
                "volume": num(o.get("lots")), "open_price": num(o.get("openPrice")),
                "sl": num(o.get("stopLoss")), "tp": num(o.get("takeProfit")),
                "profit": num(o.get("profit")), "swap": num(o.get("swap")), "commission": num(o.get("commision")),
                "open_time": server_time(o.get("openTime")), "open_time_utc": utc_time(o.get("openTimeUtc")),
                "expiration": server_time(o.get("expirationTime")),
                "magic": o.get("magicNumber") or None, "comment": o.get("comment")})
            if kind in ("buy", "sell"):
                row.pop("expiration", None)
                positions.append(row)
            else:
                for k in ("profit", "swap", "commission"):
                    row.pop(k, None)
                if "open_price" in row:
                    row["price"] = row.pop("open_price")
                pending.append(row)
    floating = sum((p.get("profit") or 0) + (p.get("swap") or 0) + (p.get("commission") or 0) for p in positions)
    return {"positions_count": len(positions), "pending_orders_count": len(pending),
            "floating_profit": round(floating, 2), "positions": positions, "pending_orders": pending}


def _paged(session, path, params, list_key, limit):
    rows, token, total, pages = [], "", None, 0
    page_size = max(1, min(limit, 1000))
    while True:
        p = dict(params)
        p["pageSize"] = page_size
        if token:
            p["pageToken"] = token
        d = session.get(path, p)
        if total is None:
            total = d.get("totalCount")
        rows.extend(d.get(list_key) or [])
        token = d.get("nextPageToken") or ""
        pages += 1
        if not token or len(rows) >= limit or pages >= 50:
            break
    return rows[:limit], total, bool(token) or len(rows) > limit


def cmd_history(session, args):
    cfg = session.cfg
    if args.from_:
        frm = parse_when(args.from_)
    else:
        frm = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=30)).strftime("%Y-%m-%dT00:00:00")
    to = parse_when(args.to, end_of_day=True) if args.to else None
    limit = max(1, min(args.limit, 5000))
    suffix = "Utc" if args.utc else ""

    def stamp(v):
        return None if v is None else v + ("Z" if args.utc else "")

    trades, cash_flows = [], []
    if cfg.platform == "mt5":
        params = {"sortType": "AH_POSITION_OPEN_TIME_ASC",
                  "positionOpenTimeFrom" + suffix: stamp(frm), "positionOpenTimeTo" + suffix: stamp(to)}
        rows, total, truncated = _paged(session, "/PositionsHistory", params, "historyPositions", limit)
        for r in rows:
            net = sum(num(r.get(k)) or 0 for k in ("profit", "swap", "commission", "fee"))
            trades.append(compact({
                "ticket": r.get("positionTicket"), "symbol": r.get("symbol"),
                "type": mt5_order_type(r.get("orderType"), "AH_ORDER_TYPE_"),
                "volume": num(r.get("volume")),
                "open_time": server_time(r.get("openTime")), "open_time_utc": utc_time(r.get("openTimeUtc")),
                "close_time": server_time(r.get("closeTime")), "close_time_utc": utc_time(r.get("closeTimeUtc")),
                "open_price": num(r.get("openPrice")), "close_price": num(r.get("closePrice")),
                "sl": num(r.get("stopLoss")), "tp": num(r.get("takeProfit")),
                "profit": num(r.get("profit")), "swap": num(r.get("swap")),
                "commission": num(r.get("commission")), "fee": num(r.get("fee")) or None,
                "net": round(net, 2), "magic": r.get("magic") or None, "comment": r.get("comment")}))
        note = ("Closed positions whose OPEN time is in the range. Deposits and withdrawals are not positions; "
                "use `stats` for their totals.")
    else:
        params = {"inputSortMode": "HISTORY_SORT_BY_OPEN_TIME_ASC",
                  "inputFrom" + suffix: stamp(frm), "inputTo" + suffix: stamp(to)}
        rows, total, truncated = _paged(session, "/OrdersHistory", params, "ordersInfo", limit)
        for r in rows:
            kind = mt4_order_type(r.get("orderType"))
            if kind in ("balance", "credit"):
                amount = num(r.get("profit")) or 0
                cash_flows.append(compact({
                    "ticket": r.get("ticket"),
                    "type": "credit" if kind == "credit" else ("deposit" if amount >= 0 else "withdrawal"),
                    "amount": amount, "time": server_time(r.get("openTime")),
                    "time_utc": utc_time(r.get("openTimeUtc")), "comment": r.get("comment")}))
                continue
            net = sum(num(r.get(k)) or 0 for k in ("profit", "swap", "commision"))
            trades.append(compact({
                "ticket": r.get("ticket"), "symbol": r.get("symbol"), "type": kind,
                "volume": num(r.get("lots")),
                "open_time": server_time(r.get("openTime")), "open_time_utc": utc_time(r.get("openTimeUtc")),
                "close_time": server_time(r.get("closeTime")), "close_time_utc": utc_time(r.get("closeTimeUtc")),
                "open_price": num(r.get("openPrice")), "close_price": num(r.get("closePrice")),
                "sl": num(r.get("stopLoss")), "tp": num(r.get("takeProfit")),
                "profit": num(r.get("profit")), "swap": num(r.get("swap")), "commission": num(r.get("commision")),
                "net": round(net, 2), "magic": r.get("magicNumber") or None, "comment": r.get("comment")}))
        note = ("Closed orders whose OPEN time is in the range; cancelled pending orders show their pending type "
                "and no profit. Balance and credit rows are listed under cash_flows.")
    closed = [t for t in trades if t.get("type") in ("buy", "sell")]
    wins = sum(1 for t in closed if (t.get("net") or 0) > 0)
    losses = sum(1 for t in closed if (t.get("net") or 0) < 0)
    breakeven = len(closed) - wins - losses
    note += (" wins/losses count net > 0 / net < 0; break-even trades are counted separately (`stats` counts"
             " them as won).")
    out = {"range": compact({"from": frm, "to": to, "clock": "utc" if args.utc else "server"}),
           "trades_count": len(trades), "total_net": round(sum(t.get("net") or 0 for t in trades), 2),
           "wins": wins, "losses": losses, "breakeven": breakeven, "truncated": truncated, "note": note,
           "trades": trades}
    if total is not None:
        # The server's row count for the range: on MT4 it includes balance/credit rows and cancelled orders.
        out["rows_in_range"] = total
    if cfg.platform == "mt4":
        out["cash_flows"] = cash_flows
    return out


def cmd_quote(session, args):
    symbol = args.symbol.strip()
    try:
        return _quote(session, symbol)
    except SkillError as e:
        raise symbol_error(e, symbol)


def _quote(session, symbol):
    if session.cfg.platform == "mt5":
        d = session.get("/SymbolInfoTick", {"symbol": symbol})
        bid, ask = num(d.get("bid")), num(d.get("ask"))
        out = compact({"symbol": symbol, "bid": bid, "ask": ask, "last": num(d.get("last")) or None,
                       "spread": round(ask - bid, 10) if bid and ask else None,
                       "time": epoch_to_iso(d.get("time"), utc=False),
                       "time_utc": epoch_to_iso(d.get("timeUtc"), utc=True)})
    else:
        d = session.get("/Quote", {"symbol": symbol})
        bid, ask = num(d.get("bid")), num(d.get("ask"))
        out = compact({"symbol": d.get("symbol") or symbol, "bid": bid, "ask": ask,
                       "spread": round(ask - bid, 10) if bid and ask else None,
                       "day_high": num(d.get("high")), "day_low": num(d.get("low")),
                       "time": server_time(d.get("dateTime")), "time_utc": utc_time(d.get("dateTimeUtc"))})
    if not out.get("bid") and not out.get("ask"):
        out["note"] = ("No price: check the exact broker symbol name (suffixes like EURUSD.m or EURUSDm are common) "
                       "or whether the market is open.")
    return out


def cmd_bars(session, args):
    cfg = session.cfg
    tf = args.timeframe.strip().upper()
    allowed = MT5_TIMEFRAMES if cfg.platform == "mt5" else MT4_TIMEFRAMES
    if tf not in allowed:
        fail("USAGE", "Timeframe %s is not available on %s. Use one of: %s." % (tf, cfg.platform, ", ".join(allowed)))
    count = max(1, min(args.count, 5000))
    minutes = TIMEFRAME_MINUTES[tf]
    enum_name = ("QH_PERIOD_" if cfg.platform == "mt5" else "QHB_PERIOD_") + tf
    bar_seconds = minutes * 60
    # Look back far enough for `count` bars across weekends and holidays; widen if it was not enough.
    if minutes < 1440:
        span = int(count * bar_seconds * 1.5) + 4 * 86400
    elif minutes == 1440:
        span = int(count * 86400 * 1.5) + 7 * 86400
    else:
        span = int(count * bar_seconds * 1.1) + 35 * 86400
    now = int(time.time())
    bars, first_utc = [], None
    for _ in range(3):
        from_utc = now - span
        bars, token, pages = [], "", 0
        while True:
            params = {"symbol": args.symbol.strip(), "timeframe": enum_name, "fromTimeUtc": from_utc, "pageSize": 5000}
            if token:
                params["pageToken"] = token
            try:
                d = session.get("/QuoteHistory/Bars", params, not_ready_retries=4)
            except SkillError as e:
                raise symbol_error(e, args.symbol.strip())
            bars.extend(d.get("bars") or [])
            first_utc = d.get("serverFirstTimeUtc") or first_utc
            token = d.get("nextPageToken") or ""
            pages += 1
            if not token or pages >= 20:
                break
        try:
            history_exhausted = first_utc is not None and int(first_utc) >= from_utc
        except (TypeError, ValueError):
            history_exhausted = False
        if len(bars) >= count or history_exhausted:
            break
        span *= 2
    bars = bars[-count:]
    rows = [[epoch_to_iso(b.get("time"), utc=False), epoch_to_iso(b.get("timeUtc"), utc=True),
             num(b.get("open")), num(b.get("high")), num(b.get("low")), num(b.get("close")),
             b.get("tickVolume"), b.get("spread")] for b in bars]
    return {"symbol": args.symbol.strip(), "timeframe": tf, "count": len(rows),
            "columns": ["time", "time_utc", "open", "high", "low", "close", "tick_volume", "spread"],
            "note": "Oldest first. `time` is broker server time, `time_utc` is UTC. The last bar may still be forming.",
            "bars": rows}


def _pct_from_fraction(v):
    f = num(v)
    return None if f is None else round(f * 100.0, 2)


def cmd_stats(session, args):
    params = {}
    if args.from_:
        params["fromUtc" if args.utc else "from"] = parse_when(args.from_)
    d = session.get("/TradeStats", params, timeout=STATS_HTTP_TIMEOUT_SECONDS)
    s = d.get("summary") or {}
    prof = d.get("profitability") or {}

    def trade(t):
        t = t or {}
        if not t.get("tiket"):
            return None  # the server sends a placeholder (ticket 0) when there is no such trade
        return compact({"ticket": t.get("tiket"), "profit": num(t.get("profit")), "date": server_time(t.get("date"))}) or None

    markets = sorted(d.get("markets") or [], key=lambda m: -(m.get("count") or 0))[:10]
    out = compact({
        "from": params.get("from") or params.get("fromUtc") or "2024-01-01T00:00:00 (server default)",
        "closed_trades": d.get("trades"),
        "won_trades": prof.get("wonTrades"), "lost_trades": prof.get("lostTrades"),
        "win_rate_pct": num(prof.get("wonTradesPercent"), 2),
        "profit_factor": num(d.get("profitFactor"), 4),
        "expectancy_per_trade": num((d.get("expectancy") or {}).get("dollar"), 2),
        "total_profit": num(s.get("totalProfit"), 2),
        "open_trades": s.get("openTrades"), "open_profit": num(s.get("openProfit"), 2),
        "today_profit": num(s.get("dayProfit"), 2), "week_profit": num(s.get("weekProfit"), 2),
        "month_profit": num(s.get("monthProfit"), 2),
        "growth_pct": num(d.get("growthPercent"), 2),
        "max_balance_drawdown": num(d.get("maxBalanceDrawdownRaw"), 2),
        "max_balance_drawdown_pct": _pct_from_fraction(d.get("maxBalanceDrawdownRelative")),
        "max_equity_drawdown": num(d.get("maxEquityDrawdownRaw"), 2),
        "max_equity_drawdown_pct": _pct_from_fraction(d.get("maxEquityDrawdownRelative")),
        "average_win": num((d.get("averageWin") or {}).get("averageUsd"), 2),
        "average_loss": num((d.get("averageLost") or {}).get("averageUsd"), 2),
        "best_trade": trade(d.get("bestTrade")), "worst_trade": trade(d.get("worstTrade")),
        "lots": num(d.get("lots"), 2), "commissions": num(d.get("comissions"), 2),
        "sharpe_ratio": num(d.get("sharpeRatio"), 4),
        "average_trade_length": d.get("averageTradeLength"),
        "deposits": num(d.get("deposits"), 2), "withdrawals": num(d.get("withdrawals"), 2),
        "top_symbols": [compact({"symbol": m.get("marketName"), "trades": m.get("count"),
                                 "lots": num(m.get("lots"), 2), "profit": num(m.get("profit"), 2),
                                 "win_rate_pct": num(m.get("winRate"), 2)}) for m in markets],
        "note": ("Money values are in the account currency. Deposits and withdrawals are not counted as profit. "
                 "Break-even trades (net 0) count as won."),
    })
    if not d.get("trades"):
        # No closed trades: the ratios do not apply, and the server's zeros would read as real results.
        for k in ("won_trades", "lost_trades", "win_rate_pct", "profit_factor", "expectancy_per_trade",
                  "average_win", "average_loss", "sharpe_ratio", "average_trade_length", "best_trade", "worst_trade"):
            out.pop(k, None)
        out["note"] = ("No closed trades in the period: win rate, profit factor and similar ratios are not "
                       "applicable. " + out["note"])
    return out


def cmd_stop(session, args):
    if not args.yes:
        fail("CONFIRMATION_REQUIRED",
             "stop shuts down the cloud terminal for this login for EVERY app using it with this API key "
             "(dashboard, copier, other scripts). Run it only when the user explicitly asked, with --yes.")
    session.connect()
    d = session.get("/Disconnect")
    return compact({"stopped": True, "lifetime_seconds": d.get("fullLifeTimeSeconds"),
                    "note": "The terminal is stopped and no longer billed. Any later command starts it again."})


# ----------------------------------------------------------------------------------------------- CLI

class JsonArgumentParser(argparse.ArgumentParser):
    """argparse that reports usage errors as JSON on stdout with exit code 1."""

    def error(self, message):
        emit({"error": "USAGE", "message": message + " (run with --help)"})
        sys.exit(1)


ENV_HELP = """environment variables:
  MRPC_API_KEY   your own mrpc.pro API key (https://mrpc.pro/my) - required
  MT_PLATFORM    mt5 (default) or mt4
  MT_LOGIN       MetaTrader account number - required
  MT_PASSWORD    account password; the INVESTOR (read-only) password is recommended - required
  MT_SERVER      broker server name exactly as in MetaTrader - required
  MRPC_BASE_URL  testing only; must be https://<name>.mrpc.pro

Read-only: this tool has no trading commands. Output is JSON on stdout;
errors are {"error": CODE, "message": ...} with exit code 1."""


def build_parser():
    parser = JsonArgumentParser(
        prog="mrpc_mt.py",
        description="Read a MetaTrader 4/5 account through the mrpc.pro cloud API (read-only).",
        epilog=ENV_HELP, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--version", action="version", version="%(prog)s " + VERSION)
    sub = parser.add_subparsers(dest="command", metavar="COMMAND")

    def add(name, help_text, func):
        p = sub.add_parser(name, help=help_text, description=help_text, epilog=ENV_HELP,
                           formatter_class=argparse.RawDescriptionHelpFormatter)
        p.set_defaults(func=func)
        return p

    add("status", "Connect and report whether the login is read-only (investor).", cmd_status)
    add("account", "Balance, equity, margin, free margin, leverage, currency, trade permission.", cmd_account)
    add("positions", "Open positions and pending orders.", cmd_positions)

    p = add("history", "Closed trades in a date range (by open time; MT4 also lists deposits/withdrawals).", cmd_history)
    p.add_argument("--from", dest="from_", metavar="DATE",
                   help="start, YYYY-MM-DD or YYYY-MM-DDTHH:MM:SS (default: 30 days ago)")
    p.add_argument("--to", metavar="DATE", help="end, inclusive; a bare date means the end of that day (default: now)")
    p.add_argument("--limit", type=int, default=500, help="maximum rows to return, 1..5000 (default 500)")
    p.add_argument("--utc", action="store_true", help="read --from/--to as UTC instead of broker server time")

    p = add("quote", "Current bid/ask of a symbol.", cmd_quote)
    p.add_argument("symbol", help="broker symbol name, e.g. EURUSD (brokers may add suffixes)")

    p = add("bars", "Recent price bars (OHLC) of a symbol, oldest first.", cmd_bars)
    p.add_argument("symbol", help="broker symbol name, e.g. EURUSD")
    p.add_argument("--timeframe", default="H1",
                   help="M1 M5 M15 M30 H1 H4 D1 W1 MN1 (MT5 also M2 M3 M4 M6 M10 M12 M20 H2 H3 H6 H8 H12); default H1")
    p.add_argument("--count", type=int, default=100, help="number of bars, 1..5000 (default 100)")

    p = add("stats", "Trade statistics: win rate, profit factor, drawdown, growth, best/worst trade.", cmd_stats)
    p.add_argument("--from", dest="from_", metavar="DATE",
                   help="start of the statistics, YYYY-MM-DD[THH:MM:SS] (server default 2024-01-01)")
    p.add_argument("--utc", action="store_true", help="read --from as UTC instead of broker server time")

    p = add("stop", "Stop (disconnect) the cloud terminal. ONLY when the user explicitly asks; needs --yes. "
                    "Stops it for every app using this login with this API key.", cmd_stop)
    p.add_argument("--yes", action="store_true", help="confirm the user explicitly asked to stop the terminal")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        parser.print_help()
        return 1
    try:
        cfg = load_config()
        session = Session(cfg)
        if args.command != "stop":
            session.connect()
        result = args.func(session, args)
        emit(result)
        return 0
    except SkillError as e:
        out = {"error": _scrub(e.code), "message": _scrub(e.message)}
        out.update(e.extra)
        emit(out)
        return 1
    except KeyboardInterrupt:
        emit({"error": "INTERRUPTED", "message": "Stopped by the user."})
        return 1
    except Exception as e:  # never print a traceback: it could hold the request URL
        emit({"error": "INTERNAL_ERROR", "message": _scrub("%s: %s" % (type(e).__name__, e))})
        return 1


if __name__ == "__main__":
    sys.exit(main())
