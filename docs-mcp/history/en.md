# MT4 · MT5 · Trade Copier — Which ID does a history request need?

[Claude Code · MCP](README.md) · [SDK](../guides/en.md) · [Python](../test_history.py)

This tool reads a local copy of the documentation. It cannot sign in or trade. Never enter a key or password.

> Use only lookup_method. Compare the four rows below and tell me where each ID goes. Do not send any HTTP requests.

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

For MT4 and MT5, send the terminal ID in a header. For the copier, the query parameter changes from `copierId` to `id` when you switch from trade logs to general logs. Leave credentials out of the prompt.

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=en&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_en) · [MT5](https://mrpc.pro/tutorials/console/history?lang=en&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_en) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=en&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_en)
