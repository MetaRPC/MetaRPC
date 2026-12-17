# Cari metode API MT4 dan MT5 secara luring

[MetaRPC · MCP](../README.md) · [Buka panduan MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=id&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_id) · [Hitung volume yang disalin](https://mrpc.pro/tools/copier-sizing?lang=id&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_id)

Alat ini membaca salinan dokumentasi lokal. Alat ini tidak dapat masuk ke akun atau mengirim order. Jangan masukkan kunci atau kata sandi.

## Server MCP dokumentasi MetaTrader untuk VS Code

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> Bandingkan metode untuk melihat harga di MT4 dan MT5. Header apa yang diperlukan masing-masing metode? Tampilkan jalurnya tanpa mengirim permintaan.

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**Panduan konsol MT5**](https://mrpc.pro/tutorials/console/workflow?lang=id&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_id) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

## AccountSummary · MT4 / MT5

> Bandingkan header permintaan AccountSummary di MT4 dan MT5. Kolom mana yang mengidentifikasi terminal?

```sh
python lookup.py --method AccountSummary --lang id
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> Cari contoh Go untuk MT4 dan panduan Rust untuk Trade Copier.

```sh
python lookup.py --product mt4 --sdk go --lang id
python lookup.py --product copy --sdk rust --lang id
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=id&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_id#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=id&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_id#copier) · [Postman / Bruno](../../api-clients/guides/id.md)

## Gunakan asisten pemrograman tanpa server MCP

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · Periksa isi folder lalu salin folder itu ke direktori keterampilan asisten. Coba pertanyaan berikut.

> Bandingkan `GET /AccountSummary` pada MT5 dan Trade Copier. Mana yang memerlukan ID terminal? Tampilkan contoh MT5 dalam Java.

[Lihat contoh MT5 dalam Java](https://mrpc.pro/sdks/java?lang=id&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_id#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)

## Periksa permintaan di editor

[**Pemasangan** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

Tinjau isi plugin sebelum memasangnya. Hapus data pribadi dari permintaan. Asisten Anda mungkin memproses teks di server jarak jauh.

> Saya memakai `GET /AccountSummary` di MT5 hanya dengan header `ApiKey`. Apa yang kurang? Bandingkan dengan `GET /CopiersByApiKey` di Trade Copier. Tunjukkan kedua contoh `C#` tanpa mengirim permintaan.

MT5 juga memerlukan header `id` untuk mengidentifikasi terminal. Untuk daftar penyalin, `ApiKey` saja sudah cukup. Mengubah huruf besar atau kecil tidak menambahkan header yang hilang.

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=id&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_id#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=id&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_id#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### Periksa pembacaan harga di Gemini CLI

[Pemasangan dan pemeriksaan](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

Gunakan nama produk saja. Gemini dapat memproses permintaan di server jarak jauh. Jangan masukkan kredensial.

```text
/metarpc:quotes MT4 MT5 Bahasa Indonesia
/metarpc:headers MT5 Trade Copier Bahasa Indonesia
/metarpc:sdk ct rust Bahasa Indonesia
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

Selisih harga pertama adalah 0,0002. Harga kedua tidak memiliki nilai ask. Biarkan selisihnya tidak diketahui dan jangan isi dengan nol.

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=id&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_id#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=id&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_id) · [Cloud EA](https://mrpc.pro/start/ea?lang=id&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_id)
