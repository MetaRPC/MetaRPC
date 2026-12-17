# ตรวจสอบ API ทั้งหกก่อนเชื่อมต่อ

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

คำขอ GET แต่ละรายการจะดาวน์โหลดเอกสาร OpenAPI สาธารณะ ไม่ต้องใช้คีย์หรือข้อมูลเข้าสู่ระบบของโบรกเกอร์ การทดสอบนี้จะไม่เปิดการเชื่อมต่อที่มีค่าใช้จ่ายหรือส่งคำสั่งซื้อขาย

1. นำเข้าไฟล์ JSON ใน Postman เปิดโฟลเดอร์ `bruno` ใน Bruno หรือเปิดไฟล์ .http ใน IDE แล้วส่งคำขอทั้งหกรายการ
2. ค้นหาเส้นทางในตารางภายในออบเจ็กต์ `paths` แล้วตรวจสอบว่ามีการดำเนินการ `get` สถานะ HTTP 200 ยืนยันเพียงว่าเข้าถึงเอกสารได้ หากต้องการประมาณค่าใช้จ่าย ให้เลือก cTrader / TradeLocker และตั้งจำนวนตัวคัดลอกเป็นศูนย์หากใช้เฉพาะ API

### Postman · Newman · คำขอนี้ใช้เฮดเดอร์ใดบ้าง

[ตรวจสอบข้อกำหนด API ทั้ง 6 ชุดด้วย Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-th.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-th.postman_collection.json
```

### Hoppscotch · คำขอนี้ใช้เฮดเดอร์ใดบ้าง

บันทึกไฟล์ JSON แล้วรันคำสั่งด้านล่าง การตรวจสอบ 34 รายการจะอ่านข้อกำหนด API สาธารณะ 6 ชุด สำหรับ MT4 และ MT5 คำขอ `GET /AccountSummary` ใช้ `APIKey` และ `id` ร่วมกัน ส่วน `GET /CopiersByApiKey` ของ Trade Copier มีตัวเลือกให้ใช้เฮดเดอร์ `ApiKey` เพียงอย่างเดียว เว้นช่องข้อมูลเข้าสู่ระบบและคีย์ไว้สำหรับการทดสอบนี้

[metarpc-headers-th.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-th.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-th.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/th.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/th.json)

ดาวน์โหลดคอลเลกชัน YAML แล้วนำเข้า Insomnia เลือก Public และเรียกใช้คำขอทั้งหกรายการ การทดสอบ 22 รายการจะตรวจสอบคำจำกัดความ API สาธารณะ ลิงก์ OpenAPI จะนำเข้าเฉพาะคำขอโดยไม่รวมการทดสอบ

**เปิดใน Insomnia**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/th.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/th.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/th.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/th.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/th.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/th.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

ต้องการราคาล่าสุดใช่ไหม ดู `GET /Quote` ใน MT4 และ `GET /SymbolInfoTick` ใน MT5 ทั้งสอง API มี `GET /OnSymbolTick` สำหรับรับข้อมูลราคาแบบสตรีม ตัวอย่างนี้อ่านเฉพาะคำอธิบาย API เท่านั้น

```sh
dotnet run --file Compare.cs -- "*" th
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [เลือกภาษาโปรแกรมและ API](https://mrpc.pro/api?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_th#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [เลือกภาษาโปรแกรมและ API](https://mrpc.pro/api?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_th#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [เครื่องคำนวณล็อตสำหรับตัวคัดลอกการซื้อขาย](https://mrpc.pro/tools/copier-sizing?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_th) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [เครื่องคำนวณค่าเทอร์มินัลที่โฮสต์](https://mrpc.pro/tools/terminal-cost?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_th) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [เครื่องคำนวณค่าเทอร์มินัลที่โฮสต์](https://mrpc.pro/tools/terminal-cost?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_th) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_th) |

## ตัวอย่างแบบอ่านอย่างเดียว

[C#](https://mrpc.pro/sdks/csharp?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_th) · [C++](https://mrpc.pro/sdks/cpp?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_th) · [Go](https://mrpc.pro/sdks/go?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_th) · [Java](https://mrpc.pro/sdks/java?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_th) · [Node.js](https://mrpc.pro/sdks/node?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_th) · [Python](https://mrpc.pro/sdks/python?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_th) · [Ruby](https://mrpc.pro/sdks/ruby?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_th) · [Rust](https://mrpc.pro/sdks/rust?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_th) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_th#copier)

[เครื่องมือตรวจสอบการจับคู่สัญลักษณ์โบรกเกอร์](https://mrpc.pro/tools/symbol-mapping?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_th) · [ปิงของเซิร์ฟเวอร์โบรกเกอร์](https://mrpc.pro/broker-ping?lang=th&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_th)
