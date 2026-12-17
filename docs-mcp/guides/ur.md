# MT4 اور MT5 کے API میتھڈ آف لائن تلاش کریں

[MetaRPC · MCP](../README.md) · [MT4 کی رہنمائی کھولیں](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_ur) · [کاپی ہونے والے لاٹ کا حجم معلوم کریں](https://mrpc.pro/tools/copier-sizing?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_ur)

یہ ٹول دستاویزات کی مقامی نقل پڑھتا ہے۔ یہ اکاؤنٹ میں لاگ ان یا ٹریڈ نہیں کر سکتا۔ کبھی بھی کلید یا پاس ورڈ درج نہ کریں۔

## VS Code میں MetaTrader کی دستاویزات کے لیے MCP سرور

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> MT4 اور MT5 میں قیمت معلوم کرنے کے طریقوں کا موازنہ کریں۔ ہر طریقے کے لیے کون سے ہیڈر درکار ہیں؟ درخواست بھیجے بغیر راستے دکھائیں۔

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**MT5 کنسول کی ویڈیو گائیڈ**](https://mrpc.pro/tutorials/console/workflow?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_ur) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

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

## ایڈیٹر میں درخواست کی جانچ کریں

[**تنصیب** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

انسٹال کرنے سے پہلے پلگ ان کی فائلیں دیکھیں۔ درخواست سے نجی معلومات ہٹا دیں۔ آپ کا معاون کسی دور دراز سرور پر متن پر کارروائی کر سکتا ہے۔

> میں نے MT5 کی `GET /AccountSummary` درخواست میں صرف `ApiKey` ہیڈر دیا ہے۔ کیا چیز رہ گئی ہے؟ اس کا موازنہ Trade Copier کی `GET /CopiersByApiKey` سے کریں اور درخواست بھیجے بغیر دونوں کی `C#` مثالیں دکھائیں۔

MT5 میں ٹرمینل کی شناخت کے لیے `id` ہیڈر بھی ضروری ہے۔ کاپیئرز کی فہرست کے لیے صرف `ApiKey` کافی ہے۔ حروف کی شکل بدلنے سے غائب ہیڈر شامل نہیں ہوتا۔

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_ur#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_ur#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### Gemini CLI میں قیمتیں پڑھنے کا طریقہ جانچیں

[تنصیب اور جانچ](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

صرف مصنوعات کے نام لکھیں۔ Gemini آپ کی درخواست کسی دور دراز سرور پر بھیج سکتا ہے۔ پاس ورڈ یا کلید درج نہ کریں۔

```text
/metarpc:quotes MT4 MT5 اردو
/metarpc:headers MT5 Trade Copier اردو
/metarpc:sdk ct rust اردو
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

پہلی قیمت کا اسپریڈ 0.0002 ہے۔ دوسری میں ask موجود نہیں۔ اسپریڈ کو نامعلوم رہنے دیں اور صفر درج نہ کریں۔

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_ur#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_ur) · [Cloud EA](https://mrpc.pro/start/ea?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_ur)
