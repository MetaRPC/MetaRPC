# Kiểm tra bảng điều khiển MT5 trong Node-RED

[↓ metarpc-vi.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-vi.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

Nhập tệp JSON vào vùng làm việc cục bộ trống. Kiểm tra luồng, nhấn Deploy, mở Debug rồi nhấn từng nút Inject một lần. Dữ liệu mẫu chỉ được xử lý trên máy. Không dán mật khẩu hoặc phản hồi thật.

Ví dụ MT5 có hai vị thế và không có lệnh chờ. Nếu thiếu danh sách, thông báo sẽ đi qua đầu ra thứ hai. Khi tạm dừng sao chép, tùy chọn sao chép lệnh chờ vẫn có thể bật. Danh sách thiết bị đầu cuối cuối cùng chưa đầy đủ.

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | Tóm tắt | `orderRecords: 2` |
| MT5 | Tóm tắt | `pendingOrders: 0, positions: 2` |
| MT5 · Thiếu danh sách | Kiểm tra | `incomplete_snapshot` |
| Trade Copier | Tóm tắt | `paused: true, copyPendingOrders: true` |
| cTrader | Tóm tắt | `"0.00" USD` |
| TradeLocker | Tóm tắt | `"1234.5600" EUR` |
| Cloud EA | Kiểm tra | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=vi&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_vi#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=vi&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_vi#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=vi&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_vi) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=vi&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_vi) · [Cloud EA](https://mrpc.pro/start/ea?lang=vi&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_vi)

[MT4 → MT5](../../migration/mt4-mt5-vi.ipynb) · [REST API](../../api-clients/guides/vi.md)
