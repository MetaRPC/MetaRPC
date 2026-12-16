# Node-RED দিয়ে MT5 ড্যাশবোর্ড যাচাই করুন

[↓ metarpc-bn.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-bn.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

খালি স্থানীয় ওয়ার্কস্পেসে JSON ফাইলটি ইমপোর্ট করুন। ফ্লো দেখে Deploy চাপুন, Debug খুলুন এবং প্রতিটি Inject বোতাম একবার চাপুন। নমুনা ডেটা আপনার কম্পিউটারেই থাকে। পাসওয়ার্ড বা আসল উত্তর পেস্ট করবেন না।

MT5 উদাহরণে কোনো অপেক্ষমাণ অর্ডার নেই এবং দুটি পজিশন খোলা আছে। তালিকা না থাকলে বার্তা দ্বিতীয় আউটপুটে যায়। কপিয়ার থামালেও অপেক্ষমাণ অর্ডার কপি করার সেটিং চালু থাকতে পারে। শেষ টার্মিনাল তালিকাটি অসম্পূর্ণ।

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | সারাংশ | `orderRecords: 2` |
| MT5 | সারাংশ | `pendingOrders: 0, positions: 2` |
| MT5 · তালিকা নেই | যাচাই করুন | `incomplete_snapshot` |
| Trade Copier | সারাংশ | `paused: true, copyPendingOrders: true` |
| cTrader | সারাংশ | `"0.00" USD` |
| TradeLocker | সারাংশ | `"1234.5600" EUR` |
| Cloud EA | যাচাই করুন | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=bn&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_bn#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=bn&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_bn#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=bn&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_bn) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=bn&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_bn) · [Cloud EA](https://mrpc.pro/start/ea?lang=bn&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_bn)

[MT4 → MT5](../../migration/mt4-mt5-bn.ipynb) · [REST API](../../api-clients/guides/bn.md)
