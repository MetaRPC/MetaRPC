# MT4 · MT5 · Trade Copier — 履歴の取得に必要な ID はどれですか？

[Claude Code · MCP](README.md) · [SDK](../guides/ja.md) · [Python](../test_history.py)

このツールはローカルの資料を参照します。口座へのログインや注文はできません。キーやパスワードを入力しないでください。

> lookup_method だけを使って次の 4 行を比較し、各 ID の指定場所を説明してください。HTTP リクエストは送信しないでください。

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

MT4 と MT5 では端末 ID をヘッダーに指定します。コピーツールで取引ログから一般ログに切り替えるときは、クエリパラメーターを `copierId` から `id` に変更します。プロンプトに認証情報を入力しないでください。

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_ja) · [MT5](https://mrpc.pro/tutorials/console/history?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_ja) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_ja)
