# MetaRPC · Referencia de API · Español

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_es.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_es.tgz) · [SHA-256](../SHA256SUMS)

Copia la URL del canal XML en Dash o Zeal. Para usar el navegador, descomprime el archivo TGZ y abre

`MetaRPC_es.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_es.xml
```

La herramienta lee una copia local de la documentación. No inicia sesión ni realiza operaciones. No introduzcas claves ni contraseñas.

## Ejemplos

```http
GET /AccountSummary
```

| API | Autenticación |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

El signo + une campos obligatorios y la barra | separa alternativas. ∅ indica que no se especifica ningún esquema. Usa las cabeceras siempre que sea posible y revisa OpenAPI antes de enviar la solicitud.

Consulta los campos condicionales y los permisos en la especificación completa.

**cTrader · TradeLocker** — Solo demo

[← MetaRPC · 16](../README.md) · [Abrir en línea ↗](https://mrpc.pro/api?lang=es&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_es#sdk-directory)
