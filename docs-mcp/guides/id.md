# Cari metode API MT4 dan MT5 secara luring

[MetaRPC · MCP](../README.md) · [Buka panduan MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=id&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_id) · [Hitung volume yang disalin](https://mrpc.pro/tools/copier-sizing?lang=id&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_id)

Alat ini membaca salinan dokumentasi lokal. Alat ini tidak dapat masuk ke akun atau mengirim order. Jangan masukkan kunci atau kata sandi.

## AccountSummary · MT4 / MT5

> Bandingkan header permintaan AccountSummary di MT4 dan MT5. Kolom mana yang mengidentifikasi terminal?

```sh
python lookup.py --method AccountSummary --lang id
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> Cari contoh Go untuk MT4 dan panduan Rust untuk Trade Copier.

```sh
python lookup.py --product mt4 --sdk go --lang id
python lookup.py --product copy --sdk rust --lang id
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=id&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_id#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=id&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_id#copier) · [Postman / Bruno](../../api-clients/guides/id.md)
