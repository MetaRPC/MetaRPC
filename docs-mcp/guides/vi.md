# Tra cứu các phương thức API của MT4 và MT5 khi ngoại tuyến

[MetaRPC · MCP](../README.md) · [Mở hướng dẫn MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_vi) · [Tính khối lượng sao chép](https://mrpc.pro/tools/copier-sizing?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_vi)

Công cụ đọc bản sao tài liệu trên máy. Công cụ không thể đăng nhập hay đặt lệnh. Không nhập khóa hoặc mật khẩu.

## Máy chủ MCP tra cứu tài liệu MetaTrader trong VS Code

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> So sánh các phương thức lấy báo giá của MT4 và MT5. Mỗi phương thức cần những tiêu đề HTTP nào? Hiển thị đường dẫn mà không gửi yêu cầu.

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**Video hướng dẫn dùng bảng điều khiển MT5**](https://mrpc.pro/tutorials/console/workflow?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_vi) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

## AccountSummary · MT4 / MT5

> So sánh các tiêu đề yêu cầu AccountSummary của MT4 và MT5. Trường nào xác định thiết bị đầu cuối?

```sh
python lookup.py --method AccountSummary --lang vi
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> Tìm ví dụ Go cho MT4 và hướng dẫn Rust cho Trade Copier.

```sh
python lookup.py --product mt4 --sdk go --lang vi
python lookup.py --product copy --sdk rust --lang vi
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=vi&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_vi#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_vi#copier) · [Postman / Bruno](../../api-clients/guides/vi.md)

## Dùng trợ lý lập trình mà không cần máy chủ MCP

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · Kiểm tra nội dung rồi sao chép cả thư mục vào thư mục kỹ năng của trợ lý. Hãy thử câu hỏi sau.

> So sánh `GET /AccountSummary` của MT5 và Trade Copier. Bên nào yêu cầu ID thiết bị đầu cuối? Hãy cho tôi xem ví dụ MT5 bằng Java.

[Xem ví dụ MT5 bằng Java](https://mrpc.pro/sdks/java?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_vi#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)

## Kiểm tra yêu cầu trong trình soạn thảo

[**Cài đặt** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

Xem nội dung tiện ích trước khi cài đặt. Xóa dữ liệu riêng tư khỏi yêu cầu. Trợ lý có thể xử lý văn bản trên máy chủ từ xa.

> Tôi gọi `GET /AccountSummary` trên MT5 chỉ với tiêu đề `ApiKey`. Còn thiếu gì? Hãy so sánh với `GET /CopiersByApiKey` của Trade Copier và cho tôi hai ví dụ `C#` mà không gửi yêu cầu.

MT5 cần thêm tiêu đề `id` chứa mã thiết bị đầu cuối. Để lấy danh sách bộ sao chép, chỉ cần `ApiKey`. Đổi chữ hoa và chữ thường không bổ sung tiêu đề còn thiếu.

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_vi#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_vi#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### Kiểm tra cách đọc báo giá trong Gemini CLI

[Cài đặt và kiểm tra](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

Chỉ nhập tên sản phẩm. Gemini có thể xử lý lời nhắc trên máy chủ từ xa. Đừng nhập thông tin đăng nhập.

```text
/metarpc:quotes MT4 MT5 Tiếng Việt
/metarpc:headers MT5 Trade Copier Tiếng Việt
/metarpc:sdk ct rust Tiếng Việt
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

Báo giá đầu tiên có chênh lệch 0,0002. Báo giá thứ hai thiếu giá bán (ask). Hãy để chênh lệch ở trạng thái chưa xác định, đừng thay bằng số 0.

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_vi#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_vi) · [Cloud EA](https://mrpc.pro/start/ea?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_vi)
