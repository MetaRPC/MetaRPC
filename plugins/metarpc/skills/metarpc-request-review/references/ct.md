# cTrader REST methods

[OpenAPI](https://mrpc.pro/openapi/ct.json) · Search by literal path, then match the verb.

A plus joins fields required together. Each **or** starts an alternative. A dash means no explicit declaration in this column. The inputs column includes required parameters and a required body, where declared.

| Operation | Authentication | Required inputs |
| --- | --- | --- |
| `GET /AccountSummary` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `GET /Authenticate` | `header APIKey` | `header APIKey` |
| `POST /Authenticate` | `header APIKey` | `header APIKey`, `body` |
| `GET /Bars` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `GET /Capabilities` | `header APIKey` | `header APIKey` |
| `GET /Connect` | `header APIKey` | `header APIKey` |
| `POST /Connect` | `header APIKey` | `header APIKey`, `body` |
| `GET /ConnectByToken` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `POST /ConnectByToken` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `GET /Disconnect` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `POST /Disconnect` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `GET /GetCommand` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `GET /History` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `GET /Journal` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `POST /OAuth/Begin` | `header APIKey` | `header APIKey`, `body` |
| `GET /OAuth/Result` | `header APIKey` | `header APIKey`, `query state` |
| `GET /OnAccount` | `query apikey` + `query id` | `query apikey`, `query id` |
| `GET /OnQuotes` | `query apikey` + `query id` | `query apikey`, `query id` |
| `GET /OnTrade` | `query apikey` + `query id` | `query apikey`, `query id` |
| `GET /OpenedOrders` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `GET /OrderCancel` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `POST /OrderCancel` | `header APIKey` + `header id` | `header APIKey`, `header id`, `body` |
| `GET /OrderModify` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `PATCH /OrderModify` | `header APIKey` + `header id` | `header APIKey`, `header id`, `body` |
| `GET /OrderSend` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `POST /OrderSend` | `header APIKey` + `header id` | `header APIKey`, `header id`, `body` |
| `GET /PositionClose` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `POST /PositionClose` | `header APIKey` + `header id` | `header APIKey`, `header id`, `body` |
| `GET /PositionModify` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `PATCH /PositionModify` | `header APIKey` + `header id` | `header APIKey`, `header id`, `body` |
| `GET /Quote` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `GET /Reconnect` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `POST /Reconnect` | `header APIKey` + `header id` | `header APIKey`, `header id`, `body` |
| `GET /ReconnectByToken` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `POST /ReconnectByToken` | `header APIKey` + `header id` | `header APIKey`, `header id`, `body` |
| `GET /RequiredMargin` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `GET /SymbolInfo` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `GET /Symbols` | `header APIKey` + `header id` | `header APIKey`, `header id` |
| `GET /oauth/callback` | — | — |
