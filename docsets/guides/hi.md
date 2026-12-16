# MetaRPC · API संदर्भ · हिन्दी

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_hi.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_hi.tgz) · [SHA-256](../SHA256SUMS)

XML फ़ीड का पता Dash या Zeal में पेस्ट करें। ब्राउज़र में पढ़ने के लिए TGZ फ़ाइल को अनपैक करें और यह फ़ाइल खोलें।

`MetaRPC_hi.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_hi.xml
```

यह टूल दस्तावेज़ों की स्थानीय कॉपी पढ़ता है। यह खाते में लॉग इन या ट्रेड नहीं कर सकता। कभी भी कुंजी या पासवर्ड न डालें।

## उदाहरण

```http
GET /AccountSummary
```

| API | प्रमाणीकरण |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

+ से जुड़े दोनों फ़ील्ड ज़रूरी हैं। | अलग-अलग विकल्प दिखाता है और ∅ का अर्थ है कि प्रमाणीकरण की विधि नहीं बताई गई है। जहाँ संभव हो हेडर का उपयोग करें और अनुरोध भेजने से पहले OpenAPI देखें।

शर्तों के अनुसार ज़रूरी इनपुट और अनुमतियों की जाँच पूरी स्पेसिफ़िकेशन में करें।

**cTrader · TradeLocker** — सिर्फ़ डेमो

[← MetaRPC · 16](../README.md) · [ऑनलाइन खोलें ↗](https://mrpc.pro/api?lang=hi&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_hi#sdk-directory)
