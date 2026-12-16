# MetaRPC offline reference for Dash and Zeal

Search **337 HTTP methods**, **41 SDK entries** and **six product guides** on your own machine. Each download contains a SQLite index and static HTML. No scripts run, no sign-in is needed, and the reference never calls a trading API. Links to examples and current specifications open online.

## Compare the same method across products

Search for `AccountSummary`. Choose **GET /AccountSummary · MT5**, then follow the related method for **Trade Copier**. MT4 and MT5 use both `APIKey` and `id` headers here. The copier specification lists the `ApiKey` header and the `apiKey` query parameter as alternatives. Prefer the header to keep keys out of URLs. Never put credentials into the search box.

Select a client to see its examples and source repository. The labels identify preview clients and demo-only cTrader and TradeLocker access. This snapshot includes Cloud EA methods as well. Method names, protocol fields and package names keep their original spelling across all translations.

## Install

1. Copy your language’s **XML** link below. Use the feed option in [Dash](https://kapeli.com/docsets) or **Tools → Docsets → Add feed** in [Zeal](https://zealdocs.org/usage.html).
2. Alternatively, download the **TGZ** archive. Check its [SHA-256 digest](SHA256SUMS), extract it and open `Contents/Resources/Documents/index.html` inside the `.docset` folder in a browser.
3. Search by method, product or language. Open the linked specification to check conditional requirements and changes since the snapshot.

## Languages

| Guide | Feed | Download |
| --- | --- | --- |
| [English](guides/en.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_en.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_en.tgz) |
| [Español](guides/es.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_es.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_es.tgz) |
| [Português](guides/pt.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_pt.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_pt.tgz) |
| [Français](guides/fr.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_fr.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_fr.tgz) |
| [Русский](guides/ru.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ru.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ru.tgz) |
| [中文](guides/zh.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_zh.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_zh.tgz) |
| [日本語](guides/ja.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ja.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ja.tgz) |
| [한국어](guides/ko.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ko.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ko.tgz) |
| [Tiếng Việt](guides/vi.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_vi.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_vi.tgz) |
| [Bahasa Indonesia](guides/id.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_id.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_id.tgz) |
| [ไทย](guides/th.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_th.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_th.tgz) |
| [Türkçe](guides/tr.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_tr.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_tr.tgz) |
| [العربية](guides/ar.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ar.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ar.tgz) |
| [हिन्दी](guides/hi.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_hi.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_hi.tgz) |
| [বাংলা](guides/bn.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_bn.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_bn.tgz) |
| [اردو](guides/ur.md) | [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ur.xml) | [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ur.tgz) |

## Rebuild or audit

Snapshot dated 16 December 2026. From a checkout of this repository, use Python 3.11 or newer with SQLite support.

```sh
cd docsets
python make.py
python test_docsets.py
```

The builder reads [the method and SDK catalogues](../docs-mcp), `details.json` for optional inputs and response codes, and `labels.json` for local translations. The test checks the archive contents, index, links and authentication metadata. Digests refer to the distributed archives. SQLite versions can produce different bytes on a local rebuild.
