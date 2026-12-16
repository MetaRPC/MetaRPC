# Node-RED flow for MT4, MT5 and Trade Copier dashboards

A dashboard reads zero pending orders. Are there still open positions? Import the [English flow](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-en.json) or choose a guide with a localized flow below. Click the second and third Inject buttons to compare a complete MT5 reply with a missing list.

[English](guides/en.md) · [Español](guides/es.md) · [Português](guides/pt.md) · [Français](guides/fr.md) · [Русский](guides/ru.md) · [中文](guides/zh.md) · [日本語](guides/ja.md) · [한국어](guides/ko.md) · [Tiếng Việt](guides/vi.md) · [Bahasa Indonesia](guides/id.md) · [ไทย](guides/th.md) · [Türkçe](guides/tr.md) · [العربية](guides/ar.md) · [हिन्दी](guides/hi.md) · [বাংলা](guides/bn.md) · [اردو](guides/ur.md)

## Run locally

1. Save the JSON file linked in your guide. Use the [Node-RED import dialog](https://nodered.org/docs/user-guide/editor/workspace/import-export) in an empty local workspace.
2. Review the Function node before deploying. It has two outputs, one for summaries and one for messages that need review. The flow has no HTTP nodes, credentials, timers, external modules or storage.
3. Deploy, open the Debug sidebar and press each of the seven Inject buttons. The [expected results](guides/en.md) show five summaries and two warnings. The links in the node notes are optional and open documentation or product pages.

## What to check before you reuse the pattern

| API | Example | Reason |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `/OpenedOrders` | `data.orderInfos` gives one record count. |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `/OpenedOrders` | Count `data.openedOrders` and `data.positionInfos` separately. Reject a missing list. |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `/GetCopier` | `paused` and `copyPendingOrders` are independent settings. Neither proves a successful copy. |
| [cTrader](https://mrpc.pro/openapi/ct.json) and [TradeLocker](https://mrpc.pro/openapi/tl.json) | `/AccountSummary` | Keep `balance.value` as decimal text, including trailing zeros. Reject missing amounts. |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `/Account/Terminals` | When `unavailable` lists a platform, an empty array cannot establish a zero total. |

The examples use synthetic data and exercise only the fields above. The sample accepts three uppercase currency letters and simple decimal strings. It checks list shape, not individual order validity. Do not paste credentials, account identifiers or actual responses into the editor. Keep the flow disconnected from live accounts and execution systems.

[Try the MT4 and MT5 migration lab](../migration) · [Explore API clients](../api-clients) · [Compare copier sizing](../copier-lab)
