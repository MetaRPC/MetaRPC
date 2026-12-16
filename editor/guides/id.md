# Periksa akses MT4, MT5 atau Trade Copier di VS Code

**Coba di browser · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-id%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-id%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-id%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-id%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-id%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-id%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. Simpan berkas di proyek Anda → `.vscode/metarpc.code-snippets`
2. Buka berkas kode sumber kosong, ketik awalan, lalu pilih cuplikan yang sesuai. `mrpc-mt5` → `Ctrl+Space`
3. Atur variabel lingkungan ini di luar kode. Jangan tempelkan data rahasia ke cuplikan.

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

Saat dijalankan, contoh mengirim satu permintaan baca dan menampilkan status HTTP. Gunakan akun demo saja untuk cTrader dan TradeLocker.

**401 / 403** · Jika akses gagal, pastikan kunci sesuai dengan produk dan terminal sudah terhubung.

## Panduan penyiapan

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_id) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_id) · [Trade Copier](https://mrpc.pro/start/copier?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_id) · [Cloud EA](https://mrpc.pro/start/ea?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_id) · [API](https://mrpc.pro/api?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_id#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_id#request) · [Python](https://mrpc.pro/sdks/python?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_id#request) · [Node.js](https://mrpc.pro/sdks/node?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_id#request) · [Go](https://mrpc.pro/sdks/go?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_id#request) · [Java](https://mrpc.pro/sdks/java?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_id#request) · [C++](https://mrpc.pro/sdks/cpp?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_id#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_id#request) · [Rust](https://mrpc.pro/sdks/rust?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_id#request) · [cURL](https://mrpc.pro/sdks/curl?lang=id&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_id#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/id.md) · [MCP](../../docs-mcp/guides/id.md)
