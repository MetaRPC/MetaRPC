# Consulter les méthodes des API MT4 et MT5 hors ligne

[MetaRPC · MCP](../README.md) · [Ouvrir le guide MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_fr) · [Calculer le volume à copier](https://mrpc.pro/tools/copier-sizing?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_fr)

L’outil lit une copie locale de la documentation. Il ne se connecte à aucun compte et ne passe aucun ordre. Ne saisissez jamais de clé ni de mot de passe.

## AccountSummary · MT4 / MT5

> Compare les en-têtes de la requête AccountSummary pour MT4 et MT5. Quel champ identifie le terminal ?

```sh
python lookup.py --method AccountSummary --lang fr
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> Trouve l’exemple en Go pour MT4 et le guide Rust pour Trade Copier.

```sh
python lookup.py --product mt4 --sdk go --lang fr
python lookup.py --product copy --sdk rust --lang fr
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=fr&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_fr#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_fr#copier) · [Postman / Bruno](../../api-clients/guides/fr.md)
