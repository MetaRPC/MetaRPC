# VS Code에서 MT4, MT5 또는 Trade Copier 접근 권한 확인

**브라우저에서 사용해 보기 · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-ko%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-ko%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-ko%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-ko%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-ko%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-ko%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. 프로젝트에 파일 저장 → `.vscode/metarpc.code-snippets`
2. 빈 소스 파일을 열고 접두사를 입력한 다음 해당 코드 조각을 선택하세요. `mrpc-mt5` → `Ctrl+Space`
3. 코드 외부에서 환경 변수를 설정하세요. 코드 조각에 비밀 정보를 붙여 넣지 마세요.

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

예제를 실행하면 읽기 전용 요청 한 건을 보내고 HTTP 상태 코드를 표시합니다. cTrader와 TradeLocker는 데모 계좌만 사용하세요.

**401 / 403** · 접근이 거부되면 제품에 맞는 키인지, 터미널이 연결되어 있는지 확인하세요.

## 설정 가이드

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_ko) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_ko) · [Trade Copier](https://mrpc.pro/start/copier?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_ko) · [Cloud EA](https://mrpc.pro/start/ea?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_ko) · [API](https://mrpc.pro/api?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_ko#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_ko#request) · [Python](https://mrpc.pro/sdks/python?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_ko#request) · [Node.js](https://mrpc.pro/sdks/node?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_ko#request) · [Go](https://mrpc.pro/sdks/go?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_ko#request) · [Java](https://mrpc.pro/sdks/java?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_ko#request) · [C++](https://mrpc.pro/sdks/cpp?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_ko#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_ko#request) · [Rust](https://mrpc.pro/sdks/rust?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_ko#request) · [cURL](https://mrpc.pro/sdks/curl?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_ko#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/ko.md) · [MCP](../../docs-mcp/guides/ko.md)
