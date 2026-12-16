# Go จัดการค่า 1.2300 อย่างไร

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

SDK ทั้งสองตัวเก็บเลขศูนย์ท้ายทศนิยมไว้ สตริงว่างในคำตอบหมายถึงไม่มีข้อมูล ส่วน 0 คือค่าตัวเลข ในคำขอให้ใช้จุดทศนิยมและหลีกเลี่ยงสัญกรณ์วิทยาศาสตร์

หลังจากดาวน์โหลดโมดูล Go แล้ว คุณสามารถเรียกใช้ตัวอย่างบนเครื่องได้โดยไม่ต้องใช้คีย์หรือบัญชี MetaRPC รองรับเฉพาะบัญชีทดลองสำหรับสองแพลตฟอร์มนี้

```sh
go mod download
go test ./...
go run .
```

| Go | `Dec` → `Text` | `Text` |
| --- | --- | --- |
| `"1.2300"` | `"1.2300"` | `"1.2300"` |
| `"0"` | `"0"` | `"0"` |
| `""` | `rejected` | `missing` |
| `"1e3"` | `rejected` | `"1e3"` |
| `"1,5"` | `rejected` | `rejected` |

```sh
go run . 0.00000001 9007199254740993.01 1E-7
```

[ดู API](https://mrpc.pro/api?lang=th&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_th) · [เชื่อมต่อบัญชีทดลอง](https://mrpc.pro/start/api?lang=th&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_th)
