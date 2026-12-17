# MT4 ve MT5 API yöntemlerini çevrimdışı arayın

[MetaRPC · MCP](../README.md) · [MT4 kılavuzunu aç](https://mrpc.pro/tutorials/console/mt4-workflow?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_tr) · [Kopyalanacak lot miktarını hesapla](https://mrpc.pro/tools/copier-sizing?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_tr)

Bu araç belgelerin yerel kopyasını okur. Hesaba giriş yapamaz ve emir gönderemez. Anahtar veya parola girmeyin.

## VS Code için MetaTrader belge sunucusu (MCP)

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> MT4 ve MT5 fiyat sorgulama yöntemlerini karşılaştır. Her biri hangi başlıkları kullanıyor? İstek göndermeden yolları göster.

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**MT5 konsol kılavuzu**](https://mrpc.pro/tutorials/console/workflow?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_tr) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

## AccountSummary · MT4 / MT5

> MT4 ve MT5 için AccountSummary istek başlıklarını karşılaştır. Terminali hangi alan tanımlar?

```sh
python lookup.py --method AccountSummary --lang tr
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> MT4 için Go örneğini ve Trade Copier için Rust kılavuzunu bul.

```sh
python lookup.py --product mt4 --sdk go --lang tr
python lookup.py --product copy --sdk rust --lang tr
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=tr&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_tr#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_tr#copier) · [Postman / Bruno](../../api-clients/guides/tr.md)

## MCP sunucusu olmadan kodlama asistanı kullanın

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · Klasörü inceleyip asistanınızın beceri dizinine kopyalayın. Şu soruyu deneyin.

> MT5 ile Trade Copier için `GET /AccountSummary` çağrılarını karşılaştır. Hangisi terminal kimliği gerektiriyor? MT5 için Java örneğini göster.

[MT5 için Java örneğini inceleyin](https://mrpc.pro/sdks/java?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_tr#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)

## İsteği düzenleyicinizde inceleyin

[**Kurulum** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

Eklentiyi kurmadan önce dosyalarını inceleyin. İstekteki özel bilgileri kaldırın. Asistanınız metni uzak bir sunucuda işleyebilir.

> MT5 için `GET /AccountSummary` isteğimde yalnızca `ApiKey` başlığı var. Ne eksik? Trade Copier için `GET /CopiersByApiKey` ile karşılaştır. İki `C#` örneğini de istek göndermeden göster.

MT5 ayrıca terminali belirten `id` başlığını gerektirir. Kopyalayıcıları listelemek için `ApiKey` yeterlidir. Büyük ve küçük harfleri değiştirmek eksik başlığı eklemez.

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_tr#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_tr#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### Gemini CLI ile fiyat okuma mantığını kontrol edin

[Kurulum ve inceleme](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

Yalnızca ürün adlarını girin. Gemini isteğinizi uzak bir sunucuda işleyebilir. Erişim bilgilerinizi paylaşmayın.

```text
/metarpc:quotes MT4 MT5 Türkçe
/metarpc:headers MT5 Trade Copier Türkçe
/metarpc:sdk ct rust Türkçe
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

İlk kotasyonda alış ve satış farkı 0,0002. İkinci kotasyonda ask değeri eksik. Sıfır yazmak yerine farkı belirsiz bırakın.

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_tr#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_tr) · [Cloud EA](https://mrpc.pro/start/ea?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_tr)
