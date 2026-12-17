# MT4, MT5 and Trade Copier API headers in Hoppscotch

Does an API key alone identify the account you want to read? Compare six API definitions before you write any connection code. The collection makes six GET requests for public JSON documents. Keep credentials empty. No broker connection, trading request or paid session is created.

## Run the checks

Choose a collection below and save the JSON under the filename shown. In that directory, use Node.js 22 or newer and npm. The first run may download the [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview) from npm. The example uses English.

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-en.json --reporter-junit metarpc-headers.xml
```

Look for six passed requests and 34 passed tests. For each endpoint, the tests check HTTP status, the document title, the GET operation, its named header definitions and a matching security option. A passing result means the documents describe this option. It says nothing about your account access or broker availability.

## Read the result

| Service | Operation in the specification | Header option checked |
|---|---|---|
| MT4 and MT5 | `GET /AccountSummary` | `APIKey` and terminal `id` together |
| cTrader and TradeLocker | `GET /AccountSummary` | `APIKey` and connection `id` together |
| Trade Copier | `GET /CopiersByApiKey` | `ApiKey` alone |
| Cloud EA | `GET /Ea/Accounts` | `APIKey` alone |

HTTP header names are case-insensitive. Use the spelling in your client’s reference. A terminal ID and a provider connection ID have different meanings even though both use the header `id`.

If a check fails, find the failing path under `paths` and inspect `get.security`. If the operation omits it, read the root `security` entry. Both keys must be in the **same object** for the paired check to pass. Two objects each containing one key describe alternative ways to authenticate. An empty list on the operation overrides the root. The test deliberately accepts other options alongside a matching group. Keep keys out of URLs and shared collections.

## Collections and guides

Descriptions and guide notes are localized. Protocol names and test labels stay in English for comparison across reports.

| Guide | Save JSON |
|---|---|
| [English](../guides/en.md) | [metarpc-headers-en.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-en.json) |
| [Español](../guides/es.md) | [metarpc-headers-es.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-es.json) |
| [Português](../guides/pt.md) | [metarpc-headers-pt.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-pt.json) |
| [Français](../guides/fr.md) | [metarpc-headers-fr.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-fr.json) |
| [Русский](../guides/ru.md) | [metarpc-headers-ru.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-ru.json) |
| [中文](../guides/zh.md) | [metarpc-headers-zh.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-zh.json) |
| [日本語](../guides/ja.md) | [metarpc-headers-ja.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-ja.json) |
| [한국어](../guides/ko.md) | [metarpc-headers-ko.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-ko.json) |
| [العربية](../guides/ar.md) | [metarpc-headers-ar.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-ar.json) |
| [हिन्दी](../guides/hi.md) | [metarpc-headers-hi.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-hi.json) |
| [বাংলা](../guides/bn.md) | [metarpc-headers-bn.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-bn.json) |
| [اردو](../guides/ur.md) | [metarpc-headers-ur.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-ur.json) |
| [Türkçe](../guides/tr.md) | [metarpc-headers-tr.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-tr.json) |
| [ไทย](../guides/th.md) | [metarpc-headers-th.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-th.json) |
| [Bahasa Indonesia](../guides/id.md) | [metarpc-headers-id.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-id.json) |
| [Tiếng Việt](../guides/vi.md) | [metarpc-headers-vi.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-vi.json) |

[Compare request headers offline](../../request-lab/README.md) · [Other API clients](../README.md)
