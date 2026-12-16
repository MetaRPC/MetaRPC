# Consulta los métodos de las API de MT4 y MT5 sin conexión

[MetaRPC · MCP](../README.md) · [Abrir la guía de MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=es&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_es) · [Calcular el tamaño de la copia](https://mrpc.pro/tools/copier-sizing?lang=es&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_es)

La herramienta lee una copia local de la documentación. No inicia sesión ni realiza operaciones. No introduzcas claves ni contraseñas.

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
