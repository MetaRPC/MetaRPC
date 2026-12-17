# Kiểm tra sáu API trước khi kết nối

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

Mỗi yêu cầu GET tải xuống một tài liệu OpenAPI công khai. Bạn không cần khóa hay thông tin đăng nhập của nhà môi giới. Các bước này không mở kết nối tính phí và không đặt lệnh.

1. Nhập tệp JSON vào Postman, mở thư mục `bruno` trong Bruno hoặc mở tệp .http trong IDE. Gửi cả sáu yêu cầu.
2. Tìm đường dẫn trong bảng ở đối tượng `paths` và kiểm tra thao tác get. HTTP 200 chỉ xác nhận quyền truy cập tài liệu. Để ước tính chi phí, hãy chọn cTrader / TradeLocker và đặt số bộ sao chép bằng 0 nếu bạn chỉ dùng API.

### Postman · Newman · Yêu cầu này dùng những tiêu đề HTTP nào?

[Kiểm tra sáu định nghĩa API bằng Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-vi.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-vi.postman_collection.json
```

### Hoppscotch · Yêu cầu này dùng những tiêu đề HTTP nào?

Lưu tệp JSON và chạy lệnh bên dưới. 34 phép kiểm tra đọc sáu định nghĩa API công khai. Với MT4 và MT5, `GET /AccountSummary` dùng đồng thời `APIKey` và `id`. Với Trade Copier, `GET /CopiersByApiKey` có tùy chọn chỉ dùng tiêu đề `ApiKey`. Hãy để trống thông tin xác thực khi chạy kiểm tra này.

[metarpc-headers-vi.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-vi.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-vi.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/vi.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/vi.json)

Tải bộ sưu tập YAML và nhập vào Insomnia. Chọn Public rồi chạy cả sáu yêu cầu. 22 bài kiểm tra đọc các định nghĩa API công khai. Liên kết OpenAPI chỉ nhập yêu cầu, không kèm bài kiểm tra.

**Mở trong Insomnia**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/vi.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/vi.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/vi.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/vi.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/vi.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/vi.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

Lấy báo giá mới nhất ở đâu? Tìm `GET /Quote` trên MT4 và `GET /SymbolInfoTick` trên MT5. Cả hai API đều có `GET /OnSymbolTick` để nhận luồng tick. Ví dụ này chỉ đọc định nghĩa API.

```sh
dotnet run --file Compare.cs -- "*" vi
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [Chọn ngôn ngữ lập trình và API](https://mrpc.pro/api?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_vi#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [Chọn ngôn ngữ lập trình và API](https://mrpc.pro/api?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_vi#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [Công cụ tính lot cho bộ sao chép giao dịch](https://mrpc.pro/tools/copier-sizing?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_vi) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [Công cụ tính chi phí terminal lưu trữ](https://mrpc.pro/tools/terminal-cost?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_vi) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [Công cụ tính chi phí terminal lưu trữ](https://mrpc.pro/tools/terminal-cost?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_vi) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_vi) |

## Ví dụ chỉ đọc

[C#](https://mrpc.pro/sdks/csharp?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_vi) · [C++](https://mrpc.pro/sdks/cpp?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_vi) · [Go](https://mrpc.pro/sdks/go?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_vi) · [Java](https://mrpc.pro/sdks/java?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_vi) · [Node.js](https://mrpc.pro/sdks/node?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_vi) · [Python](https://mrpc.pro/sdks/python?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_vi) · [Ruby](https://mrpc.pro/sdks/ruby?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_vi) · [Rust](https://mrpc.pro/sdks/rust?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_vi) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_vi#copier)

[Công cụ kiểm tra ánh xạ mã nhà môi giới](https://mrpc.pro/tools/symbol-mapping?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_vi) · [Ping đến máy chủ sàn](https://mrpc.pro/broker-ping?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_vi)
