# What happens to 1.2300 in Go?

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

Both SDKs keep the trailing zeros. An empty reply means the value is missing. A reply of 0 is a number. The request input must use a decimal point and cannot use scientific notation.

This example runs locally without a key or account after the Go modules download. MetaRPC supports demo accounts only for these two providers.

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

[Explore the APIs](https://mrpc.pro/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_en) · [Connect a demo account](https://mrpc.pro/start/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_en)
