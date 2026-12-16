# MT4 اور MT5 کے API میتھڈ آف لائن تلاش کریں

[MetaRPC · MCP](../README.md) · [MT4 کی رہنمائی کھولیں](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_ur) · [کاپی ہونے والے لاٹ کا حجم معلوم کریں](https://mrpc.pro/tools/copier-sizing?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_ur)

یہ ٹول دستاویزات کی مقامی نقل پڑھتا ہے۔ یہ اکاؤنٹ میں لاگ ان یا ٹریڈ نہیں کر سکتا۔ کبھی بھی کلید یا پاس ورڈ درج نہ کریں۔

## AccountSummary · MT4 / MT5

> MT4 اور MT5 میں AccountSummary کی درخواست کے ہیڈرز کا موازنہ کریں۔ کون سا فیلڈ ٹرمینل کی شناخت کرتا ہے؟

```sh
python lookup.py --method AccountSummary --lang ur
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> MT4 کے لیے Go کی مثال اور Trade Copier کے لیے Rust کی رہنمائی تلاش کریں۔

```sh
python lookup.py --product mt4 --sdk go --lang ur
python lookup.py --product copy --sdk rust --lang ur
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=ur&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_ur#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_ur#copier) · [Postman / Bruno](../../api-clients/guides/ur.md)

## MCP سرور کے بغیر کوڈنگ اسسٹنٹ استعمال کریں

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · فولڈر کا مواد دیکھیں اور اسے اپنے اسسٹنٹ کی اسکلز ڈائریکٹری میں کاپی کریں۔ یہ سوال پوچھ کر دیکھیں۔

> MT5 اور Trade Copier میں `GET /AccountSummary` کا موازنہ کریں۔ کس کے لیے ٹرمینل آئی ڈی درکار ہے؟ Java میں MT5 کی مثال دکھائیں۔

[Java میں MT5 کی مثال دیکھیں](https://mrpc.pro/sdks/java?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_ur#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)
