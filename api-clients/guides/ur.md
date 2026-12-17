# کنکشن سے پہلے چھ API کی جانچ کریں

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

ہر GET درخواست ایک عوامی OpenAPI دستاویز ڈاؤن لوڈ کرتی ہے۔ کلید یا بروکر کے لاگ اِن کی ضرورت نہیں ہے۔ ان ٹیسٹوں سے کوئی بامعاوضہ کنکشن نہیں کھلتا اور کوئی آرڈر نہیں بھیجا جاتا۔

1. Postman میں JSON فائل درآمد کریں، Bruno میں `bruno` فولڈر یا اپنے IDE میں .http فائل کھولیں۔ تمام چھ درخواستیں بھیجیں۔
2. `paths` آبجیکٹ میں جدول میں دیا گیا راستہ تلاش کریں اور `get` آپریشن کی تصدیق کریں۔ HTTP 200 صرف دستاویز تک رسائی کی تصدیق کرتا ہے۔ لاگت کا تخمینہ لگانے کے لیے cTrader / TradeLocker منتخب کریں اور اگر آپ صرف API استعمال کرتے ہیں تو کاپیئرز کی تعداد صفر رکھیں۔

### Postman · Newman · اس درخواست میں کون سے ہیڈر استعمال ہوتے ہیں؟

[چھ API تعریفیں جانچیں · Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-ur.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-ur.postman_collection.json
```

### Hoppscotch · اس درخواست میں کون سے ہیڈر استعمال ہوتے ہیں؟

JSON فائل محفوظ کریں اور نیچے دی گئی کمانڈ چلائیں۔ 34 جانچوں میں چھ عوامی API تعریفیں پڑھی جاتی ہیں۔ MT4 اور MT5 میں `GET /AccountSummary` کے لیے `APIKey` اور `id` ایک ساتھ استعمال ہوتے ہیں۔ Trade Copier میں `GET /CopiersByApiKey` کے لیے صرف `ApiKey` ہیڈر استعمال کرنے کا اختیار بھی ہے۔ اس ٹیسٹ کے دوران لاگ ان اور کلید کے خانے خالی رکھیں۔

[metarpc-headers-ur.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-ur.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-ur.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ur.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ur.json)

YAML کلیکشن ڈاؤن لوڈ کر کے Insomnia میں امپورٹ کریں۔ Public منتخب کریں اور تمام چھ درخواستیں چلائیں۔ 22 ٹیسٹ عوامی API کی تعریفیں جانچتے ہیں۔ OpenAPI لنک صرف درخواستیں امپورٹ کرتا ہے، ٹیسٹ نہیں۔

**Insomnia میں کھولیں**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ur.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ur.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ur.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ur.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ur.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ur.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

تازہ ترین قیمت کہاں ملے گی؟ MT4 میں `GET /Quote` اور MT5 میں `GET /SymbolInfoTick` تلاش کریں۔ دونوں میں لائیو ٹک کے لیے `GET /OnSymbolTick` موجود ہے۔ یہ مثال صرف API کی تعریفیں پڑھتی ہے۔

```sh
dotnet run --file Compare.cs -- "*" ur
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [اپنی پروگرامنگ زبان اور API منتخب کریں](https://mrpc.pro/api?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_ur#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [اپنی پروگرامنگ زبان اور API منتخب کریں](https://mrpc.pro/api?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_ur#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [ٹریڈ کاپیئر لاٹ کیلکولیٹر](https://mrpc.pro/tools/copier-sizing?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_ur) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [ہوسٹڈ ٹرمینل لاگت کیلکولیٹر](https://mrpc.pro/tools/terminal-cost?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_ur) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [ہوسٹڈ ٹرمینل لاگت کیلکولیٹر](https://mrpc.pro/tools/terminal-cost?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_ur) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_ur) |

## صرف پڑھنے کی مثالیں

[C#](https://mrpc.pro/sdks/csharp?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_ur) · [C++](https://mrpc.pro/sdks/cpp?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_ur) · [Go](https://mrpc.pro/sdks/go?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_ur) · [Java](https://mrpc.pro/sdks/java?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_ur) · [Node.js](https://mrpc.pro/sdks/node?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_ur) · [Python](https://mrpc.pro/sdks/python?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_ur) · [Ruby](https://mrpc.pro/sdks/ruby?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_ur) · [Rust](https://mrpc.pro/sdks/rust?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_ur) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_ur#copier)

[بروکر سمبل میپنگ جانچ ٹول](https://mrpc.pro/tools/symbol-mapping?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_ur) · [بروکر سرورز کا پنگ](https://mrpc.pro/broker-ping?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_ur)
