# MT4 · MT5 · Trade Copier — Какой идентификатор нужен для запроса истории?

[Claude Code · MCP](README.md) · [SDK](../guides/ru.md) · [Python](../test_history.py)

Инструмент читает локальную копию документации. Он не подключается к счетам и не совершает сделки. Никогда не вводите ключи и пароли.

> Используй только lookup_method. Сравни четыре строки и укажи, куда передать каждый идентификатор. Не отправляй HTTP-запросы.

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

В MT4 и MT5 идентификатор терминала передают в заголовке. При переходе от журнала сделок копировщика к общему журналу параметр строки запроса меняется с `copierId` на `id`. Не указывайте данные для входа в сообщении.

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_ru) · [MT5](https://mrpc.pro/tutorials/console/history?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_ru) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_ru)
