# MT4 · MT5 · Trade Copier — Qual ID devo usar para consultar o histórico?

[Claude Code · MCP](README.md) · [SDK](../guides/pt.md) · [Python](../test_history.py)

A ferramenta lê uma cópia local da documentação. Não faz login nem executa ordens. Nunca informe chaves ou senhas.

> Use apenas lookup_method. Compare as quatro linhas e indique onde inserir cada ID. Não envie requisições HTTP.

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

No MT4 e no MT5, o ID do terminal vai no cabeçalho. No copiador, o parâmetro de consulta muda de `copierId` para `id` ao passar do registro de operações para o registro geral. Omita as credenciais na pergunta.

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_pt) · [MT5](https://mrpc.pro/tutorials/console/history?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_pt) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_pt)
