# MetaRPC · Referência da API · Português

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_pt.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_pt.tgz) · [SHA-256](../SHA256SUMS)

Copie o endereço do feed XML para o Dash ou o Zeal. Para usar o navegador, extraia o arquivo TGZ e abra

`MetaRPC_pt.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_pt.xml
```

A ferramenta lê uma cópia local da documentação. Não faz login nem executa ordens. Nunca informe chaves ou senhas.

## Exemplos

```http
GET /AccountSummary
```

| API | Autenticação |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

O sinal + une campos obrigatórios e a barra | separa alternativas. ∅ indica que o esquema não foi especificado. Prefira os cabeçalhos e confira a especificação OpenAPI antes de enviar a solicitação.

Confira os campos condicionais e as permissões na especificação completa.

**cTrader · TradeLocker** — Somente demonstração

[← MetaRPC · 16](../README.md) · [Abrir online ↗](https://mrpc.pro/api?lang=pt&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_pt#sdk-directory)
