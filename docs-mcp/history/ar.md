# MT4 · MT5 · Trade Copier — ما المعرّف المطلوب لعرض السجل؟

[Claude Code · MCP](README.md) · [SDK](../guides/ar.md) · [Python](../test_history.py)

تقرأ الأداة نسخة محلية من الوثائق. لا يمكنها تسجيل الدخول أو تنفيذ الصفقات. لا تُدخل أي مفتاح أو كلمة مرور.

> استخدم lookup_method فقط لمقارنة الصفوف الأربعة أدناه وحدد موضع كل معرّف. لا ترسل أي طلب HTTP.

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

في MT4 وMT5 يوضع معرّف المنصة في ترويسة الطلب. عند الانتقال من سجل صفقات الناسخ إلى سجله العام يتغير اسم معامل الاستعلام من `copierId` إلى `id`. لا تُدخل بيانات تسجيل الدخول في السؤال.

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_ar) · [MT5](https://mrpc.pro/tutorials/console/history?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_ar) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_ar)
