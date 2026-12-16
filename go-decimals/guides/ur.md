# Go میں 1.2300 کی قدر کیسے محفوظ ہوتی ہے؟

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

دونوں SDK آخر کے صفر برقرار رکھتے ہیں۔ جواب میں خالی سٹرنگ کا مطلب ہے کہ قدر دستیاب نہیں۔ صفر ایک عدد ہے۔ درخواست میں اعشاریے کے لیے نقطہ لگائیں اور سائنسی طرزِ تحریر استعمال نہ کریں۔

Go ماڈیولز ڈاؤن لوڈ کرنے کے بعد آپ یہ مثال کلید یا اکاؤنٹ کے بغیر اپنے کمپیوٹر پر چلا سکتے ہیں۔ ان دونوں پلیٹ فارموں پر MetaRPC صرف ڈیمو اکاؤنٹس کی سہولت دیتا ہے۔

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

[API دیکھیں](https://mrpc.pro/api?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_ur) · [ڈیمو اکاؤنٹ جوڑیں](https://mrpc.pro/start/api?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_ur)
