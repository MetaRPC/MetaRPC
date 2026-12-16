# Bagaimana Go menangani 1.2300?

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

Kedua SDK mempertahankan nol di akhir angka. String kosong pada respons berarti nilainya tidak tersedia. Nol adalah nilai numerik. Gunakan titik desimal dalam permintaan dan hindari notasi ilmiah.

Setelah mengunduh modul Go, jalankan contoh ini secara lokal tanpa kunci atau akun. MetaRPC hanya mendukung akun demo untuk kedua platform ini.

```sh
go mod download
go test ./...
go run .
```

| Go | `Dec` → `Text` | `Text` |
| --- | --- | --- |
| `"1.2300"` | `"1.2300"` | `"1.2300"` |
| `"0"` | `"0"` | `"0"` |
| `""` | `rejected` | `missing` |
| `"1e3"` | `rejected` | `"1e3"` |
| `"1,5"` | `rejected` | `rejected` |

```sh
go run . 0.00000001 9007199254740993.01 1E-7
```

[Jelajahi API](https://mrpc.pro/api?lang=id&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_id) · [Hubungkan akun demo](https://mrpc.pro/start/api?lang=id&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_id)
