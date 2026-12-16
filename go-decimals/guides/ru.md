# Как Go обрабатывает 1.2300?

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

Оба SDK сохраняют нули в конце числа. Пустая строка в ответе означает, что значения нет. Ноль — это число. В запросах используйте десятичную точку и обычную запись без экспоненты.

После загрузки модулей Go пример работает локально без ключа и учётной записи. Для этих двух платформ MetaRPC поддерживает только демосчета.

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

[Изучить API](https://mrpc.pro/api?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_ru) · [Подключить демосчёт](https://mrpc.pro/start/api?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_ru)
