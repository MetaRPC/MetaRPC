# Look up MT4 and MT5 API methods offline

[MetaRPC · MCP](../README.md) · [Open the MT4 guide](https://mrpc.pro/tutorials/console/mt4-workflow?lang=en&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_en) · [Check copier sizing](https://mrpc.pro/tools/copier-sizing?lang=en&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_en)

This tool reads a local copy of the documentation. It cannot sign in or trade. Never enter a key or password.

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
