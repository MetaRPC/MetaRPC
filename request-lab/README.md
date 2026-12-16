# Which headers does my first MetaRPC request need?

**Try it in your browser with LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea%22)

Choose a product, turn headers on or off and compare the example with the linked OpenAPI definition. The exercise works offline and never takes a key, looks up an account or sends the example request. It checks the header **names** for one GET route per product. It cannot validate credentials or terminal connectivity.

LiveCodes loads a fixed snapshot from this repository and starts with the required headers selected. Change a checkbox to see what the request needs. The code picker becomes available whenever the headers match. Never enter a secret in the playground.

**Review a redacted request in your editor.** The [MetaRPC plugin for Codex, Claude Code and GitHub Copilot CLI](../plugins/metarpc/README.md) includes the same 54 examples and the method tables. It works without a terminal connection.

**Offline option.** Download [the repository ZIP](https://github.com/MetaRPC/MetaRPC/archive/refs/heads/main.zip), extract the whole folder and open `request-lab/index.html` in a recent browser. Keep the JavaScript and CSS files next to it. No build, login or package installation is required.

1. Choose MT5 and clear the `id` checkbox. With only `APIKey` selected, the example is missing the terminal connection ID. Select `id` or use **Show required headers**.
2. Switch to Trade Copier. The copier list belongs to the API key. Remove the extra `id` and compare the command.
3. Choose a language. The guide and API links open in that language. The code keeps the same HTTP headers.

| Product | Read operation | Minimum headers for this example |
| --- | --- | --- |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `/AccountSummary` | `APIKey`, `id` |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `/AccountSummary` | `APIKey`, `id` |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `/CopiersByApiKey` | `ApiKey` |
| [cTrader](https://mrpc.pro/openapi/ct.json) · demo only | `/AccountSummary` | `APIKey`, `id` |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) · demo only | `/AccountSummary` | `APIKey`, `id` |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `/Account/Terminals` | `APIKey` |

The lab flags an extra header to show the smallest request. This does not predict whether a server will reject that header. The spelling follows each specification. HTTP header names are case-insensitive.

## Start with your code language

Each link opens an MT5 account summary. Switch the product to compare its endpoint and headers in the same language.

[C#](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5--csharp%22) · [Python](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5--python%22) · [Node.js](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5--javascript%22) · [Go](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5--go%22) · [Java](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5--java%22) · [C++](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5--cpp%22) · [Ruby](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5--ruby%22) · [Rust](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5--rust%22) · [cURL](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5--shellscript%22)

## Pick a display language

[English](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-en%22) · [Español](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-es%22) · [Português](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-pt%22) · [Français](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-fr%22) · [Русский](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-ru%22) · [中文](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-zh%22) · [日本語](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-ja%22) · [한국어](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-ko%22) · [Tiếng Việt](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-vi%22) · [Bahasa Indonesia](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-id%22) · [ไทย](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-th%22) · [Türkçe](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-tr%22) · [العربية](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-ar%22) · [हिन्दी](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-hi%22) · [বাংলা](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-bn%22) · [اردو](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-ur%22)

## Run locally with Node.js

From the repository root, use Node.js 20 or newer to run the tests and preview server.

```sh
cd request-lab
node --test check.test.cjs
node server.cjs
```

Open [localhost on port 3000](http://127.0.0.1:3000). Stop the preview with Ctrl+C. The server serves only the lab's five static files. To preview a localized example, visit [MT4 in Spanish](http://127.0.0.1:3000/?product=mt4&lang=es).

After changing the HTML, CSS, translations, JavaScript or [editor templates](../editor/templates/), run `node build.cjs` to refresh `examples.js` and `livecodes.json`. Run the tests again. The LiveCodes links pin a Git commit. Update the links only after testing the new snapshot.

## Before running a copied command

Running the copied code in your private environment makes a real read request and prints the HTTP status code. Use a private local environment with `MRPC_API_KEY` and, where required, `MRPC_TERMINAL_ID` set securely. Use a connection ID for the chosen platform, never your broker password or account number. Never put secrets into a shared sandbox, source control, screenshots or issues. The response can contain private account data.

[Choose an SDK](https://mrpc.pro/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_header_lab&utm_content=readme) · [Try the Postman, Bruno and HTTP examples](../api-clients/) · [Explore copier sizing](../copier-lab/)
