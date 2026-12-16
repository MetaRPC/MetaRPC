# MetaRPC · Tài liệu API · Tiếng Việt

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_vi.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_vi.tgz) · [SHA-256](../SHA256SUMS)

Sao chép URL nguồn cấp XML vào Dash hoặc Zeal. Để xem trên trình duyệt, hãy giải nén tệp TGZ và mở

`MetaRPC_vi.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_vi.xml
```

Công cụ đọc bản sao tài liệu trên máy. Công cụ không thể đăng nhập hay đặt lệnh. Không nhập khóa hoặc mật khẩu.

## Ví dụ

```http
GET /AccountSummary
```

| API | Xác thực |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

Dấu + nối các trường bắt buộc dùng cùng nhau. Dấu | phân tách các phương án. ∅ nghĩa là chưa nêu cách xác thực. Ưu tiên tiêu đề yêu cầu và kiểm tra OpenAPI trước khi gửi.

Xem thông số kỹ thuật đầy đủ để kiểm tra các trường bắt buộc theo điều kiện và quyền truy cập.

**cTrader · TradeLocker** — Chỉ dành cho tài khoản demo

[← MetaRPC · 16](../README.md) · [Mở trực tuyến ↗](https://mrpc.pro/api?lang=vi&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_vi#sdk-directory)
