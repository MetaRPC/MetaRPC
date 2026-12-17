# ค้นหาเมธอด API ของ MT4 และ MT5 แบบออฟไลน์

[MetaRPC · MCP](../README.md) · [เปิดคู่มือ MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=th&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_th) · [คำนวณขนาดล็อตที่จะคัดลอก](https://mrpc.pro/tools/copier-sizing?lang=th&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_th)

เครื่องมือนี้อ่านสำเนาเอกสารในเครื่องเท่านั้น ไม่สามารถเข้าสู่บัญชีหรือส่งคำสั่งซื้อขายได้ ห้ามป้อนคีย์หรือรหัสผ่าน

## เซิร์ฟเวอร์ MCP สำหรับเอกสาร MetaTrader ใน VS Code

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> เปรียบเทียบวิธีเรียกดูราคาของ MT4 และ MT5 แต่ละวิธีต้องใช้ส่วนหัวใดบ้าง แสดงเส้นทางโดยไม่ส่งคำขอ

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**วิดีโอแนะนำคอนโซล MT5**](https://mrpc.pro/tutorials/console/workflow?lang=th&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_th) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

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

## ใช้ผู้ช่วยเขียนโค้ดโดยไม่ต้องใช้เซิร์ฟเวอร์ MCP

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · ตรวจสอบเนื้อหาแล้วคัดลอกทั้งโฟลเดอร์ไปยังไดเรกทอรีทักษะของผู้ช่วย ลองถามคำถามนี้

> เปรียบเทียบ `GET /AccountSummary` ของ MT5 กับ Trade Copier ตัวไหนต้องใช้ ID เทอร์มินัล ขอดูตัวอย่าง MT5 ในภาษา Java ด้วย

[ดูตัวอย่าง MT5 ในภาษา Java](https://mrpc.pro/sdks/java?lang=th&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_th#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)

## ตรวจสอบคำขอในโปรแกรมแก้ไขโค้ด

[**วิธีติดตั้ง** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

ตรวจดูไฟล์ปลั๊กอินก่อนติดตั้ง ลบข้อมูลส่วนตัวออกจากคำขอ ผู้ช่วยอาจประมวลผลข้อความบนเซิร์ฟเวอร์ภายนอก

> ใน MT5 ฉันใช้ `GET /AccountSummary` โดยมีแค่เฮดเดอร์ `ApiKey` ยังขาดอะไรอยู่ ช่วยเปรียบเทียบกับ `GET /CopiersByApiKey` ของ Trade Copier และแสดงตัวอย่าง `C#` ทั้งสองแบบโดยไม่ส่งคำขอ

MT5 ต้องมีเฮดเดอร์ `id` เพื่อระบุเทอร์มินัลด้วย ส่วนการเรียกดูรายการตัวคัดลอกใช้เพียง `ApiKey` การเปลี่ยนตัวพิมพ์ใหญ่หรือเล็กไม่ช่วยเพิ่มเฮดเดอร์ที่ขาดไป

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=th&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_th#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=th&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_th#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### ตรวจสอบการอ่านราคาใน Gemini CLI

[ติดตั้งและตรวจสอบ](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

ระบุเฉพาะชื่อผลิตภัณฑ์ Gemini อาจประมวลผลคำขอบนเซิร์ฟเวอร์ระยะไกล ห้ามกรอกรหัสผ่านหรือคีย์

```text
/metarpc:quotes MT4 MT5 ไทย
/metarpc:headers MT5 Trade Copier ไทย
/metarpc:sdk ct rust ไทย
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

ราคาแรกมีสเปรด 0.0002 ราคาที่สองไม่มีค่า ask จึงยังคำนวณสเปรดไม่ได้ อย่าใส่ศูนย์แทน

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=th&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_th#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=th&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_th) · [Cloud EA](https://mrpc.pro/start/ea?lang=th&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_th)
