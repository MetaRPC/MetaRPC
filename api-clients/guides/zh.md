# 连接前检查六个 API

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

每个 GET 请求只下载一份公开的 OpenAPI 文档。无需密钥或经纪商登录信息。检查不会建立付费连接，也不会下单。

1. 将 JSON 文件导入 Postman，在 Bruno 中打开 `bruno` 文件夹，或在开发环境中打开 .http 文件。发送这六个请求。
2. 在 `paths` 对象中查找表中所列路径，确认其中有 `get` 操作。HTTP 200 仅表示可以访问文档。估算费用时，请选择 cTrader / TradeLocker。如果只使用 API，请将复制器数量设为零。

### Postman · Newman · 这个请求使用哪些请求头？

[检查六份 API 定义 · Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-zh.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-zh.postman_collection.json
```

### Hoppscotch · 这个请求使用哪些请求头？

保存 JSON 文件并运行下面的命令。34 项检查会读取六份公开的 API 定义。在 MT4 和 MT5 中，`GET /AccountSummary` 需要同时提供 `APIKey` 和 `id`。Trade Copier 的 `GET /CopiersByApiKey` 支持仅使用 `ApiKey` 请求头的方式。运行本测试时请将凭据留空。

[metarpc-headers-zh.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-zh.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-zh.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/zh.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/zh.json)

下载 YAML 集合并导入 Insomnia，选择 Public，然后运行全部六个请求。22 项检查会读取公开的 API 定义。OpenAPI 链接仅导入请求，不包含测试。

**在 Insomnia 中打开**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/zh.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/zh.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/zh.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/zh.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/zh.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/zh.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

如何查询最新报价？MT4 使用 `GET /Quote`，MT5 使用 `GET /SymbolInfoTick`。两者都列出了用于接收实时报价流的 `GET /OnSymbolTick`。示例仅读取 API 定义。

```sh
dotnet run --file Compare.cs -- "*" zh
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [选择编程语言和 API](https://mrpc.pro/api?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_zh#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [选择编程语言和 API](https://mrpc.pro/api?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_zh#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [交易复制器手数计算器](https://mrpc.pro/tools/copier-sizing?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_zh) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [托管终端费用计算器](https://mrpc.pro/tools/terminal-cost?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_zh) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [托管终端费用计算器](https://mrpc.pro/tools/terminal-cost?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_zh) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_zh) |

## 只读示例

[C#](https://mrpc.pro/sdks/csharp?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_zh) · [C++](https://mrpc.pro/sdks/cpp?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_zh) · [Go](https://mrpc.pro/sdks/go?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_zh) · [Java](https://mrpc.pro/sdks/java?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_zh) · [Node.js](https://mrpc.pro/sdks/node?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_zh) · [Python](https://mrpc.pro/sdks/python?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_zh) · [Ruby](https://mrpc.pro/sdks/ruby?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_zh) · [Rust](https://mrpc.pro/sdks/rust?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_zh) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_zh#copier)

[经纪商品种映射检查工具](https://mrpc.pro/tools/symbol-mapping?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_zh) · [经纪商服务器延迟](https://mrpc.pro/broker-ping?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_zh)
