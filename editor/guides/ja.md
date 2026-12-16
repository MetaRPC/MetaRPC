# VS Code で MT4、MT5、Trade Copier へのアクセスを確認する

**ブラウザで試す · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-ja%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-ja%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-ja%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-ja%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-ja%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-ja%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. プロジェクト内にファイルを保存します → `.vscode/metarpc.code-snippets`
2. 空のソースファイルを開き、接頭辞を入力して該当するスニペットを選びます。 `mrpc-mt5` → `Ctrl+Space`
3. 環境変数はコードの外で設定します。スニペットに秘密情報を貼り付けないでください。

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

実行すると読み取り専用のリクエストが1回送信され、HTTP ステータスが表示されます。cTrader と TradeLocker はデモ口座のみを使用してください。

**401 / 403** · アクセスできない場合は、キーが製品に対応しているか、端末が接続されているかを確認してください。

## 設定ガイド

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_ja) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_ja) · [Trade Copier](https://mrpc.pro/start/copier?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_ja) · [Cloud EA](https://mrpc.pro/start/ea?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_ja) · [API](https://mrpc.pro/api?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_ja#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_ja#request) · [Python](https://mrpc.pro/sdks/python?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_ja#request) · [Node.js](https://mrpc.pro/sdks/node?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_ja#request) · [Go](https://mrpc.pro/sdks/go?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_ja#request) · [Java](https://mrpc.pro/sdks/java?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_ja#request) · [C++](https://mrpc.pro/sdks/cpp?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_ja#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_ja#request) · [Rust](https://mrpc.pro/sdks/rust?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_ja#request) · [cURL](https://mrpc.pro/sdks/curl?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_ja#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/ja.md) · [MCP](../../docs-mcp/guides/ja.md)
