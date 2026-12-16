# MetaRPC · Справочник API · Русский

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ru.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ru.tgz) · [SHA-256](../SHA256SUMS)

Скопируйте адрес XML-ленты в Dash или Zeal. Для просмотра в браузере распакуйте архив TGZ и откройте

`MetaRPC_ru.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ru.xml
```

Инструмент читает локальную копию документации. Он не подключается к счетам и не совершает сделки. Никогда не вводите ключи и пароли.

## Примеры

```http
GET /AccountSummary
```

| API | Аутентификация |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

Знак + объединяет обязательные поля, а | разделяет варианты. Символ ∅ означает, что схема не указана. По возможности используйте заголовки и сверяйтесь с OpenAPI перед отправкой запроса.

Проверьте условия передачи параметров и права доступа в полной спецификации.

**cTrader · TradeLocker** — Только демо

[← MetaRPC · 16](../README.md) · [Открыть в браузере ↗](https://mrpc.pro/api?lang=ru&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_ru#sdk-directory)
