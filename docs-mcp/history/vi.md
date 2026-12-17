# MT4 · MT5 · Trade Copier — Cần ID nào để xem lịch sử?

[Claude Code · MCP](README.md) · [SDK](../guides/vi.md) · [Python](../test_history.py)

Công cụ đọc bản sao tài liệu trên máy. Công cụ không thể đăng nhập hay đặt lệnh. Không nhập khóa hoặc mật khẩu.

> Chỉ dùng lookup_method để so sánh bốn dòng dưới đây và cho biết vị trí của từng ID. Không gửi yêu cầu HTTP.

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

Với MT4 và MT5, ID của terminal nằm trong tiêu đề HTTP. Khi chuyển từ nhật ký giao dịch sang nhật ký chung của bộ sao chép, tham số truy vấn đổi từ `copierId` thành `id`. Không nhập thông tin đăng nhập vào câu hỏi.

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_vi) · [MT5](https://mrpc.pro/tutorials/console/history?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_vi) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_vi)
