# MetaRPC · Français

[🌐 16](README.md) · [Moodle XML](metatrader-fr.xml) · [OpenAPI](../api-clients/guides/fr.md) · [MT5 · 10019](../copier-lab/review/fr.md)

YouTube · [Intégrer la vidéo](videos/fr.md) · HTML

MT5 · [La demande a-t-elle abouti ?](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-fr.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

Quels en-têtes HTTP cette opération exige-t-elle ensemble ?

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[Choisissez votre langage et votre API](https://mrpc.pro/api?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=fr_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

Quel en-tête HTTP peut être utilisé seul pour cette opération ?

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=fr_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

Quel schéma OpenAPI décrit l’en-tête id ?

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[Calculateur de coût des terminaux hébergés](https://mrpc.pro/tools/terminal-cost?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=fr_q3_0)

</details>

## 4. Cloud EA · platform = MT5

Quelle méthode liste les comptes EA ?

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=fr_q4_0)

</details>

## 5. MT5

Que signifie l’erreur MT5 10019 ?

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

Les fonds sont insuffisants. Vérifiez la marge disponible du suiveur et le volume demandé. TRADE_RETCODE_NO_MONEY

[Voir en français · 1:52](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=fr&t=112&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=fr_q5_0)

</details>

## 6. MT5

Par combien le volume demandé au suiveur a-t-il été multiplié ?  (0,01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0,01 = 10 000 ×  Le courtier a refusé la demande. Aucune position de 100 lots ne s’est ouverte sur le compte suiveur.

[Voir en français · 2:19](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=fr&t=139&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=fr_q6_0) · [Calculateur de lots pour copieur de trades](https://mrpc.pro/tools/copier-sizing?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=fr_q6_1)

</details>
