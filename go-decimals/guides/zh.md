# Go 如何处理 1.2300？

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

两个 SDK 都会保留末尾的零。响应中的空字符串表示缺少数据，0 则是有效数值。请求中的小数必须使用英文句点，不能使用科学计数法。

下载 Go 模块后，即可在本地运行示例，无需密钥或账户。对于这两个平台，MetaRPC 目前仅支持模拟账户。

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

[查看 API](https://mrpc.pro/api?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_zh) · [连接模拟账户](https://mrpc.pro/start/api?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_zh)
