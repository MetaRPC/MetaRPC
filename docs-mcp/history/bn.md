# MT4 · MT5 · Trade Copier — ইতিহাস দেখতে কোন আইডি লাগবে?

[Claude Code · MCP](README.md) · [SDK](../guides/bn.md) · [Python](../test_history.py)

এই টুলটি ডকুমেন্টেশনের স্থানীয় কপি পড়ে। এটি অ্যাকাউন্টে লগইন বা ট্রেড করতে পারে না। কখনো কী বা পাসওয়ার্ড লিখবেন না।

> শুধু lookup_method দিয়ে নিচের চারটি সারি তুলনা করুন এবং প্রতিটি আইডি কোথায় দিতে হবে তা বলুন। কোনো HTTP অনুরোধ পাঠাবেন না।

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

MT4 ও MT5-এ টার্মিনাল আইডি হেডারে দিতে হয়। কপিয়ারের ট্রেড লগ থেকে সাধারণ লগে গেলে কোয়েরি প্যারামিটার `copierId` থেকে `id` হয়। প্রশ্নে লগইন তথ্য দেবেন না।

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_bn) · [MT5](https://mrpc.pro/tutorials/console/history?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_bn) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_bn)
