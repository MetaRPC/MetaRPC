# Vérifier un tableau de bord MT5 dans Node-RED

[↓ metarpc-fr.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-fr.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

Importez le fichier JSON dans un espace local vide. Vérifiez le flux, cliquez sur Deploy, ouvrez Debug puis cliquez une fois sur chaque bouton Inject. Les exemples restent sur votre machine. Ne collez jamais de mots de passe ni de réponses réelles.

MT5 indique zéro ordre en attente et deux positions. Si une liste manque, le message passe par la deuxième sortie. Un copieur en pause peut conserver la copie des ordres en attente activée. La dernière liste de terminaux est incomplète.

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | Résumé | `orderRecords: 2` |
| MT5 | Résumé | `pendingOrders: 0, positions: 2` |
| MT5 · Liste absente | À vérifier | `incomplete_snapshot` |
| Trade Copier | Résumé | `paused: true, copyPendingOrders: true` |
| cTrader | Résumé | `"0.00" USD` |
| TradeLocker | Résumé | `"1234.5600" EUR` |
| Cloud EA | À vérifier | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=fr&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_fr#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=fr&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_fr#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=fr&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_fr) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=fr&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_fr) · [Cloud EA](https://mrpc.pro/start/ea?lang=fr&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_fr)

[MT4 → MT5](../../migration/mt4-mt5-fr.ipynb) · [REST API](../../api-clients/guides/fr.md)
