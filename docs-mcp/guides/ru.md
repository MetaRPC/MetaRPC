# Как найти методы API MT4 и MT5 без интернета

[MetaRPC · MCP](../README.md) · [Открыть руководство по MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_ru) · [Рассчитать объём копирования](https://mrpc.pro/tools/copier-sizing?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_ru)

Инструмент читает локальную копию документации. Он не подключается к счетам и не совершает сделки. Никогда не вводите ключи и пароли.

## AccountSummary · MT4 / MT5

> Сравни заголовки запроса AccountSummary для MT4 и MT5. Какое поле указывает на конкретный терминал?

```sh
python lookup.py --method AccountSummary --lang ru
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> Найди пример на Go для MT4 и руководство по работе с Trade Copier на Rust.

```sh
python lookup.py --product mt4 --sdk go --lang ru
python lookup.py --product copy --sdk rust --lang ru
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=ru&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_ru#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_ru#copier) · [Postman / Bruno](../../api-clients/guides/ru.md)
