# 在 VS Code 中检查 MT4、MT5 或 Trade Copier 的访问权限

**在浏览器中试用 · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-zh%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-zh%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-zh%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-zh%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-zh%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-zh%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. 将文件保存到项目中 → `.vscode/metarpc.code-snippets`
2. 打开一个空白源文件，输入前缀并选择对应的代码片段。 `mrpc-mt5` → `Ctrl+Space`
3. 在代码外设置以下环境变量。请勿将密钥粘贴到代码片段中。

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

运行示例会发送一次只读请求，并显示 HTTP 状态码。cTrader 和 TradeLocker 仅限模拟账户。

**401 / 403** · 如果访问失败，请检查密钥是否对应正确的产品，以及终端是否已连接。

## 配置指南

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_zh) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_zh) · [Trade Copier](https://mrpc.pro/start/copier?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_zh) · [Cloud EA](https://mrpc.pro/start/ea?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_zh) · [API](https://mrpc.pro/api?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_zh#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_zh#request) · [Python](https://mrpc.pro/sdks/python?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_zh#request) · [Node.js](https://mrpc.pro/sdks/node?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_zh#request) · [Go](https://mrpc.pro/sdks/go?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_zh#request) · [Java](https://mrpc.pro/sdks/java?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_zh#request) · [C++](https://mrpc.pro/sdks/cpp?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_zh#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_zh#request) · [Rust](https://mrpc.pro/sdks/rust?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_zh#request) · [cURL](https://mrpc.pro/sdks/curl?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_zh#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/zh.md) · [MCP](../../docs-mcp/guides/zh.md)
