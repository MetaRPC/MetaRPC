# VS Code ile MT4, MT5 veya Trade Copier erişimini kontrol edin

**Tarayıcıda dene · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-tr%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-tr%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-tr%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-tr%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-tr%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-tr%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. Dosyayı projenize kaydedin → `.vscode/metarpc.code-snippets`
2. Boş bir kaynak dosyası açın, ön eki yazın ve ilgili kod parçacığını seçin. `mrpc-mt5` → `Ctrl+Space`
3. Ortam değişkenlerini kodun dışında tanımlayın. Gizli bilgileri kod parçacığına yapıştırmayın.

| API | VS Code | HTTP | Header |
| --- | --- | --- | --- |
| MT5 | `mrpc-mt5` | `GET /AccountSummary` | `APIKey` + `id` |
| MT4 | `mrpc-mt4` | `GET /AccountSummary` | `APIKey` + `id` |
| Trade Copier | `mrpc-copier` | `GET /CopiersByApiKey` | `ApiKey` |
| cTrader | `mrpc-ctrader` | `GET /AccountSummary` | `APIKey` + `id` |
| TradeLocker | `mrpc-tradelocker` | `GET /AccountSummary` | `APIKey` + `id` |
| Cloud EA | `mrpc-ea` | `GET /Account/Terminals` | `APIKey` |

- `APIKey` / `ApiKey` → `MRPC_API_KEY`
- `id` → `MRPC_TERMINAL_ID`

Örneği çalıştırdığınızda tek bir salt okunur istek gönderilir ve HTTP durum kodu görüntülenir. cTrader ve TradeLocker için yalnızca demo hesapları kullanın.

**401 / 403** · Erişim başarısız olursa anahtarın ürüne ait olduğunu ve terminalin bağlı olduğunu kontrol edin.

## Kurulum kılavuzları

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_tr) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_tr) · [Trade Copier](https://mrpc.pro/start/copier?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_tr) · [Cloud EA](https://mrpc.pro/start/ea?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_tr) · [API](https://mrpc.pro/api?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_tr#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_tr#request) · [Python](https://mrpc.pro/sdks/python?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_tr#request) · [Node.js](https://mrpc.pro/sdks/node?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_tr#request) · [Go](https://mrpc.pro/sdks/go?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_tr#request) · [Java](https://mrpc.pro/sdks/java?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_tr#request) · [C++](https://mrpc.pro/sdks/cpp?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_tr#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_tr#request) · [Rust](https://mrpc.pro/sdks/rust?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_tr#request) · [cURL](https://mrpc.pro/sdks/curl?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_tr#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/tr.md) · [MCP](../../docs-mcp/guides/tr.md)
