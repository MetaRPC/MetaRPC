# Как проверить шесть API до подключения

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

Каждый запрос GET загружает открытое описание OpenAPI. Ключ и логин брокера не нужны. Проверка не создаёт платных подключений и не отправляет торговых поручений.

1. Импортируйте файл JSON в Postman, откройте папку `bruno` в Bruno или файл .http в своей среде разработки. Отправьте шесть запросов.
2. Найдите указанный путь в объекте `paths` и проверьте наличие операции get. Код HTTP 200 подтверждает только доступ к описанию. Чтобы оценить стоимость, выберите cTrader / TradeLocker и укажите ноль копировщиков, если пользуетесь только API.

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

Где взять последнюю котировку? В MT4 найдите `GET /Quote`, а в MT5 — `GET /SymbolInfoTick`. Для потока тиков обе платформы описывают `GET /OnSymbolTick`. Пример читает только описания API.

```sh
dotnet run --file Compare.cs -- "*" ru
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [Выберите язык и API](https://mrpc.pro/api?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_ru#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [Выберите язык и API](https://mrpc.pro/api?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_ru#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [Калькулятор лотов для копирования сделок](https://mrpc.pro/tools/copier-sizing?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_ru) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [Калькулятор стоимости размещённых терминалов](https://mrpc.pro/tools/terminal-cost?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_ru) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [Калькулятор стоимости размещённых терминалов](https://mrpc.pro/tools/terminal-cost?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_ru) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_ru) |

## Примеры чтения данных

[C#](https://mrpc.pro/sdks/csharp?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_ru) · [C++](https://mrpc.pro/sdks/cpp?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_ru) · [Go](https://mrpc.pro/sdks/go?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_ru) · [Java](https://mrpc.pro/sdks/java?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_ru) · [Node.js](https://mrpc.pro/sdks/node?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_ru) · [Python](https://mrpc.pro/sdks/python?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_ru) · [Ruby](https://mrpc.pro/sdks/ruby?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_ru) · [Rust](https://mrpc.pro/sdks/rust?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_ru) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_ru#copier)

[Проверка соответствия символов брокера](https://mrpc.pro/tools/symbol-mapping?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_ru) · [Пинг до серверов брокеров](https://mrpc.pro/broker-ping?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_ru)
