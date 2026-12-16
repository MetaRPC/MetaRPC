# MetaRPC · API reference · English

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_en.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_en.tgz) · [SHA-256](../SHA256SUMS)

Copy the XML feed URL into Dash or Zeal. To use a browser instead, extract the TGZ archive and open

`MetaRPC_en.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_en.xml
```

This tool reads a local copy of the documentation. It cannot sign in or trade. Never enter a key or password.

## Examples

```http
GET /AccountSummary
```

| API | Authentication |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

A plus sign (+) means both fields are needed. A vertical bar (|) separates alternatives. ∅ means no scheme is specified. Prefer headers and check OpenAPI before sending a request.

Check conditional inputs and permissions in the full specification.

**cTrader · TradeLocker** — Demo only

[← MetaRPC · 16](../README.md) · [Open online ↗](https://mrpc.pro/api?lang=en&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_en#sdk-directory)
