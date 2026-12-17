# Consulter les méthodes des API MT4 et MT5 hors ligne

[MetaRPC · MCP](../README.md) · [Ouvrir le guide MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_fr) · [Calculer le volume à copier](https://mrpc.pro/tools/copier-sizing?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_fr)

L’outil lit une copie locale de la documentation. Il ne se connecte à aucun compte et ne passe aucun ordre. Ne saisissez jamais de clé ni de mot de passe.

## Serveur MCP MetaTrader pour VS Code

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> Compare les méthodes de cotation de MT4 et MT5. Quels en-têtes chacune utilise-t-elle ? Affiche les chemins sans envoyer de requête.

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**Guide de la console MT5**](https://mrpc.pro/tutorials/console/workflow?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_fr) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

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

## Utiliser un assistant de programmation sans serveur MCP

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · Vérifiez le dossier et copiez-le dans le répertoire des compétences de votre assistant. Essayez cette question.

> Compare `GET /AccountSummary` pour MT5 et Trade Copier. Lequel exige un identifiant de terminal ? Montre-moi l’exemple MT5 en Java.

[Voir l’exemple MT5 en Java](https://mrpc.pro/sdks/java?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_fr#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)

## Vérifier une requête dans votre éditeur

[**Installation** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

Examinez le module avant de l’installer. Retirez les données privées de la requête. Votre assistant peut traiter le texte à distance.

> Sur MT5, j’utilise `GET /AccountSummary` avec le seul en-tête `ApiKey`. Que manque-t-il ? Compare avec `GET /CopiersByApiKey` de Trade Copier. Montre les deux exemples en `C#` sans rien envoyer.

MT5 exige aussi l’en-tête `id` du terminal. Pour lister les copieurs, `ApiKey` suffit. Changer les majuscules ne remplace pas l’en-tête manquant.

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_fr#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_fr#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### Vérifier la lecture des cotations dans Gemini CLI

[Installation et vérification](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

Indiquez uniquement les noms des produits. Gemini peut traiter votre demande à distance. Ne saisissez aucun identifiant secret.

```text
/metarpc:quotes MT4 MT5 Français
/metarpc:headers MT5 Trade Copier Français
/metarpc:sdk ct rust Français
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

L’écart de la première cotation vaut 0,0002. La seconde n’a pas de prix vendeur (ask). Laissez l’écart indéterminé au lieu de saisir zéro.

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_fr#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_fr) · [Cloud EA](https://mrpc.pro/start/ea?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_fr)
