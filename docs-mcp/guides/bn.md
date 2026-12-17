# অফলাইনে MT4 ও MT5 এর API মেথড খুঁজুন

[MetaRPC · MCP](../README.md) · [MT4 নির্দেশিকা খুলুন](https://mrpc.pro/tutorials/console/mt4-workflow?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_bn) · [কপি করার লটের পরিমাণ হিসাব করুন](https://mrpc.pro/tools/copier-sizing?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_bn)

এই টুলটি ডকুমেন্টেশনের স্থানীয় কপি পড়ে। এটি অ্যাকাউন্টে লগইন বা ট্রেড করতে পারে না। কখনো কী বা পাসওয়ার্ড লিখবেন না।

## VS Code-এ MetaTrader নথির জন্য MCP সার্ভার

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> MT4 ও MT5-এ দাম জানার পদ্ধতি দুটির তুলনা করুন। কোনটির জন্য কোন হেডার দরকার? অনুরোধ না পাঠিয়ে পাথ দেখান।

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**MT5 কনসোলের ভিডিও নির্দেশিকা**](https://mrpc.pro/tutorials/console/workflow?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_bn) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

## AccountSummary · MT4 / MT5

> MT4 ও MT5 এর AccountSummary অনুরোধের হেডার তুলনা করুন। কোন ফিল্ডটি টার্মিনাল শনাক্ত করে?

```sh
python lookup.py --method AccountSummary --lang bn
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> MT4 এর জন্য Go উদাহরণ এবং Trade Copier এর জন্য Rust নির্দেশিকা খুঁজুন।

```sh
python lookup.py --product mt4 --sdk go --lang bn
python lookup.py --product copy --sdk rust --lang bn
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=bn&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_bn#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_bn#copier) · [Postman / Bruno](../../api-clients/guides/bn.md)

## MCP সার্ভার ছাড়াই কোডিং সহকারী ব্যবহার করুন

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · ফোল্ডারটি যাচাই করে আপনার সহকারীর স্কিল ডিরেক্টরিতে কপি করুন। এই প্রশ্নটি করে দেখুন।

> MT5 আর Trade Copier-এর `GET /AccountSummary` তুলনা করুন। কোনটির জন্য টার্মিনাল আইডি দরকার? Java দিয়ে MT5-এর উদাহরণ দেখান।

[MT5-এর Java উদাহরণ দেখুন](https://mrpc.pro/sdks/java?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_bn#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)

## এডিটরে অনুরোধ পরীক্ষা করুন

[**ইনস্টলেশন** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

ইনস্টল করার আগে প্লাগইনের ফাইলগুলো দেখুন। অনুরোধ থেকে ব্যক্তিগত তথ্য সরিয়ে দিন। সহকারী দূরবর্তী সার্ভারে লেখা প্রক্রিয়া করতে পারে।

> MT5-এর `GET /AccountSummary` অনুরোধে শুধু `ApiKey` হেডার দিয়েছি। কী বাদ পড়েছে? Trade Copier-এর `GET /CopiersByApiKey`-এর সঙ্গে তুলনা করে অনুরোধ না পাঠিয়ে দুটির `C#` উদাহরণ দেখান।

MT5-এর জন্য টার্মিনাল শনাক্ত করতে `id` হেডারও লাগে। কপিয়ারের তালিকার জন্য শুধু `ApiKey` যথেষ্ট। বড় বা ছোট হাতের অক্ষর বদলালে অনুপস্থিত হেডার যোগ হয় না।

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_bn#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_bn#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### Gemini CLI দিয়ে দর পড়ার পদ্ধতি যাচাই করুন

[ইনস্টল ও যাচাই](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

শুধু পণ্যের নাম দিন। Gemini দূরবর্তী সার্ভারে আপনার অনুরোধ প্রক্রিয়া করতে পারে। পাসওয়ার্ড বা কী দেবেন না।

```text
/metarpc:quotes MT4 MT5 বাংলা
/metarpc:headers MT5 Trade Copier বাংলা
/metarpc:sdk ct rust বাংলা
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

প্রথম দরের স্প্রেড 0.0002। দ্বিতীয়টিতে ask মূল্য নেই। স্প্রেড অজানা রাখুন, শূন্য বসাবেন না।

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_bn#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_bn) · [Cloud EA](https://mrpc.pro/start/ea?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_bn)
