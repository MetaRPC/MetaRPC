# ตรวจสอบแดชบอร์ด MT5 ใน Node-RED

[↓ metarpc-th.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-th.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

นำเข้าไฟล์ JSON ในพื้นที่ทำงานว่างบนเครื่องของคุณ ตรวจสอบโฟลว์ กด Deploy เปิด Debug แล้วกดปุ่ม Inject แต่ละปุ่มหนึ่งครั้ง ข้อมูลตัวอย่างจะอยู่ในเครื่องเท่านั้น อย่าวางรหัสผ่านหรือผลตอบกลับจริง

ตัวอย่าง MT5 มีคำสั่งรอดำเนินการศูนย์รายการและสองสถานะเปิด หากไม่มีรายการ ข้อความจะออกทางช่องที่สอง แม้หยุดการคัดลอกชั่วคราว ตัวเลือกคัดลอกคำสั่งรอดำเนินการอาจยังเปิดอยู่ รายการเทอร์มินัลสุดท้ายไม่ครบถ้วน

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | สรุป | `orderRecords: 2` |
| MT5 | สรุป | `pendingOrders: 0, positions: 2` |
| MT5 · ไม่มีรายการ | ตรวจสอบ | `incomplete_snapshot` |
| Trade Copier | สรุป | `paused: true, copyPendingOrders: true` |
| cTrader | สรุป | `"0.00" USD` |
| TradeLocker | สรุป | `"1234.5600" EUR` |
| Cloud EA | ตรวจสอบ | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=th&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_th#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=th&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_th#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=th&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_th) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=th&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_th) · [Cloud EA](https://mrpc.pro/start/ea?lang=th&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_th)

[MT4 → MT5](../../migration/mt4-mt5-th.ipynb) · [REST API](../../api-clients/guides/th.md)
