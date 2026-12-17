# MetaRPC · Tiếng Việt

[🌐 16](README.md) · [Moodle XML](metatrader-vi.xml) · [OpenAPI](../api-clients/guides/vi.md) · [MT5 · 10019](../copier-lab/review/vi.md)

YouTube · [Nhúng video](videos/vi.md) · HTML

MT5 · [Yêu cầu đã hoàn tất chưa?](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-vi.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

Thao tác này yêu cầu gửi đồng thời các tiêu đề HTTP nào?

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[Chọn ngôn ngữ lập trình và API](https://mrpc.pro/api?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=vi_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

Theo tài liệu, tiêu đề HTTP nào có thể dùng riêng cho thao tác này?

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=vi_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

Sơ đồ bảo mật OpenAPI nào mô tả tiêu đề id?

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[Công cụ tính chi phí terminal lưu trữ](https://mrpc.pro/tools/terminal-cost?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=vi_q3_0)

</details>

## 4. Cloud EA · platform = MT5

Phương thức nào liệt kê các tài khoản EA?

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=vi_q4_0)

</details>

## 5. MT5

Lỗi MT5 10019 có nghĩa là gì?

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

Không đủ tiền cho giao dịch này. Kiểm tra ký quỹ khả dụng của tài khoản theo dõi và khối lượng yêu cầu. TRADE_RETCODE_NO_MONEY

[Xem bằng tiếng Việt · 1:51](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=vi&t=111&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=vi_q5_0)

</details>

## 6. MT5

Khối lượng yêu cầu ở tài khoản theo dõi gấp mấy lần giao dịch gốc?  (0,01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0,01 = 10 000 ×  Nhà môi giới đã từ chối yêu cầu. Tài khoản theo dõi không mở vị thế 100 lot.

[Xem bằng tiếng Việt · 2:22](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=vi&t=142&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=vi_q6_0) · [Công cụ tính lot cho bộ sao chép giao dịch](https://mrpc.pro/tools/copier-sizing?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=vi_q6_1)

</details>
