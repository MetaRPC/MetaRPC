# VS Code میں MT4، MT5 یا Trade Copier تک رسائی چیک کریں

**براؤزر میں آزمائیں · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-ur%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-ur%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-ur%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-ur%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-ur%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-ur%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. فائل اپنے پروجیکٹ میں محفوظ کریں → `.vscode/metarpc.code-snippets`
2. ایک خالی سورس فائل کھولیں، سابقہ ٹائپ کریں اور متعلقہ کوڈ کا ٹکڑا منتخب کریں۔ `mrpc-mt5` → `Ctrl+Space`
3. ماحولیاتی متغیرات کو کوڈ سے باہر سیٹ کریں۔ کوڈ میں خفیہ معلومات چسپاں نہ کریں۔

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

مثال چلانے پر صرف ڈیٹا پڑھنے کی ایک درخواست بھیجی جاتی ہے اور HTTP اسٹیٹس کوڈ دکھایا جاتا ہے۔ cTrader اور TradeLocker کے لیے صرف ڈیمو اکاؤنٹ استعمال کریں۔

**401 / 403** · اگر رسائی نہ ملے تو دیکھیں کہ کلید درست پروڈکٹ کی ہے اور ٹرمینل منسلک ہے۔

## سیٹ اپ کی ہدایات

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_ur) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_ur) · [Trade Copier](https://mrpc.pro/start/copier?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_ur) · [Cloud EA](https://mrpc.pro/start/ea?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_ur) · [API](https://mrpc.pro/api?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_ur#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_ur#request) · [Python](https://mrpc.pro/sdks/python?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_ur#request) · [Node.js](https://mrpc.pro/sdks/node?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_ur#request) · [Go](https://mrpc.pro/sdks/go?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_ur#request) · [Java](https://mrpc.pro/sdks/java?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_ur#request) · [C++](https://mrpc.pro/sdks/cpp?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_ur#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_ur#request) · [Rust](https://mrpc.pro/sdks/rust?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_ur#request) · [cURL](https://mrpc.pro/sdks/curl?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_ur#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/ur.md) · [MCP](../../docs-mcp/guides/ur.md)
