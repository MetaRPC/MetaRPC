# Go में 1.2300 का क्या होता है?

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

दोनों SDK अंत के शून्य बनाए रखते हैं। जवाब में खाली स्ट्रिंग का मतलब है कि मान उपलब्ध नहीं है। शून्य एक संख्या है। अनुरोध में दशमलव के लिए बिंदु लगाएँ और वैज्ञानिक संकेतन का उपयोग न करें।

Go मॉड्यूल डाउनलोड करने के बाद आप यह उदाहरण बिना कुंजी या खाते के स्थानीय रूप से चला सकते हैं। इन दोनों प्लेटफ़ॉर्म पर MetaRPC केवल डेमो खातों का समर्थन करता है।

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

[API देखें](https://mrpc.pro/api?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_hi) · [डेमो खाता जोड़ें](https://mrpc.pro/start/api?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_hi)
