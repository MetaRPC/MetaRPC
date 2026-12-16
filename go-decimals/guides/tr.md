# Go, 1.2300 değerini nasıl işler?

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

İki SDK da sondaki sıfırları korur. Yanıtta boş metin, değerin eksik olduğunu gösterir. Sıfır sayısal bir değerdir. İsteklerde ondalık ayırıcı olarak nokta kullanın ve bilimsel gösterimden kaçının.

Go modüllerini indirdikten sonra örneği anahtar veya hesap olmadan kendi bilgisayarınızda çalıştırabilirsiniz. MetaRPC bu iki platformda yalnızca demo hesaplarını destekler.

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

[API’leri inceleyin](https://mrpc.pro/api?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_tr) · [Demo hesabı bağlayın](https://mrpc.pro/start/api?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_tr)
