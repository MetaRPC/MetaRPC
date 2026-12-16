# Node-RED میں MT5 ڈیش بورڈ کی جانچ کریں

[↓ metarpc-ur.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-ur.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

JSON فائل خالی مقامی ورک اسپیس میں امپورٹ کریں۔ فلو دیکھ کر Deploy دبائیں، Debug کھولیں اور ہر Inject بٹن ایک بار دبائیں۔ نمونہ ڈیٹا آپ کے کمپیوٹر پر رہتا ہے۔ پاس ورڈ یا اصل جوابات پیسٹ نہ کریں۔

MT5 کی مثال میں کوئی زیر التوا آرڈر نہیں اور دو پوزیشنیں کھلی ہیں۔ فہرست غائب ہو تو پیغام دوسرے آؤٹ پٹ پر جاتا ہے۔ کاپی روکنے کے بعد بھی زیر التوا آرڈر کاپی کرنے کی سیٹنگ فعال رہ سکتی ہے۔ آخری ٹرمینل فہرست نامکمل ہے۔

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | خلاصہ | `orderRecords: 2` |
| MT5 | خلاصہ | `pendingOrders: 0, positions: 2` |
| MT5 · فہرست غائب | ڈیٹا دیکھیں | `incomplete_snapshot` |
| Trade Copier | خلاصہ | `paused: true, copyPendingOrders: true` |
| cTrader | خلاصہ | `"0.00" USD` |
| TradeLocker | خلاصہ | `"1234.5600" EUR` |
| Cloud EA | ڈیٹا دیکھیں | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=ur&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_ur#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=ur&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_ur#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=ur&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_ur) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=ur&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_ur) · [Cloud EA](https://mrpc.pro/start/ea?lang=ur&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_ur)

[MT4 → MT5](../../migration/mt4-mt5-ur.ipynb) · [REST API](../../api-clients/guides/ur.md)
