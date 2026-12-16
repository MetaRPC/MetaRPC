# Проверка панели MT5 в Node-RED

[↓ metarpc-ru.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-ru.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

Импортируйте JSON в пустую локальную рабочую область. Проверьте схему, нажмите Deploy, откройте Debug и по одному разу нажмите каждую кнопку Inject. Примеры обрабатываются локально. Не вставляйте пароли или реальные ответы API.

В примере MT5 нет отложенных ордеров, но есть две позиции. Если список отсутствует, сообщение идёт на второй выход. У приостановленного копировщика может быть включено копирование отложенных ордеров. В последнем примере список терминалов неполный.

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | Сводка | `orderRecords: 2` |
| MT5 | Сводка | `pendingOrders: 0, positions: 2` |
| MT5 · Нет списка | Проверить | `incomplete_snapshot` |
| Trade Copier | Сводка | `paused: true, copyPendingOrders: true` |
| cTrader | Сводка | `"0.00" USD` |
| TradeLocker | Сводка | `"1234.5600" EUR` |
| Cloud EA | Проверить | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=ru&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_ru#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=ru&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_ru#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=ru&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_ru) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=ru&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_ru) · [Cloud EA](https://mrpc.pro/start/ea?lang=ru&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_ru)

[MT4 → MT5](../../migration/mt4-mt5-ru.ipynb) · [REST API](../../api-clients/guides/ru.md)
