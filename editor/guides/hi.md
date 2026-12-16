# VS Code में MT4, MT5 या Trade Copier का ऐक्सेस जाँचें

**ब्राउज़र में आज़माएँ · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-hi%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-hi%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-hi%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-hi%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-hi%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-hi%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. फ़ाइल को अपने प्रोजेक्ट में सहेजें → `.vscode/metarpc.code-snippets`
2. एक खाली सोर्स फ़ाइल खोलें, प्रीफ़िक्स लिखें और उससे मेल खाने वाला स्निपेट चुनें। `mrpc-mt5` → `Ctrl+Space`
3. इन एनवायरनमेंट वेरिएबल को कोड के बाहर सेट करें। स्निपेट में गोपनीय जानकारी न डालें।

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

उदाहरण चलाने पर सिर्फ़ डेटा पढ़ने के लिए एक अनुरोध जाता है और HTTP स्टेटस कोड दिखता है। cTrader और TradeLocker के लिए केवल डेमो खाते इस्तेमाल करें।

**401 / 403** · ऐक्सेस न मिले तो जाँचें कि कुंजी सही प्रोडक्ट की है और टर्मिनल कनेक्ट है।

## सेटअप गाइड

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_hi) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_hi) · [Trade Copier](https://mrpc.pro/start/copier?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_hi) · [Cloud EA](https://mrpc.pro/start/ea?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_hi) · [API](https://mrpc.pro/api?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_hi#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_hi#request) · [Python](https://mrpc.pro/sdks/python?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_hi#request) · [Node.js](https://mrpc.pro/sdks/node?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_hi#request) · [Go](https://mrpc.pro/sdks/go?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_hi#request) · [Java](https://mrpc.pro/sdks/java?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_hi#request) · [C++](https://mrpc.pro/sdks/cpp?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_hi#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_hi#request) · [Rust](https://mrpc.pro/sdks/rust?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_hi#request) · [cURL](https://mrpc.pro/sdks/curl?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_hi#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/hi.md) · [MCP](../../docs-mcp/guides/hi.md)
