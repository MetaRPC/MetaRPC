# Verifique o acesso ao MT4, MT5 ou Trade Copier no VS Code

**Testar no navegador · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-pt%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-pt%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-pt%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-pt%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-pt%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-pt%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. Salve o arquivo no projeto → `.vscode/metarpc.code-snippets`
2. Abra um arquivo de código vazio, digite um prefixo e selecione o trecho correspondente. `mrpc-mt5` → `Ctrl+Space`
3. Defina estas variáveis fora do código. Nunca cole credenciais no trecho.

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

Ao executar o exemplo, você envia uma consulta de leitura e vê o status HTTP. Para cTrader e TradeLocker, use apenas contas de demonstração.

**401 / 403** · Se o acesso falhar, confira se a chave corresponde ao produto e se o terminal está conectado.

## Guias de configuração

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_pt) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_pt) · [Trade Copier](https://mrpc.pro/start/copier?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_pt) · [Cloud EA](https://mrpc.pro/start/ea?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_pt) · [API](https://mrpc.pro/api?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_pt#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_pt#request) · [Python](https://mrpc.pro/sdks/python?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_pt#request) · [Node.js](https://mrpc.pro/sdks/node?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_pt#request) · [Go](https://mrpc.pro/sdks/go?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_pt#request) · [Java](https://mrpc.pro/sdks/java?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_pt#request) · [C++](https://mrpc.pro/sdks/cpp?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_pt#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_pt#request) · [Rust](https://mrpc.pro/sdks/rust?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_pt#request) · [cURL](https://mrpc.pro/sdks/curl?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_pt#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/pt.md) · [MCP](../../docs-mcp/guides/pt.md)
