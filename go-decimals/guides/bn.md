# Go কীভাবে 1.2300 মানটি ব্যবহার করে?

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

দুটি SDK শেষের শূন্যগুলো ধরে রাখে। উত্তরে খালি স্ট্রিং মানে তথ্য পাওয়া যায়নি। শূন্য একটি সংখ্যা। অনুরোধে দশমিকের জন্য বিন্দু ব্যবহার করুন এবং বৈজ্ঞানিক রূপ এড়িয়ে চলুন।

Go মডিউল ডাউনলোড করার পর কোনো কী বা অ্যাকাউন্ট ছাড়াই নিজের কম্পিউটারে উদাহরণটি চালাতে পারবেন। এই দুটি প্ল্যাটফর্মে MetaRPC শুধু ডেমো অ্যাকাউন্ট সমর্থন করে।

```sh
go mod download
go test ./...
go run .
```

| Go | `Dec` → `Text` | `Text` |
| --- | --- | --- |
| `"1.2300"` | `"1.2300"` | `"1.2300"` |
| `"0"` | `"0"` | `"0"` |
| `""` | `rejected` | `missing` |
| `"1e3"` | `rejected` | `"1e3"` |
| `"1,5"` | `rejected` | `rejected` |

```sh
go run . 0.00000001 9007199254740993.01 1E-7
```

[API দেখুন](https://mrpc.pro/api?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_bn) · [ডেমো অ্যাকাউন্ট যুক্ত করুন](https://mrpc.pro/start/api?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_bn)
