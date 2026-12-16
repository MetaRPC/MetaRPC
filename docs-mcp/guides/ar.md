# البحث في واجهات MT4 وMT5 دون اتصال بالإنترنت

[MetaRPC · MCP](../README.md) · [افتح دليل MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_ar) · [احسب حجم الصفقة المنسوخة](https://mrpc.pro/tools/copier-sizing?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_ar)

تقرأ الأداة نسخة محلية من الوثائق. لا يمكنها تسجيل الدخول أو تنفيذ الصفقات. لا تُدخل أي مفتاح أو كلمة مرور.

## AccountSummary · MT4 / MT5

> قارن بين ترويسات طلب AccountSummary في MT4 وMT5. أي حقل يحدد المنصة المتصلة؟

```sh
python lookup.py --method AccountSummary --lang ar
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> اعثر على مثال بلغة Go لمنصة MT4 ودليل Rust لبرنامج Trade Copier.

```sh
python lookup.py --product mt4 --sdk go --lang ar
python lookup.py --product copy --sdk rust --lang ar
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=ar&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_ar#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_ar#copier) · [Postman / Bruno](../../api-clients/guides/ar.md)

## استخدم مساعد البرمجة من دون خادم MCP

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · راجع محتويات المجلد وانسخه إلى دليل المهارات في مساعد البرمجة. جرّب هذا السؤال.

> قارن بين `GET /AccountSummary` في MT5 وTrade Copier. أيهما يتطلب معرّف المنصة؟ اعرض مثال MT5 بلغة Java.

[اطّلع على مثال MT5 بلغة Java](https://mrpc.pro/sdks/java?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_ar#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)
