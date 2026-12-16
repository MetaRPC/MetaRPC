---
name: metarpc-api-reference
description: Look up MetaRPC REST methods, compare authentication requirements across MetaRPC products, and find the corresponding MetaRPC SDK or localized example. Use for questions about MetaRPC integrations, including MT4, MT5, cTrader, TradeLocker, Trade Copier and Cloud EA.
---

# MetaRPC API reference

Use the bundled December 15, 2026 snapshot for documentation questions. No server, credentials or account calls are needed.

## Match the operation

Choose the product first. Search its file by path and HTTP verb. When a name is ambiguous, compare the relevant rows or ask which product the integration uses.

- [MT4](references/mt4.md) and [MT5](references/mt5.md)
- [Trade Copier](references/copy.md)
- [cTrader](references/ct.md) and [TradeLocker](references/tl.md)
- [Cloud EA](references/ea.md)

Read each auth alternative as a complete set. Required parameters still apply. An unspecified security declaration does not establish anonymous access. Prefer header authentication where the operation supports it. Keep examples free of real credentials and avoid putting secrets in URLs.

For example, MT4 and MT5 `GET /AccountSummary` use the service key and terminal `id` headers together. Trade Copier has its own `/AccountSummary` with different options. A terminal ID and a broker login are different identifiers.

## Choose a client

Use the [SDK directory](references/sdks.md) for product coverage, preview status, source repositories, and localized examples. Distinguish the language of the guide from the language of the code. Match the user's platform when linking to the relevant example.

## Check the limits of the snapshot

The tables cover path, verb, security declarations and required input names. For types, optional fields, response schemas or current behavior, consult the linked public OpenAPI document when possible. Identify anything you could not verify. A GET can change state. This lookup does not run requests, manage accounts or execute trades.
