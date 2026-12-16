# تحقق من الوصول إلى MT4 أو MT5 أو Trade Copier في VS Code

**جرّب في المتصفح · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-ar%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-ar%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-ar%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-ar%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-ar%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-ar%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. احفظ الملف في مشروعك → `.vscode/metarpc.code-snippets`
2. افتح ملف كود فارغًا واكتب البادئة ثم اختر المقتطف المطابق. `mrpc-mt5` → `Ctrl+Space`
3. اضبط متغيرات البيئة خارج الكود. لا تلصق أي معلومات سرية في المقتطف.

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

يرسل المثال عند تشغيله طلبًا واحدًا للقراءة فقط ويعرض رمز حالة HTTP. استخدم حسابات تجريبية فقط مع cTrader وTradeLocker.

**401 / 403** · إذا تعذر الوصول، فتحقق من أن المفتاح يخص المنتج الصحيح وأن المنصة متصلة.

## أدلة الإعداد

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_ar) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_ar) · [Trade Copier](https://mrpc.pro/start/copier?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_ar) · [Cloud EA](https://mrpc.pro/start/ea?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_ar) · [API](https://mrpc.pro/api?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_ar#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_ar#request) · [Python](https://mrpc.pro/sdks/python?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_ar#request) · [Node.js](https://mrpc.pro/sdks/node?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_ar#request) · [Go](https://mrpc.pro/sdks/go?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_ar#request) · [Java](https://mrpc.pro/sdks/java?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_ar#request) · [C++](https://mrpc.pro/sdks/cpp?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_ar#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_ar#request) · [Rust](https://mrpc.pro/sdks/rust?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_ar#request) · [cURL](https://mrpc.pro/sdks/curl?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_ar#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/ar.md) · [MCP](../../docs-mcp/guides/ar.md)
