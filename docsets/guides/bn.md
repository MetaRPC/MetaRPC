# MetaRPC · API রেফারেন্স · বাংলা

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_bn.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_bn.tgz) · [SHA-256](../SHA256SUMS)

XML ফিডের ঠিকানা Dash বা Zeal-এ পেস্ট করুন। ব্রাউজারে পড়তে TGZ ফাইলটি আনপ্যাক করে এই ফাইলটি খুলুন।

`MetaRPC_bn.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_bn.xml
```

এই টুলটি ডকুমেন্টেশনের স্থানীয় কপি পড়ে। এটি অ্যাকাউন্টে লগইন বা ট্রেড করতে পারে না। কখনো কী বা পাসওয়ার্ড লিখবেন না।

## উদাহরণ

```http
GET /AccountSummary
```

| API | পরিচয় যাচাই |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

+ দিয়ে যুক্ত দুটি ফিল্ডই প্রয়োজন। | চিহ্নটি বিকল্পগুলো আলাদা করে। ∅ মানে পদ্ধতি উল্লেখ করা হয়নি। সম্ভব হলে হেডার ব্যবহার করুন এবং অনুরোধ পাঠানোর আগে OpenAPI দেখুন।

শর্তসাপেক্ষ ইনপুট ও অনুমতির জন্য সম্পূর্ণ স্পেসিফিকেশন দেখুন।

**cTrader · TradeLocker** — শুধু ডেমো

[← MetaRPC · 16](../README.md) · [অনলাইনে খুলুন ↗](https://mrpc.pro/api?lang=bn&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_bn#sdk-directory)
