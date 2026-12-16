# การคัดลอกคำสั่งซื้อขาย MT5 · ภาษาไทย

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-th.apkg) · [PDF](../handouts/mt5-copier-th.pdf)

ใช้บัญชีทดลองเท่านั้น อาจมีค่าบริการคลาวด์

<details>
<summary>1. บัญชีใดส่งรายการต้นฉบับ</summary>

บัญชีหลักส่งรายการ และบัญชีผู้ติดตามรับสำเนา

[ดูวิดีโอภาษาไทย · 0:13](https://mrpc.pro/tutorials/console/copier-gui?lang=th&t=13&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=th_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. ล็อตคงที่เปลี่ยนตามปริมาณในบัญชีหลักหรือไม่</summary>

ไม่ แต่ละครั้งจะขอปริมาณที่กำหนดไว้ โดยยังต้องอยู่ในขอบเขตของโบรกเกอร์

[ดูวิดีโอภาษาไทย · 1:18](https://mrpc.pro/tutorials/console/copier-gui?lang=th&t=78&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=th_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. ข้อผิดพลาด 10019 ใน MT5 หมายถึงอะไร</summary>

เงินไม่เพียงพอสำหรับรายการนี้ ตรวจสอบมาร์จิ้นที่ใช้ได้ของผู้ติดตามและปริมาณที่ขอ TRADE_RETCODE_NO_MONEY

[ดูวิดีโอภาษาไทย · 2:07](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=th&t=127&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=th_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. ปริมาณที่ขอในบัญชีผู้ติดตามเป็นกี่เท่าของรายการต้นฉบับ  (0.01 → 100)</summary>

100 ÷ 0.01 = 10 000 ×  โบรกเกอร์ปฏิเสธคำขอ จึงไม่มีการเปิดสถานะ 100 ล็อตในบัญชีผู้ติดตาม

[ดูวิดีโอภาษาไทย · 2:39](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=th&t=159&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=th_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. การบันทึกล็อตคงที่ใหม่จะส่งคำสั่งที่ล้มเหลวซ้ำโดยอัตโนมัติหรือไม่</summary>

อย่าถือว่าจะส่งซ้ำ ตรวจสอบสถานะที่เปิดอยู่แล้วทดสอบด้วยคำสั่งเดโมใหม่ที่มีหมายเลขต่างออกไป

[ดูวิดีโอภาษาไทย · 5:51](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=th&t=351&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=th_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. หมายเลขตั๋วของทั้งสองบัญชีต้องตรงกันหรือไม่</summary>

ไม่ ให้หาบันทึกที่เชื่อมโยงกันแล้วตรวจสอบสัญลักษณ์ ทิศทาง และปริมาณที่จับคู่จริง

[ดูวิดีโอภาษาไทย · 6:17](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=th&t=377&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=th_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. สถานะของผู้ติดตามยังเปิดอยู่ได้ไหมเมื่อบัญชีหลักปิดสถานะแล้ว</summary>

ได้ หากเปิด Strict close การปิดสถานะหลักเพียงอย่างเดียวจะไม่ปิดสำเนา

[ดูวิดีโอภาษาไทย · 3:28](https://mrpc.pro/tutorials/console/copier-gui?lang=th&t=208&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=th_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. จะยืนยันได้อย่างไรว่าสำเนาปิดแล้ว</summary>

ตรวจสอบทั้งสองบัญชี รีเฟรชผลลัพธ์ แล้วเปิดรายละเอียดรายการที่เชื่อมโยงกันในรายการที่ปิดแล้ว

[ดูวิดีโอภาษาไทย · 7:32](https://mrpc.pro/tutorials/console/copier-gui?lang=th&t=452&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=th_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[ทดสอบการคัดลอกด้วยบัญชีทดลองสองบัญชี](../mt5-error-10019.md#th) · [Jupyter](../mt4-mt5-lots-th.ipynb)
