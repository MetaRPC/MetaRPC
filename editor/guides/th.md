# ตรวจสอบสิทธิ์เข้าถึง MT4, MT5 หรือ Trade Copier ใน VS Code

**ลองในเบราว์เซอร์ · LiveCodes**

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5-th%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4-th%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy-th%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct-th%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl-th%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea-th%22)

[MetaRPC](../README.md) · [metarpc.code-snippets](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/editor/metarpc.code-snippets) · [VS Code](https://code.visualstudio.com/docs/editing/userdefinedsnippets#_project-snippet-scope)

1. บันทึกไฟล์ไว้ในโปรเจกต์ → `.vscode/metarpc.code-snippets`
2. เปิดไฟล์ซอร์สโค้ดเปล่า พิมพ์คำนำหน้า แล้วเลือกส่วนย่อยของโค้ดที่ตรงกัน `mrpc-mt5` → `Ctrl+Space`
3. กำหนดตัวแปรสภาพแวดล้อมเหล่านี้นอกโค้ด อย่าวางข้อมูลลับในตัวอย่าง

| API | VS Code | HTTP | Header |
| --- | --- | --- | --- |
| MT5 | `mrpc-mt5` | `GET /AccountSummary` | `APIKey` + `id` |
| MT4 | `mrpc-mt4` | `GET /AccountSummary` | `APIKey` + `id` |
| Trade Copier | `mrpc-copier` | `GET /CopiersByApiKey` | `ApiKey` |
| cTrader | `mrpc-ctrader` | `GET /AccountSummary` | `APIKey` + `id` |
| TradeLocker | `mrpc-tradelocker` | `GET /AccountSummary` | `APIKey` + `id` |
| Cloud EA | `mrpc-ea` | `GET /Account/Terminals` | `APIKey` |

- `APIKey` / `ApiKey` → `MRPC_API_KEY`
- `id` → `MRPC_TERMINAL_ID`

เมื่อรันตัวอย่าง ระบบจะส่งคำขอเพื่ออ่านข้อมูลหนึ่งครั้งและแสดงรหัสสถานะ HTTP สำหรับ cTrader และ TradeLocker ให้ใช้เฉพาะบัญชีทดลอง

**401 / 403** · หากเข้าถึงไม่ได้ ให้ตรวจว่าคีย์ตรงกับผลิตภัณฑ์และเทอร์มินัลเชื่อมต่ออยู่

## คู่มือการตั้งค่า

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt4_th) · [MT5](https://mrpc.pro/tutorials/console/workflow?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=mt5_th) · [Trade Copier](https://mrpc.pro/start/copier?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=copier_th) · [Cloud EA](https://mrpc.pro/start/ea?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ea_th) · [API](https://mrpc.pro/api?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=sdk_th#sdk-directory)

**MT5 · AccountSummary / cURL · Trade Copier**

[C#](https://mrpc.pro/sdks/csharp?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=csharp_th#request) · [Python](https://mrpc.pro/sdks/python?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=python_th#request) · [Node.js](https://mrpc.pro/sdks/node?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=node_th#request) · [Go](https://mrpc.pro/sdks/go?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=go_th#request) · [Java](https://mrpc.pro/sdks/java?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=java_th#request) · [C++](https://mrpc.pro/sdks/cpp?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=cpp_th#request) · [Ruby](https://mrpc.pro/sdks/ruby?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=ruby_th#request) · [Rust](https://mrpc.pro/sdks/rust?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=rust_th#request) · [cURL](https://mrpc.pro/sdks/curl?lang=th&utm_source=github&utm_medium=referral&utm_campaign=editor_snippets&utm_content=curl_th#copier)

[cTrader · TradeLocker](../../go-decimals/README.md) · [Postman · Bruno](../../api-clients/guides/th.md) · [MCP](../../docs-mcp/guides/th.md)
