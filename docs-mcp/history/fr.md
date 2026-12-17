# MT4 · MT5 · Trade Copier — Quel identifiant faut-il pour consulter l’historique ?

[Claude Code · MCP](README.md) · [SDK](../guides/fr.md) · [Python](../test_history.py)

L’outil lit une copie locale de la documentation. Il ne se connecte à aucun compte et ne passe aucun ordre. Ne saisissez jamais de clé ni de mot de passe.

> Utilise uniquement lookup_method. Compare les quatre lignes et indique où placer chaque identifiant. N’envoie aucune requête HTTP.

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

Pour MT4 et MT5, l’identifiant du terminal se place dans un en-tête. Pour le copieur, le paramètre de requête passe de `copierId` à `id` quand on quitte le journal des transactions pour le journal général. Ne saisis aucun identifiant de connexion dans le message.

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_fr) · [MT5](https://mrpc.pro/tutorials/console/history?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_fr) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_fr)
