# MT4 · MT5 · Trade Copier — ID mana yang diperlukan untuk melihat riwayat?

[Claude Code · MCP](README.md) · [SDK](../guides/id.md) · [Python](../test_history.py)

Alat ini membaca salinan dokumentasi lokal. Alat ini tidak dapat masuk ke akun atau mengirim order. Jangan masukkan kunci atau kata sandi.

> Gunakan hanya lookup_method untuk membandingkan empat baris berikut dan tunjukkan letak setiap ID. Jangan kirim permintaan HTTP.

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

Pada MT4 dan MT5, ID terminal berada di header. Saat beralih dari log transaksi ke log umum penyalin, parameter kueri berubah dari `copierId` menjadi `id`. Jangan masukkan kredensial dalam pertanyaan.

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=id&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_id) · [MT5](https://mrpc.pro/tutorials/console/history?lang=id&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_id) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=id&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_id)
