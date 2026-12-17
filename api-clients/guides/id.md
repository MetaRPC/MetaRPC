# Periksa enam API sebelum terhubung

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

Setiap GET mengunduh dokumen OpenAPI publik. Anda tidak memerlukan kunci atau login broker. Pengujian ini tidak membuka koneksi berbayar atau mengirim order.

1. Impor berkas JSON ke Postman, buka folder `bruno` di Bruno, atau buka berkas .http di IDE Anda. Kirim keenam permintaan.
2. Cari jalur pada tabel di dalam objek `paths` dan pastikan operasi `get` tersedia. HTTP 200 hanya mengonfirmasi akses ke spesifikasi. Untuk memperkirakan biaya, pilih cTrader / TradeLocker dan isi jumlah penyalin dengan nol jika hanya menggunakan API.

### Postman · Newman · Header apa yang digunakan permintaan ini?

[Periksa enam definisi API dengan Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-id.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-id.postman_collection.json
```

### Hoppscotch · Header apa yang digunakan permintaan ini?

Simpan berkas JSON dan jalankan perintah di bawah. Ada 34 pemeriksaan terhadap enam definisi API publik. Di MT4 dan MT5, `GET /AccountSummary` memakai `APIKey` dan `id` bersamaan. Di Trade Copier, salah satu opsi `GET /CopiersByApiKey` hanya memakai header `ApiKey`. Kosongkan kolom kredensial untuk pengujian ini.

[metarpc-headers-id.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-id.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-id.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/id.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/id.json)

Unduh koleksi YAML dan impor ke Insomnia. Pilih Public lalu jalankan keenam permintaan. Sebanyak 22 pengujian memeriksa definisi API publik. Tautan OpenAPI hanya mengimpor permintaan tanpa pengujian.

**Buka di Insomnia**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/id.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/id.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/id.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/id.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/id.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/id.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

Di mana Anda bisa melihat harga terbaru? Cari `GET /Quote` di MT4 dan `GET /SymbolInfoTick` di MT5. Kedua API menyediakan `GET /OnSymbolTick` untuk menerima aliran tick. Contoh ini hanya membaca definisi API.

```sh
dotnet run --file Compare.cs -- "*" id
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [Pilih bahasa pemrograman dan API](https://mrpc.pro/api?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_id#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [Pilih bahasa pemrograman dan API](https://mrpc.pro/api?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_id#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [Kalkulator ukuran lot penyalin transaksi](https://mrpc.pro/tools/copier-sizing?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_id) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [Kalkulator biaya terminal terkelola](https://mrpc.pro/tools/terminal-cost?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_id) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [Kalkulator biaya terminal terkelola](https://mrpc.pro/tools/terminal-cost?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_id) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_id) |

## Contoh hanya baca

[C#](https://mrpc.pro/sdks/csharp?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_id) · [C++](https://mrpc.pro/sdks/cpp?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_id) · [Go](https://mrpc.pro/sdks/go?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_id) · [Java](https://mrpc.pro/sdks/java?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_id) · [Node.js](https://mrpc.pro/sdks/node?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_id) · [Python](https://mrpc.pro/sdks/python?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_id) · [Ruby](https://mrpc.pro/sdks/ruby?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_id) · [Rust](https://mrpc.pro/sdks/rust?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_id) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_id#copier)

[Pemeriksa pemetaan simbol broker](https://mrpc.pro/tools/symbol-mapping?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_id) · [Ping server broker](https://mrpc.pro/broker-ping?lang=id&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_id)
