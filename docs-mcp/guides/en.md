# Look up MT4 and MT5 API methods offline

[MetaRPC · MCP](../README.md) · [Open the MT4 guide](https://mrpc.pro/tutorials/console/mt4-workflow?lang=en&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_en) · [Check copier sizing](https://mrpc.pro/tools/copier-sizing?lang=en&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_en)

This tool reads a local copy of the documentation. It cannot sign in or trade. Never enter a key or password.

## MetaTrader MCP server for VS Code

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> Compare the MT4 and MT5 quote methods. Which headers does each one use? Show the paths without sending a request.

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**MT5 console walkthrough**](https://mrpc.pro/tutorials/console/workflow?lang=en&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_en) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

## AccountSummary · MT4 / MT5

> Compare the headers for AccountSummary on MT4 and MT5. Which input identifies the terminal?

```sh
python lookup.py --method AccountSummary --lang en
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> Find the Go example for MT4 and the Rust guide for Trade Copier.

```sh
python lookup.py --product mt4 --sdk go --lang en
python lookup.py --product copy --sdk rust --lang en
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=en&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_en#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=en&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_en#copier) · [Postman / Bruno](../../api-clients/guides/en.md)

## Use a coding assistant without an MCP server

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · Review the folder and copy it into your assistant’s skills directory. Try this question.

> Compare `GET /AccountSummary` for MT5 and Trade Copier. Which one requires a terminal ID? Show the Java example for MT5.

[Check the MT5 example in Java](https://mrpc.pro/sdks/java?lang=en&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_en#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)

## Review a request in your editor

[**Installation** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

Review the plugin before installation. Use a redacted request. Your assistant may process text remotely.

> Check my MT5 `GET /AccountSummary` with only the `ApiKey` header. What is missing? Compare it with `GET /CopiersByApiKey` on Trade Copier. Show both in `C#` without sending anything.

MT5 also needs the terminal `id` header. For the copier list, `ApiKey` alone is enough. Changing the capitalization will not add the missing header.

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=en&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_en#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=en&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_en#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### Check a quote reader in Gemini CLI

[Install and review](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

Use product names only. Gemini may process your prompt remotely. Leave credentials out.

```text
/metarpc:quotes MT4 MT5 English
/metarpc:headers MT5 Trade Copier English
/metarpc:sdk ct rust English
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

The first quote has a spread of 0.0002. The second lacks an ask price. Keep the spread unknown instead of substituting zero.

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_en#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=en&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_en) · [Cloud EA](https://mrpc.pro/start/ea?lang=en&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_en)
