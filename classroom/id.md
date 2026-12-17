# MetaRPC · Bahasa Indonesia

[🌐 16](README.md) · [Moodle XML](metatrader-id.xml) · [OpenAPI](../api-clients/guides/id.md) · [MT5 · 10019](../copier-lab/review/id.md)

YouTube · [Sematkan video](videos/id.md) · HTML

MT5 · [Apakah permintaan selesai?](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-id.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

Header HTTP apa saja yang wajib dikirim bersamaan untuk operasi ini?

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[Pilih bahasa pemrograman dan API](https://mrpc.pro/api?lang=id&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=id_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

Menurut dokumentasi, header HTTP mana yang bisa digunakan sendiri untuk operasi ini?

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=id&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=id_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

Skema keamanan OpenAPI mana yang menjelaskan header id?

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[Kalkulator biaya terminal terkelola](https://mrpc.pro/tools/terminal-cost?lang=id&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=id_q3_0)

</details>

## 4. Cloud EA · platform = MT5

Metode mana yang menampilkan daftar akun EA?

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=id&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=id_q4_0)

</details>

## 5. MT5

Apa arti kesalahan MT5 10019?

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

Dana tidak cukup untuk transaksi tersebut. Periksa margin bebas pengikut dan volume yang diminta. TRADE_RETCODE_NO_MONEY

[Tonton dalam bahasa Indonesia · 1:59](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=id&t=119&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=id_q5_0)

</details>

## 6. MT5

Berapa kali lipat volume yang diminta pengikut dibandingkan transaksi master?  (0,01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0,01 = 10 000 ×  Broker menolak permintaan itu. Posisi 100 lot tidak terbuka di akun pengikut.

[Tonton dalam bahasa Indonesia · 2:26](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=id&t=146&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=id_q6_0) · [Kalkulator ukuran lot penyalin transaksi](https://mrpc.pro/tools/copier-sizing?lang=id&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=id_q6_1)

</details>
