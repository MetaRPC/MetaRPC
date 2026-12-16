# MT5 の取引コピー · 日本語

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-ja.apkg) · [PDF](../handouts/mt5-copier-ja.pdf)

デモ口座のみを使用してください。クラウド利用料が発生する場合があります。

<details>
<summary>1. 元の取引を送るのはどちらの口座ですか？</summary>

マスター口座が送り、フォロワー口座がコピーを受け取ります。

[日本語で見る · 0:12](https://mrpc.pro/tutorials/console/copier-gui?lang=ja&t=12&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ja_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. 固定ロットはマスターの取引量に応じて変わりますか？</summary>

いいえ。毎回設定した数量を要求します。ブローカーの数量制限も適用されます。

[日本語で見る · 1:23](https://mrpc.pro/tutorials/console/copier-gui?lang=ja&t=83&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ja_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. MT5 のエラー 10019 は何を意味しますか？</summary>

注文に必要な資金が不足しています。フォロワーの余剰証拠金と注文数量を確認します。 TRADE_RETCODE_NO_MONEY

[日本語で見る · 2:22](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ja&t=142&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ja_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. フォロワーの注文数量はマスターの約定数量の何倍でしたか？  (0.01 → 100)</summary>

100 ÷ 0.01 = 10 000 ×  注文は拒否されました。フォロワーに100ロットのポジションは開かれていません。

[日本語で見る · 2:53](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ja&t=173&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ja_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. 固定ロットを変更すると失敗した注文が再送されますか？</summary>

自動再送を前提にせず、保有ポジションを確認し、別のチケットの新しいデモ注文で試します。

[日本語で見る · 6:37](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ja&t=397&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ja_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. 両口座のチケット番号は一致する必要がありますか？</summary>

いいえ。関連付けられた記録から銘柄、売買方向、約定数量を照合します。

[日本語で見る · 7:08](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ja&t=428&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ja_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. マスターが決済してもコピーが残ることはありますか？</summary>

はい。Strict close が有効な場合、マスターの決済だけではコピーは決済されません。

[日本語で見る · 3:58](https://mrpc.pro/tutorials/console/copier-gui?lang=ja&t=238&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ja_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. コピーの決済をどう確認しますか？</summary>

両方の口座を確認し、結果を更新して決済済みの一覧から関連取引の詳細を開きます。

[日本語で見る · 8:46](https://mrpc.pro/tutorials/console/copier-gui?lang=ja&t=526&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ja_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[2つのデモ口座でコピーをテスト](../mt5-error-10019.md#ja) · [Jupyter](../mt4-mt5-lots-ja.ipynb)
