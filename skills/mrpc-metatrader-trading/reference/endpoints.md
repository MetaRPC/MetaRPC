# mrpc.pro REST endpoints used by `scripts/mrpc_mt.py` (trading skill)

Hosts:
- MT5: `https://mt5.mrpc.pro`
- MT4: `https://mt4.mrpc.pro`

Conventions on both platforms:
- Every call is a `GET` with parameters in the query string. Parameter names must be exact
  (lowerCamelCase as below): the REST layer silently ignores a name it does not know.
- The `APIKey` header goes on every call. The `id` header (the terminal id returned by ConnectEx) goes on every call after ConnectEx.
- Success replies `{"data": {...}}`. Failure replies `{"error": {"errorCode", "errorMessage", ...}}`, usually with HTTP 200.
  Trade errors add `mqlErrorCode` / `mqlErrorIntCode` (MT4 `GetLastError`) or `mqlErrorTradeCode` / `mqlErrorTradeIntCode` (MT5 retcode).
- Enums are sent and received as their names (numbers are accepted too).
- Timestamps are RFC 3339 strings. The main field is broker server time (written with a `Z`, but it is the broker's wall clock). Its `...Utc` sibling is real UTC.
- Limit: 300 calls per terminal per minute (`TERMINAL_RATE_LIMIT_EXCEEDED`). ConnectEx, Disconnect and trading calls are not counted.
  At most 5 orders (`TOO_MANY_ORDERS_IN_QUEUE`) and 20 requests (`TERMINAL_BUSY`) may wait per account; a refused request is not queued.

## Calls per command

| Command | Calls |
|---|---|
| `order`, `modify`, `close`, `cancel` | `ConnectEx` + the trading call (2 calls) |
| MT5 `close TICKET --volume V` | `ConnectEx` + `AccountSummary` (margin mode: partial close needs a hedging account) + `OrderClose` (3 calls) |
| any trading command with `--preview` | none (offline) |
| read commands | `ConnectEx` + their reads (below) |

Extra reads happen only after an unusual reply: the lookup after a lost or unclear result
(below), the history check of a cancel that was not a plain deletion, and one `AccountSummary`
after a refusal that an investor login can also cause.

## Read endpoints

The read commands use exactly the endpoints of the read-only skill (`mrpc-metatrader-readonly/reference/endpoints.md`):

| Command | MT5 | MT4 |
|---|---|---|
| every command | `ConnectEx` (`user`, `password`, `mtClusterName`, `timeoutSeconds=120`; no `id`, so the running terminal is reused) | same |
| `status`, `account` | `AccountSummary` | `AccountSummary` |
| `positions`, lookups | `OpenedOrders?inputSortMode=BMT5_OPENED_ORDER_SORT_BY_OPEN_TIME_ASC` | `OpenedOrders?sortType=SORT_BY_OPEN_TIME_ASC` |
| `history` | `PositionsHistory` (one row per position; partial closes are merged into it: `volume` = opened volume, `net` = total) | `OrdersHistory` (one row per closed order; a partial close shows as two rows) |
| `quote` | `SymbolInfoTick?symbol=` | `Quote?symbol=` |
| `bars` | `QuoteHistory/Bars` | `QuoteHistory/Bars` |
| `stats` | `TradeStats` (`trades` counts closing deals, so it can exceed the `history` row count) | `TradeStats` |
| `stop --yes` | `Disconnect` | `Disconnect` |

`AccountSummary` fields used by `status` / `account`:
- `accountTradeMode`: MT5 `MRPC_ACCOUNT_TRADE_MODE_DEMO|CONTEST|REAL`, MT4 `ACCOUNT_TRADE_MODE_DEMO|CONTEST|REAL`.
- Read-only login: MT4 `isInvestor=true` or `accountTradeAllowed=false`; MT5 `accountTradeAllowed=false` (investor password, or trading disabled by the broker). MT5 without `accountTradeAllowed`, and MT4 with neither field, are reported as read-only.
- Connected: MT5 `terminalConnected`; MT4 `accountLeverage > 0` and `accountLogin > 0`.
- `accountMarginMode` (MT5 `MRPC_ACCOUNT_MARGIN_MODE_RETAIL_HEDGING` is needed for a partial close).
- `ACCOUNT_TRADE_MODE_UNREADABLE`: the terminal read a trade mode outside demo/contest/real; run the command again.

## Trading endpoints (exactly one call per run)

The HTTP timeout for these calls is 130 s (the terminal answers within 90 s on MT5, 30 s on MT4;
the Terminal Manager's deadline is 120 s). The script sends the user's values as given; the
broker validates volume, prices and stops.

### `order`
| | MT5 `GET /OrderSend` | MT4 `GET /OrderSend` |
|---|---|---|
| Symbol | `symbol` | `symbol` (at most 12 characters) |
| Type | `operation`: `TMT5_ORDER_TYPE_BUY`, `_SELL`, `_BUY_LIMIT`, `_SELL_LIMIT`, `_BUY_STOP`, `_SELL_STOP`, `_BUY_STOP_LIMIT`, `_SELL_STOP_LIMIT` | `operationType`: `OC_OP_BUY`, `OC_OP_SELL`, `OC_OP_BUYLIMIT`, `OC_OP_SELLLIMIT`, `OC_OP_BUYSTOP`, `OC_OP_SELLSTOP` |
| Volume | `volume` (lots) | `volume` (lots) |
| Price | `price` (pending only; market orders take the current ask/bid) | `price` (pending only) |
| Stop limit | `stopLimitPrice` (stop_limit only) | - |
| SL / TP | `stopLoss`, `takeProfit` (sent only when given) | `stoploss`, `takeprofit` |
| Deviation | `slippage` (points, when given) | `slippage` (points, when given) |
| Comment | `comment`: the user's comment (or `mrpc`) + ` ai` + 6 hex characters tied to the expert id | `comment` (same) |
| Expert id | `expertId`: random per run, 1000000000..1999999999 | `magicNumber` (same) |

Not used: `OrderSendWithoutChecks`, `CLOSE_BY`, `OrderCloseBy`, expiration fields, `quotesWaitMs` (default 5000).

Reply:
- MT5 `data`: `returnedCode` (retcode), `returnedStringCode`, `deal`, `order` (the ORDER ticket), `price`, `volume`, `bid`, `ask`, `comment`, `returnedCodeDescription`.
  - `10009` DONE, `10010` DONE_PARTIAL (`volume` = filled part): executed. `10008` PLACED: executed for a pending order; for a market order the result is checked by lookup.
  - The position ticket equals `order` on hedging accounts. On netting / exchange accounts the order joins the symbol's one position, which keeps its earlier ticket (see `OpenedOrders`).
  - `10012` TIMEOUT, `10031` CONNECTION, `10011` ERROR, `10023` ORDER_CHANGED, `0`: unknown, checked by lookup. Exception: `10031` with the terminal's "<function> not sent:" text (it refused the trade up front because it has no broker connection) is `NO_CONNECTION`, nothing sent.
  - The retcodes the script maps to a named rejection (`10004`, `10006`, `10007`, `10013`-`10022`, `10024`-`10030`, `10032`-`10036`, `10038`-`10046`): rejected. Any other retcode: unknown, checked by lookup.
  - The broker's retcode can also come as `error.errorCode = MQL5_SIDE_TRADE_ERROR` with `error.mqlErrorTradeIntCode`; it is read the same way, except that `10009` / `10010` / `10008` there are never "rejected" (they are looked up).
  - `UNEXPECTED_COMMAND_EXECUTION_ERROR_IN_INTERNAL_GRPC_SERVICE` wraps any exception of the call, also one after the execution. It is `INVALID_REQUEST` (nothing sent) only with the texts of the terminal's checks before the send ("Symbol could not be empty", "Volume could not be 0", "Price must be defined", "QuotesWaitMs must be", "can't be selected in Market Watch", "were not accrued in", and the expiration / modify argument checks); any other text is unknown and checked by lookup.
  - `MQL5_SIDE_ERROR` from the terminal's own checks before the send: `SymbolExist` = `SYMBOL_NOT_FOUND`; `PositionSelectByTicket` / `OrderSelect` (modify / close / cancel) = `TICKET_NOT_FOUND`.
- MT4 `data`: `ticket`, `volume`, `price`, `openTime`, `openTimeUtc`. Errors: `MQL4_EXECUTION_FAILED` with `mqlErrorIntCode` (130 invalid stops, 134 not enough money, 138 requote, 140 long only, ...), or `MQL4_CUSTOM_EXECUTION_FAILED` for the script's own checks (e.g. "Incorrect stop loss").
  - Rejected: only the codes MQL4's trade functions return for a refused request (3, 4, 7, 8, 64, 65, 129-141, 145-150, 4051, 4106, 4107, 4109-4111; 4108 only for modify/close/cancel). 4106 from `SymbolSelect` before the send = `SYMBOL_NOT_FOUND`.
  - Unknown, checked by lookup: 0, 1, 2, 6 (no connection: the broker link can drop while the order is in flight, and such orders were placed), 9, 128 (trade timeout), 142/143 (queued / accepted by the dealer), the custom "Quotes ... could not be accrued" error, any other code, and for `order` every other error reported after the send (OrderSelect of the new ticket fails, e.g. 4108, or the order's fields cannot be read, reported with function `SymbolSelect`): the order may exist.
- Investor login: the broker refuses the trade (e.g. MT5 `10017` TRADE_DISABLED, MT4 `133`). For such refusals (`TRADE_DISABLED`, `NOT_ENOUGH_RIGHTS`, `AUTOTRADING_DISABLED_*`, `TRADE_REJECTED`, `REJECTED`, `INVALID_ACCOUNT`) the script reads `AccountSummary` once; a read-only login is reported as `READ_ONLY_LOGIN`. A broker message that names the investor password is reported as `READ_ONLY_LOGIN` directly.

### `modify`
| | MT5 `GET /OrderModify` | MT4 `GET /OrderModify` |
|---|---|---|
| Ticket | `ticket` | `orderTicket` |
| SL / TP | `stopLoss`, `takeProfit` (sent only when given; `0` removes) | `newStopLoss`, `newTakeProfit` (same) |
| Pending price | `price` | `newPrice` |

The terminal finds out itself whether the ticket is a position or a pending order and keeps the
values that are not sent. Reply: MT5 retcode as for OrderSend (`10025` NO_CHANGES is reported as
`no_change` with exit code 0, whether it comes in `data.returnedCode` or as
`error.mqlErrorTradeIntCode`); MT4 `data.orderWasModified` (false = nothing changed).

### `close` and `cancel`
| | MT5 `GET /OrderClose` | MT4 `GET /OrderCloseDelete` |
|---|---|---|
| Ticket | `ticket` | `orderTicket` |
| Partial volume | `volume` (only for a partial close; omitted = whole position) | `lots` (same) |

- Both terminals decide at execution time whether the ticket is a pending order or a position; the reply says which branch ran. The script reads that instead of reading the ticket first.
- MT5 closes a position (`closeMode` `MRPC_MARKET_ORDER_CLOSE` / `MRPC_MARKET_ORDER_PARTIAL_CLOSE`) or removes a pending order (`MRPC_PENDING_ORDER_REMOVE`). Success is retcode `10009` in `data`; every other position-close retcode, `10010` DONE_PARTIAL included, comes as `MQL5_SIDE_TRADE_ERROR` and is looked up. A ticket that is already closed answers `10009` "Position is already closed" / "Order is already closed" without a new request (`close`: status `already_closed`).
- MT5 partial close: the terminal's `PositionClosePartial` works on hedging accounts only; on netting it sends nothing and its answer is not reliable. So an MT5 `close --volume` reads `AccountSummary` first and refuses a netting account with `PARTIAL_CLOSE_NOT_SUPPORTED`.
- MT4 closes a market order (`mode` `OCD_MARKET_ORDER`) or deletes a pending order (`OCD_PENDING_ORDER`). On a partial close `historyOrderComment` (e.g. `to #39961409`) names the new ticket of the remaining part. A ticket that is already closed or deleted answers success again with mode `OCD_MARKET_ORDER` and an empty comment, the same as a full close done now, so an MT4 `close` reports `executed` with a note to check `history` (MT4 has no `already_closed`).
- `close` on a pending-order ticket deletes it (status `pending_order_deleted`).
- `cancel` counts as executed only with MT5 `MRPC_PENDING_ORDER_REMOVE` without "already closed", or MT4 `OCD_PENDING_ORDER`. Otherwise (the pending order had filled, or the ticket was a position, which the terminal then closes at market) the script reads `OpenedOrders` and the history of the last 30 days (by the order's ticket; MT5 `historyOrder.state`, deals by `order`; MT4 the history row's type) and reports `order_filled` (`ORDER_ALREADY_FILLED`), `already_gone` or `unknown`.

## Looking an attempt up after an unknown result

No trading call is ever repeated. After a timeout, a network error, a cut-off or malformed reply,
HTTP 5xx, an unreadable reply, `COMMAND_TIMEOUT_EXCEEDED` (MT5) / `COMMAND_TIMEOUT_EXEEDED` (MT4),
`TERMINAL_API_CALL_TIMEOUT`, any unexpected error after the send, or a retcode / error code that is
not a known rejection, the script reads:

- `order`: `OpenedOrders` (MT5 `positionInfos[].magicNumber`, `openedOrders[].magicNumber`; MT4 `orderInfos[].magicNumber`), then the recent history:
  MT5 `GET /OrderHistory?inputFrom=&inputTo=&inputSortMode=BMT5_SORT_BY_OPEN_TIME_DESC&pageSize=1000` (`historyData[].historyOrder.magicNumber`, `historyData[].historyDeal.magic`),
  MT4 `GET /OrdersHistory?inputFrom=&inputTo=&inputSortMode=HISTORY_SORT_BY_OPEN_TIME_DESC&pageSize=1000` (`ordersInfo[].magicNumber`).
  The window is now -3 / +3 days, which covers every broker time zone.
- `modify`: `OpenedOrders`, to see whether the ticket has the new SL / TP / price (within the broker's rounding).
- `close`: `OpenedOrders`. Ticket gone = executed. Full close still open = not found (with retcode `10010`: partially executed). MT5 partial close still open: the recent history is searched for a closing deal (`entryType` OUT) of that position and volume from the last 15 minutes.
- `cancel`: `OpenedOrders` (still pending = not found), then the history as above.

Result: `executed` (found; ticket given), `partially_executed` (close: the position is smaller but
still open), `not_found` (not seen yet: a timed-out request can still execute a little later) or
`unknown` (the lookup failed). The expert id is the key, not the comment, because some brokers
overwrite comments.

## Refusals before any trading call

| Code | Source |
|---|---|
| `USAGE` | script: invalid command line (side, symbol characters, volume with more than 8 decimals, missing `--price`, ...); checked before any network call |
| `VOLUME_ABOVE_LIMIT` | script: volume > `MRPC_MAX_LOT` when the user set it; checked before any network call for `order` and `close --volume` (a full close has no volume on the command line and is not capped) |
| `PARTIAL_CLOSE_NOT_SUPPORTED` | script: MT5 `close --volume` on a non-hedging account (after the `AccountSummary` read) |
| `ACCOUNT_NOT_CONNECTED` | Terminal Manager: broker connection lost; the order is not sent |
| `TOO_MANY_ORDERS_IN_QUEUE`, `TERMINAL_BUSY`, `TERMINAL_NO_TRADE_WORKER` | Terminal Manager / terminal: the order was not queued or not sent |
