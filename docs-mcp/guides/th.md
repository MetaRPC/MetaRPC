# ค้นหาเมธอด API ของ MT4 และ MT5 แบบออฟไลน์

[MetaRPC · MCP](../README.md) · [เปิดคู่มือ MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=th&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_th) · [คำนวณขนาดล็อตที่จะคัดลอก](https://mrpc.pro/tools/copier-sizing?lang=th&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_th)

เครื่องมือนี้อ่านสำเนาเอกสารในเครื่องเท่านั้น ไม่สามารถเข้าสู่บัญชีหรือส่งคำสั่งซื้อขายได้ ห้ามป้อนคีย์หรือรหัสผ่าน

## AccountSummary · MT4 / MT5

> เปรียบเทียบส่วนหัวของคำขอ AccountSummary ใน MT4 และ MT5 ฟิลด์ใดใช้ระบุเทอร์มินัล

```sh
python lookup.py --method AccountSummary --lang th
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> ค้นหาตัวอย่าง Go สำหรับ MT4 และคู่มือ Rust สำหรับ Trade Copier

```sh
python lookup.py --product mt4 --sdk go --lang th
python lookup.py --product copy --sdk rust --lang th
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=th&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_th#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=th&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_th#copier) · [Postman / Bruno](../../api-clients/guides/th.md)
