# MT4 と MT5 の API メソッドをオフラインで調べる

[MetaRPC · MCP](../README.md) · [MT4 ガイドを見る](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_ja) · [コピー先のロット数を計算する](https://mrpc.pro/tools/copier-sizing?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_ja)

このツールはローカルの資料を参照します。口座へのログインや注文はできません。キーやパスワードを入力しないでください。

## AccountSummary · MT4 / MT5

> MT4 と MT5 の AccountSummary のリクエストヘッダーを比較し、端末を識別する項目を教えてください。

```sh
python lookup.py --method AccountSummary --lang ja
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> MT4 の Go サンプルと Trade Copier の Rust ガイドを探してください。

```sh
python lookup.py --product mt4 --sdk go --lang ja
python lookup.py --product copy --sdk rust --lang ja
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=ja&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_ja#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_ja#copier) · [Postman / Bruno](../../api-clients/guides/ja.md)

## MCP サーバーなしでコーディング支援を使う

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · フォルダーの内容を確認し、アシスタントのスキル用ディレクトリにコピーします。次の質問を試してみてください。

> MT5 と Trade Copier の `GET /AccountSummary` を比較してください。端末 ID が必要なのはどちらですか。MT5 の Java の例も見せてください。

[MT5 の Java サンプルを見る](https://mrpc.pro/sdks/java?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_ja#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)
