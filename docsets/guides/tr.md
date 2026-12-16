# MetaRPC · API başvurusu · Türkçe

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_tr.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_tr.tgz) · [SHA-256](../SHA256SUMS)

XML akışının adresini Dash veya Zeal’e yapıştırın. Tarayıcıda okumak için TGZ arşivini çıkarın ve şu dosyayı açın.

`MetaRPC_tr.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_tr.xml
```

Bu araç belgelerin yerel kopyasını okur. Hesaba giriş yapamaz ve emir gönderemez. Anahtar veya parola girmeyin.

## Örnekler

```http
GET /AccountSummary
```

| API | Kimlik doğrulama |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

+ işareti birlikte gereken alanları birleştirir. | işareti seçenekleri ayırır. ∅ şema belirtilmediği anlamına gelir. Başlıkları tercih edin ve isteği göndermeden önce OpenAPI tanımını inceleyin.

Koşula bağlı girdiler ve izinler için tam teknik özelliklere bakın.

**cTrader · TradeLocker** — Yalnızca demo

[← MetaRPC · 16](../README.md) · [Çevrimiçi aç ↗](https://mrpc.pro/api?lang=tr&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_tr#sdk-directory)
