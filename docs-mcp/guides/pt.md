# Consulte os métodos das APIs do MT4 e do MT5 offline

[MetaRPC · MCP](../README.md) · [Abrir o guia do MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_pt) · [Calcular o volume da cópia](https://mrpc.pro/tools/copier-sizing?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_pt)

A ferramenta lê uma cópia local da documentação. Não faz login nem executa ordens. Nunca informe chaves ou senhas.

## Servidor MCP do MetaTrader para VS Code

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> Compare os métodos de cotação do MT4 e do MT5. Quais cabeçalhos cada um usa? Mostre os caminhos sem enviar requisições.

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**Guia do console MT5**](https://mrpc.pro/tutorials/console/workflow?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_pt) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

## AccountSummary · MT4 / MT5

> Compare os cabeçalhos de AccountSummary no MT4 e no MT5. Qual campo identifica o terminal?

```sh
python lookup.py --method AccountSummary --lang pt
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> Encontre o exemplo de Go para MT4 e o guia de Rust para o Trade Copier.

```sh
python lookup.py --product mt4 --sdk go --lang pt
python lookup.py --product copy --sdk rust --lang pt
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=pt&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_pt#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_pt#copier) · [Postman / Bruno](../../api-clients/guides/pt.md)

## Use um assistente de programação sem servidor MCP

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · Revise a pasta e copie-a para o diretório de habilidades do assistente. Experimente esta pergunta.

> Compare `GET /AccountSummary` no MT5 e no Trade Copier. Qual deles exige o ID do terminal? Mostre o exemplo de MT5 em Java.

[Ver o exemplo de MT5 em Java](https://mrpc.pro/sdks/java?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_pt#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)

## Confira uma requisição no editor

[**Instalação** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

Revise o plugin antes de instalar. Remova os dados privados da requisição. Seu assistente pode processar o texto em um servidor remoto.

> No MT5 uso `GET /AccountSummary` apenas com o cabeçalho `ApiKey`. O que falta? Compare com `GET /CopiersByApiKey` do Trade Copier. Mostre os dois exemplos em `C#` sem enviar nada.

O MT5 também exige o cabeçalho `id` do terminal. Para listar os copiadores basta usar `ApiKey`. Mudar as maiúsculas não inclui o cabeçalho ausente.

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_pt#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_pt#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### Confira a leitura de cotações no Gemini CLI

[Instalação e revisão](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

Use apenas nomes de produtos. O Gemini pode processar sua pergunta em um servidor remoto. Não inclua credenciais.

```text
/metarpc:quotes MT4 MT5 Português
/metarpc:headers MT5 Trade Copier Português
/metarpc:sdk ct rust Português
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

O spread da primeira cotação é 0,0002. Na segunda, falta o preço de venda (ask). Mantenha o spread indefinido em vez de usar zero.

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_pt#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_pt) · [Cloud EA](https://mrpc.pro/start/ea?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_pt)
