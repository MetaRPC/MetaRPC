# Check MetaTrader API examples in Gemini CLI

A quote reader shows a spread of −1.1000. Did the market move? Try the two records below. The error appears if you substitute zero for a missing ask.

[English](docs-mcp/guides/en.md#gemini-cli) · [Español](docs-mcp/guides/es.md#gemini-cli) · [Português](docs-mcp/guides/pt.md#gemini-cli) · [Français](docs-mcp/guides/fr.md#gemini-cli) · [Русский](docs-mcp/guides/ru.md#gemini-cli) · [中文](docs-mcp/guides/zh.md#gemini-cli) · [日本語](docs-mcp/guides/ja.md#gemini-cli) · [한국어](docs-mcp/guides/ko.md#gemini-cli) · [Tiếng Việt](docs-mcp/guides/vi.md#gemini-cli) · [Bahasa Indonesia](docs-mcp/guides/id.md#gemini-cli) · [ไทย](docs-mcp/guides/th.md#gemini-cli) · [Türkçe](docs-mcp/guides/tr.md#gemini-cli) · [العربية](docs-mcp/guides/ar.md#gemini-cli) · [हिन्दी](docs-mcp/guides/hi.md#gemini-cli) · [বাংলা](docs-mcp/guides/bn.md#gemini-cli) · [اردو](docs-mcp/guides/ur.md#gemini-cli)

## Review and install

Read the [manifest](gemini-extension.json), [three command templates](commands/metarpc) and [API reference skill](skills/metarpc-api-reference/SKILL.md) before installation. Gemini CLI installs a copy of this developer repository. The commands use text examples and the skill includes static method tables. There are no extension hooks, shell substitutions, credentials or background servers.

Gemini may send prompts and context to a remote model. Use product names and sample values only. Keep keys, account numbers, API responses and passwords out of prompts. Check generated answers against the references before using them.

```text
gemini extensions install https://github.com/MetaRPC/MetaRPC
gemini extensions list
```

Restart Gemini CLI and check `/commands list`. If a local command has the same name, check which source Gemini selected. See the [extension controls](https://geminicli.com/docs/extensions/reference/) and [command documentation](https://geminicli.com/docs/cli/custom-commands/).

## Compare two quotes

```text
/metarpc:quotes MT4 MT5 English
```

MT4 uses `GET /Quote` and MT5 uses `GET /SymbolInfoTick`. Both examples use `APIKey` and the terminal `id` headers. These normalized examples omit the broker response format.

| Record | Bid | Ask | Spread in price units |
| --- | ---: | ---: | ---: |
| A | 1.1000 | 1.1002 | 0.0002 |
| B | 1.1000 | missing | unknown |

Keep the missing value until both sides are available. The [MT4](https://mrpc.pro/openapi/mt4.json) and [MT5](https://mrpc.pro/openapi/mt5.json) specifications describe the endpoint inputs.

## Compare authentication

```text
/metarpc:headers MT5 Trade Copier Español
/metarpc:headers Cloud EA Français
```

MT5 `GET /AccountSummary` needs a terminal `id` in addition to the API key. The copier's `GET /CopiersByApiKey` list example uses the service key alone. The Cloud EA `GET /Account/Balance` example also uses a single key. Header names are case insensitive. Check the [method tables](skills/metarpc-api-reference/references) for other supported authentication methods.

## Find a client

```text
/metarpc:sdk ct rust 日本語
/metarpc:sdk tl java Türkçe
/metarpc:sdk copy curl Português
```

Use `mt4`, `mt5`, `ct` (cTrader), `tl` (TradeLocker) or `copy`. The [directory](docs-mcp/sdks.json) lists C#, C++, Go, Java, Node.js, Python, Ruby and Rust. It also lists cURL for the copier. Check the preview flags. Cloud EA has a [service guide](https://mrpc.pro/start/ea).

The final argument is the response language. For example, `ct rust 日本語` asks for the cTrader Rust repository in Japanese. Language guides use campaign tags to measure visits from GitHub. The extension adds no analytics requests.

## Update or remove

Review changes before updating. Run the command you need and restart your session.

```text
gemini extensions update metarpc-api-reference
gemini extensions uninstall metarpc-api-reference
```

For deterministic local lookups, use the [documentation CLI](docs-mcp/README.md). To check the command references against the included catalog with Python 3.11 or later, run `python docs-mcp/test_gemini.py` from the repository root.
