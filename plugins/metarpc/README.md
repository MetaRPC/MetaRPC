# Check a MetaRPC request in Codex, Claude Code or GitHub Copilot CLI

**Which header is missing?** Try this with the [request review skill](skills/metarpc-request-review/SKILL.md).

> I have `GET https://mt5.mrpc.pro/AccountSummary` with only an `ApiKey` header. Compare it with `GET https://copy.mrpc.pro/CopiersByApiKey` and show both in C# without sending anything.

The MT5 request needs the terminal `id` as well. A broker login cannot replace it. The copier list accepts the key alone. Changing the capitalization of an HTTP header will not supply the missing identifier. [Compare the two C# examples](skills/metarpc-request-review/references/example-csharp.md).

[English](../../docs-mcp/guides/en.md) · [Español](../../docs-mcp/guides/es.md) · [Português](../../docs-mcp/guides/pt.md) · [Français](../../docs-mcp/guides/fr.md) · [Русский](../../docs-mcp/guides/ru.md) · [中文](../../docs-mcp/guides/zh.md) · [日本語](../../docs-mcp/guides/ja.md) · [한국어](../../docs-mcp/guides/ko.md) · [Tiếng Việt](../../docs-mcp/guides/vi.md) · [Bahasa Indonesia](../../docs-mcp/guides/id.md) · [ไทย](../../docs-mcp/guides/th.md) · [Türkçe](../../docs-mcp/guides/tr.md) · [العربية](../../docs-mcp/guides/ar.md) · [हिन्दी](../../docs-mcp/guides/hi.md) · [বাংলা](../../docs-mcp/guides/bn.md) · [اردو](../../docs-mcp/guides/ur.md)

## Install

Choose one CLI. The first command registers MetaRPC’s own GitHub catalog and the second installs one skill. Review the [files](skills/metarpc-request-review) before installing. The plugin contains documentation and code blocks. It has no executable hooks, server, trading tools or telemetry. Your assistant can process text remotely. Remove keys, passwords and account identifiers before sharing code.

### [Codex](https://developers.openai.com/plugins/build/plugins)

```sh
codex plugin marketplace add https://github.com/MetaRPC/MetaRPC.git
codex plugin add metarpc@metarpc-tools
```

### [Claude Code](https://code.claude.com/docs/en/plugins/create-marketplace)

```sh
claude plugin marketplace add https://github.com/MetaRPC/MetaRPC.git
claude plugin install metarpc@metarpc-tools
```

### [GitHub Copilot CLI](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference)

```sh
copilot plugin marketplace add https://github.com/MetaRPC/MetaRPC.git
copilot plugin install metarpc@metarpc-tools
```

Start a fresh session and ask the question above. For a manual lookup, open the linked references directly. An assistant’s answer cannot confirm a successful connection.

## Examples

The December 15, 2026 snapshot covers 337 operations and [41 client repositories](skills/metarpc-request-review/references/sdks.md). Each language below shows six read requests, one per product. The examples print the HTTP status when run privately. No account is needed to read the files.

| Task | Reference |
| --- | --- |
| Check a terminal ID in MT4 or MT5 | [C#](skills/metarpc-request-review/references/example-csharp.md) · [Java](skills/metarpc-request-review/references/example-java.md) · [Python](skills/metarpc-request-review/references/example-python.md) |
| Get a copier list or a Cloud EA terminal list | [Go](skills/metarpc-request-review/references/example-go.md) · [Node.js](skills/metarpc-request-review/references/example-javascript.md) · [cURL](skills/metarpc-request-review/references/example-shellscript.md) |
| Inspect a cTrader or TradeLocker demo account | [Rust](skills/metarpc-request-review/references/example-rust.md) · [C++](skills/metarpc-request-review/references/example-cpp.md) · [Ruby](skills/metarpc-request-review/references/example-ruby.md) |

[Find an SDK](https://mrpc.pro/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=directory_en#sdk-directory) · [Check copier sizing](https://mrpc.pro/tools/copier-sizing?lang=en&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=sizing_en) · [Try the header exercise](../../request-lab/README.md)

Site links in the walkthroughs use fixed campaign tags. The skill references themselves have no campaign tags. Check the linked public specification for current schemas and optional inputs.

## Remove

Use only the row for the client you chose. Removing the marketplace also removes that catalog as a source of future installations.

| CLI | Remove plugin | Remove catalog |
| --- | --- | --- |
| Codex | `codex plugin remove metarpc@metarpc-tools` | `codex plugin marketplace remove metarpc-tools` |
| Claude Code | `claude plugin uninstall metarpc@metarpc-tools` | `claude plugin marketplace remove metarpc-tools` |
| GitHub Copilot | `copilot plugin uninstall metarpc@metarpc-tools` | `copilot plugin marketplace remove metarpc-tools` |
