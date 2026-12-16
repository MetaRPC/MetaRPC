# Kiểm tra quyền truy cập MT4, MT5 hoặc Trade Copier trong VS Code

**Thử trên trình duyệt · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-vi%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-vi%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-vi%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-vi%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-vi%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-vi%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. Lưu tệp vào dự án → `.vscode/metarpc.code-snippets`
2. Mở một tệp mã nguồn trống, nhập tiền tố rồi chọn đoạn mã tương ứng. `mrpc-mt5` → `Ctrl+Space`
3. Đặt các biến môi trường bên ngoài mã. Không dán thông tin bí mật vào đoạn mã.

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

Khi chạy, ví dụ gửi một yêu cầu chỉ đọc và in mã trạng thái HTTP. Chỉ dùng tài khoản demo cho cTrader và TradeLocker.

**401 / 403** · Nếu truy cập thất bại, hãy kiểm tra xem khóa có đúng với sản phẩm và thiết bị đầu cuối đã kết nối chưa.

## Hướng dẫn thiết lập

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_vi) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_vi) · [Trade Copier](https://mrpc.pro/start/copier?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_vi) · [Cloud EA](https://mrpc.pro/start/ea?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_vi) · [API](https://mrpc.pro/api?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_vi#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_vi#request) · [Python](https://mrpc.pro/sdks/python?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_vi#request) · [Node.js](https://mrpc.pro/sdks/node?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_vi#request) · [Go](https://mrpc.pro/sdks/go?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_vi#request) · [Java](https://mrpc.pro/sdks/java?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_vi#request) · [C++](https://mrpc.pro/sdks/cpp?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_vi#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_vi#request) · [Rust](https://mrpc.pro/sdks/rust?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_vi#request) · [cURL](https://mrpc.pro/sdks/curl?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_vi#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/vi.md) · [MCP](../../docs-mcp/guides/vi.md)
