# VS Code থেকে MT4, MT5 বা Trade Copier-এর অ্যাক্সেস যাচাই করুন

**ব্রাউজারে চেষ্টা করুন · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-bn%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-bn%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-bn%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-bn%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-bn%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-bn%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. আপনার প্রজেক্টে ফাইলটি সংরক্ষণ করুন → `.vscode/metarpc.code-snippets`
2. একটি খালি সোর্স ফাইল খুলে প্রিফিক্স লিখুন এবং মিল থাকা স্নিপেটটি বেছে নিন। `mrpc-mt5` → `Ctrl+Space`
3. কোডের বাইরে এনভায়রনমেন্ট ভেরিয়েবলগুলো সেট করুন। স্নিপেটে গোপন তথ্য পেস্ট করবেন না।

| API | VS Code | HTTP | Header |
| --- | --- | --- | --- |
| MT5 | `mrpc-mt5` | `GET /AccountSummary` | `APIKey` + `id` |
| MT4 | `mrpc-mt4` | `GET /AccountSummary` | `APIKey` + `id` |
| Trade Copier | `mrpc-copier` | `GET /CopiersByApiKey` | `ApiKey` |
| cTrader | `mrpc-ctrader` | `GET /AccountSummary` | `APIKey` + `id` |
| TradeLocker | `mrpc-tradelocker` | `GET /AccountSummary` | `APIKey` + `id` |
| Cloud EA | `mrpc-ea` | `GET /Account/Terminals` | `APIKey` |

- `APIKey` / `ApiKey` → `MRPC_API_KEY`
- `id` → `MRPC_TERMINAL_ID`

উদাহরণটি চালালে শুধু তথ্য পড়ার জন্য একটি অনুরোধ পাঠানো হয় এবং HTTP স্ট্যাটাস কোড দেখা যায়। cTrader ও TradeLocker-এর জন্য শুধু ডেমো অ্যাকাউন্ট ব্যবহার করুন।

**401 / 403** · অ্যাক্সেস না পেলে সঠিক পণ্যের কী ব্যবহার করছেন কি না এবং টার্মিনাল সংযুক্ত আছে কি না যাচাই করুন।

## সেটআপ নির্দেশিকা

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_bn) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_bn) · [Trade Copier](https://mrpc.pro/start/copier?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_bn) · [Cloud EA](https://mrpc.pro/start/ea?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_bn) · [API](https://mrpc.pro/api?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_bn#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_bn#request) · [Python](https://mrpc.pro/sdks/python?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_bn#request) · [Node.js](https://mrpc.pro/sdks/node?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_bn#request) · [Go](https://mrpc.pro/sdks/go?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_bn#request) · [Java](https://mrpc.pro/sdks/java?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_bn#request) · [C++](https://mrpc.pro/sdks/cpp?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_bn#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_bn#request) · [Rust](https://mrpc.pro/sdks/rust?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_bn#request) · [cURL](https://mrpc.pro/sdks/curl?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_bn#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/bn.md) · [MCP](../../docs-mcp/guides/bn.md)
