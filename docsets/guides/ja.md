# MetaRPC · API リファレンス · 日本語

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ja.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ja.tgz) · [SHA-256](../SHA256SUMS)

XML フィードの URL を Dash または Zeal に貼り付けます。ブラウザで閲覧する場合は、TGZ ファイルを展開し、次のファイルを開きます。

`MetaRPC_ja.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ja.xml
```

このツールはローカルの資料を参照します。口座へのログインや注文はできません。キーやパスワードを入力しないでください。

## サンプル

```http
GET /AccountSummary
```

| API | 認証 |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

「+」は両方の項目が必要なことを示し、「|」は選択肢を区切ります。∅ は認証方式が未指定です。可能な限りヘッダーを使用し、送信前に OpenAPI 定義を確認してください。

条件付きの入力項目と権限は完全な仕様書で確認してください。

**cTrader · TradeLocker** — デモ専用

[← MetaRPC · 16](../README.md) · [オンラインで開く ↗](https://mrpc.pro/api?lang=ja&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_ja#sdk-directory)
