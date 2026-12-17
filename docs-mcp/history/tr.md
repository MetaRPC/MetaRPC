# MT4 · MT5 · Trade Copier — Geçmiş sorgusu için hangi kimlik gerekiyor?

[Claude Code · MCP](README.md) · [SDK](../guides/tr.md) · [Python](../test_history.py)

Bu araç belgelerin yerel kopyasını okur. Hesaba giriş yapamaz ve emir gönderemez. Anahtar veya parola girmeyin.

> Yalnızca lookup_method kullanarak aşağıdaki dört satırı karşılaştır ve her kimliğin nereye yazılacağını belirt. HTTP isteği gönderme.

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

MT4 ve MT5 için terminal kimliği başlıkta gönderilir. Kopyalayıcının işlem kayıtlarından genel kayıtlara geçerken sorgu parametresi `copierId` yerine `id` olur. Sorunuza giriş bilgilerinizi eklemeyin.

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_tr) · [MT5](https://mrpc.pro/tutorials/console/history?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_tr) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_tr)
