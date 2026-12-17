# MT4 · MT5 · Trade Copier — ریکارڈ دیکھنے کے لیے کون سی آئی ڈی چاہیے؟

[Claude Code · MCP](README.md) · [SDK](../guides/ur.md) · [Python](../test_history.py)

یہ ٹول دستاویزات کی مقامی نقل پڑھتا ہے۔ یہ اکاؤنٹ میں لاگ ان یا ٹریڈ نہیں کر سکتا۔ کبھی بھی کلید یا پاس ورڈ درج نہ کریں۔

> صرف lookup_method سے نیچے دی گئی چار سطروں کا موازنہ کریں اور بتائیں کہ ہر آئی ڈی کہاں لکھنی ہے۔ کوئی HTTP درخواست نہ بھیجیں۔

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

MT4 اور MT5 میں ٹرمینل کی آئی ڈی ہیڈر میں جاتی ہے۔ کاپیئر کے تجارتی لاگ سے عمومی لاگ پر جانے پر کوئری پیرامیٹر `copierId` سے بدل کر `id` ہو جاتا ہے۔ سوال میں لاگ ان کی تفصیلات نہ لکھیں۔

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_ur) · [MT5](https://mrpc.pro/tutorials/console/history?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_ur) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_ur)
