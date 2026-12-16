# MetaRPC · Référence de l’API · Français

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_fr.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_fr.tgz) · [SHA-256](../SHA256SUMS)

Copiez l’adresse du flux XML dans Dash ou Zeal. Pour consulter la référence dans un navigateur, décompressez l’archive TGZ et ouvrez

`MetaRPC_fr.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_fr.xml
```

L’outil lit une copie locale de la documentation. Il ne se connecte à aucun compte et ne passe aucun ordre. Ne saisissez jamais de clé ni de mot de passe.

## Exemples

```http
GET /AccountSummary
```

| API | Authentification |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

Le signe + relie les champs exigés ensemble. La barre | sépare les options. ∅ indique qu’aucun schéma n’est précisé. Privilégiez les en-têtes et vérifiez la définition OpenAPI avant l’envoi.

Vérifiez les champs conditionnels et les autorisations dans la spécification complète.

**cTrader · TradeLocker** — Démo uniquement

[← MetaRPC · 16](../README.md) · [Ouvrir en ligne ↗](https://mrpc.pro/api?lang=fr&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_fr#sdk-directory)
