# MT4 · MT5 · Trade Copier — 查询历史记录时该用哪个 ID？

[Claude Code · MCP](README.md) · [SDK](../guides/zh.md) · [Python](../test_history.py)

此工具仅读取本地文档，无法登录账户或下单。请勿输入密钥或密码。

> 只用 lookup_method 对比下面四行，说明每个 ID 应放在哪里。不要发送 HTTP 请求。

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

在 MT4 和 MT5 中，终端 ID 放在请求头中。查询跟单系统时，从交易日志切换到常规日志，查询参数要从 `copierId` 改为 `id`。请勿在提示词中输入凭据。

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_zh) · [MT5](https://mrpc.pro/tutorials/console/history?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_zh) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_zh)
