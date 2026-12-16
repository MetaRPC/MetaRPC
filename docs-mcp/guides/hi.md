# MT4 और MT5 के API मेथड ऑफ़लाइन खोजें

[MetaRPC · MCP](../README.md) · [MT4 गाइड खोलें](https://mrpc.pro/tutorials/console/mt4-workflow?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_hi) · [कॉपी होने वाले लॉट की गणना करें](https://mrpc.pro/tools/copier-sizing?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_hi)

यह टूल दस्तावेज़ों की स्थानीय कॉपी पढ़ता है। यह खाते में लॉग इन या ट्रेड नहीं कर सकता। कभी भी कुंजी या पासवर्ड न डालें।

## AccountSummary · MT4 / MT5

> MT4 और MT5 में AccountSummary के अनुरोध हेडर की तुलना करें। कौन सा फ़ील्ड टर्मिनल की पहचान करता है?

```sh
python lookup.py --method AccountSummary --lang hi
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> MT4 के लिए Go का उदाहरण और Trade Copier के लिए Rust की गाइड खोजें।

```sh
python lookup.py --product mt4 --sdk go --lang hi
python lookup.py --product copy --sdk rust --lang hi
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=hi&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_hi#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_hi#copier) · [Postman / Bruno](../../api-clients/guides/hi.md)

## MCP सर्वर के बिना कोडिंग सहायक का इस्तेमाल करें

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · फ़ोल्डर की सामग्री जाँचें और उसे अपने सहायक की स्किल डायरेक्टरी में कॉपी करें। यह सवाल आज़माएँ।

> MT5 और Trade Copier में `GET /AccountSummary` की तुलना करें। किसमें टर्मिनल आईडी ज़रूरी है? MT5 का Java उदाहरण दिखाएँ।

[MT5 का Java उदाहरण देखें](https://mrpc.pro/sdks/java?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_hi#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)
