# সংযোগের আগে ছয়টি API যাচাই করুন

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

প্রতিটি GET অনুরোধ একটি উন্মুক্ত OpenAPI নথি ডাউনলোড করে। কোনো কী বা ব্রোকারের লগইন তথ্য প্রয়োজন নেই। এই যাচাই কোনো সশুল্ক সংযোগ খোলে না এবং অর্ডার পাঠায় না।

1. Postman-এ JSON ফাইলটি আমদানি করুন, Bruno-তে `bruno` ফোল্ডার খুলুন অথবা আপনার IDE-তে .http ফাইল খুলুন। ছয়টি অনুরোধ পাঠান।
2. `paths` অবজেক্টে সারণির পথটি খুঁজুন এবং `get` অপারেশনটি যাচাই করুন। HTTP 200 শুধু নথিতে প্রবেশের সুবিধা নিশ্চিত করে। খরচ হিসাব করতে cTrader / TradeLocker বেছে নিন এবং শুধু API ব্যবহার করলে কপিয়ারের সংখ্যা শূন্য রাখুন।

### Postman · Newman · এই অনুরোধে কোন হেডার লাগে?

[ছয়টি API সংজ্ঞা যাচাই করুন · Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-bn.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-bn.postman_collection.json
```

### Hoppscotch · এই অনুরোধে কোন হেডার লাগে?

JSON ফাইলটি সংরক্ষণ করে নিচের কমান্ড চালান। ৩৪টি পরীক্ষায় ছয়টি প্রকাশ্য API সংজ্ঞা পড়া হয়। MT4 ও MT5-এ `GET /AccountSummary`-এর জন্য `APIKey` ও `id` একসঙ্গে ব্যবহার করা হয়। Trade Copier-এ `GET /CopiersByApiKey`-এর জন্য শুধু `ApiKey` হেডার ব্যবহারের বিকল্পও আছে। এই পরীক্ষায় লগইন ও কী-এর ঘর খালি রাখুন।

[metarpc-headers-bn.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-bn.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-bn.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/bn.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/bn.json)

YAML সংগ্রহ ডাউনলোড করে Insomnia-তে আমদানি করুন। Public বেছে নিয়ে ছয়টি অনুরোধই চালান। ২২টি পরীক্ষা প্রকাশ্য API সংজ্ঞা যাচাই করে। OpenAPI লিংক থেকে শুধু অনুরোধ আমদানি হয়, পরীক্ষা নয়।

**Insomnia-তে খুলুন**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/bn.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/bn.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/bn.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/bn.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/bn.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/bn.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

সর্বশেষ দাম কোথায় পাবেন? MT4-এ `GET /Quote` আর MT5-এ `GET /SymbolInfoTick` খুঁজুন। সরাসরি টিক পেতে দুটিতেই `GET /OnSymbolTick` আছে। এই উদাহরণটি শুধু API-এর সংজ্ঞা পড়ে।

```sh
dotnet run --file Compare.cs -- "*" bn
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [আপনার প্রোগ্রামিং ভাষা ও API বেছে নিন](https://mrpc.pro/api?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_bn#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [আপনার প্রোগ্রামিং ভাষা ও API বেছে নিন](https://mrpc.pro/api?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_bn#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [ট্রেড কপিয়ার লট ক্যালকুলেটর](https://mrpc.pro/tools/copier-sizing?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_bn) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [হোস্টেড টার্মিনাল খরচ ক্যালকুলেটর](https://mrpc.pro/tools/terminal-cost?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_bn) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [হোস্টেড টার্মিনাল খরচ ক্যালকুলেটর](https://mrpc.pro/tools/terminal-cost?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_bn) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_bn) |

## শুধু পড়ার উদাহরণ

[C#](https://mrpc.pro/sdks/csharp?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_bn) · [C++](https://mrpc.pro/sdks/cpp?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_bn) · [Go](https://mrpc.pro/sdks/go?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_bn) · [Java](https://mrpc.pro/sdks/java?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_bn) · [Node.js](https://mrpc.pro/sdks/node?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_bn) · [Python](https://mrpc.pro/sdks/python?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_bn) · [Ruby](https://mrpc.pro/sdks/ruby?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_bn) · [Rust](https://mrpc.pro/sdks/rust?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_bn) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_bn#copier)

[ব্রোকার সিম্বল ম্যাপিং যাচাই টুল](https://mrpc.pro/tools/symbol-mapping?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_bn) · [ব্রোকার সার্ভারের পিং](https://mrpc.pro/broker-ping?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_bn)
