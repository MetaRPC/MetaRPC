# Check an MT5 dashboard in Node-RED

[↓ metarpc-en.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-en.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

Import the JSON file into a fresh local workspace. Review the flow, deploy it, open Debug and click each Inject button once. The sample data stays local. Never paste passwords or real replies.

MT5 has no pending orders and two positions. A missing list goes to the second output. A paused copier can still have pending-order copying enabled. The last example has an incomplete terminal list.

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | Summary | `orderRecords: 2` |
| MT5 | Summary | `pendingOrders: 0, positions: 2` |
| MT5 · Missing list | Check input | `incomplete_snapshot` |
| Trade Copier | Summary | `paused: true, copyPendingOrders: true` |
| cTrader | Summary | `"0.00" USD` |
| TradeLocker | Summary | `"1234.5600" EUR` |
| Cloud EA | Check input | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=en&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_en#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=en&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_en#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=en&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_en) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=en&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_en) · [Cloud EA](https://mrpc.pro/start/ea?lang=en&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_en)

[MT4 → MT5](../../migration/mt4-mt5-en.ipynb) · [REST API](../../api-clients/guides/en.md)
