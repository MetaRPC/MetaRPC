# Trade Copier REST methods

[OpenAPI](https://mrpc.pro/openapi/copy.json) · Search by literal path, then match the verb.

A plus joins fields required together. Each **or** starts an alternative. A dash means no explicit declaration in this column. The inputs column includes required parameters and a required body, where declared.

| Operation | Authentication | Required inputs |
| --- | --- | --- |
| `GET /AccountProviders` | — | — |
| `GET /AccountSetEnabled` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query accountId` |
| `GET /AccountSummary` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | — |
| `GET /AccountWithSummary` | `query userKey` | `query accountId`, `query userKey` |
| `GET /AccountWithTradeSummary` | `query userKey` | `query accountId`, `query userKey` |
| `GET /Accounts` | `query userKey` | `query userKey` |
| `GET /AccountsWithSummary` | `query userKey` | `query userKey` |
| `GET /AccountsWithTradeSummary` | `query userKey` | `query userKey` |
| `GET /AddAccount` | `query userKey` **or** `query userKey` + `header ApiKey` | `query name`, `query password`, `query server`, `query type`, `query user`, `query userKey` |
| `GET /AddAccountByApiId` | `query userKey` **or** `query userKey` + `header ApiKey` | `query apiId`, `query type`, `query userKey` |
| `POST /AddProviderAccount` | `header ApiKey` | — |
| `GET /AddSymbolMapping` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query id`, `query masterSymbol`, `query slaveSymbol` |
| `POST /AddTradingAccount` | `header ApiKey` | — |
| `GET /ChangePassword` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query accountId`, `query newPassword`, `query type` |
| `POST /ChangePassword` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `body` |
| `GET /ChangePasswordByApiId` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query apiId`, `query newPassword`, `query type` |
| `POST /ChangePasswordByApiId` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `body` |
| `GET /ClosedOrders` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query accountId`, `query from`, `query to` |
| `GET /ClosedOrdersAll` | `query userKey` | `query from`, `query to`, `query userKey` |
| `GET /CopierPause` | `header ApiKey` **or** `query userKey` **or** `query managerKey` **or** `header X-Manager-Key` | `query id`, `query paused` |
| `GET /CopiersByApiKey` | `header ApiKey` **or** `query apiKey` | — |
| `GET /CopyReport` | `query userKey` **or** `query managerKey` | — |
| `GET /DeleteSymbolMapping` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query id`, `query masterSymbol` |
| `GET /GetAccount` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query accountId` |
| `GET /GetCopier` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query id` |
| `GET /GetUserByEmail` | `query managerKey` | `query email`, `query managerKey` |
| `GET /Logs` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query id` |
| `GET /Manager/Accounts` | `query managerKey` | — |
| `GET /Manager/CopierLogs` | `query managerKey` | — |
| `GET /Manager/CopierTradeLogs` | `query managerKey` | — |
| `GET /Manager/Copiers` | `query managerKey` | — |
| `GET /Manager/RemovedCopiers` | `query managerKey` | — |
| `GET /Manager/TogglePauseCopier` | `query managerKey` | — |
| `GET /Manager/UnPauseAll` | `query managerKey` | — |
| `GET /Manager/UserAccounts` | `query managerKey` | — |
| `GET /Manager/UserCopiers` | `query managerKey` | — |
| `GET /Manager/UserFailedAddAccounts` | `query managerKey` | — |
| `GET /Manager/UserFailedStarts` | `query managerKey` | — |
| `GET /Manager/UserRemovedCopiers` | `query managerKey` | — |
| `GET /Manager/Users` | `query managerKey` | — |
| `GET /MappedSymbols` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query id` |
| `GET /OnSlaveTradeConfirm` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query id` |
| `GET /OnTradeLog` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query id` |
| `GET /OnUpdateEquityProtector` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query id` |
| `GET /OnUpdateEquityProtectorByAccountId` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query id` |
| `GET /OpenOrders` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query accountId` |
| `GET /OpenOrdersAll` | `query userKey` | `query userKey` |
| `GET /PasswordForgot` | — | `query email`, `query frontEndResetUrl` |
| `GET /PasswordReset` | — | `query newPasswordHash`, `query resetKey` |
| `GET /ReadMe` | — | — |
| `GET /Remove` | `header ApiKey` **or** `query userKey` **or** `query managerKey` **or** `header X-Manager-Key` | `query id` |
| `GET /RemoveAccount` | `query userKey` | `query accountId`, `query userKey` |
| `GET /RemoveAccountByApiId` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query apiId`, `query userKey` |
| `GET /ServerNames` | — | — |
| `GET /SignIn` | — | `query email`, `query passwordHash` |
| `GET /SignUp` | `query managerKey` | `query email` |
| `GET /SignUpNonHashed` | `query managerKey` | `query email`, `query password` |
| `POST /Signals/Source` | `header ApiKey` | — |
| `GET /Signals/Sources` | `header ApiKey` | — |
| `DELETE /Signals/{sourceId}` | `header ApiKey` **or** `header X-Manager-Key` | `path sourceId` |
| `GET /Signals/{sourceId}` | `header ApiKey` **or** `header X-Manager-Key` | `path sourceId` |
| `PUT /Signals/{sourceId}` | `header ApiKey` **or** `header X-Manager-Key` | `path sourceId` |
| `DELETE /Signals/{sourceId}/Callback` | `header ApiKey` **or** `header X-Manager-Key` | `path sourceId` |
| `PUT /Signals/{sourceId}/Callback` | `header ApiKey` **or** `header X-Manager-Key` | `path sourceId` |
| `POST /Signals/{sourceId}/Callback/RotateSecret` | `header ApiKey` **or** `header X-Manager-Key` | `path sourceId` |
| `POST /Signals/{sourceId}/Callback/Test` | `header ApiKey` **or** `header X-Manager-Key` | `path sourceId` |
| `PUT /Signals/{sourceId}/Equity` | `header ApiKey` **or** `header X-Manager-Key` | `path sourceId` |
| `POST /Signals/{sourceId}/Open` | `header ApiKey` **or** `header X-Manager-Key` | `path sourceId` |
| `GET /Signals/{sourceId}/{signalId}` | `header ApiKey` **or** `header X-Manager-Key` | `path signalId`, `path sourceId` |
| `POST /Signals/{sourceId}/{signalId}/Close` | `header ApiKey` **or** `header X-Manager-Key` | `path signalId`, `path sourceId` |
| `POST /Signals/{sourceId}/{signalId}/Modify` | `header ApiKey` **or** `header X-Manager-Key` | `path signalId`, `path sourceId` |
| `POST /Signals/{sourceId}/{signalId}/PartialClose` | `header ApiKey` **or** `header X-Manager-Key` | `path signalId`, `path sourceId` |
| `GET /Signals/{sourceId}/{signalId}/Results` | `header ApiKey` **or** `header X-Manager-Key` | `path signalId`, `path sourceId` |
| `GET /SlaveTradeConfirm` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query id`, `query uniqueTradeId` |
| `GET /SlaveTradesAwaitingConfirmation` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query id` |
| `GET /Start` | `query userKey` **or** `query userKey` + `header ApiKey` | `query masterApiId`, `query masterName`, `query masterServer`, `query masterType`, `query masterUser`, `query riskType`, `query riskValue`, `query slaveApiId`, `query slaveName`, `query slaveServer`, `query slaveType`, `query slaveUser`, `query userKey` |
| `GET /StartByAccountId` | `query userKey` **or** `query userKey` + `header ApiKey` | `query masterAccountId`, `query riskType`, `query riskValue`, `query slaveAccountId`, `query userKey` |
| `POST /StartByTerminals` | `header ApiKey` | — |
| `POST /StartCopier` | `header ApiKey` | — |
| `GET /SymbolList` | — | `query apiId`, `query type` |
| `GET /SymbolParamsLite` | — | `query apiId`, `query type` |
| `GET /SymbolsEnable` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query accountId`, `query enableAllSymbols` |
| `GET /TestEquityProtectorCallback` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query copierId` |
| `GET /TradeLogs` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query copierId` |
| `GET /TradeLogsAll` | `query userKey` | `query userKey` |
| `GET /TradeReportByManager` | `query managerKey` | `query id` |
| `GET /TradeReportByManagerCsv` | `query managerKey` | `query id` |
| `GET /TradeReportByUser` | `query userKey` | `query userKey` |
| `GET /TradeReportByUserCsv` | `query userKey` | `query userKey` |
| `GET /TradeReportStatus` | — | — |
| `GET /TradeStatsByAccountId` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query accountId` |
| `GET /TradeStatsByApiId` | — | `query apiId`, `query type` |
| `GET /TradeStatsWithoutCharts` | — | `query apiId`, `query type` |
| `GET /UpdateAccount` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query accountId` |
| `GET /UpdateCopier` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query userKey` |
| `GET /UpdateEquityProtector` | `header ApiKey` **or** `header X-User-Key` **or** `query userKey` **or** `header X-Manager-Key` **or** `query managerKey` **or** `query apiKey` | `query accountId` |
| `GET /UserCopiers` | `query userKey` | `query userKey` |
