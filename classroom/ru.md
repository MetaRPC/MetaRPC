# MetaRPC · Русский

[🌐 16](README.md) · [Moodle XML](metatrader-ru.xml) · [OpenAPI](../api-clients/guides/ru.md) · [MT5 · 10019](../copier-lab/review/ru.md)

YouTube · [Встроить видео](videos/ru.md) · HTML

MT5 · [Запрос выполнен?](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-ru.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

Какие HTTP-заголовки эта операция требует одновременно?

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[Выберите язык и API](https://mrpc.pro/api?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ru_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

Какой HTTP-заголовок документация разрешает использовать отдельно для этой операции?

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ru_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

Какая схема OpenAPI описывает заголовок id?

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[Калькулятор стоимости размещённых терминалов](https://mrpc.pro/tools/terminal-cost?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ru_q3_0)

</details>

## 4. Cloud EA · platform = MT5

Какой метод возвращает список счетов EA?

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ru_q4_0)

</details>

## 5. MT5

Что означает ошибка MT5 10019?

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

Недостаточно средств для сделки. Проверьте свободную маржу на ведомом счёте и запрошенный объём. TRADE_RETCODE_NO_MONEY

[Смотреть на русском · 1:57](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ru&t=117&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ru_q5_0)

</details>

## 6. MT5

Во сколько раз запрошенный объём на ведомом счёте превысил исходный?  (0,01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0,01 = 10 000 ×  Брокер отклонил запрос. Позиция на 100 лотов не открылась.

[Смотреть на русском · 2:23](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ru&t=143&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ru_q6_0) · [Калькулятор лотов для копирования сделок](https://mrpc.pro/tools/copier-sizing?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ru_q6_1)

</details>
