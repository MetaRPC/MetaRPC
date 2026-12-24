# MetaRPC — MT4, MT5, cTrader, TradeLocker and Trade Copier APIs

[**A trade is missing from history**](docs-mcp/history/) · Compare MT4 orders, MT5 deals and copier logs in Claude Code or a local MCP client. Four read-only documentation checks in 16 languages.

Build MT4 and MT5 integrations in **C#, Python, Go, Java, JavaScript / Node.js, C++, Rust or Ruby**. Your client can run on Windows, macOS, Linux or a cloud server; MetaRPC hosts the terminal infrastructure separately.

This is the official MetaRPC developer account. We provide APIs, SDKs and software infrastructure. We do not invest, manage customer trading funds or make trading decisions for customers.

## Choose your starting point

**Open a read-only example in LiveCodes** · 9 code options · 16 languages · No credentials

[MT5](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt5%22) · [MT4](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22mt4%22) · [Trade Copier](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22copy%22) · [cTrader](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ct%22) · [TradeLocker](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22tl%22) · [Cloud EA](https://livecodes.io/?mode=result&config=https://raw.githubusercontent.com/MetaRPC/MetaRPC/0243b5b48ba2d9336d17efe451fc492f5b6d1d2a/request-lab/livecodes.json&htmlAttrs=data-lab%3D%22ea%22)

| Build | Start here |
| --- | --- |
| **MT4 API / MT5 API** — account data, quotes and broker-account workflows | [Explore the API playground and SDKs](https://mrpc.pro/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=api_playground) |
| **Trade copier** — customer-configured copying between connected accounts | [See setup, sizing and pricing](https://mrpc.pro/start/copier?lang=en&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=copier_setup) |
| **Plan before connecting** — calculate follower volume and review constraints | [Free copier-sizing calculator](https://mrpc.pro/tools/copier-sizing?lang=en&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=sizing_tool) |
| **Learn by example** — product walkthroughs and implementation guides | [Browse tutorials](https://mrpc.pro/tutorials?lang=en&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=tutorials) |
| **Check a broker server** — compare latency from Germany and Singapore | [Check broker latency](https://mrpc.pro/broker-ping?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=profile_en) |
| **MT4 and MT5 broker latency** — compare Germany and Singapore across 7,311 server listings | [Grafana dashboards](https://github.com/MetaRPC/MetaRPC/tree/main/latency/grafana) · [Jupyter, Colab and CSV](https://github.com/MetaRPC/MetaRPC/tree/main/latency) · 16 languages |
| **Compare six APIs without credentials** | [Open the Hoppscotch, Insomnia, Postman, Bruno and IDE checks in 16 languages](https://github.com/MetaRPC/MetaRPC/tree/main/api-clients) |
| **MT4 and MT5 in C#** — distinguish an offline terminal from a missing status flag | [Run ten local checks with both .NET SDKs](https://github.com/MetaRPC/MetaRPC/tree/main/dotnet) |
| **MT5 account history** — separate deposits from trade results | [Filter a chart in 16 languages](https://github.com/MetaRPC/MetaRPC/tree/main/history-sql/charts) or [compare C# and SQL totals](https://github.com/MetaRPC/MetaRPC/tree/main/history-sql) |

## Let an AI assistant read or trade your MT4 or MT5 account

Three free [Agent Skills](skills/) for Claude Code, Codex, Cursor and any assistant that reads `SKILL.md`. Each one is a short instruction file plus one Python script (standard library only) that calls the mrpc.pro API with your own API key.

| Skill | What it does |
| --- | --- |
| [mrpc-metatrader-readonly](skills/mrpc-metatrader-readonly/) | Balance, equity, open positions, history, quotes, bars and trade statistics. The script has no trading calls; use the broker's investor password. |
| [mrpc-metatrader-trading](skills/mrpc-metatrader-trading/) | Everything above, plus market and pending orders, SL/TP changes, full or partial closes and cancels. |
| [mrpc-copy-signals](skills/mrpc-copy-signals/) | Send your strategy's signals to a signal source so every subscribed MT4/MT5 account copies them, and read each subscriber's result. |

Copy a skill folder into your assistant's skills directory (for Claude Code: `~/.claude/skills/`). An API key comes from [mrpc.pro/my](https://mrpc.pro/my?utm_source=github&utm_medium=referral&utm_campaign=agent_skills&utm_content=profile_readme). The [documentation MCP server](docs-mcp/) answers API questions offline and never touches an account.

## Why is my MT4 or MT5 trade copier idle?

[Open the n8n exercise in 16 languages](https://github.com/MetaRPC/MetaRPC/tree/main/n8n). Run five synthetic examples to distinguish a paused copier from a failed load or a missing status flag. No credentials or live orders are involved.

## Building a dashboard in Node-RED?

[Import a sample flow in 16 languages](https://github.com/MetaRPC/MetaRPC/tree/main/node-red). Compare zero pending orders with two open positions, check a paused copier and flag an incomplete terminal list. All seven examples run locally without credentials.

## Moving a quote reader from MT4 to MT5?

**Why does MT5 show zero pending orders with two positions open?** [Try four cases in StackBlitz](https://stackblitz.com/github/MetaRPC/MetaRPC/tree/main/migration/web?file=index.html) or [download the standalone HTML](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/migration/web/index.html). Choose any of 16 languages and switch between an empty array and a missing field. The examples use sample data only.

[Compare six MT4 and MT5 responses in your language](https://github.com/MetaRPC/MetaRPC/tree/main/migration). See why an empty pending-order list can coexist with two open positions. Run the example offline or in Colab.

[Compare the REST paths in C#](https://github.com/MetaRPC/MetaRPC/tree/main/api-clients#compare-rest-paths-in-c). The demo checks the six public OpenAPI documents, including Trade Copier. It never requests prices or opens a terminal.

## Test API access in VS Code

[Download 54 read-only snippets](https://github.com/MetaRPC/MetaRPC/tree/main/editor) for MT4, MT5, Trade Copier, cTrader, TradeLocker and Cloud EA. Type `mrpc-mt5` or `mrpc-copier` in an empty file. The examples print the HTTP status and leave account data out of the console. Setup guides are available in 16 languages.

## Is your MT4 or MT5 quote stale?

[Run the five-quote check in your browser](https://github.com/MetaRPC/MetaRPC/tree/main/quote-check). Compare the same inputs in C#, Rust, C++, Go, Java, Python, JavaScript and Ruby, or run PowerShell locally. Change a timestamp to see when a valid spread becomes stale. No account or API key is needed. The exercise is available in 16 languages.

## Why does a decimal work in a reply but fail in a request?

[Run the Go example for cTrader and TradeLocker](go-decimals/README.md). Compare `1.2300`, `1e3`, an empty value and zero using both SDKs. The example runs locally after the modules download. No key or account is required. Guides are available in 16 languages.

## Look up API methods from your editor

[Install the offline Dash or Zeal reference](docsets/README.md) in 16 languages. Search 337 HTTP methods and 41 SDK entries, or open the HTML files in any browser.

[Try the Gemini CLI extension](GEMINI-CLI.md). Compare MT4 and MT5 quote methods, spot a missing terminal header and find the right client among 41 repositories. Examples are available in 16 languages.

[Check a request in Codex, Claude Code or GitHub Copilot CLI](https://github.com/MetaRPC/MetaRPC/tree/main/plugins/metarpc). Compare a redacted MT5 request with the copier API in your editor. The plugin includes 54 HTTP examples and has no execution tools.

[Use the MetaRPC reference skill](https://github.com/MetaRPC/MetaRPC/tree/main/skills/metarpc-api-reference) with a coding assistant that supports `SKILL.md`. Try “Compare the headers for MT5 and Trade Copier on GET /AccountSummary.” The reference consists of local text files. [Setup and examples in 16 languages](docs-mcp/README.md).

[Search MetaRPC documentation offline](docs-mcp/README.md) or [connect the MetaTrader documentation MCP server to VS Code](docs-mcp/README.md#vs-code). Compare MT4 and MT5 headers, find a copier endpoint or open one of 41 SDK repositories. The local examples cover six APIs in 16 languages and require no account or API key.

## Which headers do I need for MT4, MT5 or Trade Copier?

[Check the published headers with Hoppscotch](https://github.com/MetaRPC/MetaRPC/tree/main/api-clients/hoppscotch). Run 34 checks across six APIs and save a JUnit report without a key. [Try six practice questions or import them into Moodle](https://github.com/MetaRPC/MetaRPC/tree/main/classroom) in 16 languages.

[Did the MT5 request finish?](https://github.com/MetaRPC/MetaRPC/tree/main/classroom/mt5) Compare three broker responses on one printable page, then check the result against the demo video.

Choose a language in the [interactive header lab](https://github.com/MetaRPC/MetaRPC/tree/main/request-lab). Start with an MT5 account summary, then switch to the copier list. See why one needs a terminal ID and the other only needs an API key. The lab also covers cTrader, TradeLocker and Cloud EA.

[Download the examples](https://github.com/MetaRPC/MetaRPC/archive/refs/heads/main.zip), extract the folder and open `request-lab/index.html`. The exercise runs offline without credentials or an installation. [Compare the live API documentation](https://mrpc.pro/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_header_lab&utm_content=profile).

## Why can a 0.05-lot copy fail?

[Diagnose MT5 error 10019 with printable guides in 16 languages](copier-lab/mt5-error-10019.md). The master opened 0.01 lots. Why did the follower request 100? [Test your diagnosis on GitHub or in Anki](copier-lab/review/README.md).

[Embed the MT4 and MT5 lot calculator on your website](copier-lab/widget/README.md) or open a standalone HTML file offline. Choose from 16 languages.

[Download the MT4 and MT5 lot checker for Excel](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/mt4-mt5-copier-lots.xlsx) or [see the worked example](copier-lab/README.md#check-12-symbols-in-excel). Compare up to 12 symbols on one sheet. Each of the 16 language tabs works offline without an API key or macros.

[Run the MT4/MT5 copier sizing lab in 16 languages](copier-lab/README.md). Change the follower minimum or lot step and see which check fails. The notebooks run without credentials. Use the same 16 JSON and CSV test cases in any SDK.

## SDK documentation

Choose a language for a read-only REST example or follow the product links for SDK documentation. Each documentation site links to its source repository and setup instructions. API transports, supported methods and prerequisites differ by SDK.

| Read-only example | MT4 API | MT5 API | cTrader API | TradeLocker API | Trade copier |
| --- | --- | --- | --- | --- | --- |
| [C#](https://mrpc.pro/sdks/csharp?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=profile_csharp_en) | [MT4](https://metarpc.github.io/CSharpMT4/) | [MT5](https://metarpc.github.io/CSharpMT5/) | [cTrader](https://metarpc.github.io/CSharpCTrader/) | [TradeLocker](https://metarpc.github.io/CSharpTradeLocker/) | [Copier](https://metarpc.github.io/CSharpCopier/) |
| [Python](https://mrpc.pro/sdks/python?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=profile_python_en) | [MT4](https://metarpc.github.io/PyMT4/) | [MT5](https://metarpc.github.io/PyMT5/) | [cTrader](https://metarpc.github.io/PyCTrader/) | [TradeLocker](https://metarpc.github.io/PyTradeLocker/) | [Copier](https://metarpc.github.io/PyCopier/) |
| [Go](https://mrpc.pro/sdks/go?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=profile_go_en) | [MT4](https://metarpc.github.io/GoMT4/) | [MT5](https://metarpc.github.io/GoMT5/) | [cTrader](https://metarpc.github.io/GoCTrader/) | [TradeLocker](https://metarpc.github.io/GoTradeLocker/) | [Copier](https://metarpc.github.io/GoCopier/) |
| [Java](https://mrpc.pro/sdks/java?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=profile_java_en) | [MT4](https://metarpc.github.io/JavaMT4/) | [MT5](https://metarpc.github.io/JavaMT5/) | [cTrader](https://metarpc.github.io/JavaCTrader/) | [TradeLocker](https://metarpc.github.io/JavaTradeLocker/) | [Copier](https://metarpc.github.io/JavaCopier/) |
| [JavaScript / Node.js](https://mrpc.pro/sdks/node?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=profile_node_en) | [MT4](https://metarpc.github.io/NodeMT4/) | [MT5](https://metarpc.github.io/NodeMT5/) | [cTrader](https://metarpc.github.io/NodeCTrader/) | [TradeLocker](https://metarpc.github.io/NodeTradeLocker/) | [Copier](https://metarpc.github.io/NodeCopier/) |
| [C++](https://mrpc.pro/sdks/cpp?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=profile_cpp_en) | [MT4 · preview](https://metarpc.github.io/CppMT4/) | [MT5 · preview](https://metarpc.github.io/CppMT5/) | [cTrader](https://metarpc.github.io/CppCTrader/) | [TradeLocker](https://metarpc.github.io/CppTradeLocker/) | [Copier](https://metarpc.github.io/CppCopier/) |
| [Rust](https://mrpc.pro/sdks/rust?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=profile_rust_en) | [MT4 · preview](https://metarpc.github.io/RustMT4/) | [MT5 · preview](https://metarpc.github.io/RustMT5/) | [cTrader](https://metarpc.github.io/RustCTrader/) | [TradeLocker](https://metarpc.github.io/RustTradeLocker/) | [Copier](https://metarpc.github.io/RustCopier/) |
| [Ruby](https://mrpc.pro/sdks/ruby?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=profile_ruby_en) | [MT4 · preview](https://metarpc.github.io/RubyMT4/) | [MT5 · preview](https://metarpc.github.io/RubyMT5/) | [cTrader](https://metarpc.github.io/RubyCTrader/) | [TradeLocker](https://metarpc.github.io/RubyTradeLocker/) | [Copier](https://metarpc.github.io/RubyCopier/) |

[List copiers with cURL](https://mrpc.pro/sdks/curl?lang=en&utm_source=github&utm_medium=referral&utm_campaign=sdk_quickstarts&utm_content=profile_curl_en#copier). The [cURL / PowerShell copier reference](https://metarpc.github.io/CurlCopier/) is available alongside the eight language SDKs.

**Preview** describes the SDK, not the underlying API. Review method coverage and test with demo accounts before relying on an integration.

For REST tooling, the [public API catalog](https://mrpc.pro/apis.json) links separate OpenAPI specifications for MT4, MT5, Trade Copier, cTrader, TradeLocker and Cloud EA. These HTTP specifications are distinct from the gRPC SDK contracts above.

## A practical first integration

1. Select your product and language above; follow that SDK’s own installation guide.
2. Start with a demo broker account. Connect, read the account and check the result before sending an order.
3. For a copier, verify symbol mapping and follower sizing, then test opening, closing and pause/resume.
4. Disconnect test sessions and check account usage. Hosted resources use service credit; consult the linked product page for current pricing.

Keep API keys and broker credentials out of repositories, issue reports and screenshots. Use the relevant SDK’s issue tracker for reproducible bugs, with secrets removed.

## Worked examples from our developer publications

Practical checks you can reproduce before using a live account. These articles are written by MetaRPC and link to the matching tools and implementation guides.

| Language | Worked examples |
| --- | --- |
| English | [API acceptance, copier sizing and Go response checks](https://dev.to/timur_khamatov_0d0427f649/series/48070) |
| Español | [Comprueba los símbolos antes de configurar un copiador](https://dev.to/timur_khamatov_0d0427f649/mt4-y-mt5-comprueba-los-simbolos-antes-de-configurar-un-copiador-55i3) |
| Português | [Confira os símbolos antes de configurar um copiador](https://dev.to/timur_khamatov_0d0427f649/mt4-e-mt5-confira-os-simbolos-antes-de-configurar-um-copiador-cco) |
| 日本語 | [Java・BigDecimalでコピー取引のロット数を検証](https://dev.to/timur_khamatov_0d0427f649/javademt4mt5kopiqu-yin-norotutoshu-wojian-zheng-surubigdecimalto23ge-noohuraintesuto-2e38) |
| Français | [Vérifier les volumes du copieur en Java avec BigDecimal](https://metarpc.hashnode.dev/java-verifier-volumes-copieur-mt4-mt5-bigdecimal) |

## Guides in your language

[Save the developer bookmarks or import a tutorial feed](https://github.com/MetaRPC/MetaRPC/tree/main/reading-list). Choose one of 16 languages for 19 walkthroughs, nine SDK and command-line pages, three tools and four product guides.

The product setup pages and video tutorials are localized. SDK code and documentation language varies by repository. Open a tutorial in your language, or copy its RSS link into your feed reader to follow new walkthroughs. Reading the feeds requires no account; hosted terminal use is paid separately.

| Language | API | Copier | Tutorials / RSS |
| --- | --- | --- | --- |
| English | [API setup](https://mrpc.pro/start/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=en_api) | [Trade copier](https://mrpc.pro/start/copier?lang=en&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=en_copier) | [Learn MetaRPC, step by step](https://mrpc.pro/tutorials?lang=en&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=en_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=en) |
| Español | [Integración API](https://mrpc.pro/start/api?lang=es&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=es_api) | [Copiador de operaciones](https://mrpc.pro/start/copier?lang=es&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=es_copier) | [Aprende a usar MetaRPC paso a paso](https://mrpc.pro/tutorials?lang=es&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=es_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=es) |
| Português | [Integração API](https://mrpc.pro/start/api?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=pt_api) | [Copiador de operações](https://mrpc.pro/start/copier?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=pt_copier) | [Aprenda a usar o MetaRPC passo a passo](https://mrpc.pro/tutorials?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=pt_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=pt) |
| Français | [Intégration API](https://mrpc.pro/start/api?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=fr_api) | [Copieur de transactions](https://mrpc.pro/start/copier?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=fr_copier) | [Découvrez MetaRPC pas à pas](https://mrpc.pro/tutorials?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=fr_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=fr) |
| Русский | [Подключение API](https://mrpc.pro/start/api?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ru_api) | [Копирование сделок](https://mrpc.pro/start/copier?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ru_copier) | [MetaRPC: пошаговые видеоинструкции](https://mrpc.pro/tutorials?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ru_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=ru) |
| العربية | [ربط API](https://mrpc.pro/start/api?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ar_api) | [نسخ الصفقات](https://mrpc.pro/start/copier?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ar_copier) | [تعلّم استخدام MetaRPC خطوة بخطوة](https://mrpc.pro/tutorials?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ar_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=ar) |
| Türkçe | [API bağlantısı](https://mrpc.pro/start/api?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=tr_api) | [İşlem kopyalama](https://mrpc.pro/start/copier?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=tr_copier) | [MetaRPC'yi adım adım öğrenin](https://mrpc.pro/tutorials?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=tr_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=tr) |
| Bahasa Indonesia | [Integrasi API](https://mrpc.pro/start/api?lang=id&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=id_api) | [Penyalin transaksi](https://mrpc.pro/start/copier?lang=id&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=id_copier) | [Pelajari MetaRPC langkah demi langkah](https://mrpc.pro/tutorials?lang=id&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=id_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=id) |
| Tiếng Việt | [Tích hợp API](https://mrpc.pro/start/api?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=vi_api) | [Sao chép giao dịch](https://mrpc.pro/start/copier?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=vi_copier) | [Tìm hiểu MetaRPC từng bước](https://mrpc.pro/tutorials?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=vi_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=vi) |
| ไทย | [เชื่อมต่อ API](https://mrpc.pro/start/api?lang=th&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=th_api) | [คัดลอกการซื้อขาย](https://mrpc.pro/start/copier?lang=th&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=th_copier) | [เรียนรู้ MetaRPC ทีละขั้นตอน](https://mrpc.pro/tutorials?lang=th&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=th_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=th) |
| 中文 | [API 接入](https://mrpc.pro/start/api?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=zh_api) | [交易复制](https://mrpc.pro/start/copier?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=zh_copier) | [一步步学会使用 MetaRPC](https://mrpc.pro/tutorials?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=zh_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=zh) |
| 日本語 | [API 接続](https://mrpc.pro/start/api?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ja_api) | [取引コピー](https://mrpc.pro/start/copier?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ja_copier) | [MetaRPCをステップごとに学ぶ](https://mrpc.pro/tutorials?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ja_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=ja) |
| 한국어 | [API 연결](https://mrpc.pro/start/api?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ko_api) | [거래 복사](https://mrpc.pro/start/copier?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ko_copier) | [단계별로 배우는 MetaRPC](https://mrpc.pro/tutorials?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ko_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=ko) |
| हिन्दी | [API से जुड़ें](https://mrpc.pro/start/api?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=hi_api) | [ट्रेड कॉपी करें](https://mrpc.pro/start/copier?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=hi_copier) | [MetaRPC को चरण-दर-चरण सीखें](https://mrpc.pro/tutorials?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=hi_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=hi) |
| বাংলা | [API সংযোগ](https://mrpc.pro/start/api?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=bn_api) | [ট্রেড কপি](https://mrpc.pro/start/copier?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=bn_copier) | [ধাপে ধাপে MetaRPC শিখুন](https://mrpc.pro/tutorials?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=bn_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=bn) |
| اردو | [API سے جوڑیں](https://mrpc.pro/start/api?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ur_api) | [ٹریڈ کاپی کریں](https://mrpc.pro/start/copier?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ur_copier) | [MetaRPC کا استعمال مرحلہ وار سیکھیں](https://mrpc.pro/tutorials?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=profile_sdk_directory&utm_content=ur_tutorials) · [RSS](https://mrpc.pro/tutorials/feed.xml?lang=ur) |

Links back to MetaRPC use campaign tags to measure visits from this directory. No ad budget is attached to this page.

## License

MIT. See [LICENSE](LICENSE).
