# Periksa dasbor MT5 di Node-RED

[↓ metarpc-id.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-id.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

Impor berkas JSON ke ruang kerja lokal yang kosong. Periksa alur, klik Deploy, buka Debug, lalu klik setiap tombol Inject satu kali. Data contoh tetap di komputer Anda. Jangan tempelkan kata sandi atau respons asli.

Contoh MT5 memiliki nol order tertunda dan dua posisi. Jika daftar hilang, pesan masuk ke keluaran kedua. Saat penyalinan dijeda, pengaturan untuk menyalin order tertunda bisa tetap aktif. Daftar terminal terakhir tidak lengkap.

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | Ringkasan | `orderRecords: 2` |
| MT5 | Ringkasan | `pendingOrders: 0, positions: 2` |
| MT5 · Daftar hilang | Periksa data | `incomplete_snapshot` |
| Trade Copier | Ringkasan | `paused: true, copyPendingOrders: true` |
| cTrader | Ringkasan | `"0.00" USD` |
| TradeLocker | Ringkasan | `"1234.5600" EUR` |
| Cloud EA | Periksa data | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=id&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_id#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=id&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_id#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=id&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_id) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=id&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_id) · [Cloud EA](https://mrpc.pro/start/ea?lang=id&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_id)

[MT4 → MT5](../../migration/mt4-mt5-id.ipynb) · [REST API](../../api-clients/guides/id.md)
