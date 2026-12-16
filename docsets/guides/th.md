# MetaRPC · คู่มืออ้างอิง API · ไทย

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_th.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_th.tgz) · [SHA-256](../SHA256SUMS)

คัดลอก URL ฟีด XML ไปวางใน Dash หรือ Zeal หากต้องการใช้เบราว์เซอร์ ให้แตกไฟล์ TGZ แล้วเปิด

`MetaRPC_th.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_th.xml
```

เครื่องมือนี้อ่านสำเนาเอกสารในเครื่องเท่านั้น ไม่สามารถเข้าสู่บัญชีหรือส่งคำสั่งซื้อขายได้ ห้ามป้อนคีย์หรือรหัสผ่าน

## ตัวอย่าง

```http
GET /AccountSummary
```

| API | การยืนยันตัวตน |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

เครื่องหมาย + หมายถึงต้องใช้ทั้งสองฟิลด์ ส่วน | ใช้คั่นตัวเลือก และ ∅ หมายถึงไม่ได้ระบุวิธียืนยันตัวตน ควรใช้ส่วนหัวของคำขอและตรวจสอบ OpenAPI ก่อนส่ง

ตรวจสอบข้อมูลที่ต้องระบุตามเงื่อนไขและสิทธิ์ในข้อกำหนดฉบับเต็ม

**cTrader · TradeLocker** — เฉพาะบัญชีทดลอง

[← MetaRPC · 16](../README.md) · [เปิดออนไลน์ ↗](https://mrpc.pro/api?lang=th&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_th#sdk-directory)
