# MetaRPC · مرجع واجهة البرمجة · العربية

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ar.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ar.tgz) · [SHA-256](../SHA256SUMS)

انسخ رابط موجز XML إلى Dash أو Zeal. للقراءة في المتصفح، فك ضغط أرشيف TGZ وافتح الملف التالي.

`MetaRPC_ar.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ar.xml
```

تقرأ الأداة نسخة محلية من الوثائق. لا يمكنها تسجيل الدخول أو تنفيذ الصفقات. لا تُدخل أي مفتاح أو كلمة مرور.

## أمثلة

```http
GET /AccountSummary
```

| API | المصادقة |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

تجمع علامة + الحقول المطلوبة معًا وتفصل العلامة | بين البدائل. يعني الرمز ∅ أن آلية المصادقة غير محددة. استخدم ترويسات الطلب متى أمكن وراجع تعريف OpenAPI قبل الإرسال.

راجع المواصفات الكاملة للتحقق من المدخلات المشروطة والأذونات.

**cTrader · TradeLocker** — للحسابات التجريبية فقط

[← MetaRPC · 16](../README.md) · [فتح على الويب ↗](https://mrpc.pro/api?lang=ar&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_ar#sdk-directory)
