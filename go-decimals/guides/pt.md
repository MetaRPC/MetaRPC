# Como o Go trata 1.2300?

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

Os dois SDKs preservam os zeros finais. Uma resposta vazia indica que o valor está ausente. O valor 0 é um número. Nas solicitações, use ponto decimal e evite a notação científica.

Após baixar os módulos Go, o exemplo roda localmente sem chave nem conta. A MetaRPC aceita apenas contas de demonstração nesses dois provedores.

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

[Explorar as APIs](https://mrpc.pro/api?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_pt) · [Conectar uma conta de demonstração](https://mrpc.pro/start/api?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_pt)
