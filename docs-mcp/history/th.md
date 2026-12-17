# MT4 · MT5 · Trade Copier — การดูประวัติต้องใช้ ID ใด

[Claude Code · MCP](README.md) · [SDK](../guides/th.md) · [Python](../test_history.py)

เครื่องมือนี้อ่านสำเนาเอกสารในเครื่องเท่านั้น ไม่สามารถเข้าสู่บัญชีหรือส่งคำสั่งซื้อขายได้ ห้ามป้อนคีย์หรือรหัสผ่าน

> ใช้เฉพาะ lookup_method เปรียบเทียบสี่แถวด้านล่าง แล้วบอกตำแหน่งของแต่ละ ID โดยไม่ส่งคำขอ HTTP

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

ใน MT4 และ MT5 ให้ใส่ ID ของเทอร์มินัลในส่วนหัว เมื่อเปลี่ยนจากบันทึกการซื้อขายเป็นบันทึกทั่วไปของระบบคัดลอก ให้เปลี่ยนพารามิเตอร์ใน URL จาก `copierId` เป็น `id` อย่าใส่ข้อมูลเข้าสู่ระบบในคำถาม

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=th&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_th) · [MT5](https://mrpc.pro/tutorials/console/history?lang=th&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_th) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=th&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_th)
