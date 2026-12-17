# اختبر ست واجهات برمجية قبل الاتصال

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

ينزّل كل طلب GET مستند OpenAPI عامًا. لا تحتاج إلى مفتاح أو بيانات دخول الوسيط. لا تفتح هذه الاختبارات اتصالًا مدفوعًا ولا ترسل أوامر تداول.

1. استورد ملف JSON في Postman أو افتح مجلد `bruno` في Bruno أو ملف .http في بيئة التطوير. أرسل الطلبات الستة.
2. ابحث عن المسار الموضح في الجدول داخل الكائن `paths` وتحقق من وجود العملية get. تؤكد حالة HTTP 200 إمكانية الوصول إلى المواصفات فقط. لتقدير التكلفة اختر cTrader / TradeLocker واضبط عدد الناسخات على صفر إذا كنت تستخدم الواجهة البرمجية فقط.

### Postman · Newman · ما الترويسات التي يستخدمها هذا الطلب؟

[تحقق من ستة تعريفات لواجهات API باستخدام Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-ar.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-ar.postman_collection.json
```

### Hoppscotch · ما الترويسات التي يستخدمها هذا الطلب؟

احفظ ملف JSON وشغّل الأمر أدناه. تقرأ الاختبارات البالغ عددها 34 ستة تعريفات عامة لواجهات API. في MT4 وMT5 يستخدم `GET /AccountSummary` الترويستين `APIKey` و`id` معًا. يتيح Trade Copier استخدام ترويسة `ApiKey` وحدها مع `GET /CopiersByApiKey` كأحد الخيارات. اترك حقول بيانات الاعتماد فارغة أثناء الاختبار.

[metarpc-headers-ar.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-ar.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-ar.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ar.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ar.json)

نزّل مجموعة YAML واستوردها في Insomnia. اختر Public وشغّل الطلبات الستة. تفحص الاختبارات الـ 22 تعريفات واجهات API العامة. يستورد رابط OpenAPI الطلبات فقط من دون الاختبارات.

**افتح في Insomnia**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ar.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ar.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ar.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ar.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ar.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ar.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

أين تجد أحدث سعر؟ ابحث عن `GET /Quote` في MT4 وعن `GET /SymbolInfoTick` في MT5. توثّق المنصتان `GET /OnSymbolTick` لتلقّي تدفّق الأسعار. يقرأ المثال تعريفات الواجهات فقط.

```sh
dotnet run --file Compare.cs -- "*" ar
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [اختر لغة البرمجة وواجهة API](https://mrpc.pro/api?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_ar#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [اختر لغة البرمجة وواجهة API](https://mrpc.pro/api?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_ar#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [حاسبة حجم اللوت لناسخ الصفقات](https://mrpc.pro/tools/copier-sizing?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_ar) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [حاسبة تكلفة الطرفيات المستضافة](https://mrpc.pro/tools/terminal-cost?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_ar) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [حاسبة تكلفة الطرفيات المستضافة](https://mrpc.pro/tools/terminal-cost?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_ar) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_ar) |

## أمثلة للقراءة فقط

[C#](https://mrpc.pro/sdks/csharp?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_ar) · [C++](https://mrpc.pro/sdks/cpp?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_ar) · [Go](https://mrpc.pro/sdks/go?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_ar) · [Java](https://mrpc.pro/sdks/java?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_ar) · [Node.js](https://mrpc.pro/sdks/node?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_ar) · [Python](https://mrpc.pro/sdks/python?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_ar) · [Ruby](https://mrpc.pro/sdks/ruby?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_ar) · [Rust](https://mrpc.pro/sdks/rust?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_ar) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_ar#copier)

[أداة فحص ربط رموز الوسطاء](https://mrpc.pro/tools/symbol-mapping?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_ar) · [البينغ إلى خوادم الوسطاء](https://mrpc.pro/broker-ping?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_ar)
