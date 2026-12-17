# 离线查询 MT4 和 MT5 的 API 方法

[MetaRPC · MCP](../README.md) · [查看 MT4 指南](https://mrpc.pro/tutorials/console/mt4-workflow?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_zh) · [计算跟单手数](https://mrpc.pro/tools/copier-sizing?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_zh)

此工具仅读取本地文档，无法登录账户或下单。请勿输入密钥或密码。

## 在 VS Code 中使用 MetaTrader 文档 MCP 服务器

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> 比较 MT4 和 MT5 的报价接口。各自需要哪些请求头？只列出路径，不要发送请求。

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**MT5 控制台视频教程**](https://mrpc.pro/tutorials/console/workflow?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_zh) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

## AccountSummary · MT4 / MT5

> 比较 MT4 和 MT5 的 AccountSummary 请求头。哪个字段用于标识终端？

```sh
python lookup.py --method AccountSummary --lang zh
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> 查找 MT4 的 Go 示例和 Trade Copier 的 Rust 指南。

```sh
python lookup.py --product mt4 --sdk go --lang zh
python lookup.py --product copy --sdk rust --lang zh
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=zh&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_zh#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_zh#copier) · [Postman / Bruno](../../api-clients/guides/zh.md)

## 无需 MCP 服务器即可使用编程助手

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · 检查文件夹内容，再将整个文件夹复制到编程助手的技能目录中。试着这样提问。

> 比较 MT5 和 Trade Copier 的 `GET /AccountSummary`。哪个需要终端 ID？请给出 MT5 的 Java 示例。

[查看 MT5 的 Java 示例](https://mrpc.pro/sdks/java?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_zh#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)

## 在编辑器中检查请求

[**安装说明** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

安装前请检查插件文件。先删除请求中的敏感数据。编程助手可能会将文本发送到远程服务器处理。

> 我在 MT5 中调用 `GET /AccountSummary` 时只设置了 `ApiKey` 请求头。还缺什么？请与 Trade Copier 的 `GET /CopiersByApiKey` 对比，用 `C#` 展示两个示例，不要发送请求。

MT5 还需要包含终端标识符的 `id` 请求头。获取复制器列表只需 `ApiKey`。更改大小写无法补上缺失的请求头。

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_zh#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_zh#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### 在 Gemini CLI 中检查报价读取逻辑

[安装与检查](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

只填写产品名称。Gemini 可能会在远程服务器上处理提示词。请勿输入密钥或密码。

```text
/metarpc:quotes MT4 MT5 中文
/metarpc:headers MT5 Trade Copier 中文
/metarpc:sdk ct rust 中文
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

第一条报价的点差为 0.0002。第二条报价缺少卖价（ask），无法计算点差，不能用零代替。

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_zh#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_zh) · [Cloud EA](https://mrpc.pro/start/ea?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_zh)
