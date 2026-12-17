# कनेक्ट करने से पहले छह API जाँचें

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

हर GET अनुरोध एक सार्वजनिक OpenAPI दस्तावेज़ डाउनलोड करता है। कुंजी या ब्रोकर लॉगिन की ज़रूरत नहीं है। इन जाँचों से कोई सशुल्क कनेक्शन नहीं खुलता और कोई ऑर्डर नहीं भेजा जाता।

1. Postman में JSON फ़ाइल आयात करें, Bruno में `bruno` फ़ोल्डर खोलें या अपने IDE में .http फ़ाइल खोलें। सभी छह अनुरोध भेजें।
2. `paths` ऑब्जेक्ट में तालिका का पथ ढूँढें और `get` ऑपरेशन की जाँच करें। HTTP 200 केवल दस्तावेज़ तक पहुँच की पुष्टि करता है। लागत का अनुमान लगाने के लिए cTrader / TradeLocker चुनें और अगर आप सिर्फ़ API इस्तेमाल करते हैं तो कॉपियर की संख्या शून्य रखें।

### Postman · Newman · इस अनुरोध में कौन से हेडर लगते हैं?

[छह API परिभाषाओं की जाँच करें · Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-hi.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-hi.postman_collection.json
```

### Hoppscotch · इस अनुरोध में कौन से हेडर लगते हैं?

JSON फ़ाइल सहेजें और नीचे दी गई कमांड चलाएँ। 34 जाँचों में छह सार्वजनिक API परिभाषाएँ पढ़ी जाती हैं। MT4 और MT5 में `GET /AccountSummary` के लिए `APIKey` और `id` साथ दिए जाते हैं। Trade Copier में `GET /CopiersByApiKey` के लिए केवल `ApiKey` हेडर का विकल्प भी है। इस परीक्षण में लॉगिन और कुंजी के फ़ील्ड खाली रखें।

[metarpc-headers-hi.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-hi.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-hi.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/hi.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/hi.json)

YAML कलेक्शन डाउनलोड करके Insomnia में इम्पोर्ट करें। Public चुनें और सभी छह अनुरोध चलाएँ। 22 जाँचें सार्वजनिक API परिभाषाओं को पढ़ती हैं। OpenAPI लिंक से केवल अनुरोध इम्पोर्ट होते हैं, टेस्ट नहीं।

**Insomnia में खोलें**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/hi.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/hi.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/hi.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/hi.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/hi.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/hi.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

ताज़ा भाव कहाँ मिलेगा? MT4 में `GET /Quote` और MT5 में `GET /SymbolInfoTick` खोजें। दोनों में लाइव टिक के लिए `GET /OnSymbolTick` है। यह उदाहरण केवल API की परिभाषाएँ पढ़ता है।

```sh
dotnet run --file Compare.cs -- "*" hi
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [अपनी प्रोग्रामिंग भाषा और API चुनें](https://mrpc.pro/api?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_hi#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [अपनी प्रोग्रामिंग भाषा और API चुनें](https://mrpc.pro/api?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_hi#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [ट्रेड कॉपियर लॉट कैलकुलेटर](https://mrpc.pro/tools/copier-sizing?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_hi) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [होस्टेड टर्मिनल लागत कैलकुलेटर](https://mrpc.pro/tools/terminal-cost?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_hi) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [होस्टेड टर्मिनल लागत कैलकुलेटर](https://mrpc.pro/tools/terminal-cost?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_hi) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_hi) |

## केवल पढ़ने के उदाहरण

[C#](https://mrpc.pro/sdks/csharp?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_hi) · [C++](https://mrpc.pro/sdks/cpp?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_hi) · [Go](https://mrpc.pro/sdks/go?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_hi) · [Java](https://mrpc.pro/sdks/java?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_hi) · [Node.js](https://mrpc.pro/sdks/node?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_hi) · [Python](https://mrpc.pro/sdks/python?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_hi) · [Ruby](https://mrpc.pro/sdks/ruby?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_hi) · [Rust](https://mrpc.pro/sdks/rust?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_hi) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_hi#copier)

[ब्रोकर सिंबल मैपिंग जाँच टूल](https://mrpc.pro/tools/symbol-mapping?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_hi) · [ब्रोकर सर्वरों का पिंग](https://mrpc.pro/broker-ping?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_hi)
