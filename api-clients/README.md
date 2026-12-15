# MetaRPC API checks for Postman, Bruno and HTTP clients

Does the platform you want document the operation you need? Check the six public API definitions before you write a client. Each request downloads a JSON document from mrpc.pro. Leave authentication empty. No account, paid connection or order is created.

[English](guides/en.md) · [Español](guides/es.md) · [Português](guides/pt.md) · [Français](guides/fr.md) · [Русский](guides/ru.md) · [中文](guides/zh.md) · [日本語](guides/ja.md) · [한국어](guides/ko.md) · [العربية](guides/ar.md) · [हिन्दी](guides/hi.md) · [Bahasa Indonesia](guides/id.md) · [Türkçe](guides/tr.md) · [Tiếng Việt](guides/vi.md) · [ไทย](guides/th.md) · [বাংলা](guides/bn.md) · [اردو](guides/ur.md)

## Run one check

- **Postman** — Import [the collection](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) using its URL or the downloaded JSON. Select **MT5** and send the request. The Tests tab should show three passes.
- **Bruno** — Download the repository and open the [bruno](bruno) folder as a collection. Run the MT5 request. With the [Bruno CLI](https://www.usebruno.com/product/cli) installed, run `bru run` from that folder to check all six definitions.
- **IDE HTTP client** — Open [metarpc.http](metarpc.http). Send the MT5 block and look under `paths` for `/AccountSummary` and then `get`. See [HTTP request syntax](https://www.jetbrains.com/help/idea/exploring-http-syntax.html).
- **Command line** — With Newman installed, run `newman run metarpc.postman_collection.json` from this directory. The [Postman import guide](https://learning.postman.com/docs/getting-started/importing-and-exporting/importing-data) also covers file and URL imports.

## Compare the contracts

| Public document | Paths as of 15 Dec 2026 | Look up in the document | Next step |
|---|---:|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | 53 | `GET /AccountSummary` | [Explore MT4 SDKs](https://mrpc.pro/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_en#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | 78 | `GET /AccountSummary` | [Explore MT5 SDKs](https://mrpc.pro/api?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_en#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | 92 | `GET /GetCopier` | [Check copier lot sizing](https://mrpc.pro/tools/copier-sizing?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_en) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | 28 | `GET /AccountSummary` | [Estimate cTrader costs](https://mrpc.pro/tools/terminal-cost?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_en) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | 25 | `GET /AccountSummary` | [Estimate TradeLocker costs](https://mrpc.pro/tools/terminal-cost?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_en) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | 16 | `GET /Account/Terminals` | [Explore Cloud EA setup](https://mrpc.pro/start/ea?lang=en&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_en) |

### What the checks prove

The two collections check the HTTP status, the API title and the named GET operation. A passing run confirms that the public contract is readable. It cannot confirm your permissions, broker connectivity or the results of an authenticated request. The IDE file leaves the inspection to you.

For example, MT4 and MT5 both describe `GET /AccountSummary`. Compare its parameters and response schema before reusing a model between platforms. For the copier, inspect `GET /GetCopier` in the contract and consult the [authentication guide](https://metarpc.github.io/NodeCopier/authentication/) before private calls. Never put secrets in links, examples or shared files.

### When you are ready for a demo

[Choose a language](../README.md#sdk-documentation) for the corresponding SDK. SDK examples can use gRPC while these checks describe REST. Connected services are paid. For cTrader and TradeLocker choose the shared provider option in the calculator and set copiers to zero for an API-only estimate. Disconnect the account when finished.
