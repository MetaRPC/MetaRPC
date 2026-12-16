# فحص لوحة MT5 في Node-RED

[↓ metarpc-ar.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-ar.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

استورد ملف JSON في مساحة عمل محلية فارغة. راجع التدفق واضغط على Deploy وافتح Debug ثم اضغط على كل زر Inject مرة واحدة. تبقى البيانات التجريبية على جهازك. لا تلصق كلمات المرور أو الردود الحقيقية.

في مثال MT5 يوجد مركزان مفتوحان ولا توجد أوامر معلقة. عند غياب قائمة تنتقل الرسالة إلى المخرج الثاني. قد يظل خيار نسخ الأوامر المعلقة مفعّلاً عند إيقاف الناسخ مؤقتاً. قائمة المنصات الأخيرة غير مكتملة.

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | الملخص | `orderRecords: 2` |
| MT5 | الملخص | `pendingOrders: 0, positions: 2` |
| MT5 · قائمة مفقودة | تحقق من البيانات | `incomplete_snapshot` |
| Trade Copier | الملخص | `paused: true, copyPendingOrders: true` |
| cTrader | الملخص | `"0.00" USD` |
| TradeLocker | الملخص | `"1234.5600" EUR` |
| Cloud EA | تحقق من البيانات | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=ar&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_ar#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=ar&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_ar#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=ar&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_ar) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=ar&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_ar) · [Cloud EA](https://mrpc.pro/start/ea?lang=ar&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_ar)

[MT4 → MT5](../../migration/mt4-mt5-ar.ipynb) · [REST API](../../api-clients/guides/ar.md)
