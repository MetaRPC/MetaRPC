# Go で 1.2300 はどう扱われますか？

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

どちらの SDK も末尾のゼロを保持します。応答の空文字列は値がないことを示し、0 は数値を表します。リクエストでは小数点にピリオドを使い、指数表記は避けてください。

Go モジュールをダウンロードすれば、キーやアカウントなしでローカル実行できます。この 2 つのプラットフォームで MetaRPC が対応するのはデモ口座のみです。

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

[API を確認する](https://mrpc.pro/api?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_ja) · [デモ口座を接続する](https://mrpc.pro/start/api?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_ja)
