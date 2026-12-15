# Which headers does my first MetaRPC request need?

Choose a product, turn headers on or off and compare the resulting Bash command with the linked OpenAPI definition. The exercise works offline and never takes a key, looks up an account or sends the example request. It checks the header **names** for one GET route per product. It cannot validate credentials or terminal connectivity.

**Start here.** Download [the repository ZIP](https://github.com/MetaRPC/MetaRPC/archive/refs/heads/main.zip), extract the whole folder and open `request-lab/index.html` in a recent browser. Keep the JavaScript and CSS files next to it. No build, login or package installation is required.

1. Choose MT5. With only `APIKey` selected, the example is missing the terminal connection ID. Select `id` or use **Show required headers**.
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

## Run locally with Node.js

From the repository root, use Node.js 20 or newer to run the tests and preview server.

```sh
cd request-lab
node --test check.test.cjs
node server.cjs
```

Open [localhost on port 3000](http://127.0.0.1:3000). Stop the preview with Ctrl+C. The server serves only the lab's four static files.

## Before running a copied command

Running the command in your own shell makes a real read request. Use a private local environment with `MRPC_API_KEY` and, where required, `MRPC_TERMINAL_ID` set securely. Use a connection ID for the chosen platform, never your broker password or account number. Never put secrets into a shared sandbox, source control, screenshots or issues. The response can contain private account data.

[Choose an SDK](https://mrpc.pro/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_header_lab&utm_content=readme) · [Try the Postman, Bruno and HTTP examples](../api-clients/) · [Explore copier sizing](../copier-lab/)

The language selector supports English, español, français, português, русский, 中文, 日本語, 한국어, العربية, हिन्दी, বাংলা, اردو, Bahasa Indonesia, Tiếng Việt, ไทย and Türkçe.
