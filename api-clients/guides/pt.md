# Verifique seis APIs antes de se conectar

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

Cada GET baixa um documento OpenAPI público. Você não precisa de chave nem de credenciais da corretora. Os testes não abrem conexões pagas nem enviam ordens.

1. Importe o arquivo JSON no Postman, abra a pasta `bruno` no Bruno ou abra o arquivo .http na sua IDE. Envie as seis solicitações.
2. Localize o caminho indicado no objeto `paths` e confira a operação get. HTTP 200 só confirma acesso à especificação. Para estimar o custo, escolha cTrader / TradeLocker e defina zero copiadores se usar apenas a API.

### Postman · Newman · Quais cabeçalhos esta requisição usa?

[Confira seis definições de API com Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-pt.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-pt.postman_collection.json
```

### Hoppscotch · Quais cabeçalhos esta requisição usa?

Salve o arquivo JSON e execute o comando abaixo. As 34 verificações leem seis definições públicas de API. No MT4 e no MT5, `GET /AccountSummary` indica `APIKey` e `id` em conjunto. No Trade Copier, `GET /CopiersByApiKey` aceita apenas o cabeçalho `ApiKey` como uma das opções. Deixe as credenciais em branco durante o teste.

[metarpc-headers-pt.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-pt.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-pt.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/pt.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/pt.json)

Baixe a coleção YAML e importe no Insomnia. Selecione Public e execute as seis solicitações. As 22 verificações leem as definições públicas das APIs. O link OpenAPI importa as solicitações sem os testes.

**Abrir no Insomnia**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/pt.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/pt.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/pt.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/pt.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/pt.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/pt.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

Onde encontrar a cotação mais recente? Procure `GET /Quote` no MT4 e `GET /SymbolInfoTick` no MT5. As duas APIs oferecem `GET /OnSymbolTick` para receber ticks em tempo real. O exemplo lê apenas as definições das APIs.

```sh
dotnet run --file Compare.cs -- "*" pt
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [Escolha a linguagem e a API](https://mrpc.pro/api?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_pt#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [Escolha a linguagem e a API](https://mrpc.pro/api?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_pt#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [Calculadora de lotes para copiadores de operações](https://mrpc.pro/tools/copier-sizing?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_pt) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [Calculadora de custos de terminais hospedados](https://mrpc.pro/tools/terminal-cost?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_pt) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [Calculadora de custos de terminais hospedados](https://mrpc.pro/tools/terminal-cost?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_pt) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_pt) |

## Exemplos somente de leitura

[C#](https://mrpc.pro/sdks/csharp?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_pt) · [C++](https://mrpc.pro/sdks/cpp?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_pt) · [Go](https://mrpc.pro/sdks/go?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_pt) · [Java](https://mrpc.pro/sdks/java?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_pt) · [Node.js](https://mrpc.pro/sdks/node?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_pt) · [Python](https://mrpc.pro/sdks/python?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_pt) · [Ruby](https://mrpc.pro/sdks/ruby?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_pt) · [Rust](https://mrpc.pro/sdks/rust?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_pt) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_pt#copier)

[Verificador de mapeamento de símbolos da corretora](https://mrpc.pro/tools/symbol-mapping?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_pt) · [Ping dos servidores das corretoras](https://mrpc.pro/broker-ping?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_pt)
