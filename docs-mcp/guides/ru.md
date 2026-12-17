# Как найти методы API MT4 и MT5 без интернета

[MetaRPC · MCP](../README.md) · [Открыть руководство по MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_ru) · [Рассчитать объём копирования](https://mrpc.pro/tools/copier-sizing?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_ru)

Инструмент читает локальную копию документации. Он не подключается к счетам и не совершает сделки. Никогда не вводите ключи и пароли.

## MCP-сервер для работы с документацией MetaTrader в VS Code

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> Сравни методы получения котировок в MT4 и MT5. Какие заголовки нужны для каждого из них? Покажи пути без отправки запросов.

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**Видео о работе с консолью MT5**](https://mrpc.pro/tutorials/console/workflow?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_ru) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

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

## Помощник программиста без сервера MCP

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · Проверьте содержимое папки и скопируйте её в каталог навыков вашего помощника. Попробуйте такой запрос.

> Сравни `GET /AccountSummary` в MT5 и Trade Copier. Где нужен идентификатор терминала? Покажи пример для MT5 на Java.

[Посмотреть пример MT5 на Java](https://mrpc.pro/sdks/java?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_ru#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)

## Проверка запроса в редакторе

[**Установка** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

Перед установкой изучите файлы плагина. Удалите из запроса личные данные и секреты. Ваш помощник может обрабатывать текст на удалённом сервере.

> В MT5 у меня `GET /AccountSummary` только с заголовком `ApiKey`. Чего не хватает? Сравни с `GET /CopiersByApiKey` в Trade Copier. Покажи оба примера на `C#` без отправки запросов.

Для MT5 нужен ещё заголовок `id` с идентификатором терминала. Для списка копировщиков достаточно `ApiKey`. Смена регистра букв не добавит недостающий заголовок.

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_ru#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_ru#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### Проверка чтения котировок в Gemini CLI

[Установка и проверка](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

Укажите только названия продуктов. Gemini может обработать запрос на удалённом сервере. Не вводите ключи и пароли.

```text
/metarpc:quotes MT4 MT5 Русский
/metarpc:headers MT5 Trade Copier Русский
/metarpc:sdk ct rust Русский
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

В первой котировке спред равен 0,0002. Во второй нет цены ask. Оставьте спред неопределённым, не подставляйте ноль.

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_ru#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_ru) · [Cloud EA](https://mrpc.pro/start/ea?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_ru)
