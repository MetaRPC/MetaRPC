# MT4 · MT5 · Trade Copier — इतिहास देखने के लिए कौन सी आईडी चाहिए?

[Claude Code · MCP](README.md) · [SDK](../guides/hi.md) · [Python](../test_history.py)

यह टूल दस्तावेज़ों की स्थानीय कॉपी पढ़ता है। यह खाते में लॉग इन या ट्रेड नहीं कर सकता। कभी भी कुंजी या पासवर्ड न डालें।

> केवल lookup_method से नीचे दी गई चार पंक्तियों की तुलना करें और बताएँ कि हर आईडी कहाँ जाएगी। कोई HTTP अनुरोध न भेजें।

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

MT4 और MT5 में टर्मिनल आईडी हेडर में जाती है। कॉपियर के ट्रेड लॉग से सामान्य लॉग पर जाने पर क्वेरी पैरामीटर `copierId` से बदलकर `id` हो जाता है। सवाल में लॉगिन की जानकारी न लिखें।

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_hi) · [MT5](https://mrpc.pro/tutorials/console/history?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_hi) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_hi)
