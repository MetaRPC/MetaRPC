# MetaRPC · Türkçe

[🌐 16](README.md) · [Moodle XML](metatrader-tr.xml) · [OpenAPI](../api-clients/guides/tr.md) · [MT5 · 10019](../copier-lab/review/tr.md)

YouTube · [Videoyu yerleştir](videos/tr.md) · HTML

MT5 · [İstek tamamlandı mı?](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-tr.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

Bu işlem için hangi HTTP başlıkları birlikte gereklidir?

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[Dilinizi ve API’nizi seçin](https://mrpc.pro/api?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=tr_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

Belgelere göre bu işlemde hangi HTTP başlığı tek başına kullanılabilir?

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=tr_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

Hangi OpenAPI güvenlik şeması id başlığını tanımlar?

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[Barındırılan terminal maliyet hesaplayıcısı](https://mrpc.pro/tools/terminal-cost?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=tr_q3_0)

</details>

## 4. Cloud EA · platform = MT5

Hangi yöntem EA hesaplarını listeler?

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=tr_q4_0)

</details>

## 5. MT5

MT5 hata kodu 10019 ne anlama gelir?

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

İşlem için yeterli kaynak yoktur. Takipçinin serbest teminatını ve istenen hacmi kontrol edin. TRADE_RETCODE_NO_MONEY

[Türkçe izle · 2:03](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=tr&t=123&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=tr_q5_0)

</details>

## 6. MT5

Takipçide istenen hacim ana işlem hacminin kaç katıydı?  (0,01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0,01 = 10 000 ×  Aracı kurum talebi reddetti. Takipçide 100 lotluk pozisyon açılmadı.

[Türkçe izle · 2:31](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=tr&t=151&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=tr_q6_0) · [İşlem kopyalayıcı lot hesaplayıcısı](https://mrpc.pro/tools/copier-sizing?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=tr_q6_1)

</details>
