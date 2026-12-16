# Go xử lý 1.2300 như thế nào?

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

Cả hai SDK đều giữ các số 0 ở cuối. Chuỗi rỗng trong phản hồi có nghĩa là thiếu giá trị. Số 0 là một giá trị số. Trong yêu cầu, hãy dùng dấu chấm thập phân và tránh ký hiệu khoa học.

Sau khi tải các mô-đun Go, bạn có thể chạy ví dụ trên máy mà không cần khóa hay tài khoản. MetaRPC chỉ hỗ trợ tài khoản demo trên hai nền tảng này.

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

[Khám phá API](https://mrpc.pro/api?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_vi) · [Kết nối tài khoản demo](https://mrpc.pro/start/api?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_vi)
