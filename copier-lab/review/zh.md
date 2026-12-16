# MT5 跟单 · 简体中文

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-zh.apkg) · [PDF](../handouts/mt5-copier-zh.pdf)

仅使用模拟账户。云服务可能产生费用。

<details>
<summary>1. 哪个账户发出原始交易？</summary>

主账户发出交易，跟单账户接收复制的交易。

[观看中文版 · 0:20](https://mrpc.pro/tutorials/console/copier-gui?lang=zh&t=20&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=zh_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. 固定手数会随主账户的交易量变化吗？</summary>

不会。每次跟单都请求设定的手数，仍受经纪商的交易量限制。

[观看中文版 · 1:39](https://mrpc.pro/tutorials/console/copier-gui?lang=zh&t=99&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=zh_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. MT5 错误 10019 表示什么？</summary>

资金不足以执行这笔交易。检查跟单账户的可用保证金和请求手数。 TRADE_RETCODE_NO_MONEY

[观看中文版 · 1:59](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=zh&t=119&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=zh_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. 跟单请求的手数是主账户成交手数的多少倍？  (0.01 → 100)</summary>

100 ÷ 0.01 = 10 000 ×  经纪商拒绝了请求。跟单账户并没有开出 100 手的持仓。

[观看中文版 · 2:26](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=zh&t=146&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=zh_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. 保存新的固定手数就会重试失败订单吗？</summary>

不要假定会自动重试。先检查现有持仓，再用新编号的模拟订单测试。

[观看中文版 · 5:21](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=zh&t=321&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=zh_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. 两个账户的订单号必须相同吗？</summary>

不必。找到关联记录，再核对品种、方向和实际成交手数。

[观看中文版 · 5:46](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=zh&t=346&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=zh_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. 主账户平仓后，跟单账户还能持仓吗？</summary>

可以。启用严格平仓（Strict close）后，仅主账户平仓不会触发跟单平仓。

[观看中文版 · 3:52](https://mrpc.pro/tutorials/console/copier-gui?lang=zh&t=232&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=zh_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. 怎样确认跟单也已平仓？</summary>

核对两个账户，刷新结果，在已平仓列表中展开关联交易查看详情。

[观看中文版 · 9:05](https://mrpc.pro/tutorials/console/copier-gui?lang=zh&t=545&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=zh_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[用两个模拟账户测试跟单](../mt5-error-10019.md#zh) · [Jupyter](../mt4-mt5-lots-zh.ipynb)
