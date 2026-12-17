# MetaRPC · 日本語

[🌐 16](README.md) · [Moodle XML](metatrader-ja.xml) · [OpenAPI](../api-clients/guides/ja.md) · [MT5 · 10019](../copier-lab/review/ja.md)

YouTube · [動画を埋め込む](videos/ja.md) · HTML

MT5 · [リクエストは完了した？](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-ja.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

この操作で同時に必要な HTTP ヘッダーはどれですか？

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[言語とAPIを選ぶ](https://mrpc.pro/api?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ja_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

この操作で単独で使用できると記載されている HTTP ヘッダーはどれですか？

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ja_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

id ヘッダーを定義する OpenAPI のセキュリティスキームはどれですか？

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[ホスト型ターミナル費用計算ツール](https://mrpc.pro/tools/terminal-cost?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ja_q3_0)

</details>

## 4. Cloud EA · platform = MT5

EA 口座の一覧を取得するメソッドはどれですか？

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ja_q4_0)

</details>

## 5. MT5

MT5 のエラー 10019 は何を意味しますか？

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

注文に必要な資金が不足しています。フォロワーの余剰証拠金と注文数量を確認します。 TRADE_RETCODE_NO_MONEY

[日本語で見る · 2:22](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ja&t=142&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ja_q5_0)

</details>

## 6. MT5

フォロワーの注文数量はマスターの約定数量の何倍でしたか？  (0.01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0.01 = 10 000 ×  注文は拒否されました。フォロワーに100ロットのポジションは開かれていません。

[日本語で見る · 2:53](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ja&t=173&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ja_q6_0) · [取引コピーのロット計算ツール](https://mrpc.pro/tools/copier-sizing?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ja_q6_1)

</details>
