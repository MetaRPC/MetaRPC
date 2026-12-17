# Consulta los métodos de las API de MT4 y MT5 sin conexión

[MetaRPC · MCP](../README.md) · [Abrir la guía de MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=es&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_es) · [Calcular el tamaño de la copia](https://mrpc.pro/tools/copier-sizing?lang=es&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_es)

La herramienta lee una copia local de la documentación. No inicia sesión ni realiza operaciones. No introduzcas claves ni contraseñas.

## Servidor MCP de MetaTrader para VS Code

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> Compara los métodos de cotización de MT4 y MT5. ¿Qué cabeceras usa cada uno? Muestra las rutas sin enviar solicitudes.

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**Guía de la consola MT5**](https://mrpc.pro/tutorials/console/workflow?lang=es&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_es) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

## AccountSummary · MT4 / MT5

> Compara las cabeceras de AccountSummary en MT4 y MT5. ¿Qué campo identifica el terminal?

```sh
python lookup.py --method AccountSummary --lang es
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> Busca el ejemplo de Go para MT4 y la guía de Rust para Trade Copier.

```sh
python lookup.py --product mt4 --sdk go --lang es
python lookup.py --product copy --sdk rust --lang es
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=es&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_es#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=es&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_es#copier) · [Postman / Bruno](../../api-clients/guides/es.md)

## Usa un asistente de programación sin servidor MCP

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · Revisa la carpeta y cópiala en el directorio de habilidades de tu asistente. Prueba con esta pregunta.

> Compara `GET /AccountSummary` en MT5 y Trade Copier. ¿Cuál necesita el ID del terminal? Muéstrame el ejemplo de MT5 en Java.

[Ver el ejemplo de MT5 en Java](https://mrpc.pro/sdks/java?lang=es&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_es#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)

## Revisa una solicitud desde tu editor

[**Instalación** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

Revisa el complemento antes de instalarlo. Elimina los datos privados de la solicitud. Tu asistente puede procesar el texto en un servidor remoto.

> En MT5 envío `GET /AccountSummary` solo con la cabecera `ApiKey`. ¿Qué falta? Compáralo con `GET /CopiersByApiKey` de Trade Copier. Muéstrame ambos ejemplos en `C#` sin enviar nada.

MT5 también requiere la cabecera `id` del terminal. Para listar los copiadores basta con `ApiKey`. Cambiar las mayúsculas no añade la cabecera que falta.

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=es&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_es#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=es&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_es#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### Comprueba un lector de cotizaciones en Gemini CLI

[Instalación y revisión](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

Usa solo los nombres de los productos. Gemini puede procesar la consulta en un servidor externo. No incluyas credenciales.

```text
/metarpc:quotes MT4 MT5 Español
/metarpc:headers MT5 Trade Copier Español
/metarpc:sdk ct rust Español
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

En la primera cotización, el diferencial es 0,0002. En la segunda falta el precio de venta del bróker (ask). Deja el diferencial sin calcular.

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=es&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_es#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=es&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_es) · [Cloud EA](https://mrpc.pro/start/ea?lang=es&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_es)
