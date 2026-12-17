# 接続前に6つのAPIを確認する

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

各 GET リクエストは公開の OpenAPI 仕様書を取得します。API キーやブローカーのログイン情報は不要です。有料の接続や発注は行いません。

1. Postman に JSON ファイルをインポートするか、Bruno で `bruno` フォルダーを開くか、IDE で .http ファイルを開きます。6つのリクエストを送信します。
2. `paths` オブジェクトで表のパスを探し、get 操作があることを確認します。HTTP 200 は仕様書を取得できたことだけを示します。料金の見積もりでは cTrader / TradeLocker を選び、API のみを使う場合はコピアの数を 0 にします。

### Postman · Newman · このリクエストで使うヘッダーは？

[6 件の API 定義を確認 · Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-ja.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-ja.postman_collection.json
```

### Hoppscotch · このリクエストで使うヘッダーは？

JSON ファイルを保存し、下のコマンドを実行します。6 件の公開 API 定義を対象に 34 項目を確認します。MT4 と MT5 の `GET /AccountSummary` では `APIKey` と `id` を併用します。Trade Copier の `GET /CopiersByApiKey` では `ApiKey` ヘッダーだけを使う方法も選べます。このテストでは認証情報を空欄にしてください。

[metarpc-headers-ja.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-ja.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-ja.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ja.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ja.json)

YAML コレクションをダウンロードして Insomnia にインポートします。Public を選び、6 件のリクエストをすべて実行します。22 項目のテストで公開 API 定義を確認できます。OpenAPI リンクからはテストを含まないリクエストのみをインポートできます。

**Insomnia で開く**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ja.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ja.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ja.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ja.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ja.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ja.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

最新の価格を取得するには、MT4 では `GET /Quote`、MT5 では `GET /SymbolInfoTick` を探します。ティックのストリーミングにはどちらも `GET /OnSymbolTick` を使えます。この例では API 定義だけを読み取ります。

```sh
dotnet run --file Compare.cs -- "*" ja
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [言語とAPIを選ぶ](https://mrpc.pro/api?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_ja#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [言語とAPIを選ぶ](https://mrpc.pro/api?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_ja#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [取引コピーのロット計算ツール](https://mrpc.pro/tools/copier-sizing?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_ja) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [ホスト型ターミナル費用計算ツール](https://mrpc.pro/tools/terminal-cost?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_ja) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [ホスト型ターミナル費用計算ツール](https://mrpc.pro/tools/terminal-cost?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_ja) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_ja) |

## 読み取り専用の例

[C#](https://mrpc.pro/sdks/csharp?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_ja) · [C++](https://mrpc.pro/sdks/cpp?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_ja) · [Go](https://mrpc.pro/sdks/go?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_ja) · [Java](https://mrpc.pro/sdks/java?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_ja) · [Node.js](https://mrpc.pro/sdks/node?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_ja) · [Python](https://mrpc.pro/sdks/python?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_ja) · [Ruby](https://mrpc.pro/sdks/ruby?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_ja) · [Rust](https://mrpc.pro/sdks/rust?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_ja) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_ja#copier)

[ブローカー銘柄マッピング確認ツール](https://mrpc.pro/tools/symbol-mapping?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_ja) · [ブローカーサーバーのPing値](https://mrpc.pro/broker-ping?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_ja)
