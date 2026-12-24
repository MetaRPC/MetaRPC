#!/usr/bin/env python3
# Copyright (c) 2026 Meta RPC LLC. MIT License (see ../LICENSE).
"""MetaTrader 4/5 account reader AND trader for AI agents, on top of the mrpc.pro cloud API.

Read commands: account summary, open positions and pending orders, closed-trade history, the current
quote of a symbol, recent price bars and trade statistics.

Trading commands: `order`, `modify`, `close`, `cancel`. Each run sends the trade right away: ConnectEx
(which returns the running cloud terminal) and then the one trading call. The broker checks volumes,
prices and stops. `--preview` only prints the request that would be sent and makes no network call.
MRPC_MAX_LOT, when the user sets it, caps order and partial-close volumes (checked offline).
A trading call is never sent twice: after a timeout or an unknown result the script looks the attempt up
(an order by its expert id / magic number, which is new for every run; modify / close / cancel by the
ticket) and reports executed / not_found / unknown.

Configuration comes ONLY from environment variables:
  MRPC_API_KEY             your own API key from https://mrpc.pro/my (required)
  MT_PLATFORM              mt5 (default) or mt4
  MT_LOGIN                 MetaTrader account number (required)
  MT_PASSWORD              MetaTrader password; trading needs the master (trading) password (required)
  MT_SERVER                broker server name exactly as MetaTrader shows it, e.g. "MetaQuotes-Demo" (required)
  MRPC_MAX_LOT             optional, largest volume in lots per order / partial close (unset: no cap)
  MRPC_BASE_URL            optional, for testing only; must be https:// and a host ending in ".mrpc.pro"

Network: HTTPS GET requests to https://mt5.mrpc.pro or https://mt4.mrpc.pro only (or the
MRPC_BASE_URL host, which must also be a *.mrpc.pro host), through the proxy that urllib finds
(HTTPS_PROXY / https_proxy, or the Windows / macOS system proxy) if there is one. Redirects are
refused. Nothing is written to disk; the cloud terminal id is kept in memory for the run and never
printed.

Python 3.8+, standard library only.
"""

import argparse
import datetime
import hashlib
import http.client
import json
import os
import re
import shlex
import socket
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

VERSION = "1.0.0"
USER_AGENT = "mrpc-metatrader-trading-skill/" + VERSION
DEFAULT_BASE_URLS = {"mt5": "https://mt5.mrpc.pro", "mt4": "https://mt4.mrpc.pro"}

# ConnectEx: the server waits up to this long for a cold terminal start (its default is 120 s);
# the HTTP read timeout adds a margin on top.
CONNECT_TIMEOUT_SECONDS = 120
CONNECT_HTTP_TIMEOUT_SECONDS = 150
# Every read call: the server answers within 15-30 s.
CALL_HTTP_TIMEOUT_SECONDS = 60
# TradeStats runs five terminal reads one after another (each with its own 15-30 s limit plus queue
# time), so it gets the same long HTTP timeout as ConnectEx.
STATS_HTTP_TIMEOUT_SECONDS = 150
# Trading calls: the terminal waits up to 90 s for MT5's answer (30 s on MT4) and the Terminal Manager up
# to 120 s. The HTTP timeout is longer, so a slow but successful order is not turned into an unknown result.
TRADE_HTTP_TIMEOUT_SECONDS = 130

COMMENT_MAX_LEN = 22  # + " " + 8-char tag = 31, the MetaTrader comment limit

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

# OrderSend operation enum names per platform (no CLOSE_BY: one ticket per command, no bulk/close-by).
MT5_OPERATIONS = {"buy": "TMT5_ORDER_TYPE_BUY", "sell": "TMT5_ORDER_TYPE_SELL",
                  "buy_limit": "TMT5_ORDER_TYPE_BUY_LIMIT", "sell_limit": "TMT5_ORDER_TYPE_SELL_LIMIT",
                  "buy_stop": "TMT5_ORDER_TYPE_BUY_STOP", "sell_stop": "TMT5_ORDER_TYPE_SELL_STOP",
                  "buy_stop_limit": "TMT5_ORDER_TYPE_BUY_STOP_LIMIT",
                  "sell_stop_limit": "TMT5_ORDER_TYPE_SELL_STOP_LIMIT"}
MT4_OPERATIONS = {"buy": "OC_OP_BUY", "sell": "OC_OP_SELL", "buy_limit": "OC_OP_BUYLIMIT",
                  "sell_limit": "OC_OP_SELLLIMIT", "buy_stop": "OC_OP_BUYSTOP", "sell_stop": "OC_OP_SELLSTOP"}

# MT5 trade return codes (MqlTradeResult.retcode).
MT5_RETCODE_NAMES = {
    0: "TRADE_RETCODE_SUCCESS", 10004: "TRADE_RETCODE_REQUOTE", 10006: "TRADE_RETCODE_REJECT",
    10007: "TRADE_RETCODE_CANCEL", 10008: "TRADE_RETCODE_PLACED", 10009: "TRADE_RETCODE_DONE",
    10010: "TRADE_RETCODE_DONE_PARTIAL", 10011: "TRADE_RETCODE_ERROR", 10012: "TRADE_RETCODE_TIMEOUT",
    10013: "TRADE_RETCODE_INVALID", 10014: "TRADE_RETCODE_INVALID_VOLUME", 10015: "TRADE_RETCODE_INVALID_PRICE",
    10016: "TRADE_RETCODE_INVALID_STOPS", 10017: "TRADE_RETCODE_TRADE_DISABLED",
    10018: "TRADE_RETCODE_MARKET_CLOSED", 10019: "TRADE_RETCODE_NO_MONEY", 10020: "TRADE_RETCODE_PRICE_CHANGED",
    10021: "TRADE_RETCODE_PRICE_OFF", 10022: "TRADE_RETCODE_INVALID_EXPIRATION",
    10023: "TRADE_RETCODE_ORDER_CHANGED", 10024: "TRADE_RETCODE_TOO_MANY_REQUESTS",
    10025: "TRADE_RETCODE_NO_CHANGES", 10026: "TRADE_RETCODE_SERVER_DISABLES_AT",
    10027: "TRADE_RETCODE_CLIENT_DISABLES_AT", 10028: "TRADE_RETCODE_LOCKED", 10029: "TRADE_RETCODE_FROZEN",
    10030: "TRADE_RETCODE_INVALID_FILL", 10031: "TRADE_RETCODE_CONNECTION", 10032: "TRADE_RETCODE_ONLY_REAL",
    10033: "TRADE_RETCODE_LIMIT_ORDERS", 10034: "TRADE_RETCODE_LIMIT_VOLUME", 10035: "TRADE_RETCODE_INVALID_ORDER",
    10036: "TRADE_RETCODE_POSITION_CLOSED", 10038: "TRADE_RETCODE_INVALID_CLOSE_VOLUME",
    10039: "TRADE_RETCODE_CLOSE_ORDER_EXIST", 10040: "TRADE_RETCODE_LIMIT_POSITIONS",
    10041: "TRADE_RETCODE_REJECT_CANCEL", 10042: "TRADE_RETCODE_LONG_ONLY", 10043: "TRADE_RETCODE_SHORT_ONLY",
    10044: "TRADE_RETCODE_CLOSE_ONLY", 10045: "TRADE_RETCODE_FIFO_CLOSE", 10046: "TRADE_RETCODE_HEDGE_PROHIBITED",
}
# MT5 retcodes whose outcome is unknown or partly executed: look the attempt up, never report "nothing executed".
# 10009/10010 can arrive as an error (e.g. OrderClose answers every position-close code other than 10009, 10010
# included, as MQL5_SIDE_TRADE_ERROR); 10023 means the order changed while it was processed.
MT5_UNKNOWN_RETCODES = (0, 10008, 10009, 10010, 10011, 10012, 10023, 10031)
# Only the retcodes in MT5_RETCODE_TO_CODE are definite rejections; any other retcode is looked up.
MT5_RETCODE_TO_CODE = {
    10004: "REQUOTE", 10006: "REJECTED", 10007: "CANCELED", 10013: "INVALID_REQUEST", 10014: "INVALID_VOLUME",
    10015: "INVALID_PRICE", 10016: "INVALID_STOPS", 10017: "TRADE_DISABLED", 10018: "MARKET_CLOSED",
    10019: "NOT_ENOUGH_MONEY", 10020: "PRICE_CHANGED", 10021: "NO_QUOTES", 10022: "INVALID_EXPIRATION",
    10023: "ORDER_CHANGED", 10024: "TOO_MANY_REQUESTS", 10025: "NO_CHANGES",
    10026: "AUTOTRADING_DISABLED_BY_SERVER", 10027: "AUTOTRADING_DISABLED_IN_TERMINAL", 10028: "ORDER_LOCKED",
    10029: "FROZEN", 10030: "INVALID_FILL", 10032: "ONLY_REAL_ACCOUNTS", 10033: "LIMIT_ORDERS",
    10034: "LIMIT_VOLUME", 10035: "INVALID_ORDER_TYPE", 10036: "POSITION_CLOSED", 10038: "INVALID_CLOSE_VOLUME",
    10039: "CLOSE_ORDER_EXISTS", 10040: "LIMIT_POSITIONS", 10041: "REJECTED", 10042: "LONG_ONLY",
    10043: "SHORT_ONLY", 10044: "CLOSE_ONLY", 10045: "FIFO_CLOSE", 10046: "HEDGE_PROHIBITED",
}
# MT4 GetLastError() codes that the trade functions themselves return for a refused request: definite rejections.
# Any other code is looked up (it may come from a step after the trade, e.g. OrderSelect of the new ticket).
MT4_ERROR_TO_CODE = {
    3: "INVALID_REQUEST", 4: "SERVER_BUSY", 7: "NOT_ENOUGH_RIGHTS", 8: "TOO_MANY_REQUESTS",
    64: "ACCOUNT_DISABLED", 65: "INVALID_ACCOUNT", 129: "INVALID_PRICE",
    130: "INVALID_STOPS", 131: "INVALID_VOLUME", 132: "MARKET_CLOSED", 133: "TRADE_DISABLED",
    134: "NOT_ENOUGH_MONEY", 135: "PRICE_CHANGED", 136: "NO_QUOTES", 137: "BROKER_BUSY", 138: "REQUOTE",
    139: "ORDER_LOCKED", 140: "LONG_ONLY", 141: "TOO_MANY_REQUESTS", 145: "FROZEN", 146: "TRADE_CONTEXT_BUSY",
    147: "INVALID_EXPIRATION", 148: "LIMIT_ORDERS", 149: "HEDGE_PROHIBITED", 150: "FIFO_CLOSE",
    4051: "INVALID_REQUEST", 4106: "SYMBOL_NOT_FOUND", 4107: "INVALID_PRICE", 4108: "INVALID_TICKET",
    4109: "AUTOTRADING_DISABLED_IN_TERMINAL", 4110: "SHORT_ONLY", 4111: "LONG_ONLY",
}
# MT4 error codes whose outcome is unknown (no result, common error, no connection, malfunctional trade, trade
# timeout, order queued / accepted by the dealer). 6 (ERR_NO_CONNECTION) also comes when the broker link drops while
# the order is in flight, and such orders were placed (staging, 2026-12-07): looked up, never "rejected".
MT4_UNKNOWN_ERRORS = (0, 1, 2, 6, 9, 128, 142, 143)
# After MT4's OrderSend returned a ticket the script still selects and reads the new order; a failure there is
# reported with these codes (or with function "SymbolSelect") although the order exists: looked up, never "rejected".
MT4_ORDER_AFTER_SEND_ERRORS = (4105, 4108)

TRADE_MESSAGES = {
    "REQUOTE": "Requote: the price moved. Nothing was executed; the order can be sent again.",
    "PRICE_CHANGED": "The price changed. Nothing was executed; the order can be sent again.",
    "REJECTED": "The broker rejected the request. Nothing was executed.",
    "CANCELED": "The request was cancelled. Nothing was executed.",
    "INVALID_REQUEST": "The broker called the request invalid. Nothing was executed.",
    "INVALID_VOLUME": "Invalid volume for this symbol (below its minimum, above its maximum or not a multiple of "
                      "its volume step). Nothing was executed.",
    "INVALID_PRICE": "Invalid price: a limit/stop price is on the wrong side of the market or too close to it. "
                     "Nothing was executed.",
    "INVALID_STOPS": "Invalid stop loss / take profit: on the wrong side of the price or closer than the broker's "
                     "stops level. Nothing was executed.",
    "TRADE_DISABLED": "Trading is disabled for this symbol or account. Nothing was executed.",
    "MARKET_CLOSED": "The market for this symbol is closed now. Nothing was executed; try again when it opens.",
    "NOT_ENOUGH_MONEY": "Not enough free margin for this volume. Nothing was executed; a smaller volume may work.",
    "NO_QUOTES": "No prices for this symbol right now. Nothing was executed.",
    "INVALID_EXPIRATION": "The broker refused the order expiration. Nothing was executed.",
    "ORDER_CHANGED": "The order changed while the request was processed. Check `positions` before anything else.",
    "TOO_MANY_REQUESTS": "The broker refused: too many requests. Nothing was executed; wait a little.",
    "NO_CHANGES": "Nothing to change: the values are already set.",
    "AUTOTRADING_DISABLED_BY_SERVER": "The broker disabled automated (API/EA) trading for this account. "
                                      "Nothing was executed.",
    "AUTOTRADING_DISABLED_IN_TERMINAL": "Automated trading is switched off in the cloud terminal. Nothing was "
                                        "executed. Contact mrpc.pro support.",
    "ORDER_LOCKED": "The order is locked for processing. Nothing was executed.",
    "FROZEN": "The order or position is too close to the market price (broker freeze level) and cannot be "
              "changed now. Nothing was executed.",
    "INVALID_FILL": "The broker refused the order filling type. Nothing was executed.",
    "ONLY_REAL_ACCOUNTS": "This operation is allowed only on real accounts. Nothing was executed.",
    "LIMIT_ORDERS": "The broker's limit of pending orders is reached. Nothing was executed.",
    "LIMIT_VOLUME": "The broker's volume limit for this symbol is reached. Nothing was executed.",
    "LIMIT_POSITIONS": "The broker's limit of open positions is reached. Nothing was executed.",
    "INVALID_ORDER_TYPE": "The broker does not allow this order type. Nothing was executed.",
    "POSITION_CLOSED": "The position is already closed.",
    "INVALID_CLOSE_VOLUME": "The close volume is larger than the position. Nothing was executed.",
    "CLOSE_ORDER_EXISTS": "A close order for this position already exists. Check `positions`.",
    "LONG_ONLY": "Only buy positions are allowed for this symbol. Nothing was executed.",
    "SHORT_ONLY": "Only sell positions are allowed for this symbol. Nothing was executed.",
    "CLOSE_ONLY": "This symbol allows only closing positions. Nothing was executed.",
    "FIFO_CLOSE": "The broker allows closing only the oldest position first (FIFO). Nothing was executed.",
    "HEDGE_PROHIBITED": "The broker does not allow opposite positions (hedging) on this account. Nothing was "
                        "executed.",
    "SERVER_BUSY": "The trade server is busy. Nothing was executed; wait a little.",
    "BROKER_BUSY": "The broker is busy. Nothing was executed; wait a little.",
    "TRADE_CONTEXT_BUSY": "The terminal's trade context is busy. Nothing was executed; wait a little.",
    "NO_CONNECTION": "The terminal has no connection to the broker. Nothing was executed; retry in a minute.",
    "SYMBOL_NOT_FOUND": "The broker has no symbol with that name. Check the exact name in Market Watch.",
    "INVALID_TICKET": "No open position or order with that ticket. Nothing was executed.",
    "TICKET_NOT_FOUND": "No open position or pending order with that ticket (see `positions`). Nothing was executed.",
    "NOT_ENOUGH_RIGHTS": "The broker says this login has no right to trade. Nothing was executed.",
    "ACCOUNT_DISABLED": "The broker disabled this account. Nothing was executed.",
    "INVALID_ACCOUNT": "The broker refused the account. Nothing was executed.",
}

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


def _scrub_obj(obj):
    """Scrubs every string inside a result (broker comments and messages included)."""
    if isinstance(obj, dict):
        return dict((k, _scrub_obj(v)) for k, v in obj.items())
    if isinstance(obj, list):
        return [_scrub_obj(v) for v in obj]
    if isinstance(obj, str):
        return _scrub(obj)
    return obj


def emit(obj):
    sys.stdout.write(json.dumps(obj, separators=(",", ":"), ensure_ascii=True) + "\n")
    sys.stdout.flush()


class SkillError(Exception):
    def __init__(self, code, message, extra=None, details=None):
        Exception.__init__(self, code)
        self.code = code
        self.message = message
        self.extra = extra or {}
        # Raw (scrubbed) error fields of an API reply, used to classify trade results. Never printed as a whole.
        self.details = details or {}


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
             "Set MT_PASSWORD to the account password (trading needs the master password; the investor "
             "password allows reading only).")
    _SECRETS.append(cfg.password)
    _SECRETS.append(urllib.parse.quote_plus(cfg.password))
    _SECRETS.append(urllib.parse.quote(cfg.password, safe=""))
    _SECRETS.append(urllib.parse.quote(cfg.password))

    cfg.server = (os.environ.get("MT_SERVER") or "").strip()
    if not cfg.server:
        fail("MT_SERVER_MISSING", "Set MT_SERVER to the broker server name exactly as MetaTrader shows it.")

    # Optional volume cap; unset (or empty) means no cap.
    raw_max = (os.environ.get("MRPC_MAX_LOT") or "").strip()
    cfg.max_lot = None
    if raw_max:
        try:
            cfg.max_lot = float(raw_max)
        except ValueError:
            cfg.max_lot = float("nan")
        if not (cfg.max_lot > 0) or cfg.max_lot != cfg.max_lot or cfg.max_lot == float("inf"):
            fail("CONFIG_INVALID", "MRPC_MAX_LOT must be a positive number of lots, e.g. 0.5 (or unset for no cap).")
    return cfg


# ----------------------------------------------------------------------------------------------- HTTP

class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Refuses every redirect, so the API key and credentials can never be forwarded to another host."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


_OPENER = urllib.request.build_opener(_NoRedirect(),
                                      urllib.request.HTTPSHandler(context=ssl.create_default_context()))


def _int_or_none(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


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
                   "investor password while MT_PASSWORD now holds the master one). Nothing was changed. To switch: "
                   "with the user's OK, stop that terminal at https://mrpc.pro/my, or run `stop --yes` with the "
                   "password it was started with, then retry. Check first that no copier or other app uses it.")
    # Only the fields needed to classify a trade result are kept (no properties: they can hold the terminal id).
    details = {
        "errorCode": _scrub(err.get("errorCode") or ""),
        "errorMessage": _scrub(err.get("errorMessage") or ""),
        "mqlErrorCode": _scrub(err.get("mqlErrorCode") or ""),
        "mqlErrorIntCode": _int_or_none(err.get("mqlErrorIntCode")),
        "mqlErrorDescription": _scrub(err.get("mqlErrorDescription") or ""),
        "mqlErrorTradeCode": _scrub(err.get("mqlErrorTradeCode") or ""),
        "mqlErrorTradeIntCode": _int_or_none(err.get("mqlErrorTradeIntCode")),
        "mqlErrorTradeDescription": _scrub(err.get("mqlErrorTradeDescription") or ""),
    }
    return SkillError(_scrub(code), _scrub(message), extra, details)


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
    except http.client.HTTPException as e:  # truncated or malformed HTTP reply (IncompleteRead, BadStatusLine, ...)
        fail("NETWORK_ERROR", "The reply from %s was cut off or malformed (%s)." % (urllib.parse.urlsplit(cfg.base_url).hostname, _scrub(type(e).__name__)))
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
        self.trade_sent = False
        self.expert_id = None  # the order's expert id once a trading call is about to be sent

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

    def trade(self, path, params):
        """The single place a trading call is sent. Exactly one attempt: never retried, never resent."""
        if not self._terminal_id:
            fail("INTERNAL_ERROR", "Not connected before a trading call.")
        self.trade_sent = True
        return http_get(self.cfg, path, params, terminal_id=self._terminal_id, timeout=TRADE_HTTP_TIMEOUT_SECONDS)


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

TRADE_MODE_NUMBERS = {0: "demo", 1: "contest", 2: "real"}
MARGIN_MODE_NUMBERS = {0: "retail_netting", 1: "exchange", 2: "retail_hedging"}


def account_type_of(cfg, raw):
    """demo / contest / real, or None when the terminal did not say (None counts as real for trading)."""
    if isinstance(raw, int) and not isinstance(raw, bool):
        return TRADE_MODE_NUMBERS.get(raw)
    if isinstance(raw, str) and raw:
        prefix = "ACCOUNT_TRADE_MODE_" if cfg.platform == "mt4" else "MRPC_ACCOUNT_TRADE_MODE_"
        tail = enum_tail(raw, prefix)
        if raw.isdigit():
            return TRADE_MODE_NUMBERS.get(int(raw))
        return tail if tail in ("demo", "contest", "real") else None
    return None


def account_view(cfg, d):
    leverage = d.get("accountLeverage") or 0
    balance = num(d.get("accountBalance"))
    equity = num(d.get("accountEquity"))
    trade_allowed = d.get("accountTradeAllowed")
    if cfg.platform == "mt4":
        connected = bool(leverage) and bool(d.get("accountLogin"))
        is_investor = d.get("isInvestor")
        # Fails safe: tradable only when the terminal says so. isInvestor=false with accountTradeAllowed not false,
        # or (isInvestor absent) accountTradeAllowed=true. Both absent = unknown = read-only.
        tradable = ((is_investor is False and trade_allowed is not False)
                    or (is_investor is None and trade_allowed is True))
        read_only = (not tradable) if connected else None
        if read_only:
            basis = ("isInvestor" if is_investor else "accountTradeAllowed=false" if trade_allowed is False
                     else "isInvestor and accountTradeAllowed not reported: treated as read-only")
        else:
            basis = "isInvestor" if connected else "not connected yet"
    else:
        connected = d.get("terminalConnected") if "terminalConnected" in d else bool(leverage)
        is_investor = None
        read_only = (not trade_allowed) if connected else None
        basis = ("accountTradeAllowed=false: investor login, or trading disabled by the broker"
                 if read_only else ("accountTradeAllowed" if connected else "not connected yet"))
    margin_mode_prefix = "ACCOUNT_MARGIN_MODE_" if cfg.platform == "mt4" else "MRPC_ACCOUNT_MARGIN_MODE_"
    return compact({
        "platform": cfg.platform,
        "login": d.get("accountLogin"),
        "name": d.get("accountUserName"),
        "broker": d.get("accountCompanyName"),
        "server": cfg.server,
        "account_type": account_type_of(cfg, d.get("accountTradeMode")),
        "currency": d.get("accountCurrency"),
        "balance": balance,
        "equity": equity,
        "floating_profit": round(equity - balance, 2) if balance is not None and equity is not None else None,
        "credit": num(d.get("accountCredit")),
        "margin": num(d.get("accountMargin")),
        "free_margin": num(d.get("accountMarginFree")),
        "margin_level_pct": num(d.get("accountMarginLevel"), 2),
        "leverage": leverage,
        "margin_mode": (MARGIN_MODE_NUMBERS.get(d.get("accountMarginMode"))
                        if isinstance(d.get("accountMarginMode"), int)
                        else enum_tail(d.get("accountMarginMode"), margin_mode_prefix)),
        "connected_to_broker": connected,
        "trade_allowed": trade_allowed,
        "trade_expert_allowed": d.get("accountTradeExpert"),
        "is_investor": is_investor,
        "read_only": read_only,
        "read_only_basis": basis,
        "server_time": server_time(d.get("serverTime")),
        "server_time_utc": utc_time(d.get("serverTimeUtc")),
        "server_utc_offset_seconds": d.get("serverUtcOffsetSeconds"),
    })


def read_account(session):
    return account_view(session.cfg, session.get("/AccountSummary"))


def skill_may_trade(acc):
    """(allowed, reason) for the trading commands, from the account view."""
    if acc.get("connected_to_broker") is not True:
        return False, "not connected to the broker yet"
    if acc.get("read_only") is not False:
        return False, "read-only login (investor password) or trading disabled by the broker"
    return True, "%s account" % (acc.get("account_type") or "unknown-type")


def cmd_status(session, args):
    cfg = session.cfg
    acc = read_account(session)
    may, why = skill_may_trade(acc)
    out = {"connected": True, "platform": acc.get("platform"), "server": acc.get("server"),
           "login": acc.get("login"), "account_type": acc.get("account_type") or "unknown",
           "connected_to_broker": acc.get("connected_to_broker"),
           "read_only": acc.get("read_only"), "read_only_basis": acc.get("read_only_basis"),
           "trading_commands_allowed": may, "trading_commands_reason": why, "max_lot": cfg.max_lot}
    if acc.get("read_only") is True:
        out["advice"] = ("This login is read-only: the broker refuses order/modify/close/cancel. Trading needs the "
                         "master password in MT_PASSWORD (stop this terminal first, or the switch is refused).")
    elif acc.get("read_only") is None:
        out["advice"] = "The terminal is not connected to the broker yet; run the command again in a minute."
    else:
        out["advice"] = ("order/modify/close/cancel send the trade in one run; add --preview to see the request "
                         "without sending it.")
    return compact(out)


def cmd_account(session, args):
    return read_account(session)


def _ticket(v):
    """Tickets are int64: JSON may carry them as numbers or strings."""
    try:
        return int(str(v))
    except (TypeError, ValueError):
        return v


def read_open_book(session):
    """Open positions and pending orders as two lists of normalised rows."""
    cfg = session.cfg
    positions, pending = [], []
    if cfg.platform == "mt5":
        d = session.get("/OpenedOrders", {"inputSortMode": "BMT5_OPENED_ORDER_SORT_BY_OPEN_TIME_ASC"})
        for p in d.get("positionInfos") or []:
            positions.append(compact({
                "ticket": _ticket(p.get("ticket")), "symbol": p.get("symbol"),
                "type": enum_tail(p.get("type"), "BMT5_POSITION_TYPE_"),
                "volume": num(p.get("volume")), "open_price": num(p.get("priceOpen")),
                "current_price": num(p.get("priceCurrent")), "sl": num(p.get("stopLoss")),
                "tp": num(p.get("takeProfit")), "profit": num(p.get("profit")), "swap": num(p.get("swap")),
                "commission": num(p.get("positionCommission")),
                "open_time": server_time(p.get("openTime")), "open_time_utc": utc_time(p.get("openTimeUtc")),
                "magic": _ticket(p.get("magicNumber")) or None, "comment": p.get("comment")}))
        for o in d.get("openedOrders") or []:
            pending.append(compact({
                "ticket": _ticket(o.get("ticket")), "symbol": o.get("symbol"),
                "type": mt5_order_type(o.get("type"), "BMT5_ORDER_TYPE_"),
                "volume": num(o.get("volumeCurrent")), "price": num(o.get("priceOpen")),
                "stop_limit_price": num(o.get("stopLimit")) or None, "current_price": num(o.get("priceCurrent")),
                "sl": num(o.get("stopLoss")), "tp": num(o.get("takeProfit")),
                "setup_time": server_time(o.get("timeSetup")), "setup_time_utc": utc_time(o.get("timeSetupUtc")),
                "expiration": server_time(o.get("timeExpiration")),
                "magic": _ticket(o.get("magicNumber")) or None, "comment": o.get("comment")}))
    else:
        d = session.get("/OpenedOrders", {"sortType": "SORT_BY_OPEN_TIME_ASC"})
        for o in d.get("orderInfos") or []:
            kind = mt4_order_type(o.get("orderType"))
            row = compact({
                "ticket": _ticket(o.get("ticket")), "symbol": o.get("symbol"), "type": kind,
                "volume": num(o.get("lots")), "open_price": num(o.get("openPrice")),
                "sl": num(o.get("stopLoss")), "tp": num(o.get("takeProfit")),
                "profit": num(o.get("profit")), "swap": num(o.get("swap")), "commission": num(o.get("commision")),
                "open_time": server_time(o.get("openTime")), "open_time_utc": utc_time(o.get("openTimeUtc")),
                "expiration": server_time(o.get("expirationTime")),
                "magic": _ticket(o.get("magicNumber")) or None, "comment": o.get("comment")})
            if kind in ("buy", "sell"):
                row.pop("expiration", None)
                positions.append(row)
            else:
                for k in ("profit", "swap", "commission"):
                    row.pop(k, None)
                if "open_price" in row:
                    row["price"] = row.pop("open_price")
                pending.append(row)
    return positions, pending


def cmd_positions(session, args):
    positions, pending = read_open_book(session)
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
                    "note": "The terminal is stopped and no longer billed. Any later command starts it again. "
                            "Open positions and pending orders stay open at the broker."})


# ----------------------------------------------------------------------------------------------- trading: input

def fmt(v):
    """A number as short text for messages: 0.1 -> "0.1", 1.10000 -> "1.1"."""
    return "%.10g" % float(v)


def exact(v):
    """A number as exact, stable text for the printed command: the shortest text that reads back as the same float."""
    text = repr(float(v))
    return text[:-2] if text.endswith(".0") else text


def _positive(name, v, allow_zero=False):
    if v is None:
        return None
    if v != v or v in (float("inf"), float("-inf")) or v < 0 or (v == 0 and not allow_zero):
        fail("USAGE", "%s must be a %s number." % (name, "non-negative" if allow_zero else "positive"))
    return v


_COMMENT_RE = re.compile(r"^[A-Za-z0-9 _.:#-]*$")
# Characters brokers use in symbol names (EURUSD.m, #AAPL, US30+, S&P500, BTC/USD, GER40(c)). No quotes, backticks,
# backslashes, spaces or shell control characters; the printed command quotes every argument anyway.
_SYMBOL_RE = re.compile(r"^[A-Za-z0-9._#+!&$/^@%~=,()-]{1,32}$")


def shell_command(argv):
    """The `command` text of a preview: every argument that needs it is single-quoted, which bash/zsh and PowerShell
    both read literally (no argument can contain a single quote: symbols and comments are validated)."""
    return " ".join(shlex.quote(a) for a in argv)


def _check_volume_decimals(name, v):
    """Volumes have at most 8 decimals, so the value shown and the value sent are one value."""
    if v is not None and round(v, 8) != v:
        fail("USAGE", "%s has more than 8 decimals; give the volume in lots, e.g. 0.01." % name)


def normalize_trade_args(cfg, args):
    """Checks the command line offline (no network call) and returns the command as an argv list (shown by
    --preview). The broker checks volumes, prices and stops."""
    cmd = args.command
    if cmd == "order":
        side = args.side.lower()
        if side not in ("buy", "sell"):
            fail("USAGE", "SIDE must be buy or sell.")
        symbol = args.symbol.strip()
        if not _SYMBOL_RE.match(symbol) or (cfg.platform == "mt4" and len(symbol) > 12):
            fail("USAGE", "SYMBOL must be the broker symbol name: letters, digits and . _ # + ! & $ / ^ @ % ~ = , ( ) -, "
                          "no spaces or quotes (MT4: at most 12 characters).")
        _positive("VOLUME", args.volume)
        _check_volume_decimals("VOLUME", args.volume)
        otype = args.type
        if otype == "stop_limit" and cfg.platform != "mt5":
            fail("USAGE", "stop_limit orders exist on MT5 only.")
        if otype == "market":
            if args.price is not None or args.stop_limit_price is not None:
                fail("USAGE", "A market order takes no --price / --stop-limit-price; it fills at the current price.")
        else:
            if args.price is None:
                fail("USAGE", "A %s order needs --price." % otype)
            _positive("--price", args.price)
            if otype == "stop_limit":
                if args.stop_limit_price is None:
                    fail("USAGE", "A stop_limit order needs --stop-limit-price (the limit price placed when --price "
                                  "is reached).")
                _positive("--stop-limit-price", args.stop_limit_price)
            elif args.stop_limit_price is not None:
                fail("USAGE", "--stop-limit-price is only for --type stop_limit.")
        _positive("--sl", args.sl)
        _positive("--tp", args.tp)
        if args.slippage is not None and not (0 <= args.slippage <= 10000):
            fail("USAGE", "--slippage is in points, 0..10000.")
        comment = (args.comment or "").strip()
        if len(comment) > COMMENT_MAX_LEN or not _COMMENT_RE.match(comment):
            fail("USAGE", "--comment: at most %d characters of letters, digits, space and _ . : # -." % COMMENT_MAX_LEN)
        args.side, args.symbol, args.comment = side, symbol, comment
        disp = ["order", side, symbol, exact(args.volume)]
        if otype != "market":
            disp += ["--type", otype, "--price", exact(args.price)]
        if args.stop_limit_price is not None:
            disp += ["--stop-limit-price", exact(args.stop_limit_price)]
        if args.sl is not None:
            disp += ["--sl", exact(args.sl)]
        if args.tp is not None:
            disp += ["--tp", exact(args.tp)]
        if comment:
            disp += ["--comment", comment]
        if args.slippage is not None:
            disp += ["--slippage", str(args.slippage)]
    elif cmd == "modify":
        if args.ticket <= 0:
            fail("USAGE", "TICKET must be a positive number.")
        if args.sl is None and args.tp is None and args.price is None:
            fail("USAGE", "modify needs at least one of --sl, --tp, --price.")
        _positive("--sl", args.sl, allow_zero=True)
        _positive("--tp", args.tp, allow_zero=True)
        _positive("--price", args.price)
        disp = ["modify", str(args.ticket)]
        for flag, v in (("--sl", args.sl), ("--tp", args.tp), ("--price", args.price)):
            if v is not None:
                disp += [flag, exact(v)]
    elif cmd == "close":
        if args.ticket <= 0:
            fail("USAGE", "TICKET must be a positive number.")
        _positive("--volume", args.volume)
        _check_volume_decimals("--volume", args.volume)
        disp = ["close", str(args.ticket)] + (["--volume", exact(args.volume)] if args.volume is not None else [])
    else:  # cancel
        if args.ticket <= 0:
            fail("USAGE", "TICKET must be a positive number.")
        disp = ["cancel", str(args.ticket)]
    if cfg.platform == "mt4" and cmd != "order" and args.ticket > 2147483647:
        fail("USAGE", "MT4 tickets are at most 2147483647.")
    return disp


def new_expert_id():
    """A fresh expert id (magic number) for one order, so a lost reply can be looked up. Random,
    1000000000..1999999999: fits MT4's int32 and stays exact in JSON."""
    return 1000000000 + int.from_bytes(os.urandom(8), "big") % 1000000000


def comment_tag(expert_id):
    """6 hex characters tied to the expert id, appended to the order comment ("mrpc ai1a2b3c")."""
    return "ai" + hashlib.sha256(("expert|%d" % expert_id).encode("ascii")).hexdigest()[:6]


def check_volume_cap(cfg, volume, what):
    """MRPC_MAX_LOT, only when the user set it. Checked offline, before any network call."""
    if cfg.max_lot is not None and volume is not None and volume > cfg.max_lot + 1e-9:
        fail("VOLUME_ABOVE_LIMIT", "%s of %s lots is above MRPC_MAX_LOT (%s lots), so nothing was sent. MRPC_MAX_LOT "
                                   "is the user's own setting." % (what, fmt(volume), fmt(cfg.max_lot)),
             {"max_lot": cfg.max_lot})


def _find(rows, ticket):
    for r in rows:
        if r.get("ticket") == ticket:
            return r
    return None


# ----------------------------------------------------------------------------------------------- trading: plans

class Plan(object):
    """The one trading request of a run, built offline from the command line."""

    def __init__(self, action):
        self.action = action
        self.summary = None
        self.path = None
        self.params = {}
        self.context = {}


def plan_order(cfg, args):
    side, symbol, otype = args.side, args.symbol, args.type
    kind = side if otype == "market" else "%s_%s" % (side, otype)
    p = Plan("order")
    if otype == "market":
        entry = "at market"
    else:
        entry = "as a %s order at %s" % (kind.replace("_", " "), fmt(args.price))
        if otype == "stop_limit":
            entry += " (then a limit order at %s)" % fmt(args.stop_limit_price)
    parts = ["%s %s lots of %s %s" % (side.upper(), fmt(args.volume), symbol, entry)]
    if args.sl:
        parts.append("stop loss %s" % fmt(args.sl))
    if args.tp:
        parts.append("take profit %s" % fmt(args.tp))
    p.summary = ", ".join(parts)
    p.context = {"symbol": symbol, "kind": kind, "comment": args.comment or "mrpc"}
    p.path = "/OrderSend"
    if cfg.platform == "mt5":
        p.params = compact({"symbol": symbol, "operation": MT5_OPERATIONS[kind], "volume": args.volume,
                            "price": args.price if otype != "market" else None,
                            "stopLimitPrice": args.stop_limit_price if otype == "stop_limit" else None,
                            "stopLoss": args.sl or None, "takeProfit": args.tp or None, "slippage": args.slippage})
    else:
        p.params = compact({"symbol": symbol, "operationType": MT4_OPERATIONS[kind], "volume": args.volume,
                            "price": args.price if otype != "market" else None, "slippage": args.slippage,
                            "stoploss": args.sl or None, "takeprofit": args.tp or None})
    return p


def plan_modify(cfg, args):
    p = Plan("modify")
    changes = []
    if args.price is not None:
        changes.append("price %s" % fmt(args.price))
    if args.sl is not None:
        changes.append("stop loss %s" % (fmt(args.sl) if args.sl else "removed"))
    if args.tp is not None:
        changes.append("take profit %s" % (fmt(args.tp) if args.tp else "removed"))
    p.summary = "Modify ticket %d: %s" % (args.ticket, ", ".join(changes))
    p.context = {"ticket": args.ticket, "sl": args.sl, "tp": args.tp, "price": args.price}
    p.path = "/OrderModify"
    if cfg.platform == "mt5":
        names = {"ticket": "ticket", "sl": "stopLoss", "tp": "takeProfit", "price": "price"}
    else:
        names = {"ticket": "orderTicket", "sl": "newStopLoss", "tp": "newTakeProfit", "price": "newPrice"}
    p.params = {names["ticket"]: args.ticket}
    for key in ("sl", "tp", "price"):
        if getattr(args, key) is not None:
            p.params[names[key]] = getattr(args, key)
    return p


def plan_close(cfg, args):
    p = Plan("close")
    partial = args.volume is not None
    p.summary = ("Close %s lots of position %d at market" % (fmt(args.volume), args.ticket) if partial
                 else "Close position %d at market" % args.ticket)
    p.context = {"ticket": args.ticket, "partial": partial, "close_volume": args.volume}
    if cfg.platform == "mt5":
        p.path, p.params = "/OrderClose", {"ticket": args.ticket}
        if partial:
            p.params["volume"] = args.volume
    else:
        p.path, p.params = "/OrderCloseDelete", {"orderTicket": args.ticket}
        if partial:
            p.params["lots"] = args.volume
    return p


def plan_cancel(cfg, args):
    p = Plan("cancel")
    p.summary = "Cancel pending order %d" % args.ticket
    p.context = {"ticket": args.ticket}
    if cfg.platform == "mt5":
        p.path, p.params = "/OrderClose", {"ticket": args.ticket}
    else:
        p.path, p.params = "/OrderCloseDelete", {"orderTicket": args.ticket}
    return p


PLANNERS = {"order": plan_order, "modify": plan_modify, "close": plan_close, "cancel": plan_cancel}


# ----------------------------------------------------------------------------------------------- trading: results

# Errors that prove the trading call was refused before it reached the broker or was rejected by it for sure.
DEFINITE_NOT_SENT = ("TOO_MANY_ORDERS_IN_QUEUE", "TERMINAL_BUSY", "ACCOUNT_NOT_CONNECTED", "TERMINAL_NO_TRADE_WORKER",
                     "TERMINAL_RATE_LIMIT_EXCEEDED", "API_KEY_INVALID", "AUTHORITY_UNAVAILABLE", "INVALID_ARGUMENT",
                     "TIME_SENT_IN_BOTH_ZONES", "TIME_IN_BOTH_ZONES", "SERVER_TIMEZONE_UNDETERMINED",
                     "EXECUTION_ERROR_IN_INTERNAL_GRPC_SERVICE", "MQL5_SIDE_ERROR", "MQL5_SIDE_ERROR_CUSTOM",
                     "HTTP_400", "HTTP_401", "HTTP_403", "HTTP_404", "REDIRECT_REFUSED")
UNKNOWN_HINT = ("It was not sent again. Check `positions` and `history` (for an order look for expert_id %s, shown as "
                "`magic`) before sending it again.")
MT5_CLOSE_MODES = {0: "MRPC_MARKET_ORDER_CLOSE", 1: "MRPC_MARKET_ORDER_PARTIAL_CLOSE", 2: "MRPC_PENDING_ORDER_REMOVE"}
MT4_CLOSE_MODES = {0: "OCD_MARKET_ORDER", 1: "OCD_PENDING_ORDER"}
# MT5 wraps every exception of a trading call in UNEXPECTED_COMMAND_EXECUTION_ERROR_IN_INTERNAL_GRPC_SERVICE, also one
# thrown after the order was executed. Only these texts come from the terminal's checks before anything is sent.
MT5_PRE_SEND_TEXTS = ("Symbol could not be empty", "Volume could not be 0", "Price must be defined",
                      "QuotesWaitMs must be", "but ExpirationTime is missed", "can't be selected in Market Watch",
                      "were not accrued in", "ticket should be defined", "ExpirationTime must be defined",
                      "You must defined a changable property", "Please set expiration type time")
# Rejections that an investor (read-only) login also produces: one AccountSummary read tells them apart.
READ_ONLY_SUSPECTS = ("TRADE_DISABLED", "NOT_ENOUGH_RIGHTS", "AUTOTRADING_DISABLED_IN_TERMINAL",
                      "AUTOTRADING_DISABLED_BY_SERVER", "TRADE_REJECTED", "REJECTED", "INVALID_ACCOUNT")
READ_ONLY_MESSAGE = ("The broker refused the trade because this login cannot trade: MT_PASSWORD is the investor "
                     "(read-only) password, or trading is disabled for the account. Nothing was executed. Trading "
                     "needs the account's master password in MT_PASSWORD.")


def _error_text(e):
    d = e.details or {}
    return " ".join(str(x) for x in (e.code, e.message, d.get("errorMessage"), d.get("mqlErrorDescription"),
                                     d.get("mqlErrorTradeDescription")) if x)


def classify_error(cfg, e, action):
    """("rejected" | "no_change" | "unknown", code, message, info). "rejected" only when nothing was executed for
    sure; every result that is not known to be a rejection is "unknown" and gets looked up."""
    d = e.details or {}
    info = {}
    text = _error_text(e)
    if cfg.platform == "mt5":
        rc = d.get("mqlErrorTradeIntCode")
        if e.code == "MQL5_SIDE_TRADE_ERROR":
            if rc:
                info = {"retcode": rc, "retcode_name": d.get("mqlErrorTradeCode") or MT5_RETCODE_NAMES.get(rc)}
            if action == "modify" and rc == 10025:
                return "no_change", "NO_CHANGES", TRADE_MESSAGES["NO_CHANGES"], info
            if rc == 10031 and "not sent:" in text:
                # The terminal refused the trade up front (no broker connection) and handed nothing to MT5.
                return "rejected", "NO_CONNECTION", TRADE_MESSAGES["NO_CONNECTION"], info
            if rc is None or rc in MT5_UNKNOWN_RETCODES or rc not in MT5_RETCODE_TO_CODE:
                return "unknown", e.code, e.message, info
            code = MT5_RETCODE_TO_CODE[rc]
            return "rejected", code, TRADE_MESSAGES.get(code, "The broker rejected the request. Nothing was executed."), info
        if e.code in ("MQL5_SIDE_ERROR", "MQL5_SIDE_ERROR_CUSTOM"):
            # The terminal's own checks before anything is sent: unknown symbol, unknown ticket.
            if action == "order" and ("SymbolExist" in text or "UnknownSymbol" in text or "4301" in text):
                return "rejected", "SYMBOL_NOT_FOUND", TRADE_MESSAGES["SYMBOL_NOT_FOUND"], info
            if action != "order" and "SelectByTicket" in text:
                return "rejected", "TICKET_NOT_FOUND", TRADE_MESSAGES["TICKET_NOT_FOUND"], info
        if e.code == "UNEXPECTED_COMMAND_EXECUTION_ERROR_IN_INTERNAL_GRPC_SERVICE":
            # Rejected only for the terminal's own checks before the send; any other text can come from after the
            # execution, so it is looked up like every unknown result.
            if any(t in text for t in MT5_PRE_SEND_TEXTS):
                return "rejected", "INVALID_REQUEST", (e.message or "") + " Nothing was executed.", info
            return "unknown", e.code, e.message, info
    else:
        if e.code == "MQL4_EXECUTION_FAILED":
            ec = d.get("mqlErrorIntCode")
            info = compact({"mql_error": ec, "mql_error_name": d.get("mqlErrorCode") or None})
            if action == "order" and ec == 4106 and "SymbolSelect" in text:
                # The symbol could not be selected before the send: the broker has no such symbol.
                return "rejected", "SYMBOL_NOT_FOUND", TRADE_MESSAGES["SYMBOL_NOT_FOUND"], info
            # OrderSend already returned a ticket when the script fails to select / read the new order.
            after_send = action == "order" and (ec in MT4_ORDER_AFTER_SEND_ERRORS
                                                or "SymbolSelect" in (d.get("errorMessage") or ""))
            if ec is None or ec in MT4_UNKNOWN_ERRORS or after_send or ec not in MT4_ERROR_TO_CODE:
                return "unknown", e.code, e.message, info
            code = MT4_ERROR_TO_CODE[ec]
            msg = TRADE_MESSAGES.get(code, "The broker rejected the request. Nothing was executed.")
            if code == "INVALID_STOPS":
                msg += (" Some MT4 brokers (market execution) refuse SL/TP sent with a new order: then place it "
                        "without SL/TP and set them with `modify`.")
            if code == "REQUOTE":
                msg += " On MT4 a --slippage of some points (e.g. 20) avoids most requotes."
            return "rejected", code, msg, info
        if e.code == "MQL4_CUSTOM_EXECUTION_FAILED":
            low = (e.message or "").lower()
            if "could not be accrued" in low or "quotes for symbol" in low:
                # The script may still place a pending order after this error.
                return "unknown", e.code, e.message, info
            if "stop loss" in low or "take profit" in low:
                return "rejected", "INVALID_STOPS", e.message + ". Nothing was executed.", info
            if "incorrect price" in low:
                return "rejected", "INVALID_PRICE", e.message + ". Nothing was executed.", info
            return "rejected", "TRADE_REJECTED", e.message, info
    if e.code in DEFINITE_NOT_SENT:
        return "rejected", e.code, e.message, info
    # Timeouts (COMMAND_TIMEOUT_EXCEEDED / COMMAND_TIMEOUT_EXEEDED / TERMINAL_API_CALL_TIMEOUT), network errors,
    # HTTP 5xx, unreadable replies and anything unexpected: the outcome is unknown.
    return "unknown", e.code, e.message, info


def explain_rejection(session, code, message, broker_text):
    """Turns a rejection that an investor (read-only) login causes into READ_ONLY_LOGIN. Runs only after a rejection:
    the broker's own words, or one AccountSummary read for the ambiguous codes."""
    if "investor" in ("%s %s" % (message, broker_text)).lower():
        return "READ_ONLY_LOGIN", READ_ONLY_MESSAGE
    if code not in READ_ONLY_SUSPECTS:
        return code, message
    try:
        acc = read_account(session)
    except SkillError:
        return code, message
    if acc.get("read_only") is True:
        return "READ_ONLY_LOGIN", READ_ONLY_MESSAGE
    return code, message


def _magic_hits(rows, magic):
    return [r for r in rows if _ticket(r.get("magic")) == magic]


def _history_window(days_back=3):
    """inputFrom / inputTo for a recent-history read: now -days_back / +3 days (covers every broker time zone)."""
    now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
    frm = now - datetime.timedelta(days=days_back)
    to = now + datetime.timedelta(days=3)
    return frm.strftime("%Y-%m-%dT%H:%M:%S"), to.strftime("%Y-%m-%dT%H:%M:%S")


def read_recent_history(session, days_back=3):
    """Recent history orders (and MT5 deals) as normalised rows: (orders, deals). Raises SkillError."""
    cfg = session.cfg
    frm, to = _history_window(days_back)
    orders, deals = [], []
    if cfg.platform == "mt5":
        d = session.get("/OrderHistory", {"inputFrom": frm, "inputTo": to,
                                          "inputSortMode": "BMT5_SORT_BY_OPEN_TIME_DESC", "pageSize": 1000})
        for h in d.get("historyData") or []:
            o, deal = h.get("historyOrder") or {}, h.get("historyDeal") or {}
            if o:
                orders.append({"ticket": _ticket(o.get("ticket")), "symbol": o.get("symbol"),
                               "type": mt5_order_type(o.get("type"), "BMT5_ORDER_TYPE_"),
                               "state": enum_tail(o.get("state"), "BMT5_ORDER_STATE_"),
                               "magic": _ticket(o.get("magicNumber")), "position": _ticket(o.get("positionId")),
                               "volume": num(o.get("volumeInitial")), "price": num(o.get("priceOpen"))})
            if deal:
                deals.append({"deal": _ticket(deal.get("ticket")), "order": _ticket(deal.get("order")),
                              "position": _ticket(deal.get("positionId")), "magic": _ticket(deal.get("magic")),
                              "price": num(deal.get("price")), "volume": num(deal.get("volume")),
                              "symbol": deal.get("symbol"), "entry": str(deal.get("entryType") or "").upper(),
                              "time_utc": utc_time(deal.get("timeUtc"))})
    else:
        d = session.get("/OrdersHistory", {"inputFrom": frm, "inputTo": to,
                                           "inputSortMode": "HISTORY_SORT_BY_OPEN_TIME_DESC", "pageSize": 1000})
        for r in d.get("ordersInfo") or []:
            orders.append({"ticket": _ticket(r.get("ticket")), "symbol": r.get("symbol"),
                           "type": mt4_order_type(r.get("orderType")), "magic": _ticket(r.get("magicNumber")),
                           "volume": num(r.get("lots")), "price": num(r.get("openPrice")),
                           "close_time": server_time(r.get("closeTime"))})
    return orders, deals


def lookup_order(session, magic):
    """Finds an order attempt by its expert id in open positions, pending orders and recent history."""
    try:
        positions, pending = read_open_book(session)
    except SkillError as e:
        return {"status": "unknown", "lookup_error": e.code}
    hits = _magic_hits(positions, magic)
    if hits:
        return {"status": "executed", "found_in": "open positions", "ticket": hits[0].get("ticket"),
                "volume": hits[0].get("volume"), "price": hits[0].get("open_price"), "symbol": hits[0].get("symbol")}
    hits = _magic_hits(pending, magic)
    if hits:
        return {"status": "executed", "found_in": "pending orders", "ticket": hits[0].get("ticket"),
                "volume": hits[0].get("volume"), "price": hits[0].get("price"), "symbol": hits[0].get("symbol")}
    try:
        orders, deals = read_recent_history(session)
    except SkillError as e:
        return {"status": "unknown", "lookup_error": e.code}
    for o in orders:
        if o.get("magic") == magic:
            return compact({"status": "executed", "found_in": "order history", "ticket": o.get("ticket"),
                            "order_state": o.get("state"), "symbol": o.get("symbol"), "volume": o.get("volume"),
                            "price": o.get("price")})
    for deal in deals:
        if deal.get("magic") == magic:
            return compact({"status": "executed", "found_in": "deal history", "deal": deal.get("deal"),
                            "ticket": deal.get("order"), "position": deal.get("position"), "price": deal.get("price"),
                            "volume": deal.get("volume")})
    return {"status": "not_found"}


def _recent_utc(ts, minutes=15):
    """True when a UTC timestamp is within the last `minutes` (or a little in the future); None when unreadable."""
    try:
        t = datetime.datetime.strptime((ts or "")[:19], "%Y-%m-%dT%H:%M:%S")
    except ValueError:
        return None
    now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)
    return now - datetime.timedelta(minutes=minutes) <= t <= now + datetime.timedelta(minutes=5)


def lookup_close(session, plan, info):
    ctx = plan.context
    t = ctx["ticket"]
    try:
        positions, pending = read_open_book(session)
    except SkillError as e:
        return {"status": "unknown", "lookup_error": e.code}
    pos = _find(positions, t)
    if not pos:
        if _find(pending, t):
            return {"status": "not_found", "detail": "ticket %d is a pending order and is still there" % t}
        return {"status": "executed", "detail": "position %d is no longer open" % t}
    left = pos.get("volume") or 0
    if not ctx.get("partial"):
        if info.get("retcode") == 10010:
            return {"status": "partially_executed", "remaining_volume": left,
                    "detail": "the broker filled only part of the close; position %d is open with %s lots"
                              % (t, fmt(left))}
        return {"status": "not_found", "detail": "position %d is still open with %s lots" % (t, fmt(left))}
    if session.cfg.platform != "mt5":
        # MT4 gives the rest of a partly closed order a new ticket, so the old ticket would be gone.
        return {"status": "not_found", "detail": "position %d is still open with %s lots" % (t, fmt(left))}
    try:
        _, deals = read_recent_history(session)
    except SkillError as e:
        return {"status": "unknown", "lookup_error": e.code, "remaining_volume": left}
    unclear = False
    for dl in deals:
        if (dl.get("position") == t and dl.get("order") != t and "OUT" in dl.get("entry", "")
                and dl.get("volume") is not None and abs(dl["volume"] - ctx["close_volume"]) < 1e-9):
            recent = _recent_utc(dl.get("time_utc"))
            if recent:
                return {"status": "executed", "remaining_volume": left,
                        "detail": "a closing deal of %s lots for position %d was just made; %s lots are still open"
                                  % (fmt(ctx["close_volume"]), t, fmt(left))}
            if recent is None:
                unclear = True
    if unclear:
        return {"status": "unknown", "remaining_volume": left,
                "detail": "position %d has a closing deal of that volume of unknown time; %s lots are open"
                          % (t, fmt(left))}
    return {"status": "not_found", "remaining_volume": left,
            "detail": "position %d is still open with %s lots and has no new closing deal" % (t, fmt(left))}


def lookup_modify(session, plan):
    ctx = plan.context
    t = ctx["ticket"]
    try:
        positions, pending = read_open_book(session)
    except SkillError as e:
        return {"status": "unknown", "lookup_error": e.code}
    row = _find(positions, t) or _find(pending, t)
    if not row:
        return {"status": "unknown", "detail": "ticket %d is no longer open" % t}

    def same(cur, want):
        if want is None:
            return True
        # Brokers round prices to the symbol's digits: allow that much difference.
        return abs((cur or 0.0) - want) <= max(abs(want) * 1e-5, 1e-9)

    ok = same(row.get("sl"), ctx.get("sl")) and same(row.get("tp"), ctx.get("tp")) and same(row.get("price"),
                                                                                         ctx.get("price"))
    return {"status": "executed" if ok else "not_found",
            "detail": "current sl %s, tp %s" % (fmt(row.get("sl") or 0), fmt(row.get("tp") or 0))}


def verify_cancel(session, plan, how, positions=None):
    """What happened to a pending order that a cancel did not clearly delete, from open positions and recent history.
    `how` is what the terminal said: "lookup" (no clear reply: timeout etc.), "already_gone" (MT5 "already closed"),
    "closed_position" (MT5 took the position branch and closed a position), "mt4_market_mode" (MT4 answered
    OCD_MARKET_ORDER: it closed a trade, or the ticket was already closed/deleted) or "unknown_mode"."""
    t = plan.context["ticket"]
    try:
        if positions is None:
            positions, _ = read_open_book(session)
        orders, deals = read_recent_history(session, days_back=30)
    except SkillError as e:
        return {"status": "unknown", "lookup_error": e.code}
    pos = _find(positions, t)
    hist = [o for o in orders if o.get("ticket") == t]
    # MT4 turns a filled pending order into a buy/sell order; MT5 keeps the type and sets state filled.
    filled = (any(o.get("state") in ("filled", "partial") for o in hist)
              or any(o.get("state") is None and o.get("type") in ("buy", "sell") for o in hist)
              or any(dl.get("order") == t for dl in deals))
    deleted = (any(o.get("state") in ("canceled", "expired", "rejected") for o in hist)
               or any(o.get("state") is None and o.get("type") not in ("buy", "sell") for o in hist))
    if pos:
        return {"status": "order_filled", "position_open": True, "position": pos,
                "detail": "Pending order %d was filled before the cancel; position %d is open." % (t, t)}
    if how == "closed_position":
        return {"status": "order_filled", "position_open": False,
                "detail": "Ticket %d was a position when the cancel arrived (the pending order had filled, or the "
                          "ticket was a position), and the terminal closed it at market: close and cancel use the "
                          "same broker call." % t}
    if filled:
        detail = "Pending order %d was filled before the cancel." % t
        if how == "mt4_market_mode":
            detail += " Its trade is closed now (by this request at market, or before it)."
        else:
            detail += (" No position with ticket %d is open: on MT5 netting accounts the fill joined the symbol's "
                       "position, or the position was closed already." % t)
        return {"status": "order_filled", "position_open": False, "detail": detail}
    if deleted:
        if how in ("already_gone", "mt4_market_mode"):
            return {"status": "already_gone", "detail": "Pending order %d had already been deleted or had expired "
                                                        "before this request; nothing was done." % t}
        return {"status": "executed", "detail": "Pending order %d is deleted." % t}
    if how == "lookup":
        return {"status": "executed", "detail": "Pending order %d is gone." % t}
    if how == "already_gone":
        return {"status": "already_gone", "detail": "Pending order %d was no longer pending before this request; "
                                                    "its history could not be found." % t}
    return {"status": "unknown", "detail": "Pending order %d is gone, but its history could not be found." % t}


def cancel_outcome(base, plan, look):
    """Exit code and output of a cancel that was not a plain deletion."""
    status = look.get("status")
    out = dict(base, status=status, ticket=plan.context["ticket"], lookup=look)
    if status == "executed":
        return 0, out
    if status == "already_gone":
        out["note"] = "The pending order no longer existed when the request arrived (deleted or expired); nothing was done."
        return 0, out
    if status == "order_filled":
        out["error"] = "ORDER_ALREADY_FILLED"
        out["message"] = ("The order could not be cancelled because it was no longer a pending order. %s See "
                          "`positions` and `history`." % look.get("detail", ""))
        return 1, out
    out["error"] = "TRADE_RESULT_UNKNOWN"
    out["message"] = "The cancel's result is unclear; see `positions` and `history`. " + (look.get("detail") or "")
    return 1, out


def lookup_cancel(session, plan):
    t = plan.context["ticket"]
    try:
        positions, pending = read_open_book(session)
    except SkillError as e:
        return {"status": "unknown", "lookup_error": e.code}
    if _find(pending, t):
        return {"status": "not_found", "detail": "pending order %d is still there" % t}
    return verify_cancel(session, plan, "lookup", positions)


LOOKUPS = {"modify": lookup_modify, "cancel": lookup_cancel}


def uncertain_result(session, plan, code, message, info, magic):
    """Unknown outcome: never resend; look the attempt up and report."""
    if plan.action == "order":
        look = lookup_order(session, magic)
    elif plan.action == "close":
        look = lookup_close(session, plan, info)
    else:
        look = LOOKUPS[plan.action](session, plan)
    status = look.get("status")
    if plan.action == "cancel" and status not in ("not_found", "unknown"):
        base = {"action": plan.action, "summary": plan.summary, "original_error": code, "original_message": message}
        base.update(info)
        return cancel_outcome(base, plan, look)
    out = {"status": status, "action": plan.action, "summary": plan.summary, "original_error": code,
           "original_message": message, "lookup": look}
    out.update(info)
    if magic:
        out["expert_id"] = magic
    if status == "executed":
        out["verified_by_lookup"] = True
        out["note"] = "The reply was lost or unclear; the lookup shows the request was executed."
        return 0, out
    if status == "partially_executed":
        out["verified_by_lookup"] = True
        out["remaining_volume"] = look.get("remaining_volume")
        out["note"] = "Only part of the volume was closed; remaining_volume lots are still open."
        return 0, out
    out["error"] = "TRADE_RESULT_UNKNOWN" if status == "unknown" else "TRADE_NOT_FOUND_YET"
    if status == "not_found":
        out["message"] = ("The reply was lost and the lookup does not show the request executed (yet); a timed-out "
                          "request can still be executed a little later. " + (UNKNOWN_HINT % (magic or "-")))
    else:
        out["message"] = "The result is unknown and could not be checked. " + (UNKNOWN_HINT % (magic or "-"))
    return 1, out


def rejected_result(session, plan, code, message, info, broker_message, magic, retry_after=None):
    code, message = explain_rejection(session, code, message, broker_message)
    out = {"error": code, "message": message, "status": "rejected", "nothing_executed": True,
           "action": plan.action, "summary": plan.summary, "broker_message": broker_message}
    out.update(info)
    if retry_after is not None:
        out["retry_after_seconds"] = retry_after
    if magic:
        out["expert_id"] = magic
    return 1, compact(out)


def execute(session, plan):
    """Sends the run's one trading call. Never retried, never resent."""
    cfg = session.cfg
    magic = None
    params = dict(plan.params)
    if plan.action == "order":
        magic = new_expert_id()
        session.expert_id = magic
        params["comment"] = ("%s %s" % (plan.context["comment"], comment_tag(magic))).strip()
        params["expertId" if cfg.platform == "mt5" else "magicNumber"] = magic
    try:
        data = session.trade(plan.path, params)
    except SkillError as e:
        kind, code, message, info = classify_error(cfg, e, plan.action)
        if kind == "no_change":
            out = dict({"action": plan.action, "summary": plan.summary}, status="no_change",
                       ticket=plan.context["ticket"], note=message)
            out.update(info)
            return 0, out
        if kind == "rejected":
            return rejected_result(session, plan, code, message, info, e.message, magic,
                                   e.extra.get("retry_after_seconds"))
        return uncertain_result(session, plan, code, message, info, magic)
    except Exception as e:  # anything after the send (never a traceback): the result is unknown, look it up
        return uncertain_result(session, plan, "INTERNAL_ERROR", _scrub("%s: %s" % (type(e).__name__, e)), {}, magic)
    return interpret_data(session, plan, data, magic, params.get("comment"))


def _mode_name(v, names):
    if isinstance(v, bool):
        return None
    if isinstance(v, int):
        return names.get(v)
    if isinstance(v, str) and v.isdigit():
        return names.get(int(v))
    return v if isinstance(v, str) and v else None


def interpret_data(session, plan, data, magic, comment):
    cfg = session.cfg
    base = {"action": plan.action, "summary": plan.summary}
    if cfg.platform == "mt5":
        rc = _int_or_none(data.get("returnedCode"))
        rc_info = {"retcode": rc, "retcode_name": data.get("returnedStringCode") or MT5_RETCODE_NAMES.get(rc)}
        if plan.action == "order":
            pending = plan.context["kind"] not in ("buy", "sell")
            if rc in (10009, 10010) or (pending and rc == 10008):
                order_ticket = _ticket(data.get("order")) or None
                out = dict(base, status="executed", **rc_info)
                out.update(compact({"ticket": order_ticket, "order": order_ticket,
                                    "deal": _ticket(data.get("deal")) or None,
                                    "price": num(data.get("price")) or None, "volume": num(data.get("volume")),
                                    "expert_id": magic, "comment": comment,
                                    "broker_comment": data.get("comment")}))
                notes = []
                if rc == 10010:
                    notes.append("Partly filled: `volume` is the filled volume.")
                if pending:
                    notes.append("Pending order placed.")
                else:
                    notes.append("Position opened. On netting accounts the order joins the symbol's position, whose "
                                 "ticket can differ (see `positions`).")
                out["note"] = " ".join(notes)
                return 0, out
        elif plan.action == "modify":
            if rc in (10009, 10008):
                return 0, dict(base, status="executed", ticket=plan.context["ticket"], **rc_info)
            if rc == 10025:
                return 0, dict(base, status="no_change", ticket=plan.context["ticket"],
                               note=TRADE_MESSAGES["NO_CHANGES"], **rc_info)
        elif rc == 10009:
            mode = _mode_name(data.get("closeMode"), MT5_CLOSE_MODES)
            if mode is None and plan.action == "close":
                mode = "MRPC_MARKET_ORDER_CLOSE"  # the enum's 0 may be left out of the reply
            desc = str(data.get("returnedCodeDescription") or "")
            already = "already closed" in desc.lower()
            out = dict(base, ticket=plan.context["ticket"], **rc_info)
            out.update(compact({"close_mode": enum_tail(mode, "MRPC_") if mode else None, "broker_comment": desc}))
            if plan.action == "cancel":
                if mode == "MRPC_PENDING_ORDER_REMOVE" and not already:
                    out["status"] = "executed"
                    return 0, out
                # The ticket was no longer a pending order at execution time: the terminal answered "already
                # closed", or it took the position branch and closed the position.
                how = "already_gone" if already else (
                    "closed_position" if mode in ("MRPC_MARKET_ORDER_CLOSE", "MRPC_MARKET_ORDER_PARTIAL_CLOSE")
                    else "unknown_mode")
                return cancel_outcome(out, plan, verify_cancel(session, plan, how))
            # close
            if already:
                out["status"] = "already_closed"
                out["note"] = ("Ticket %d was already closed before this request (for example by its stop loss or "
                               "take profit); nothing was done. See `history`." % plan.context["ticket"])
                return 0, out
            if mode == "MRPC_PENDING_ORDER_REMOVE":
                out["status"] = "pending_order_deleted"
                out["note"] = ("Ticket %d was a pending order, so the terminal deleted it (close and cancel use the "
                               "same broker call)." % plan.context["ticket"])
                return 0, out
            if mode not in ("MRPC_MARKET_ORDER_CLOSE", "MRPC_MARKET_ORDER_PARTIAL_CLOSE"):
                return uncertain_result(session, plan, "UNEXPECTED_CLOSE_MODE",
                                        "The terminal answered close mode %s for a position close." % mode,
                                        rc_info, magic)
            out["status"] = "executed"
            if plan.context.get("partial"):
                out["closed_volume"] = plan.context["close_volume"]
                out["note"] = "Partly closed; run `positions` to see the volume still open."
            return 0, out
        if rc is None or rc in MT5_UNKNOWN_RETCODES or rc not in MT5_RETCODE_TO_CODE:
            return uncertain_result(session, plan, rc_info.get("retcode_name") or "UNKNOWN_RETCODE",
                                    "The terminal answered retcode %s." % rc, rc_info, magic)
        code = MT5_RETCODE_TO_CODE[rc]
        return rejected_result(session, plan, code,
                               TRADE_MESSAGES.get(code, "The broker rejected the request. Nothing was executed."),
                               rc_info, data.get("returnedCodeDescription") or data.get("comment"), magic)
    # MT4
    if plan.action == "order":
        ticket = _ticket(data.get("ticket"))
        if ticket:
            pending = plan.context["kind"] not in ("buy", "sell")
            out = dict(base, status="executed")
            out.update(compact({"ticket": ticket, "price": num(data.get("price")) or None,
                                "volume": num(data.get("volume")), "open_time": server_time(data.get("openTime")),
                                "expert_id": magic, "comment": comment,
                                "note": "Pending order placed." if pending else "Position opened."}))
            return 0, out
        return uncertain_result(session, plan, "NO_TICKET", "The terminal answered without a ticket.", {}, magic)
    if plan.action == "modify":
        if data.get("orderWasModified"):
            return 0, dict(base, status="executed", ticket=plan.context["ticket"])
        return 0, dict(base, status="no_change", ticket=plan.context["ticket"], note=TRADE_MESSAGES["NO_CHANGES"])
    mode = _mode_name(data.get("mode"), MT4_CLOSE_MODES) or "OCD_MARKET_ORDER"  # 0 may be left out of the reply
    out = dict(base, ticket=plan.context["ticket"], close_mode=enum_tail(mode, "OCD_"))
    if plan.action == "cancel":
        if mode == "OCD_PENDING_ORDER":
            out["status"] = "executed"
            return 0, out
        # OCD_MARKET_ORDER for a cancel: the order had become a trade and was closed, or it was already gone.
        return cancel_outcome(out, plan, verify_cancel(session, plan, "mt4_market_mode"))
    if mode == "OCD_PENDING_ORDER":
        out["status"] = "pending_order_deleted"
        out["note"] = ("Ticket %d was a pending order, so the terminal deleted it (close and cancel use the same "
                       "broker call)." % plan.context["ticket"])
        return 0, out
    if mode != "OCD_MARKET_ORDER":
        return uncertain_result(session, plan, "UNEXPECTED_CLOSE_MODE",
                                "The terminal answered close mode %s for a position close." % mode, {}, magic)
    out["status"] = "executed"
    hc = data.get("historyOrderComment") or ""
    m = re.search(r"#(\d+)", hc)
    if plan.context.get("partial"):
        out["closed_volume"] = plan.context["close_volume"]
    if m:
        out["remaining_ticket"] = int(m.group(1))
        out["note"] = "Partly closed; the remaining part now has ticket %s." % m.group(1)
    else:
        # MT4 gives the same answer for a ticket that was already closed (e.g. by its SL/TP) as for a close done now.
        out["note"] = ("MT4 answers a ticket that had already closed (e.g. by its SL/TP) the same way; `history` "
                       "shows the close time and price.")
    return 0, out


def cmd_trade(session, args):
    """order / modify / close / cancel: one run sends the trade (ConnectEx + the trading call). --preview only shows
    the request and makes no network call."""
    cfg = session.cfg
    argv = normalize_trade_args(cfg, args)
    if args.command == "order":
        check_volume_cap(cfg, args.volume, "Order volume")
    elif args.command == "close" and args.volume is not None:
        check_volume_cap(cfg, args.volume, "Close volume")
    plan = PLANNERS[args.command](cfg, args)
    mt5_partial_close = cfg.platform == "mt5" and args.command == "close" and args.volume is not None
    if args.preview:
        out = {"preview": True, "nothing_sent": True, "action": plan.action, "summary": plan.summary,
               "platform": cfg.platform, "endpoint": plan.path, "params": plan.params,
               "command": shell_command(argv), "next_step": "Run the same command without --preview to send it."}
        if args.command == "order":
            out["added_when_sent"] = ("expert id (magic number), new for each run, and the comment '%s ai' + 6 "
                                      "characters" % plan.context["comment"])
        if mt5_partial_close:
            out["note"] = "When sent, the run first reads AccountSummary: MT5 closes part of a position only on hedging accounts."
        if cfg.max_lot is not None:
            out["max_lot"] = cfg.max_lot
        return 0, out
    session.connect()
    if mt5_partial_close:
        # The terminal's partial close works on hedging accounts only; on netting it does not close anything and
        # its answer is not reliable. One read tells the margin mode.
        mode = read_account(session).get("margin_mode")
        if mode != "retail_hedging":
            fail("PARTIAL_CLOSE_NOT_SUPPORTED",
                 "This MT5 account is not a hedging account (margin mode %s); here a position can only be closed as a "
                 "whole. Nothing was sent." % (mode or "unknown"))
    return execute(session, plan)


# ----------------------------------------------------------------------------------------------- CLI

class JsonArgumentParser(argparse.ArgumentParser):
    """argparse that reports usage errors as JSON on stdout with exit code 1."""

    def error(self, message):
        emit({"error": "USAGE", "message": message + " (run with --help)"})
        sys.exit(1)


ENV_HELP = """environment variables:
  MRPC_API_KEY             your own mrpc.pro API key (https://mrpc.pro/my) - required
  MT_PLATFORM              mt5 (default) or mt4
  MT_LOGIN                 MetaTrader account number - required
  MT_PASSWORD              account password (master password to trade) - required
  MT_SERVER                broker server name exactly as in MetaTrader - required
  MRPC_MAX_LOT             optional cap in lots for order / partial-close volumes (unset: no cap)
  MRPC_BASE_URL            testing only; must be https://<name>.mrpc.pro

Trading commands (order, modify, close, cancel) send the trade in one run. --preview shows the
request without sending it. Output is JSON on stdout; errors are {"error": CODE, "message": ...}
with exit code 1."""


def build_parser():
    parser = JsonArgumentParser(
        prog="mrpc_mt.py",
        description="Read and trade a MetaTrader 4/5 account through the mrpc.pro cloud API.",
        epilog=ENV_HELP, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--version", action="version", version="%(prog)s " + VERSION)
    sub = parser.add_subparsers(dest="command", metavar="COMMAND")

    def add(name, help_text, func):
        p = sub.add_parser(name, help=help_text, description=help_text, epilog=ENV_HELP,
                           formatter_class=argparse.RawDescriptionHelpFormatter)
        p.set_defaults(func=func)
        return p

    add("status", "Connect; report read-only state, account type and whether this login can trade.",
        cmd_status)
    add("account", "Balance, equity, margin, free margin, leverage, currency, trade permission.", cmd_account)
    add("positions", "Open positions and pending orders (with tickets).", cmd_positions)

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

    preview_help = "only show the request that would be sent; nothing is sent"

    p = add("order", "Trade: open a position (market) or place a pending order.", cmd_trade)
    p.add_argument("side", help="buy or sell")
    p.add_argument("symbol", help="broker symbol name, e.g. EURUSD")
    p.add_argument("volume", type=float, help="volume in lots, e.g. 0.01")
    p.add_argument("--type", default="market", choices=["market", "limit", "stop", "stop_limit"],
                   help="market (default), limit, stop, stop_limit (MT5 only)")
    p.add_argument("--price", type=float, help="order price for limit / stop / stop_limit")
    p.add_argument("--stop-limit-price", dest="stop_limit_price", type=float,
                   help="stop_limit only: the limit price placed when --price is reached")
    p.add_argument("--sl", type=float, help="stop loss price (omit for none)")
    p.add_argument("--tp", type=float, help="take profit price (omit for none)")
    p.add_argument("--comment", help="short comment, at most %d characters" % COMMENT_MAX_LEN)
    p.add_argument("--slippage", type=int, help="maximum price deviation in points for market orders")
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("modify", "Trade: change SL/TP of a position or pending order, or a pending order's price.", cmd_trade)
    p.add_argument("ticket", type=int, help="position or pending order ticket (see `positions`)")
    p.add_argument("--sl", type=float, help="new stop loss price; 0 removes it")
    p.add_argument("--tp", type=float, help="new take profit price; 0 removes it")
    p.add_argument("--price", type=float, help="new price (pending orders only)")
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("close", "Trade: close an open position fully, or partly with --volume.", cmd_trade)
    p.add_argument("ticket", type=int, help="position ticket (see `positions`)")
    p.add_argument("--volume", type=float, help="lots to close (default: the whole position)")
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("cancel", "Trade: delete a pending order.", cmd_trade)
    p.add_argument("ticket", type=int, help="pending order ticket (see `positions`)")
    p.add_argument("--preview", action="store_true", help=preview_help)

    p = add("stop", "Stop (disconnect) the cloud terminal when the user asks; needs --yes. "
                    "Stops it for every app using this login with this API key. Positions stay open.", cmd_stop)
    p.add_argument("--yes", action="store_true", help="confirm the user explicitly asked to stop the terminal")
    return parser


TRADING_COMMANDS = ("order", "modify", "close", "cancel")


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        parser.print_help()
        return 1
    session = None
    try:
        cfg = load_config()
        session = Session(cfg)
        if args.command in TRADING_COMMANDS:
            rc, result = cmd_trade(session, args)
            emit(_scrub_obj(result))
            return rc
        if args.command != "stop":
            session.connect()
        result = args.func(session, args)
        emit(_scrub_obj(result))
        return 0
    except SkillError as e:
        out = {"error": _scrub(e.code), "message": _scrub(e.message)}
        out.update(_scrub_obj(e.extra))
        if args.command in TRADING_COMMANDS:
            if session is not None and session.trade_sent:
                out["warning"] = ("A trading request was sent and its result is unknown. Check `positions` and "
                                  "`history` before sending it again.")
                if session.expert_id:
                    out["expert_id"] = session.expert_id
            else:
                out["nothing_sent"] = True
        emit(out)
        return 1
    except KeyboardInterrupt:
        out = {"error": "INTERRUPTED", "message": "Stopped by the user. If a trading command was running, its result "
                                                  "is unknown: check `positions` before sending it again."}
        if session is not None and session.trade_sent and session.expert_id:
            out["expert_id"] = session.expert_id
        emit(out)
        return 1
    except Exception as e:  # never print a traceback: it could hold the request URL
        out = {"error": "INTERNAL_ERROR", "message": _scrub("%s: %s" % (type(e).__name__, e))}
        if session is not None and session.trade_sent:
            out["warning"] = ("A trading request was sent and its result is unknown. Check `positions` and "
                              "`history` before sending it again.")
            if session.expert_id:
                out["expert_id"] = session.expert_id
        emit(out)
        return 1


if __name__ == "__main__":
    sys.exit(main())
