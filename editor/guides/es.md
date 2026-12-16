# Comprueba el acceso a MT4, MT5 o Trade Copier en VS Code

**Probar en el navegador · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-es%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-es%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-es%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-es%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-es%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-es%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. Guarda el archivo en tu proyecto → `.vscode/metarpc.code-snippets`
2. Abre un archivo de código vacío, escribe un prefijo y elige el fragmento correspondiente. `mrpc-mt5` → `Ctrl+Space`
3. Define estas variables fuera del código. No pegues secretos en el fragmento.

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

Al ejecutarlo se envía una consulta de solo lectura y se muestra el estado HTTP. Para cTrader y TradeLocker usa solo cuentas demo.

**401 / 403** · Si falla el acceso, comprueba que la clave corresponda al producto y que el terminal esté conectado.

## Guías de configuración

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_es) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_es) · [Trade Copier](https://mrpc.pro/start/copier?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_es) · [Cloud EA](https://mrpc.pro/start/ea?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_es) · [API](https://mrpc.pro/api?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_es#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_es#request) · [Python](https://mrpc.pro/sdks/python?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_es#request) · [Node.js](https://mrpc.pro/sdks/node?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_es#request) · [Go](https://mrpc.pro/sdks/go?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_es#request) · [Java](https://mrpc.pro/sdks/java?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_es#request) · [C++](https://mrpc.pro/sdks/cpp?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_es#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_es#request) · [Rust](https://mrpc.pro/sdks/rust?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_es#request) · [cURL](https://mrpc.pro/sdks/curl?lang=es&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_es#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/es.md) · [MCP](../../docs-mcp/guides/es.md)
