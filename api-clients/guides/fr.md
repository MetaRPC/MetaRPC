# Vérifier six API avant la connexion

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

Chaque requête GET télécharge un document OpenAPI public. Aucune clé ni aucun identifiant de courtier ne sont nécessaires. Ces tests n’ouvrent aucune connexion payante et ne passent aucun ordre.

1. Importez le fichier JSON dans Postman, ouvrez le dossier `bruno` dans Bruno ou le fichier .http dans votre IDE. Envoyez les six requêtes.
2. Repérez le chemin indiqué dans l’objet `paths` et vérifiez l’opération get. HTTP 200 confirme uniquement l’accès à la spécification. Pour estimer le coût, choisissez cTrader / TradeLocker et indiquez zéro copieur si vous utilisez uniquement l’API.

### Postman · Newman · Quels en-têtes cette requête utilise-t-elle ?

[Vérifier six définitions d’API avec Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-fr.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-fr.postman_collection.json
```

### Hoppscotch · Quels en-têtes cette requête utilise-t-elle ?

Enregistrez le fichier JSON et exécutez la commande ci-dessous. Les 34 vérifications portent sur six définitions publiques d’API. Pour MT4 et MT5, `GET /AccountSummary` associe `APIKey` et `id`. Pour Trade Copier, `GET /CopiersByApiKey` accepte aussi l’en-tête `ApiKey` seul. Laissez les identifiants vides pour ce test.

[metarpc-headers-fr.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-fr.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-fr.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/fr.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/fr.json)

Téléchargez la collection YAML et importez-la dans Insomnia. Sélectionnez Public et lancez les six requêtes. Les 22 vérifications portent sur les définitions publiques des API. Le lien OpenAPI importe les requêtes sans les tests.

**Ouvrir dans Insomnia**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/fr.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/fr.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/fr.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/fr.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/fr.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/fr.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

Où trouver la dernière cotation ? Dans MT4, cherchez `GET /Quote`. Dans MT5, cherchez `GET /SymbolInfoTick`. Les deux proposent `GET /OnSymbolTick` pour le flux de ticks. Cet exemple lit uniquement les définitions des API.

```sh
dotnet run --file Compare.cs -- "*" fr
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [Choisissez votre langage et votre API](https://mrpc.pro/api?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_fr#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [Choisissez votre langage et votre API](https://mrpc.pro/api?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_fr#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [Calculateur de lots pour copieur de trades](https://mrpc.pro/tools/copier-sizing?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_fr) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [Calculateur de coût des terminaux hébergés](https://mrpc.pro/tools/terminal-cost?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_fr) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [Calculateur de coût des terminaux hébergés](https://mrpc.pro/tools/terminal-cost?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_fr) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_fr) |

## Exemples en lecture seule

[C#](https://mrpc.pro/sdks/csharp?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_fr) · [C++](https://mrpc.pro/sdks/cpp?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_fr) · [Go](https://mrpc.pro/sdks/go?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_fr) · [Java](https://mrpc.pro/sdks/java?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_fr) · [Node.js](https://mrpc.pro/sdks/node?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_fr) · [Python](https://mrpc.pro/sdks/python?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_fr) · [Ruby](https://mrpc.pro/sdks/ruby?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_fr) · [Rust](https://mrpc.pro/sdks/rust?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_fr) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_fr#copier)

[Vérificateur de correspondance des symboles du courtier](https://mrpc.pro/tools/symbol-mapping?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_fr) · [Ping vers les serveurs des courtiers](https://mrpc.pro/broker-ping?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_fr)
