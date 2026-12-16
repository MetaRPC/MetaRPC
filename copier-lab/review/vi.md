# Sao chép giao dịch MT5 · Tiếng Việt

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-vi.apkg) · [PDF](../handouts/mt5-copier-vi.pdf)

Chỉ sử dụng tài khoản demo. Dịch vụ đám mây có thể tính phí.

<details>
<summary>1. Tài khoản nào gửi giao dịch gốc?</summary>

Tài khoản chính gửi giao dịch và tài khoản theo dõi nhận bản sao.

[Xem bằng tiếng Việt · 0:11](https://mrpc.pro/tutorials/console/copier-gui?lang=vi&t=11&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=vi_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. Lot cố định có thay đổi theo khối lượng của tài khoản chính không?</summary>

Không. Mỗi bản sao yêu cầu khối lượng đã đặt. Giới hạn của nhà môi giới vẫn áp dụng.

[Xem bằng tiếng Việt · 1:17](https://mrpc.pro/tutorials/console/copier-gui?lang=vi&t=77&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=vi_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. Lỗi MT5 10019 có nghĩa là gì?</summary>

Không đủ tiền cho giao dịch này. Kiểm tra ký quỹ khả dụng của tài khoản theo dõi và khối lượng yêu cầu. TRADE_RETCODE_NO_MONEY

[Xem bằng tiếng Việt · 1:51](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=vi&t=111&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=vi_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. Khối lượng yêu cầu ở tài khoản theo dõi gấp mấy lần giao dịch gốc?  (0,01 → 100)</summary>

100 ÷ 0,01 = 10 000 ×  Nhà môi giới đã từ chối yêu cầu. Tài khoản theo dõi không mở vị thế 100 lot.

[Xem bằng tiếng Việt · 2:22](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=vi&t=142&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=vi_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. Đổi lot cố định có tự động gửi lại lệnh bị lỗi không?</summary>

Đừng mặc định như vậy. Kiểm tra vị thế đang mở rồi thử một lệnh demo mới có mã khác.

[Xem bằng tiếng Việt · 5:24](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=vi&t=324&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=vi_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. Mã lệnh ở hai tài khoản có phải giống nhau không?</summary>

Không. Tìm hai bản ghi liên kết rồi đối chiếu mã sản phẩm, hướng và khối lượng đã khớp.

[Xem bằng tiếng Việt · 5:48](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=vi&t=348&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=vi_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. Vị thế sao chép có thể vẫn mở sau khi vị thế chính đóng không?</summary>

Có. Khi bật Strict close, chỉ đóng vị thế chính sẽ không khiến bản sao đóng theo.

[Xem bằng tiếng Việt · 3:23](https://mrpc.pro/tutorials/console/copier-gui?lang=vi&t=203&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=vi_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. Làm sao xác nhận bản sao đã đóng?</summary>

Kiểm tra cả hai tài khoản, làm mới kết quả rồi mở chi tiết giao dịch liên kết trong danh sách đã đóng.

[Xem bằng tiếng Việt · 7:24](https://mrpc.pro/tutorials/console/copier-gui?lang=vi&t=444&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=vi_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[Thử sao chép trên hai tài khoản demo](../mt5-error-10019.md#vi) · [Jupyter](../mt4-mt5-lots-vi.ipynb)
