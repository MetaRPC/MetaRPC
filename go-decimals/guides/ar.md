# كيف تتعامل Go مع القيمة 1.2300؟

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

تحتفظ كلتا الحزمتين بالأصفار الأخيرة. تعني السلسلة الفارغة في الرد أن القيمة مفقودة، أما الصفر فهو قيمة عددية. استخدم النقطة للفصل العشري في الطلبات وتجنب الصيغة العلمية.

بعد تنزيل وحدات Go يمكنك تشغيل المثال محليًا دون مفتاح أو حساب. تدعم MetaRPC الحسابات التجريبية فقط على هاتين المنصتين.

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

[استكشف واجهات البرمجة](https://mrpc.pro/api?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_ar) · [اربط حسابًا تجريبيًا](https://mrpc.pro/start/api?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_ar)
