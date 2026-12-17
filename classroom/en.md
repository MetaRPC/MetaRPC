# MetaRPC · English

[🌐 16](README.md) · [Moodle XML](metatrader-en.xml) · [OpenAPI](../api-clients/guides/en.md) · [MT5 · 10019](../copier-lab/review/en.md)

YouTube · [Embed video](videos/en.md) · HTML

MT5 · [Did the request finish?](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-en.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

Which HTTP headers does this operation require together?

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[Choose your language and API](https://mrpc.pro/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=en_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

Which single HTTP header is a documented option for this operation?

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=en&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=en_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

Which OpenAPI scheme describes the id header?

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[Hosted terminal cost calculator](https://mrpc.pro/tools/terminal-cost?lang=en&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=en_q3_0)

</details>

## 4. Cloud EA · platform = MT5

Which method lists EA accounts?

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=en&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=en_q4_0)

</details>

## 5. MT5

What does MT5 error 10019 mean?

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

Insufficient funds for the requested trade. Check the follower’s available margin and requested volume. TRADE_RETCODE_NO_MONEY

[Watch in English · 1:36](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=en&t=96&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=en_q5_0)

</details>

## 6. MT5

How many times larger was the follower request than the master trade?  (0.01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0.01 = 10 000 ×  The broker rejected the request. The follower did not open a 100-lot position.

[Watch in English · 1:57](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=en&t=117&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=en_q6_0) · [Trade copier lot-sizing calculator](https://mrpc.pro/tools/copier-sizing?lang=en&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=en_q6_1)

</details>
