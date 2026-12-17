# MetaRPC · हिन्दी

[🌐 16](README.md) · [Moodle XML](metatrader-hi.xml) · [OpenAPI](../api-clients/guides/hi.md) · [MT5 · 10019](../copier-lab/review/hi.md)

YouTube · [वीडियो एम्बेड करें](videos/hi.md) · HTML

MT5 · [क्या अनुरोध पूरा हुआ?](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-hi.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

इस ऑपरेशन के लिए कौन से HTTP हेडर एक साथ देने ज़रूरी हैं?

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[अपनी प्रोग्रामिंग भाषा और API चुनें](https://mrpc.pro/api?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=hi_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

दस्तावेज़ के अनुसार इस ऑपरेशन के लिए किस HTTP हेडर को अकेले इस्तेमाल किया जा सकता है?

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=hi_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

कौन सी OpenAPI सुरक्षा स्कीम id हेडर का वर्णन करती है?

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[होस्टेड टर्मिनल लागत कैलकुलेटर](https://mrpc.pro/tools/terminal-cost?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=hi_q3_0)

</details>

## 4. Cloud EA · platform = MT5

किस मेथड से EA खातों की सूची मिलती है?

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=hi_q4_0)

</details>

## 5. MT5

MT5 की त्रुटि 10019 का क्या अर्थ है?

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

ट्रेड के लिए पर्याप्त धन नहीं है। फ़ॉलोअर का उपलब्ध मार्जिन और माँगी गई मात्रा जाँचें। TRADE_RETCODE_NO_MONEY

[हिन्दी में देखें · 2:07](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=hi&t=127&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=hi_q5_0)

</details>

## 6. MT5

फ़ॉलोअर के लिए माँगी गई मात्रा मूल ट्रेड की कितनी गुना थी?  (0.01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0.01 = 10 000 ×  ब्रोकर ने अनुरोध अस्वीकार कर दिया। फ़ॉलोअर में 100 लॉट की पोज़िशन नहीं खुली।

[हिन्दी में देखें · 2:33](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=hi&t=153&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=hi_q6_0) · [ट्रेड कॉपियर लॉट कैलकुलेटर](https://mrpc.pro/tools/copier-sizing?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=hi_q6_1)

</details>
