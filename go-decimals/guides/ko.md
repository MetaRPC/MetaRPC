# Go에서 1.2300은 어떻게 처리되나요?

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

두 SDK 모두 끝의 0을 유지합니다. 응답의 빈 문자열은 값이 없다는 뜻이며 0은 숫자입니다. 요청에는 소수점으로 마침표를 사용하고 지수 표기법은 사용하지 마세요.

Go 모듈을 다운로드한 후에는 키나 계정 없이 로컬에서 예제를 실행할 수 있습니다. MetaRPC는 두 플랫폼에서 데모 계좌만 지원합니다.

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

[API 살펴보기](https://mrpc.pro/api?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_ko) · [데모 계좌 연결](https://mrpc.pro/start/api?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_ko)
