# MetaRPC · 中文

[🌐 16](README.md) · [Moodle XML](metatrader-zh.xml) · [OpenAPI](../api-clients/guides/zh.md) · [MT5 · 10019](../copier-lab/review/zh.md)

YouTube · [嵌入视频](videos/zh.md) · HTML

MT5 · [请求完成了吗？](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-zh.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

此操作必须同时提供哪些 HTTP 请求头？

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[选择编程语言和 API](https://mrpc.pro/api?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=zh_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

根据文档，哪个 HTTP 请求头可单独用于此操作？

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=zh_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

哪个 OpenAPI 安全方案描述了 id 请求头？

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[托管终端费用计算器](https://mrpc.pro/tools/terminal-cost?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=zh_q3_0)

</details>

## 4. Cloud EA · platform = MT5

哪个方法列出 EA 账户？

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=zh_q4_0)

</details>

## 5. MT5

MT5 错误 10019 表示什么？

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

资金不足以执行这笔交易。检查跟单账户的可用保证金和请求手数。 TRADE_RETCODE_NO_MONEY

[观看中文版 · 1:59](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=zh&t=119&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=zh_q5_0)

</details>

## 6. MT5

跟单请求的手数是主账户成交手数的多少倍？  (0.01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0.01 = 10 000 ×  经纪商拒绝了请求。跟单账户并没有开出 100 手的持仓。

[观看中文版 · 2:26](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=zh&t=146&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=zh_q6_0) · [交易复制器手数计算器](https://mrpc.pro/tools/copier-sizing?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=zh_q6_1)

</details>
