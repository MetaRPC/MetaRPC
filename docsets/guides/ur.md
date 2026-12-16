# MetaRPC · API حوالہ · اردو

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ur.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ur.tgz) · [SHA-256](../SHA256SUMS)

XML فیڈ کا لنک Dash یا Zeal میں پیسٹ کریں۔ براؤزر میں دیکھنے کے لیے TGZ فائل نکال کر یہ فائل کھولیں۔

`MetaRPC_ur.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ur.xml
```

یہ ٹول دستاویزات کی مقامی نقل پڑھتا ہے۔ یہ اکاؤنٹ میں لاگ ان یا ٹریڈ نہیں کر سکتا۔ کبھی بھی کلید یا پاس ورڈ درج نہ کریں۔

## مثالیں

```http
GET /AccountSummary
```

| API | تصدیق |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

علامت + سے جڑے دونوں فیلڈ ضروری ہیں۔ علامت | متبادل الگ کرتی ہے۔ ∅ کا مطلب ہے کہ طریقہ درج نہیں ہے۔ جہاں ممکن ہو ہیڈر استعمال کریں اور درخواست بھیجنے سے پہلے OpenAPI دیکھیں۔

مشروط معلومات اور اجازتوں کے لیے مکمل تفصیلات دیکھیں۔

**cTrader · TradeLocker** — صرف ڈیمو

[← MetaRPC · 16](../README.md) · [آن لائن کھولیں ↗](https://mrpc.pro/api?lang=ur&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_ur#sdk-directory)
