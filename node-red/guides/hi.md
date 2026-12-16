# Node-RED में MT5 डैशबोर्ड जाँचें

[↓ metarpc-hi.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-hi.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

JSON फ़ाइल को खाली स्थानीय कार्यक्षेत्र में इंपोर्ट करें। फ़्लो जाँचकर Deploy दबाएँ। Debug खोलें और हर Inject बटन एक बार दबाएँ। उदाहरण का डेटा आपके कंप्यूटर पर रहता है। पासवर्ड या असली जवाब पेस्ट न करें।

MT5 के उदाहरण में कोई लंबित ऑर्डर नहीं है और दो पोज़िशन खुली हैं। सूची न मिले तो संदेश दूसरे आउटपुट पर जाता है। कॉपियर रुकने पर भी लंबित ऑर्डर की कॉपी का विकल्प चालू रह सकता है। अंतिम टर्मिनल सूची अधूरी है।

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | सारांश | `orderRecords: 2` |
| MT5 | सारांश | `pendingOrders: 0, positions: 2` |
| MT5 · सूची गायब | डेटा जाँचें | `incomplete_snapshot` |
| Trade Copier | सारांश | `paused: true, copyPendingOrders: true` |
| cTrader | सारांश | `"0.00" USD` |
| TradeLocker | सारांश | `"1234.5600" EUR` |
| Cloud EA | डेटा जाँचें | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=hi&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_hi#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=hi&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_hi#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=hi&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_hi) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=hi&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_hi) · [Cloud EA](https://mrpc.pro/start/ea?lang=hi&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_hi)

[MT4 → MT5](../../migration/mt4-mt5-hi.ipynb) · [REST API](../../api-clients/guides/hi.md)
