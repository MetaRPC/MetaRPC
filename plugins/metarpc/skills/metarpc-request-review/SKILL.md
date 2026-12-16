---
name: metarpc-request-review
description: Review redacted MetaRPC REST requests for MT4, MT5, Trade Copier, cTrader, TradeLocker or Cloud EA. Check the URL, verb, headers and required inputs against the bundled snapshot, and show a matching read example. For static review only.
---

# Review a MetaRPC request

Use the local December 15, 2026 reference. Work with placeholders and header names. Omit values and query strings containing credentials from the answer. Never request keys, fetch secrets, execute examples or call the service during this review. A GET can change state.

## Identify the product

Match the exact hostname and verb plus path. Compare the intended product with the actual host, especially if a copied request still points at MT5. If the caller omitted a product and several match, explain the difference before choosing a sample.

| Product | Host | Contract | Example GET |
| --- | --- | --- | --- |
| MT4 | mt4.mrpc.pro | [MT4](references/mt4.md) | /AccountSummary |
| MT5 | mt5.mrpc.pro | [MT5](references/mt5.md) | /AccountSummary |
| Trade Copier | copy.mrpc.pro | [Copier](references/copy.md) | /CopiersByApiKey |
| cTrader | ct.mrpc.pro | [cTrader](references/ct.md) | /AccountSummary |
| TradeLocker | tl.mrpc.pro | [TradeLocker](references/tl.md) | /AccountSummary |
| Cloud EA | back.mrpc.pro | [EA](references/ea.md) | /Account/Terminals |

## Check the smallest correction

Choose one complete authentication alternative. Also check required inputs including any required body. Compare HTTP header names case-insensitively. Prefer a supported header over a credential in the URL. Missing security metadata leaves access uncertain. A match cannot establish that the credential works, the account is connected or a response succeeded.

For example, `GET /AccountSummary` on MT5 with `ApiKey` alone is missing the terminal `id` header. Changing the capitalization will not fix it. A broker login and a terminal ID serve different purposes. On the copier host the same path has different requirements. Check its own row before adding an ID.

Report the mismatch and a redacted correction in the developer's language. Flag anything the table cannot settle, including types and optional fields. When relevant, point to the public OpenAPI link in the product table for the full schema.

## Choose a working example

Only for the six GETs above, use the relevant client file and exact product section. The samples print HTTP status. cTrader and TradeLocker are demo-only in these guides.

[C#](references/example-csharp.md) · [C++](references/example-cpp.md) · [Go](references/example-go.md) · [Java](references/example-java.md) · [Node.js](references/example-javascript.md) · [Python](references/example-python.md) · [Ruby](references/example-ruby.md) · [Rust](references/example-rust.md) · [cURL](references/example-shellscript.md)

For SDK questions consult the [SDK directory](references/sdks.md). Preserve any preview label. An HTTP example does not imply a dedicated SDK exists. For localized help use the matching guide language and requested code language independently.
