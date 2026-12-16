# Check MT4, MT5 or Trade Copier access in VS Code

**Try in your browser · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-en%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-en%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-en%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-en%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-en%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-en%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. Save the file in your project → `.vscode/metarpc.code-snippets`
2. Open an empty source file, type a prefix and choose the matching snippet. `mrpc-mt5` → `Ctrl+Space`
3. Set these variables outside your code. Never paste secrets into the snippet.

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

Running the example sends one read-only request and prints the HTTP status. Use demo accounts only for cTrader and TradeLocker.

**401 / 403** · If access fails, check that the key belongs to the right product and the terminal is connected.

## Setup guides

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_en) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_en) · [Trade Copier](https://mrpc.pro/start/copier?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_en) · [Cloud EA](https://mrpc.pro/start/ea?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_en) · [API](https://mrpc.pro/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_en#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_en#request) · [Python](https://mrpc.pro/sdks/python?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_en#request) · [Node.js](https://mrpc.pro/sdks/node?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_en#request) · [Go](https://mrpc.pro/sdks/go?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_en#request) · [Java](https://mrpc.pro/sdks/java?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_en#request) · [C++](https://mrpc.pro/sdks/cpp?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_en#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_en#request) · [Rust](https://mrpc.pro/sdks/rust?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_en#request) · [cURL](https://mrpc.pro/sdks/curl?lang=en&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_en#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/en.md) · [MCP](../../docs-mcp/guides/en.md)
