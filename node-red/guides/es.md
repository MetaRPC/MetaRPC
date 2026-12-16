# Comprueba un panel de MT5 en Node-RED

[↓ metarpc-es.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-es.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

Importa el archivo JSON en un espacio local vacío. Revisa el flujo, pulsa Deploy, abre Debug y pulsa cada botón Inject una vez. Los datos de ejemplo se quedan en tu equipo. No pegues contraseñas ni respuestas reales.

MT5 muestra cero órdenes pendientes y dos posiciones. Si falta una lista, el mensaje sale por la segunda salida. Un copiador en pausa puede conservar la opción de copiar órdenes pendientes. La última lista de terminales está incompleta.

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | Resumen | `orderRecords: 2` |
| MT5 | Resumen | `pendingOrders: 0, positions: 2` |
| MT5 · Falta una lista | Revisar datos | `incomplete_snapshot` |
| Trade Copier | Resumen | `paused: true, copyPendingOrders: true` |
| cTrader | Resumen | `"0.00" USD` |
| TradeLocker | Resumen | `"1234.5600" EUR` |
| Cloud EA | Revisar datos | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=es&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_es#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=es&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_es#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=es&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_es) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=es&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_es) · [Cloud EA](https://mrpc.pro/start/ea?lang=es&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_es)

[MT4 → MT5](../../migration/mt4-mt5-es.ipynb) · [REST API](../../api-clients/guides/es.md)
