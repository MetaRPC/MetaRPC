# MetaRPC · Referensi API · Bahasa Indonesia

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_id.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_id.tgz) · [SHA-256](../SHA256SUMS)

Salin URL umpan XML ke Dash atau Zeal. Untuk membacanya di peramban, ekstrak arsip TGZ lalu buka

`MetaRPC_id.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_id.xml
```

Alat ini membaca salinan dokumentasi lokal. Alat ini tidak dapat masuk ke akun atau mengirim order. Jangan masukkan kunci atau kata sandi.

## Contoh

```http
GET /AccountSummary
```

| API | Autentikasi |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

Tanda + menghubungkan kolom yang wajib diisi bersama. Tanda | memisahkan pilihan. ∅ berarti skema tidak disebutkan. Utamakan header dan periksa OpenAPI sebelum mengirim permintaan.

Periksa input bersyarat dan izin di spesifikasi lengkap.

**cTrader · TradeLocker** — Khusus demo

[← MetaRPC · 16](../README.md) · [Buka daring ↗](https://mrpc.pro/api?lang=id&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_id#sdk-directory)
