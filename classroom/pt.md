# MetaRPC · Português

[🌐 16](README.md) · [Moodle XML](metatrader-pt.xml) · [OpenAPI](../api-clients/guides/pt.md) · [MT5 · 10019](../copier-lab/review/pt.md)

YouTube · [Incorporar vídeo](videos/pt.md) · HTML

MT5 · [A solicitação foi concluída?](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-pt.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

Quais cabeçalhos HTTP são obrigatórios em conjunto nesta operação?

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[Escolha a linguagem e a API](https://mrpc.pro/api?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=pt_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

Qual cabeçalho HTTP pode ser usado sozinho nesta operação?

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=pt_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

Qual esquema OpenAPI descreve o cabeçalho id?

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[Calculadora de custos de terminais hospedados](https://mrpc.pro/tools/terminal-cost?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=pt_q3_0)

</details>

## 4. Cloud EA · platform = MT5

Qual método lista as contas de EA?

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=pt_q4_0)

</details>

## 5. MT5

O que significa o erro 10019 no MT5?

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

Saldo ou margem insuficiente para essa operação. Confira a margem disponível na seguidora e o volume solicitado. TRADE_RETCODE_NO_MONEY

[Assistir em português · 2:12](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=pt&t=132&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=pt_q5_0)

</details>

## 6. MT5

Quantas vezes o volume solicitado na seguidora superou o da conta principal?  (0,01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0,01 = 10 000 ×  A corretora recusou a solicitação. A seguidora não abriu uma posição de 100 lotes.

[Assistir em português · 2:41](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=pt&t=161&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=pt_q6_0) · [Calculadora de lotes para copiadores de operações](https://mrpc.pro/tools/copier-sizing?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=pt_q6_1)

</details>
