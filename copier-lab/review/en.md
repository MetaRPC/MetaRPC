# MT5 trade copier · English

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-en.apkg) · [PDF](../handouts/mt5-copier-en.pdf)

Demo accounts only. Cloud service charges may apply.

<details>
<summary>1. Which account sends the original trade?</summary>

The master sends it. The follower receives the copy.

[Watch in English · 0:09](https://mrpc.pro/tutorials/console/copier-gui?lang=en&t=9&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=en_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. Does a fixed lot scale with the master’s volume?</summary>

No. It requests the configured volume for each copy. Broker limits still apply.

[Watch in English · 1:11](https://mrpc.pro/tutorials/console/copier-gui?lang=en&t=71&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=en_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. What does MT5 error 10019 mean?</summary>

Insufficient funds for the requested trade. Check the follower’s available margin and requested volume. TRADE_RETCODE_NO_MONEY

[Watch in English · 1:36](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=en&t=96&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=en_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. How many times larger was the follower request than the master trade?  (0.01 → 100)</summary>

100 ÷ 0.01 = 10 000 ×  The broker rejected the request. The follower did not open a 100-lot position.

[Watch in English · 1:57](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=en&t=117&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=en_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. Does saving a new fixed lot automatically retry the failed trade?</summary>

Do not assume it does. Check open positions and use a fresh demo order with a new ticket.

[Watch in English · 4:33](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=en&t=273&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=en_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. Must the master and follower tickets match?</summary>

No. Match the linked records, then verify symbol, direction and actual volume.

[Watch in English · 4:52](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=en&t=292&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=en_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. Can the follower stay open when the master closes?</summary>

Yes. With Strict close enabled, the master closing alone does not close the follower.

[Watch in English · 3:18](https://mrpc.pro/tutorials/console/copier-gui?lang=en&t=198&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=en_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. How can you verify the copied close?</summary>

Check both accounts and expand the linked trade in the refreshed Closed results.

[Watch in English · 7:37](https://mrpc.pro/tutorials/console/copier-gui?lang=en&t=457&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=en_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[Test a copy on two demo accounts](../mt5-error-10019.md#en) · [Jupyter](../mt4-mt5-lots-en.ipynb)
