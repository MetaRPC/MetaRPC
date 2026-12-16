# অফলাইনে MT4 ও MT5 এর API মেথড খুঁজুন

[MetaRPC · MCP](../README.md) · [MT4 নির্দেশিকা খুলুন](https://mrpc.pro/tutorials/console/mt4-workflow?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_bn) · [কপি করার লটের পরিমাণ হিসাব করুন](https://mrpc.pro/tools/copier-sizing?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_bn)

এই টুলটি ডকুমেন্টেশনের স্থানীয় কপি পড়ে। এটি অ্যাকাউন্টে লগইন বা ট্রেড করতে পারে না। কখনো কী বা পাসওয়ার্ড লিখবেন না।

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
