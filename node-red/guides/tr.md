# Node-RED ile MT5 panelini kontrol edin

[↓ metarpc-tr.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-tr.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

JSON dosyasını boş bir yerel çalışma alanına aktarın. Akışı inceleyin, Deploy düğmesine basın, Debug panelini açın ve her Inject düğmesine bir kez basın. Örnek veriler cihazınızda kalır. Parola veya gerçek yanıt yapıştırmayın.

MT5 örneğinde bekleyen emir yoktur ve iki açık pozisyon vardır. Bir liste eksikse ileti ikinci çıkışa gider. Kopyalama duraklatıldığında bekleyen emirleri kopyalama ayarı açık kalabilir. Son terminal listesi eksiktir.

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | Özet | `orderRecords: 2` |
| MT5 | Özet | `pendingOrders: 0, positions: 2` |
| MT5 · Liste yok | Kontrol et | `incomplete_snapshot` |
| Trade Copier | Özet | `paused: true, copyPendingOrders: true` |
| cTrader | Özet | `"0.00" USD` |
| TradeLocker | Özet | `"1234.5600" EUR` |
| Cloud EA | Kontrol et | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=tr&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_tr#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=tr&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_tr#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=tr&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_tr) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=tr&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_tr) · [Cloud EA](https://mrpc.pro/start/ea?lang=tr&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_tr)

[MT4 → MT5](../../migration/mt4-mt5-tr.ipynb) · [REST API](../../api-clients/guides/tr.md)
