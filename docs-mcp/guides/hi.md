# MT4 और MT5 के API मेथड ऑफ़लाइन खोजें

[MetaRPC · MCP](../README.md) · [MT4 गाइड खोलें](https://mrpc.pro/tutorials/console/mt4-workflow?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_hi) · [कॉपी होने वाले लॉट की गणना करें](https://mrpc.pro/tools/copier-sizing?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_hi)

यह टूल दस्तावेज़ों की स्थानीय कॉपी पढ़ता है। यह खाते में लॉग इन या ट्रेड नहीं कर सकता। कभी भी कुंजी या पासवर्ड न डालें।

## VS Code में MetaTrader दस्तावेज़ों के लिए MCP सर्वर

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> MT4 और MT5 में भाव पाने के तरीकों की तुलना करें। हर तरीके में कौन से हेडर चाहिए? अनुरोध भेजे बिना पाथ दिखाएँ।

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**MT5 कंसोल का वीडियो**](https://mrpc.pro/tutorials/console/workflow?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_hi) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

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

## एडिटर में अनुरोध की जाँच करें

[**इंस्टॉल करने का तरीका** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

इंस्टॉल करने से पहले प्लगइन की फ़ाइलें देखें। अनुरोध से निजी जानकारी हटा दें। आपका असिस्टेंट किसी दूरस्थ सर्वर पर टेक्स्ट प्रोसेस कर सकता है।

> मैंने MT5 के `GET /AccountSummary` में सिर्फ़ `ApiKey` हेडर दिया है। क्या छूट गया है? इसकी तुलना Trade Copier के `GET /CopiersByApiKey` से करें और अनुरोध भेजे बिना दोनों के `C#` उदाहरण दिखाएँ।

MT5 को टर्मिनल की पहचान के लिए `id` हेडर भी चाहिए। कॉपियर की सूची के लिए सिर्फ़ `ApiKey` काफ़ी है। अक्षरों का केस बदलने से छूटा हुआ हेडर नहीं जुड़ता।

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_hi#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_hi#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### Gemini CLI में भाव पढ़ने का तरीका जाँचें

[इंस्टॉल करें और जाँचें](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

केवल उत्पादों के नाम दें। Gemini आपके अनुरोध को किसी दूरस्थ सर्वर पर संसाधित कर सकता है। पासवर्ड या कुंजी न डालें।

```text
/metarpc:quotes MT4 MT5 हिन्दी
/metarpc:headers MT5 Trade Copier हिन्दी
/metarpc:sdk ct rust हिन्दी
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

पहले भाव का स्प्रेड 0.0002 है। दूसरे में ask मूल्य नहीं है। स्प्रेड को अज्ञात रखें और शून्य न भरें।

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_hi#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_hi) · [Cloud EA](https://mrpc.pro/start/ea?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_hi)
