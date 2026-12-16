# Проверка доступа к MT4, MT5 и Trade Copier в VS Code

**Открыть в браузере · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-ru%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-ru%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-ru%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-ru%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-ru%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-ru%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. Сохраните файл в проекте → `.vscode/metarpc.code-snippets`
2. Откройте пустой файл исходного кода, введите префикс и выберите нужный фрагмент. `mrpc-mt5` → `Ctrl+Space`
3. Задайте переменные окружения вне кода. Не вставляйте секретные данные в пример.

| API | VS Code | HTTP | Header |
| --- | --- | --- | --- |
| MT5 | `mrpc-mt5` | `GET /AccountSummary` | `APIKey` + `id` |
| MT4 | `mrpc-mt4` | `GET /AccountSummary` | `APIKey` + `id` |
| Trade Copier | `mrpc-copier` | `GET /CopiersByApiKey` | `ApiKey` |
| cTrader | `mrpc-ctrader` | `GET /AccountSummary` | `APIKey` + `id` |
| TradeLocker | `mrpc-tradelocker` | `GET /AccountSummary` | `APIKey` + `id` |
| Cloud EA | `mrpc-ea` | `GET /Account/Terminals` | `APIKey` |

- `APIKey` / `ApiKey` → `MRPC_API_KEY`
- `id` → `MRPC_TERMINAL_ID`

При запуске пример отправляет один запрос на чтение и выводит код HTTP. Для cTrader и TradeLocker используйте только демосчета.

**401 / 403** · Если доступ отклонён, проверьте, что ключ соответствует продукту, а терминал подключён.

## Инструкции по настройке

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_ru) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_ru) · [Trade Copier](https://mrpc.pro/start/copier?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_ru) · [Cloud EA](https://mrpc.pro/start/ea?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_ru) · [API](https://mrpc.pro/api?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_ru#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_ru#request) · [Python](https://mrpc.pro/sdks/python?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_ru#request) · [Node.js](https://mrpc.pro/sdks/node?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_ru#request) · [Go](https://mrpc.pro/sdks/go?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_ru#request) · [Java](https://mrpc.pro/sdks/java?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_ru#request) · [C++](https://mrpc.pro/sdks/cpp?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_ru#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_ru#request) · [Rust](https://mrpc.pro/sdks/rust?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_ru#request) · [cURL](https://mrpc.pro/sdks/curl?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_ru#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/ru.md) · [MCP](../../docs-mcp/guides/ru.md)
