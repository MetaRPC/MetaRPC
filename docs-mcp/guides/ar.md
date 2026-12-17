# البحث في واجهات MT4 وMT5 دون اتصال بالإنترنت

[MetaRPC · MCP](../README.md) · [افتح دليل MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_ar) · [احسب حجم الصفقة المنسوخة](https://mrpc.pro/tools/copier-sizing?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_ar)

تقرأ الأداة نسخة محلية من الوثائق. لا يمكنها تسجيل الدخول أو تنفيذ الصفقات. لا تُدخل أي مفتاح أو كلمة مرور.

## خادم MCP لوثائق MetaTrader في VS Code

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> قارن بين طريقتي جلب الأسعار في MT4 وMT5. ما ترويسات كل منهما؟ اعرض المسارين دون إرسال أي طلب.

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**دليل فيديو لوحدة تحكم MT5**](https://mrpc.pro/tutorials/console/workflow?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_ar) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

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

## مراجعة الطلب في محرر الأكواد

[**التثبيت** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

راجع ملفات الإضافة قبل تثبيتها واحذف البيانات الخاصة من الطلب. قد يعالج المساعد النص على خادم بعيد.

> أستخدم `GET /AccountSummary` في MT5 مع ترويسة `ApiKey` فقط. ما الذي ينقص الطلب؟ قارنه مع `GET /CopiersByApiKey` في Trade Copier واعرض المثالين بلغة `C#` دون إرسال أي طلب.

يتطلب MT5 أيضًا ترويسة `id` لتحديد المنصة. تكفي ترويسة `ApiKey` لعرض قائمة النُسّاخ. لن تؤدي كتابة الأحرف بحالة مختلفة إلى إضافة الترويسة الناقصة.

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_ar#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_ar#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### اختبار قراءة الأسعار في Gemini CLI

[التثبيت والمراجعة](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

استخدم أسماء المنتجات فقط. قد يعالج Gemini طلبك على خادم بعيد. لا تُدخل مفاتيح الوصول أو كلمات المرور.

```text
/metarpc:quotes MT4 MT5 العربية
/metarpc:headers MT5 Trade Copier العربية
/metarpc:sdk ct rust العربية
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

فارق السعر الأول يساوي 0.0002. لا يتوفر سعر الطلب (ask) في المثال الثاني، لذا اترك الفارق غير محدد ولا تضع صفراً مكانه.

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_ar#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_ar) · [Cloud EA](https://mrpc.pro/start/ea?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_ar)
