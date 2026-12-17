# MT4 と MT5 の API メソッドをオフラインで調べる

[MetaRPC · MCP](../README.md) · [MT4 ガイドを見る](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_ja) · [コピー先のロット数を計算する](https://mrpc.pro/tools/copier-sizing?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_ja)

このツールはローカルの資料を参照します。口座へのログインや注文はできません。キーやパスワードを入力しないでください。

## VS Code で使う MetaTrader ドキュメントの MCP サーバー

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> MT4 と MT5 の価格取得メソッドを比較してください。それぞれに必要なヘッダーは何ですか。リクエストは送信せずにパスを示してください。

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**MT5 コンソールの動画ガイド**](https://mrpc.pro/tutorials/console/workflow?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_ja) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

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

## エディターでリクエストを確認する

[**インストール** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

インストール前にプラグインの内容を確認し、リクエストから機密情報を取り除いてください。アシスタントが外部サーバーでテキストを処理する場合があります。

> MT5 の `GET /AccountSummary` に `ApiKey` ヘッダーだけを設定しました。何が足りませんか？ Trade Copier の `GET /CopiersByApiKey` と比較し、送信せずに両方の `C#` の例を見せてください。

MT5 では端末を識別する `id` ヘッダーも必要です。コピアーの一覧取得には `ApiKey` だけで十分です。大文字と小文字を変えても不足しているヘッダーは追加されません。

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_ja#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_ja#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### Gemini CLI でレートの読み取りを確認する

[インストールと確認](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

製品名だけを指定してください。Gemini はリモートで入力を処理する場合があります。認証情報は入力しないでください。

```text
/metarpc:quotes MT4 MT5 日本語
/metarpc:headers MT5 Trade Copier 日本語
/metarpc:sdk ct rust 日本語
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

最初のレートのスプレッドは 0.0002 です。次のレートには Ask がないため、ゼロで補わず、スプレッドは不明として扱います。

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_ja#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_ja) · [Cloud EA](https://mrpc.pro/start/ea?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_ja)
