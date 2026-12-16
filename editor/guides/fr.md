# Vérifier l’accès à MT4, MT5 ou Trade Copier dans VS Code

**Essayer dans le navigateur · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-fr%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-fr%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-fr%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-fr%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-fr%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-fr%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. Enregistrez le fichier dans votre projet → `.vscode/metarpc.code-snippets`
2. Ouvrez un fichier source vide, tapez un préfixe et choisissez l’extrait correspondant. `mrpc-mt5` → `Ctrl+Space`
3. Définissez ces variables en dehors du code. Ne collez jamais de secrets dans l’extrait.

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

L’exécution envoie une requête en lecture seule et affiche le statut HTTP. Utilisez uniquement des comptes de démonstration pour cTrader et TradeLocker.

**401 / 403** · En cas de refus, vérifiez que la clé correspond au produit et que le terminal est connecté.

## Guides de configuration

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_fr) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_fr) · [Trade Copier](https://mrpc.pro/start/copier?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_fr) · [Cloud EA](https://mrpc.pro/start/ea?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_fr) · [API](https://mrpc.pro/api?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_fr#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_fr#request) · [Python](https://mrpc.pro/sdks/python?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_fr#request) · [Node.js](https://mrpc.pro/sdks/node?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_fr#request) · [Go](https://mrpc.pro/sdks/go?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_fr#request) · [Java](https://mrpc.pro/sdks/java?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_fr#request) · [C++](https://mrpc.pro/sdks/cpp?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_fr#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_fr#request) · [Rust](https://mrpc.pro/sdks/rust?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_fr#request) · [cURL](https://mrpc.pro/sdks/curl?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_fr#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/fr.md) · [MCP](../../docs-mcp/guides/fr.md)
