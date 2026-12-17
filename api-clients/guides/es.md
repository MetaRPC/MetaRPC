# Comprueba seis API antes de conectarte

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

Cada GET descarga un documento OpenAPI público. No necesitas una clave ni las credenciales del bróker. Estas pruebas no abren conexiones de pago ni envían órdenes.

1. Importa el archivo JSON en Postman, abre la carpeta `bruno` en Bruno o abre el archivo .http en tu IDE. Envía las seis solicitudes.
2. Busca la ruta indicada en el objeto `paths` y comprueba la operación get. HTTP 200 solo confirma el acceso a la especificación. Para estimar el coste, elige cTrader / TradeLocker y pon el número de copiadores a cero si solo usas la API.

### Postman · Newman · ¿Qué cabeceras usa esta solicitud?

[Comprueba seis definiciones de API con Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-es.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-es.postman_collection.json
```

### Hoppscotch · ¿Qué cabeceras usa esta solicitud?

Guarda el archivo JSON y ejecuta el comando de abajo. Las 34 comprobaciones leen seis definiciones públicas de API. En MT4 y MT5, `GET /AccountSummary` indica `APIKey` e `id` juntos. En Trade Copier, `GET /CopiersByApiKey` admite `ApiKey` por sí sola. Deja las credenciales en blanco durante la prueba.

[metarpc-headers-es.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-es.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-es.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/es.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/es.json)

Descarga la colección YAML e impórtala en Insomnia. Elige Public y ejecuta las seis solicitudes. Las 22 comprobaciones leen las definiciones públicas de las API. El enlace OpenAPI importa las solicitudes sin las pruebas.

**Abrir en Insomnia**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/es.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/es.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/es.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/es.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/es.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/es.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

¿Cómo obtener la última cotización? Busca `GET /Quote` en MT4 y `GET /SymbolInfoTick` en MT5. Ambas API incluyen `GET /OnSymbolTick` para recibir ticks en tiempo real. El ejemplo solo lee las definiciones de las API.

```sh
dotnet run --file Compare.cs -- "*" es
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [Elige tu lenguaje y API](https://mrpc.pro/api?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_es#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [Elige tu lenguaje y API](https://mrpc.pro/api?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_es#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [Calculadora de lotes para copiadores de operaciones](https://mrpc.pro/tools/copier-sizing?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_es) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [Calculadora de costes de terminales alojados](https://mrpc.pro/tools/terminal-cost?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_es) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [Calculadora de costes de terminales alojados](https://mrpc.pro/tools/terminal-cost?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_es) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_es) |

## Ejemplos de solo lectura

[C#](https://mrpc.pro/sdks/csharp?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_es) · [C++](https://mrpc.pro/sdks/cpp?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_es) · [Go](https://mrpc.pro/sdks/go?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_es) · [Java](https://mrpc.pro/sdks/java?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_es) · [Node.js](https://mrpc.pro/sdks/node?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_es) · [Python](https://mrpc.pro/sdks/python?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_es) · [Ruby](https://mrpc.pro/sdks/ruby?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_es) · [Rust](https://mrpc.pro/sdks/rust?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_es) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_es#copier)

[Comprobador de correspondencias de símbolos del bróker](https://mrpc.pro/tools/symbol-mapping?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_es) · [Ping a los servidores de brókeres](https://mrpc.pro/broker-ping?lang=es&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_es)
