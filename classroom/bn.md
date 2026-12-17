# MetaRPC · বাংলা

[🌐 16](README.md) · [Moodle XML](metatrader-bn.xml) · [OpenAPI](../api-clients/guides/bn.md) · [MT5 · 10019](../copier-lab/review/bn.md)

YouTube · [ভিডিও এম্বেড করুন](videos/bn.md) · HTML

MT5 · [অনুরোধটি কি সম্পন্ন হয়েছে?](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-bn.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

এই অপারেশনের জন্য কোন HTTP হেডারগুলো একসঙ্গে দিতে হবে?

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[আপনার প্রোগ্রামিং ভাষা ও API বেছে নিন](https://mrpc.pro/api?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=bn_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

ডকুমেন্টেশন অনুযায়ী এই অপারেশনে কোন HTTP হেডারটি একাই ব্যবহার করা যায়?

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=bn_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

কোন OpenAPI নিরাপত্তা স্কিমটি id হেডারের বর্ণনা দেয়?

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[হোস্টেড টার্মিনাল খরচ ক্যালকুলেটর](https://mrpc.pro/tools/terminal-cost?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=bn_q3_0)

</details>

## 4. Cloud EA · platform = MT5

কোন মেথডে EA অ্যাকাউন্টের তালিকা পাওয়া যায়?

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=bn_q4_0)

</details>

## 5. MT5

MT5 ত্রুটি 10019 কী বোঝায়?

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

ট্রেডের জন্য যথেষ্ট অর্থ নেই। ফলোয়ারের ফ্রি মার্জিন ও অনুরোধ করা পরিমাণ দেখুন। TRADE_RETCODE_NO_MONEY

[বাংলায় দেখুন · 2:31](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=bn&t=151&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=bn_q5_0)

</details>

## 6. MT5

ফলোয়ারের জন্য চাওয়া পরিমাণ মূল ট্রেডের কত গুণ ছিল?  (0.01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0.01 = 10 000 ×  ব্রোকার অনুরোধ প্রত্যাখ্যান করেছে। ফলোয়ারের অ্যাকাউন্টে 100 লটের পজিশন খোলেনি।

[বাংলায় দেখুন · 3:05](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=bn&t=185&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=bn_q6_0) · [ট্রেড কপিয়ার লট ক্যালকুলেটর](https://mrpc.pro/tools/copier-sizing?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=bn_q6_1)

</details>
