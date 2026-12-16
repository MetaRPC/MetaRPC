# MT4 REST methods

[OpenAPI](https://mrpc.pro/openapi/mt4.json) · Search by literal path, then match the verb.

A plus joins fields required together. Each **or** starts an alternative. A dash means no explicit declaration in this column. The inputs column includes required parameters and a required body, where declared.

| Operation | Authentication | Required inputs |
| --- | --- | --- |
| `GET /AccountSummary` | `header APIKey` + `header id` | `header id` |
| `GET /Accounts` | `header APIKey` | — |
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
| `GET /OnConnectState` | `header APIKey` + `header id` | `header id` |
| `GET /OnDrawdown` | `header APIKey` + `header id` | `header id` |
| `GET /OnOpenedOrdersProfit` | `header APIKey` + `header id` | `header id` |
| `GET /OnOpenedOrdersTickets` | `header APIKey` + `header id` | `header id` |
| `GET /OnSymbolTick` | `header APIKey` + `header id` | `header id` |
| `GET /OnTrade` | `header APIKey` + `header id` | `header id` |
| `GET /OpenedOrders` | `header APIKey` + `header id` | `header id` |
| `GET /OpenedOrdersTickets` | `header APIKey` + `header id` | `header id` |
| `GET /OrderCloseBy` | `header APIKey` + `header id` | `header id` |
| `GET /OrderCloseDelete` | `header APIKey` + `header id` | `header id` |
| `GET /OrderModify` | `header APIKey` + `header id` | `header id` |
| `GET /OrderSend` | `header APIKey` + `header id` | `header id` |
| `GET /OrdersHistory` | `header APIKey` + `header id` | `header id` |
| `GET /PublicAccount/Publish` | `header APIKey` + `header id` | `header id` |
| `GET /PublicAccount/Status` | `header APIKey` + `header id` | `header id` |
| `GET /PublicAccount/Unpublish` | `header APIKey` + `header id` | `header id` |
| `GET /Quote` | `header APIKey` + `header id` | `header id` |
| `GET /QuoteHistory` | `header APIKey` + `header id` | `header id` |
| `GET /QuoteHistory/Bars` | `header APIKey` + `header id` | `header id` |
| `GET /QuoteMany` | `header APIKey` + `header id` | `header id` |
| `GET /Reconnect` | `header APIKey` + `header id` | `header id` |
| `GET /Screenshot` | `header APIKey` + `header id` | `header id` |
| `GET /ServerTimezone` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolParamsMany` | `header APIKey` + `header id` | `header id` |
| `GET /SymbolSelect` | `header APIKey` + `header id` | `header id` |
| `GET /Symbols` | `header APIKey` + `header id` | `header id` |
| `GET /TickValueWithSize` | `header APIKey` + `header id` | `header id` |
| `GET /TradeStats` | `header APIKey` + `header id` | `header id` |
| `GET /TradeStatsEquityHistory` | `header APIKey` + `header id` | `header id` |
| `GET /TradeUnrealizedPL` | `header APIKey` + `header id` | `header id` |
