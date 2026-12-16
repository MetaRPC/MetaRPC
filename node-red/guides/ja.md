# Node-RED で MT5 のダッシュボードを確認する

[↓ metarpc-ja.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-ja.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

空のローカル作業領域に JSON を読み込みます。フローを確認して Deploy を押し、Debug を開いて各 Inject ボタンを一度ずつ押します。サンプルはローカルで処理されます。パスワードや実際の応答を貼り付けないでください。

MT5 の例では待機中の注文はゼロ、ポジションは二つです。リストが欠けるとメッセージは二番目の出力に送られます。コピーを一時停止しても待機注文のコピー設定は有効なままの場合があります。最後の端末一覧は不完全です。

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | 概要 | `orderRecords: 2` |
| MT5 | 概要 | `pendingOrders: 0, positions: 2` |
| MT5 · リストなし | 要確認 | `incomplete_snapshot` |
| Trade Copier | 概要 | `paused: true, copyPendingOrders: true` |
| cTrader | 概要 | `"0.00" USD` |
| TradeLocker | 概要 | `"1234.5600" EUR` |
| Cloud EA | 要確認 | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=ja&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_ja#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=ja&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_ja#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=ja&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_ja) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=ja&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_ja) · [Cloud EA](https://mrpc.pro/start/ea?lang=ja&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_ja)

[MT4 → MT5](../../migration/mt4-mt5-ja.ipynb) · [REST API](../../api-clients/guides/ja.md)
