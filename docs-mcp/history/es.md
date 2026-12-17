# MT4 · MT5 · Trade Copier — ¿Qué identificador necesito para consultar el historial?

[Claude Code · MCP](README.md) · [SDK](../guides/es.md) · [Python](../test_history.py)

La herramienta lee una copia local de la documentación. No inicia sesión ni realiza operaciones. No introduzcas claves ni contraseñas.

> Usa solo lookup_method. Compara las cuatro filas e indica dónde va cada identificador. No envíes solicitudes HTTP.

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

En MT4 y MT5 el identificador del terminal va en una cabecera. En el copiador, al pasar del registro de operaciones al registro general, el parámetro de consulta cambia de `copierId` a `id`. Omite las credenciales en el mensaje.

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=es&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_es) · [MT5](https://mrpc.pro/tutorials/console/history?lang=es&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_es) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=es&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_es)
