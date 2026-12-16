# MT4, MT5 and Trade Copier REST snippets for VS Code

Check whether your app can read a connected terminal or list copiers before adding trading logic. Choose a language and type `mrpc-mt5` in an empty source file. Each snippet is a standalone program that prints the HTTP status only.

**[Download the snippets file](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets)** · [Inspect all 54 examples](metarpc.code-snippets) · [Compare the headers offline](../request-lab/README.md)

[English](guides/en.md) · [Español](guides/es.md) · [Português](guides/pt.md) · [Français](guides/fr.md) · [Русский](guides/ru.md) · [中文](guides/zh.md) · [日本語](guides/ja.md) · [한국어](guides/ko.md) · [Tiếng Việt](guides/vi.md) · [Bahasa Indonesia](guides/id.md) · [ไทย](guides/th.md) · [Türkçe](guides/tr.md) · [العربية](guides/ar.md) · [हिन्दी](guides/hi.md) · [বাংলা](guides/bn.md) · [اردو](guides/ur.md)

**Try it in your browser with LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea%22)

## Try one request

1. Save the [raw file](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) as `.vscode/metarpc.code-snippets` inside your project. Keep the filename extension. The [VS Code project snippets guide](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope) explains how VS Code uses this directory. No extension installation is needed.
2. Open a new file in a supported language, for example `check.py` or `check.mjs`. Type `mrpc-` and invoke completion with **Ctrl+Space** or use **Insert Snippet**. Select one program per empty file.
3. Review the URL and headers. Set `MRPC_API_KEY` in your process environment. For account summaries also set `MRPC_TERMINAL_ID` to an already connected terminal for that API. Keep the values outside your files and shell history. Use demo accounts only for cTrader and TradeLocker.
4. Run the file using the matching runtime. Expanding a snippet is local. Running it sends one read-only HTTPS request to the named MetaRPC service. The examples neither place orders nor create terminals. Redirects are disabled. The Bash example passes headers on standard input.

| Type this prefix | Service | Read operation | Variables |
| --- | --- | --- | --- |
| `mrpc-mt4` | MT4 | `/AccountSummary` | Key and terminal ID |
| `mrpc-mt5` | MT5 | `/AccountSummary` | Key and terminal ID |
| `mrpc-copier` | Trade Copier | `/CopiersByApiKey` | Key only |
| `mrpc-ctrader` | cTrader | `/AccountSummary` | Key and terminal ID |
| `mrpc-tradelocker` | TradeLocker | `/AccountSummary` | Key and terminal ID |
| `mrpc-ea` | Cloud EA | `/Account/Terminals` | Key only |

### Why does a copier list work without a terminal ID?

The copier list belongs to your API key. A terminal summary needs both the key and an identifier for the specific connected terminal. Use the key for the product you selected. The [local method lookup](../docs-mcp/README.md) lists alternative authentication schemes for other requests.

### Run from a terminal

| VS Code mode | File | Example command |
| --- | --- | --- |
| Python | check.py | `python check.py` |
| JavaScript | check.mjs | `node check.mjs` with Node.js 18+ |
| C# | Program.cs | `dotnet run` inside a .NET console project |
| Go | main.go | `go run main.go` |
| Java | CheckAccess.java | `java CheckAccess.java` with JDK 11+ |
| Rust | src/main.rs | In a Cargo binary project run `cargo add reqwest@0.13 --no-default-features --features blocking,native-tls` then `cargo run` |
| Ruby | check.rb | `ruby check.rb` |
| C++ | check.cpp | With libcurl development files, `g++ -std=c++17 check.cpp -lcurl -o check` then run the binary |
| Shell Script | check.sh | `bash check.sh` with cURL 7.55+ |

These are REST examples. The [SDK table](../README.md#sdk-documentation) lists separate packages and preview status. A cURL snippet for a service does not imply a separate SDK.

### Interpret the result

- **200** indicates HTTP success. Inspect the response contract before using the data. A successful list may be empty.
- **301 / 302** means the server requested a redirect. Check the URL before doing anything with credentials.
- **401 / 403** means access was denied. Check the product key, terminal selection and permissions. Do not copy secrets into a support request.
- **429** means slow down. Avoid retry loops. A network error or missing variable can stop the program before any HTTP status appears.

### Rebuild and verify

Run `python build.py` and `python test_snippets.py` from this folder with Python 3.9+. The generator checks the six GET operations against the bundled [catalog](../docs-mcp/catalog.json). The tests use no credentials or network. They check the generated file, headers and editor escaping. They do not execute the programs.
