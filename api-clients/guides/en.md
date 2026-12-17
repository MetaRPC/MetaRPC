# Check six APIs before connecting

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

Each GET downloads a public OpenAPI document. You need no key or broker login. These checks never open a paid connection or place an order.

1. Import the JSON file into Postman, open the `bruno` folder in Bruno, or open the .http file in your IDE. Send the six requests.
2. Find the listed path inside the `paths` object and check its `get` operation. HTTP 200 confirms access to the specification only. For a cost estimate, choose cTrader / TradeLocker and set the copier count to zero if you use only the API.

### Postman · Newman · Which headers does this request use?

[Check six API definitions with Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-en.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-en.postman_collection.json
```

### Hoppscotch · Which headers does this request use?

Save the JSON file and run the command below. The 34 checks read six public API definitions. For MT4 and MT5, `GET /AccountSummary` lists `APIKey` and `id` together. Trade Copier lists `ApiKey` as a standalone option for `GET /CopiersByApiKey`. Leave all credentials blank for this test.

[metarpc-headers-en.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-en.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-en.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/en.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/en.json)

Download the YAML collection, import it in Insomnia, select Public and run all six requests. The 22 checks read the public API definitions. The OpenAPI shortcut imports the requests without the tests.

**Open in Insomnia**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/en.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/en.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/en.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/en.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/en.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/en.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

Where is the latest quote? MT4 lists `GET /Quote`. For MT5, look for `GET /SymbolInfoTick`. Both list `GET /OnSymbolTick` for streams. This example reads the definitions only.

```sh
dotnet run --file Compare.cs -- "*" en
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [Choose your language and API](https://mrpc.pro/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_en#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [Choose your language and API](https://mrpc.pro/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_en#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [Trade copier lot-sizing calculator](https://mrpc.pro/tools/copier-sizing?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_en) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [Hosted terminal cost calculator](https://mrpc.pro/tools/terminal-cost?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_en) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [Hosted terminal cost calculator](https://mrpc.pro/tools/terminal-cost?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_en) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_en) |

## Read-only examples

[C#](https://mrpc.pro/sdks/csharp?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_en) · [C++](https://mrpc.pro/sdks/cpp?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_en) · [Go](https://mrpc.pro/sdks/go?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_en) · [Java](https://mrpc.pro/sdks/java?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_en) · [Node.js](https://mrpc.pro/sdks/node?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_en) · [Python](https://mrpc.pro/sdks/python?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_en) · [Ruby](https://mrpc.pro/sdks/ruby?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_en) · [Rust](https://mrpc.pro/sdks/rust?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_en) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_en#copier)

[Broker symbol-mapping checker](https://mrpc.pro/tools/symbol-mapping?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_en) · [Broker server ping](https://mrpc.pro/broker-ping?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_en)
