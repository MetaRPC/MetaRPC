# MetaRPC · Español

[🌐 16](README.md) · [Moodle XML](metatrader-es.xml) · [OpenAPI](../api-clients/guides/es.md) · [MT5 · 10019](../copier-lab/review/es.md)

YouTube · [Insertar vídeo](videos/es.md) · HTML

MT5 · [¿Se completó la solicitud?](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-es.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

¿Qué cabeceras HTTP exige esta operación en conjunto?

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[Elige tu lenguaje y API](https://mrpc.pro/api?lang=es&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=es_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

¿Qué cabecera HTTP se admite por sí sola para esta operación?

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=es&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=es_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

¿Qué esquema de OpenAPI describe la cabecera id?

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[Calculadora de costes de terminales alojados](https://mrpc.pro/tools/terminal-cost?lang=es&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=es_q3_0)

</details>

## 4. Cloud EA · platform = MT5

¿Qué método lista las cuentas de EA?

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=es&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=es_q4_0)

</details>

## 5. MT5

¿Qué significa el error 10019 de MT5?

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

Faltan fondos para la operación. Revisa el margen disponible de la seguidora y el volumen solicitado. TRADE_RETCODE_NO_MONEY

[Ver en español · 2:14](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=es&t=134&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=es_q5_0)

</details>

## 6. MT5

¿Cuántas veces mayor fue el volumen solicitado en la seguidora?  (0,01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0,01 = 10 000 ×  El bróker rechazó la solicitud. No se abrió una posición de 100 lotes.

[Ver en español · 2:44](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=es&t=164&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=es_q6_0) · [Calculadora de lotes para copiadores de operaciones](https://mrpc.pro/tools/copier-sizing?lang=es&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=es_q6_1)

</details>
