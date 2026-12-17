# Как проверить шесть API до подключения

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

Каждый запрос GET загружает открытое описание OpenAPI. Ключ и логин брокера не нужны. Проверка не создаёт платных подключений и не отправляет торговых поручений.

1. Импортируйте файл JSON в Postman, откройте папку `bruno` в Bruno или файл .http в своей среде разработки. Отправьте шесть запросов.
2. Найдите указанный путь в объекте `paths` и проверьте наличие операции get. Код HTTP 200 подтверждает только доступ к описанию. Чтобы оценить стоимость, выберите cTrader / TradeLocker и укажите ноль копировщиков, если пользуетесь только API.

### Postman · Newman · Какие заголовки нужны для запроса?

[Проверить шесть спецификаций API в Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-ru.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-ru.postman_collection.json
```

### Hoppscotch · Какие заголовки нужны для запроса?

Сохраните файл JSON и выполните команду ниже. 34 проверки охватывают шесть открытых спецификаций API. В MT4 и MT5 для `GET /AccountSummary` указана пара заголовков `APIKey` и `id`. В Trade Copier один из вариантов для `GET /CopiersByApiKey` — только заголовок `ApiKey`. Для этой проверки оставьте поля авторизации пустыми.

[metarpc-headers-ru.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-ru.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-ru.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ru.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ru.json)

Скачайте коллекцию YAML и импортируйте её в Insomnia. Выберите Public и выполните все шесть запросов. 22 проверки используют общедоступные описания API. По ссылке OpenAPI импортируются только запросы без тестов.

**Открыть в Insomnia**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ru.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ru.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ru.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ru.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ru.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ru.json)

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
