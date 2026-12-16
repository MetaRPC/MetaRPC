# Confira um painel do MT5 no Node-RED

[↓ metarpc-pt.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-pt.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

Importe o JSON em um espaço local vazio. Revise o fluxo, clique em Deploy, abra Debug e clique uma vez em cada botão Inject. Os exemplos ficam no seu computador. Não cole senhas nem respostas reais.

O MT5 mostra zero ordens pendentes e duas posições. Se faltar uma lista, a mensagem segue pela segunda saída. Um copiador pausado pode manter a cópia de ordens pendentes ativada. A última lista de terminais está incompleta.

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | Resumo | `orderRecords: 2` |
| MT5 | Resumo | `pendingOrders: 0, positions: 2` |
| MT5 · Lista ausente | Revisar dados | `incomplete_snapshot` |
| Trade Copier | Resumo | `paused: true, copyPendingOrders: true` |
| cTrader | Resumo | `"0.00" USD` |
| TradeLocker | Resumo | `"1234.5600" EUR` |
| Cloud EA | Revisar dados | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=pt&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_pt#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=pt&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_pt#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=pt&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_pt) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=pt&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_pt) · [Cloud EA](https://mrpc.pro/start/ea?lang=pt&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_pt)

[MT4 → MT5](../../migration/mt4-mt5-pt.ipynb) · [REST API](../../api-clients/guides/pt.md)
