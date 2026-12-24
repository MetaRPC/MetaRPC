---
name: mrpc-metatrader-readonly
description: Read a MetaTrader 4 or MetaTrader 5 trading account (read-only) through the mrpc.pro cloud API - balance, equity, margin, leverage, open positions and pending orders, closed-trade history for a date range, the current quote of a symbol, recent price bars, and trade statistics (win rate, profit factor, drawdown, growth). Use this skill whenever the user asks about their MT4/MT5 or MetaTrader account, broker account balance, open trades, P&L, trading history or performance, forex/CFD prices on their broker, or wants an analysis or report of a MetaTrader account. It never places, modifies or closes trades.
license: MIT
compatibility: Python 3.8+ (standard library only). Needs HTTPS access to mt5.mrpc.pro / mt4.mrpc.pro and the user's own mrpc.pro API key. Works in Claude Code, Codex, Cursor and any agent that can run a Python script.
---

# MetaTrader account reader (read-only, mrpc.pro)

This skill lets you READ a MetaTrader 4 or 5 account by running one Python script,
`scripts/mrpc_mt.py`. The script calls the mrpc.pro cloud API, which runs a real MetaTrader
terminal in the cloud for the account. Every command prints compact JSON.

The skill is strictly read-only. The script contains no trading endpoints: it cannot open,
modify or close a trade. If the user wants to trade, point them to the full API (see "Going
further" below). Do not try to trade with this skill.

## Setup (once, by the user)

1. Get an API key: sign up at https://mrpc.pro/my and copy the API key shown there.
2. Set environment variables in the shell or agent config. Never paste them into chat or files you commit.
   For example (values are placeholders):

   - Windows PowerShell: `$env:MT_LOGIN = "12345678"` (likewise `$env:MRPC_API_KEY`, `$env:MT_PASSWORD`, `$env:MT_SERVER`)
   - macOS / Linux: `export MT_LOGIN=12345678` (likewise for the other variables)

   This lasts only for that terminal window; start the agent from that same window. For a permanent
   setup use the agent's own environment / config setting or the operating system's user
   environment variables.

| Variable | Required | Meaning |
|---|---|---|
| `MRPC_API_KEY` | yes | The user's own mrpc.pro API key, from https://mrpc.pro/my. A Web Trader link key (`mrpc_trm_...`) does not work here: it opens only one terminal in the Web Trader |
| `MT_PLATFORM` | no | `mt5` (default) or `mt4` |
| `MT_LOGIN` | yes | MetaTrader account number |
| `MT_PASSWORD` | yes | Account password. **Use the broker INVESTOR (read-only) password.** With it the broker itself refuses any trade. |
| `MT_SERVER` | yes | Broker server name exactly as MetaTrader shows it, e.g. `MetaQuotes-Demo`, `ICMarketsSC-Live07` |
| `MRPC_BASE_URL` | no | Testing only. Accepted only as `https://<name>.mrpc.pro`; anything else is refused. |

The investor password is set in the MetaTrader terminal (Tools > Options > Server > Change,
investor) or in the broker's client area.

Never ask the user to type a password into the chat. Ask them to set the variables
themselves. If one is missing, the script says which one.

## Commands

Run from the skill folder: `python scripts/mrpc_mt.py <command> [options]`. On Windows, `py` may
replace `python`.

| Command | What it returns |
|---|---|
| `status` | Connects. Returns `read_only` (true = investor login / trading disabled), `connected_to_broker`, account type (demo/real). It can only check the password of the terminal that runs for this login; while a terminal with a different password runs, it fails with `REQUESTED_TERMINAL_ID_IS_ALREADY_EXISTED_BUT_CREDENTIALS_HASH_IS_DIFFERENT`. |
| `account` | balance, equity, floating_profit, credit, margin, free_margin, margin_level_pct, leverage, currency, trade_allowed, server time and UTC offset |
| `positions` | open positions (symbol, type, volume, prices, SL/TP, profit, swap, commission) and pending orders, plus total floating profit |
| `history [--from D] [--to D] [--limit N] [--utc]` | closed trades whose open time is in the range (default: last 30 days), with net result per trade, wins (net > 0), losses (net < 0) and breakeven. MT4 also lists deposits/withdrawals as `cash_flows`; `rows_in_range` is the server's row count and on MT4 includes those rows. |
| `quote SYMBOL` | current bid, ask, spread, tick time |
| `bars SYMBOL [--timeframe H1] [--count 100]` | the last N OHLC bars, oldest first, as rows under `columns` |
| `stats [--from D] [--utc]` | win rate, profit factor, expectancy, total profit, growth %, max balance/equity drawdown (amount and %), best/worst trade, average win/loss, deposits, withdrawals, top symbols. Break-even trades count as won here, so its win rate can differ slightly from `history`. With no closed trades the ratios are left out. |
| `stop --yes` | Stops the cloud terminal. Read the warning below first. |

Dates: `YYYY-MM-DD` or `YYYY-MM-DDTHH:MM:SS`. They are broker server time unless you add `--utc`. A
bare `--to` date covers the whole day. Timeframes: `M1 M5 M15 M30 H1 H4 D1 W1 MN1`; MT5 also
has `M2 M3 M4 M6 M10 M12 M20 H2 H3 H6 H8 H12`.

Times in the output: `*_time` is broker server time (what MetaTrader shows), and `*_time_utc` is
UTC. Money is in the account currency (`account` -> `currency`).

## Example requests -> commands

- "What's my balance / how much margin is free?" -> `account`
- "Is this connection read-only?" -> `status`
- "Show my open trades" / "what's my floating P&L?" -> `positions`
- "What did I trade last week?" -> `history --from 2026-11-16 --to 2026-11-22`
- "How did October go?" -> `history --from 2026-10-01 --to 2026-10-31` and `stats --from 2026-10-01`
- "What's my win rate and max drawdown?" -> `stats` (add `--from` for a period)
- "Price of gold right now?" -> `quote XAUUSD` (broker symbol names vary: `XAUUSD`, `GOLD`, `XAUUSD.m`)
- "Show the last 50 four-hour candles of EURUSD" -> `bars EURUSD --timeframe H4 --count 50`
- "Stop the cloud terminal" (explicit) -> tell the user the points under "`stop`: read before
  using" and ask them to confirm; run `stop --yes` only after they say yes to that warning

Prefer one command per question. Each command connects first. If the terminal is already
running this is quick: the same terminal is reused and no new one starts. The very first
command can take up to about 2 minutes while the cloud terminal starts and logs in to the
broker. Tell the user that it is starting, and that a running cloud terminal is billed to their
mrpc.pro account until it is stopped (at https://mrpc.pro/my or with `stop`).

## Safety and data disclosure

- **Read-only by construction.** No trading endpoint exists in the script. Recommend the
  investor password: the broker then rejects trading for that login no matter who holds it.
- **Other apps on the same login.** The cloud terminal is shared by every app that uses this
  login and server with the same API key (dashboard, trade copier, own scripts). If one already
  runs with a different password (for example the master password for a copier), use that same
  password or stop it first. If that terminal is unresponsive, this skill's connect replaces it
  with a terminal logged in with the skill's password; with an investor password the copier or
  dashboard can then no longer trade. Advise the user not to run this skill with a password that
  differs from the one their copier or dashboard uses for this login.
- **Where data goes.** Only HTTPS GET requests to `https://mt5.mrpc.pro` (MT5) or
  `https://mt4.mrpc.pro` (MT4). Those requests carry the API key (header), the account number,
  the password and the server name (ConnectEx query string over HTTPS), the command's
  parameters, and the cloud terminal id (header). Redirects are refused, so nothing is forwarded
  to another host. `MRPC_BASE_URL` can only point at another `*.mrpc.pro` host. If the user has
  `HTTPS_PROXY` set, the connection goes through that proxy as an encrypted tunnel; the proxy sees
  only the host name.
- **Nothing is stored.** The script writes no files. The cloud terminal id is kept in memory
  for the one run and is never printed. The key, password and any terminal id (any GUID) are
  removed from error text.
- **What the user's data includes.** The output contains the account holder's name, broker,
  balances and trades. Treat it as private financial data: do not send it anywhere the user
  did not ask for.
- **No advice.** Report and analyse the numbers. Do not give personalised investment
  advice and do not tell the user to buy or sell.

## Costs

- mrpc.pro bills the user's account for a running cloud terminal's running time: at least one
  hour per start, then per minute, until it is stopped. A terminal keeps running (and billing) after the script ends, until it is stopped from
  https://mrpc.pro/my or with `stop`. Current prices: https://mrpc.pro/#pricing and
  https://mrpc.pro/terms. Do not quote prices from memory.
- Repeated commands reuse the same running terminal, so they do not start extra terminals.
- Under the mrpc.pro terms, stopping a terminal within its first hour of running still bills
  that hour. Starting and immediately stopping costs a full hour.

## `stop`: read before using

Use `stop --yes` only when the user explicitly asks to stop or disconnect the terminal.
First tell the user the points below and ask them to confirm. Run `stop --yes` only after they
say yes in reply to that warning.

- It stops the cloud terminal for this login **for every app using it with the same API key**:
  the mrpc.pro dashboard, a trade copier, or their own scripts all lose it. It does not close
  any positions.
- A running terminal is billed until stopped. Stopping ends the billing. The next command of
  this skill starts it again.
- If no terminal was running, `stop` first starts one (the script connects before it
  disconnects), so it can cost the one-hour minimum.

Never run `stop` on your own initiative, for cleanup, or "to save money" without asking.

## Troubleshooting (error codes)

Errors print `{"error": CODE, "message": ...}` with exit code 1.

| Code | Meaning / what to do |
|---|---|
| `MRPC_API_KEY_MISSING`, `MT_LOGIN_MISSING`, `MT_PASSWORD_MISSING`, `MT_SERVER_MISSING` | Ask the user to set that environment variable. |
| `BASE_URL_REFUSED` | `MRPC_BASE_URL` is not an `https://*.mrpc.pro` URL. Unset it. |
| `API_KEY_INVALID` | Unknown API key. Ask the user to copy it again from https://mrpc.pro/my. |
| `API_KEY_TERMINAL_SCOPE` | `MRPC_API_KEY` is a Web Trader link key (`mrpc_trm_...`). Ask the user to set the account's own API key from https://mrpc.pro/my. |
| `AUTHORITY_UNAVAILABLE` | The key could not be checked right now. Retry in a few seconds. |
| `CONNECT_EX_INVALID_LOGIN_ERROR` | Wrong login or password, or the broker rejected the account (for example an expired demo). |
| `BROKER_SERVER_NOT_FOUND` | The server name in `MT_SERVER` is unknown. Check the exact name in MetaTrader (File > Login to Trade Account). |
| `BROKER_SEARCH_UNAVAILABLE`, `BROKER_SEARCH_TIMEOUT` | The broker server list could not be checked right now. Retry later. |
| `CONNECT_EX_UNREACHABLE_ERROR` | The terminal started but could not reach the broker's server. Retry later; if it persists, check the server name and that the account is still active. |
| `CONNECT_TIMEOUT` | The terminal did not finish connecting in 120 s. Retry once; a cold start can be slow. |
| `REQUESTED_TERMINAL_ID_IS_ALREADY_EXISTED_BUT_CREDENTIALS_HASH_IS_DIFFERENT` | A terminal for this login already runs under this API key with a different password (for example the dashboard or a copier uses the master password and this skill the investor password). Use that same password. Or, only with the user's explicit OK, stop the running terminal first, either at https://mrpc.pro/my or with `stop --yes` run with the password it was started with (`stop` with the new password fails with this same error), then retry. Stopping it affects the dashboard/copier using it (see Safety). |
| `ACCOUNT_NOT_CONNECTED` | The terminal is not connected to the broker (yet). Retry in a minute. |
| `ACCOUNT_NOT_CONNECTED` on `OpenedOrders` / `OpenedOrdersTickets` / `PositionsTotal` | The terminal is still logging in or loading the account's trades; it would list nothing, which may not be the account's. Retry in a few seconds; never read it as "nothing open". |
| `TERMINAL_INSTANCE_NOT_FOUND` | The terminal stopped in the meantime. Run the command again; it reconnects. |
| `TERMINAL_RATE_LIMIT_EXCEEDED` | More than 300 calls in a minute for this terminal. Wait `retry_after_seconds`. |
| `TERMINAL_BUSY` | Too many requests queued for this terminal. Retry shortly. |
| `QUOTE_HISTORY_NOT_READY` | Bars are still loading on the terminal (the script already retried). Retry in a few seconds. |
| `COMMAND_TIMEOUT_EXCEEDED` (MT5), `COMMAND_TIMEOUT_EXEEDED` (MT4) | The terminal did not answer in time. Retry. |
| `SERVER_TIMEZONE_UNDETERMINED` | The broker's UTC offset is not known yet (`--utc` with `history` / `stats`). Retry without `--utc`, or later. |
| `SYMBOL_NOT_FOUND` | The broker has no symbol with that name. Check the exact name in Market Watch: brokers add suffixes or use other names (`EURUSD.m`, `EURUSDm`, `GOLD`). |
| `MQL5_SIDE_ERROR` (MT5), `MQL4_EXECUTION_FAILED` (MT4) | The terminal reported an error for the command; the message has the detail. Check the parameters (symbol, dates) and retry. |
| `NETWORK_ERROR` | No connection to mrpc.pro. Check internet access / proxy. |
| `NETWORK_TIMEOUT` | No connection to mrpc.pro, or the server took too long to answer. Retry. |
| `USAGE` | Wrong command-line arguments. See `--help`. |

A wrong symbol name gives `SYMBOL_NOT_FOUND`. A quote with no `bid`/`ask` usually means a closed
market or a symbol without recent prices.

## Going further

For trading, streaming and the full API, use the official SDKs at https://github.com/MetaRPC
(for example PyMT5) or try the interactive console at https://mt5.mrpc.pro/apiui. This skill
deliberately stays read-only.

Endpoint details: `reference/endpoints.md`.

Support: Telegram https://t.me/mrpc_pro, contact form https://mrpc.pro/contact.
