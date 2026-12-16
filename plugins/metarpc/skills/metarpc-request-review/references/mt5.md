# MT5 REST methods

[OpenAPI](https://mrpc.pro/openapi/mt5.json) · Search by literal path, then match the verb.

A plus joins fields required together. Each **or** starts an alternative. A dash means no explicit declaration in this column. The inputs column includes required parameters and a required body, where declared.

| Operation | Authentication | Required inputs |
| --- | --- | --- |
| `GET /AccountInfoDouble` | `header APIKey` + `header id` | `header id` |
| `GET /AccountInfoInteger` | `header APIKey` + `header id` | `header id` |
| `GET /AccountInfoString` | `header APIKey` + `header id` | `header id` |
| `GET /AccountSummary` | `header APIKey` + `header id` | `header id` |
| `GET /Accounts` | `header APIKey` | — |
| `GET /AllHistoryOrders` | `header APIKey` + `header id` | `header id` |
| `GET /CheckConnect` | `header APIKey` + `header id` | `header id` |
| `GET /Connect` | `header APIKey` | — |
| `POST /Connect` | `header APIKey` | `body` |
| `GET /ConnectByToken` | `header APIKey` + `header id` | `header id` |
| `POST /ConnectByToken` | `header APIKey` + `header id` | `header id`, `body` |
| `GET /ConnectEx` | `header APIKey` | — |
| `POST /ConnectEx` | `header APIKey` | `body` |
| `GET /ConnectExProxy` | `header APIKey` | — |
| `POST /ConnectExProxy` | `header APIKey` | `body` |
| `GET /ConnectExStream` | `header APIKey` | — |
| `POST /ConnectExStream` | `header APIKey` | `body` |
| `GET /ConnectProxy` | `header APIKey` | — |
| `POST /ConnectProxy` | `header APIKey` | `body` |
| `GET /ConnectState` | `header APIKey` + `header id` | `header id` |
| `GET /ConnectStream` | `header APIKey` | — |
| `POST /ConnectStream` | `header APIKey` | `body` |
| `GET /ConnectionStatus` | `header APIKey` + `header id` | `header id` |
| `GET /DealsHistory` | `header APIKey` + `header id` | `header id` |
| `GET /DemoAccount/EnumControls` | `header APIKey` | — |
| `GET /DemoAccount/FindCompanies` | `header APIKey` | — |
| `GET /DemoAccount/Open` | `header APIKey` | — |
| `GET /DemoAccount/ServersAndAccountTypes` | `header APIKey` | — |
| `GET /Disconnect` | `header APIKey` + `header id` | `header id` |
| `GET /EquityHistory` | `header APIKey` + `header id` | `header id` |
| `GET /GetBrokerServersByBrokerName` | `header APIKey` + `header id` | `header id` |
| `GET /GetId` | `header APIKey` | — |
| `POST /GetId` | `header APIKey` | `body` |
| `GET /Logs/Experts` | `header APIKey` + `header id` | `header id` |
| `GET /Logs/Journal` | `header APIKey` + `header id` | `header id` |
| `GET /Logs/OnExperts` | `header APIKey` + `header id` | `header id` |
| `GET /Logs/OnJournal` | `header APIKey` + `header id` | `header id` |
| `GET /MarketBookAdd` | `header APIKey` + `header id` | `header id` |
| `GET /MarketBookGet` | `header APIKey` + `header id` | `header id` |
| `GET /MarketBookRelease` | `header APIKey` + `header id` | `header id` |
| `GET /OnConnectState` | `header APIKey` + `header id` | `header id` |
| `GET /OnDrawdown` | `header APIKey` + `header id` | `header id` |
| `GET /OnPositionProfit` | `header APIKey` + `header id` | `header id` |
| `GET /OnPositionsAndPendingOrdersTickets` | `header APIKey` + `header id` | `header id` |
| `GET /OnSymbolTick` | `header APIKey` + `header id` | `header id` |
| `GET /OnTrade` | `header APIKey` + `header id` | `header id` |
| `GET /OnTradeTransaction` | `header APIKey` + `header id` | `header id` |
| `GET /OpenedOrders` | `header APIKey` + `header id` | `header id` |
| `GET /OpenedOrdersTickets` | `header APIKey` + `header id` | `header id` |
| `GET /OrderCalcMargin` | `header APIKey` + `header id` | `header id` |
| `GET /OrderCalcProfit` | `header APIKey` + `header id` | `header id` |
| `GET /OrderCheck` | `header APIKey` + `header id` | `header id` |
| `GET /OrderClose` | `header APIKey` + `header id` | `header id` |
| `GET /OrderHistory` | `header APIKey` + `header id` | `header id` |
| `GET /OrderModify` | `header APIKey` + `header id` | `header id` |
| `GET /OrderSend` | `header APIKey` + `header id` | `header id` |
| `GET /OrderSendWithoutChecks` | `header APIKey` + `header id` | `header id` |
| `GET /PositionsHistory` | `header APIKey` + `header id` | `header id` |
| `GET /PositionsTotal` | `header APIKey` + `header id` | `header id` |
| `GET /PriceHistory` | `header APIKey` + `header id` | `header id` |
| `GET /PublicAccount/Publish` | `header APIKey` + `header id` | `header id` |
| `GET /PublicAccount/Status` | `header APIKey` + `header id` | `header id` |
| `GET /PublicAccount/Unpublish` | `header APIKey` + `header id` | `header id` |
| `GET /QuoteHistory/Bars` | `header APIKey` + `header id` | `header id` |
| `GET /QuoteHistory/Ticks` | `header APIKey` + `header id` | `header id` |
| `GET /Reconnect` | `header APIKey` + `header id` | `header id` |
| `GET /Screenshot` | `header APIKey` + `header id` | `header id` |
| `GET /ServerTimezone` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolExist` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolInfoDouble` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolInfoInteger` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolInfoMarginRate` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolInfoSessionQuote` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolInfoSessionTrade` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolInfoString` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolInfoTick` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolIsSynchronized` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolList` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolName` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolParamsMany` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolSelect` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolsTotal` | `header APIKey` + `header id` | `header id` |
| `GET /TickValueWithSize` | `header APIKey` + `header id` | `header id` |
| `GET /TradeStats` | `header APIKey` + `header id` | `header id` |
| `GET /TradeStatsEquityHistory` | `header APIKey` + `header id` | `header id` |
| `GET /TradeUnrealizedPL` | `header APIKey` + `header id` | `header id` |
