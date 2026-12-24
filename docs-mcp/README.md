# MetaRPC documentation MCP server for MT4, MT5 and Trade Copier

[**A trade is missing from history**](history/) · Compare MT4 orders, MT5 deals and copier logs in Claude Code or a local MCP client. Four read-only documentation checks in 16 languages.

Find the headers for `AccountSummary`, compare two API paths or open a matching SDK example. The local index covers **337 operations** across MT4, MT5, cTrader, TradeLocker, Trade Copier and Cloud EA, plus **41 SDK repositories**.

[English](guides/en.md) · [Español](guides/es.md) · [Português](guides/pt.md) · [Français](guides/fr.md) · [Русский](guides/ru.md) · [中文](guides/zh.md) · [日本語](guides/ja.md) · [한국어](guides/ko.md) · [Tiếng Việt](guides/vi.md) · [Bahasa Indonesia](guides/id.md) · [ไทย](guides/th.md) · [Türkçe](guides/tr.md) · [العربية](guides/ar.md) · [हिन्दी](guides/hi.md) · [বাংলা](guides/bn.md) · [اردو](guides/ur.md)

[Compare two prices in Gemini CLI](../GEMINI-CLI.md) and check how a missing ask changes a spread calculation. The three commands use synthetic examples without an MCP process.

[Install the request review plugin](../plugins/metarpc/README.md) for Codex, Claude Code or GitHub Copilot CLI. The package includes 54 read examples alongside the method tables. After a reference or example change, run `python build_skill.py --check` and `node build_plugin.cjs` here. Verify the package with `node build_plugin.cjs --check`. Update both plugin versions together for a new release.

## Use a coding assistant without running a server

If your assistant supports `SKILL.md`, review the [MetaRPC reference folder](../skills/metarpc-api-reference) and copy the entire `metarpc-api-reference` directory into the assistant’s skills directory. Keep the references beside the skill. You can also read the [SDK directory](../skills/metarpc-api-reference/references/sdks.md) directly on GitHub.

Try “Compare GET /AccountSummary for MT5 and Trade Copier. Which one requires a terminal ID?” MT5 requires the terminal `id` header alongside `APIKey`. The copier route has its own authentication options and does not declare that terminal header. See the [MT5 table](../skills/metarpc-api-reference/references/mt5.md) and [copier table](../skills/metarpc-api-reference/references/copy.md).

The skill contains no executable scripts or telemetry. Your assistant may process prompts remotely. Example links from the translated guides include fixed source and language tags. The reference itself uses clean links.

After refreshing the catalog or SDK list, run `python build_skill.py` from `docs-mcp`. Run `python build_skill.py --check` to check the generated tables against the local data.

## Try it without an AI client

[Download the source](https://github.com/MetaRPC/MetaRPC/archive/refs/heads/main.zip), extract it and open a terminal in `docs-mcp`. The command-line tool uses the Python 3.10+ standard library. It reads local files. No API key, account or network connection is needed for a lookup.

```sh
python lookup.py --method AccountSummary
python lookup.py --method "GET /Quote" --product mt4
python lookup.py --method SymbolInfoTick --product mt5
python lookup.py --method CopiersByApiKey --product copy
python lookup.py --product mt4 --sdk go --lang es
python lookup.py --product copy --sdk rust --lang ja
```

For example, the MT4 and MT5 definitions both declare `APIKey` and `id` headers on `GET /AccountSummary`. The first identifies the service account and the second selects the connected terminal. For `GET /CopiersByApiKey`, the copier definition lists alternatives. Use the `ApiKey` header and keep credentials out of URLs. [Practice with the offline header lab](../request-lab).

## Connect an MCP client

**One-click install:** download `metarpc-docs-mcp-<version>.mcpb` from the [latest docs-mcp release](https://github.com/MetaRPC/MetaRPC/releases?q=docs-mcp) and open it in a client that supports MCP Bundles (Claude Desktop, for example). The bundle runs `lookup.py` through `uv`, which installs the pinned `mcp` package. The server is also listed in the [official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=io.github.MetaRPC) as `io.github.MetaRPC/metarpc-docs`.

The optional server runs over standard input and output. It exposes two documentation tools. It cannot sign in, fetch balances, place orders or modify an account. **Never send credentials or customer information to these tools.** Your AI client may process prompts and tool results remotely. Opening a guide makes a separate browser request. Guide URLs carry fixed campaign, product and language tags. They exclude search text.

Review the files before running them. Create a dedicated virtual environment and install the [Python MCP SDK](https://github.com/modelcontextprotocol/python-sdk) from the pinned requirements file. Installation requires network access.

```sh
python -m venv .venv
# macOS or Linux
.venv/bin/python -m pip install -r requirements.txt
# Windows PowerShell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### VS Code

To compare quote endpoints in a chat, start with the local MetaTrader documentation MCP server. Ask it to look up `Quote` for `mt4` and `SymbolInfoTick` for `mt5`. Expect `GET /Quote` and `GET /SymbolInfoTick` with `APIKey` and `id` in both authentication definitions. The result describes the APIs. It contains no market prices.

From `docs-mcp`, choose the command for your system after installing the dependencies above. [client_config.py](client_config.py) prints JSON to review. It does not edit your settings, start a process or request an API key. Keep the output private because it contains your local paths.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -I client_config.py vscode
```

**macOS and Linux**

```sh
.venv/bin/python -I client_config.py vscode
```

For the [VS Code configuration format](https://code.visualstudio.com/docs/agents/reference/mcp-configuration), merge just the `metarpc-docs` entry under `servers` in your local `.vscode/mcp.json`. Preserve other entries and keep machine-specific paths out of version control. If the destination uses `mcpServers` instead, replace `vscode` with `portable` in the command. Do not mix the two formats. In a remote workspace, run the command on the machine that starts the server.

Review the paths and the server source before allowing it to start. Confirm that `lookup_method` and `sdk_guide` appear. For a terminal-only check, run `test_client_config.py` with the same virtual environment's Python, without `-I`. If a folder moves, generate the paths again.

### Portable example

For clients with an `mcpServers` configuration, replace both absolute paths below. On Windows, use forward slashes and the `.venv/Scripts/python.exe` interpreter. Keep the two JSON data files and `languages.json` beside `lookup.py`.

```json
{
  "mcpServers": {
    "metarpc-docs": {
      "command": "/absolute/path/docs-mcp/.venv/bin/python",
      "args": ["-I", "/absolute/path/docs-mcp/lookup.py", "--stdio"]
    }
  }
}
```

- **lookup_method** searches by method name or HTTP verb and path. Ask “Which MT4 and MT5 operations return an account summary? Compare their headers.” Pass `next_offset` as `offset` to continue a long list.
- **sdk_guide** returns source, SDK docs, a localized site link and preview status. Ask “Find a C# TradeLocker example and the MT4 Go guide in Spanish.” The cTrader and TradeLocker SDKs are for demo accounts only. Cloud EA has a setup guide, with no SDK in this catalog.

| Product | Identifier | SDK identifiers |
| --- | --- | --- |
| MT4, MT5, cTrader, TradeLocker | `mt4`, `mt5`, `ct`, `tl` | `csharp`, `cpp`, `go`, `java`, `node`, `python`, `ruby`, `rust` |
| Trade Copier | `copy` | All eight above and `curl` |
| Cloud EA | `ea` | Use `lookup_method` with `/Account/Terminals` |

## Read the results

Each inner list in `auth` is one set of requirements. An empty or missing security declaration does not guarantee anonymous access. The `required` list shows parameters explicitly marked required. The `body` flag indicates a required request body. This compact index omits schemas and business rules. A GET operation may have side effects. Check the linked live OpenAPI document before implementing a request.

The snapshot is from December 15, 2026. Run `python test_lookup.py` for the offline tests and `python test_stdio.py` with the virtual environment interpreter for a client/server round trip. To rebuild the index, save the six public specifications from `https://mrpc.pro/openapi/{identifier}.json` in one folder under their original filenames and run `python build_catalog.py /path/to/folder`. Review the changes before replacing a trusted snapshot. The SDK list is maintained separately.
