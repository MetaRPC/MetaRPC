# mrpc.pro REST endpoints used by `scripts/mrpc_mt.py`

Hosts:
- MT5: `https://mt5.mrpc.pro`
- MT4: `https://mt4.mrpc.pro`

Conventions on both platforms:
- Every call is a `GET` with parameters in the query string.
- The `APIKey` header goes on every call. The `id` header (the terminal id returned by ConnectEx) goes on every call after ConnectEx.
- Success replies `{"data": {...}}`. Failure replies `{"error": {"errorCode", "errorMessage", ...}}`, usually with HTTP 200.
- JSON field names are lowerCamelCase.
- Enums are written as their names.
- Timestamps are RFC 3339 strings. The main field is broker server time (written with a `Z`, but it is the broker's wall clock). Its `...Utc` sibling is real UTC.
- Limit: 300 calls per terminal per minute (`TERMINAL_RATE_LIMIT_EXCEEDED`). ConnectEx and Disconnect are not counted.

The script calls only the endpoints below. It contains no trading endpoint (OrderSend, OrderModify, OrderClose, OrderCloseDelete, OrderCloseBy).

## ConnectEx: `GET /ConnectEx` (every command)

| Param | Value sent |
|---|---|
| `user` | `MT_LOGIN` |
| `password` | `MT_PASSWORD` (over HTTPS; REST accepts it only in the query string) |
| `mtClusterName` | `MT_SERVER` |
| `timeoutSeconds` | `120` |

- Not sent: `name`, `expiration`, `expertsToAdd` and the `id` header. Without an `id`, the API returns the terminal that is already running for the same API key + login + server (same password required), so no new terminal starts.
- Reply: `data.terminalInstanceGuid` (kept in memory, never printed) and `data.terminalType` (`MT4` / `MT5`).
- A cold start waits up to 120 s. The script's HTTP timeout is 150 s.

## AccountSummary: `GET /AccountSummary` (`status`, `account`)

No params.

Common fields:
- `accountLogin`, `accountUserName`, `accountCompanyName`, `accountCurrency`
- `accountBalance`, `accountEquity`, `accountCredit`
- `accountMargin`, `accountMarginFree`, `accountMarginLevel` (%), `accountMarginMode`, `accountLeverage`
- `accountTradeMode` (demo / contest / real)
- `accountTradeAllowed`, `accountTradeExpert`
- `serverTime`, `serverTimeUtc`, `serverUtcOffsetSeconds`

MT4 vs MT5:

| | MT4 | MT5 |
|---|---|---|
| Investor flag | `isInvestor` (true = investor login; `accountTradeAllowed` is its negation) | no such field: `accountTradeAllowed=false` means an investor login or trading disabled by the broker |
| Connected to broker | `accountLeverage > 0` and `accountLogin > 0` | `terminalConnected` (optional; falls back to `accountLeverage > 0`) |
| Trade mode enum | `ACCOUNT_TRADE_MODE_*` | `MRPC_ACCOUNT_TRADE_MODE_*` |
| Server time shift | `utcServerTimeShiftMinutes` | `utcTimezoneServerTimeShiftMinutes` |

There is no profit field. The script computes `floating_profit = equity - balance`. All values are 0/false until the account is connected. The script then reports `read_only: null`.

## Open positions and orders: `GET /OpenedOrders` (`positions`)

| | MT4 | MT5 |
|---|---|---|
| Sort param | `sortType=SORT_BY_OPEN_TIME_ASC` | `inputSortMode=BMT5_OPENED_ORDER_SORT_BY_OPEN_TIME_ASC` |
| Positions | `data.orderInfos[]` with `orderType` `OO_OP_BUY`/`OO_OP_SELL` | `data.positionInfos[]` |
| Pending orders | same list, `orderType` `OO_OP_BUYLIMIT`/`SELLLIMIT`/`BUYSTOP`/`SELLSTOP` | `data.openedOrders[]` |
| Volume | `lots` | `volume` (positions), `volumeCurrent` (orders) |
| Prices | `openPrice`, `stopLoss`, `takeProfit` | `priceOpen`, `priceCurrent`, `stopLoss`, `takeProfit`, `stopLimit` |
| Money | `profit`, `swap`, `commision` (sic) | `profit`, `swap`, `positionCommission` |
| Other | `ticket`, `symbol`, `magicNumber`, `comment`, `openTime(+Utc)`, `expirationTime(+Utc)` | `ticket`, `symbol`, `type`, `magicNumber`, `comment`, `openTime(+Utc)`, `timeSetup(+Utc)`, `timeExpiration` |

## Closed history (`history`)

### MT5: `GET /PositionsHistory`
- Params:
  - `sortType=AH_POSITION_OPEN_TIME_ASC`
  - `positionOpenTimeFrom` / `positionOpenTimeTo` (broker time), or the `...Utc` variants with `--utc`
  - `pageSize` (1..5000) and `pageToken` (cursor paging; never mixed with `pageNumber`/`itemsPerPage`)
- The range filters by position OPEN time.
- Reply:
  - `data.historyPositions[]`: `positionTicket`, `orderType` (`AH_ORDER_TYPE_*`), `symbol`, `volume`, `openTime(+Utc)`, `closeTime(+Utc)`, `openPrice`, `closePrice`, `stopLoss`, `takeProfit`, `profit`, `swap`, `commission`, `fee`, `magic`, `comment`
  - `data.totalCount`
  - `data.nextPageToken` (empty = last page)
- Deposits and withdrawals are not positions. `stats` reports their totals.

### MT4: `GET /OrdersHistory`
- Params:
  - `inputSortMode=HISTORY_SORT_BY_OPEN_TIME_ASC`
  - `inputFrom` / `inputTo` (broker time), or `inputFromUtc` / `inputToUtc`
  - `pageSize`, `pageToken`
- The range filters by order OPEN time.
- Reply:
  - `data.ordersInfo[]`: the OpenedOrders fields plus `closeTime(+Utc)` and `closePrice`
  - `data.totalCount`, `data.nextPageToken`
- `orderType` `OO_OP_BALANCE` rows are deposits/withdrawals (amount in `profit`). `OO_OP_CREDIT` rows are credit. The script lists them under `cash_flows`.
- The script prints `totalCount` as `rows_in_range`; on MT4 it includes balance/credit rows and cancelled orders.
## Quote (`quote`)

| | MT4 `GET /Quote?symbol=` | MT5 `GET /SymbolInfoTick?symbol=` |
|---|---|---|
| Prices | `bid`, `ask`, `high`, `low` (day) | `bid`, `ask`, `last`, `volume`, `volumeReal`, `flags` |
| Time | `dateTime`, `dateTimeUtc` (RFC 3339) | `time`, `timeUtc` (Unix seconds), `timeMsc`, `timeMscUtc` |

An unknown symbol in `quote` or `bars` answers `MQL5_SIDE_ERROR` (ErrMarketUnknownSymbol 4301, MT5) or `MQL4_EXECUTION_FAILED` (SymbolSelect, MT4). The script reports it as `SYMBOL_NOT_FOUND`.

## Bars: `GET /QuoteHistory/Bars` (`bars`)

- Params:
  - `symbol`
  - `timeframe`
  - `fromTimeUtc` (Unix seconds; the script computes it from `--count`)
  - `toTime` not sent (= now)
  - `pageSize=5000`, `pageToken`
- There is no `count` param. The script requests a large enough window and keeps the last N bars.
- Timeframe enum names differ by platform:
  - MT5: `QH_PERIOD_` + `M1 M2 M3 M4 M5 M6 M10 M12 M15 M20 M30 H1 H2 H3 H4 H6 H8 H12 D1 W1 MN1`
  - MT4: `QHB_PERIOD_` + `M1 M5 M15 M30 H1 H4 D1 W1 MN1`
- Reply:
  - `data.bars[]`, oldest first: `time` (broker clock, Unix seconds), `timeUtc`, `open`, `high`, `low`, `close`, `tickVolume`, `spread`, `realVolume` (0 on MT4)
  - `data.nextPageToken`, `data.serverFirstTime(+Utc)`
- The first request for a symbol can answer `QUOTE_HISTORY_NOT_READY`. The script retries up to 4 times, 3 s apart.

## Trade statistics: `GET /TradeStats` (`stats`)

Same on MT4 and MT5.
- Params: `from` (`yyyy-MM-ddTHH:mm:ss`, broker time) or `fromUtc`. When neither is sent, the server starts at 2024-01-01.
- Reply fields used:
  - `summary{openTrades, openProfit, dayProfit, weekProfit, monthProfit, totalProfit}`
  - `trades` (closed trades)
  - `profitability{wonTrades, wonTradesPercent, lostTrades}`
  - `profitFactor`, `expectancy.dollar`, `growthPercent` (time-weighted)
  - `maxBalanceDrawdownRaw` / `maxBalanceDrawdownRelative` and `maxEquityDrawdownRaw` / `maxEquityDrawdownRelative`. The relative values are a fraction 0..1; the script prints them as %.
  - `averageWin.averageUsd`, `averageLost.averageUsd`
  - `bestTrade` / `worstTrade` `{tiket (sic), date, profit}`
  - `lots`, `comissions` (sic), `sharpeRatio`, `averageTradeLength`, `deposits`, `withdrawals`
  - `markets[]{marketName, count, lots, profit, winRate}`
- Deposits and withdrawals are cash flows, never profit.
- A break-even trade (net 0) counts as won (`history` lists it as `breakeven`).
- With no closed trades the server still sends `bestTrade`/`worstTrade` with ticket 0 and zero ratios; the script leaves those out.
- The server reads five terminal lists one after another, so the script waits up to 150 s for this reply (60 s for other reads).

## Disconnect: `GET /Disconnect` (`stop --yes` only)

- No params. The script never sends `delete`.
- Reply: `data.uniqueIdentifier` (not printed) and `data.fullLifeTimeSeconds`.
- Stops the terminal with that id on every server. Every client that uses it (dashboard, copier, other scripts with the same API key) loses it.
- Open positions are not closed.
- Billing for the terminal stops.
