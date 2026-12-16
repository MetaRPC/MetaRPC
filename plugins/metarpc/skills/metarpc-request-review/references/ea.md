# Cloud EA REST methods

[OpenAPI](https://mrpc.pro/openapi/ea.json) · Search by literal path, then match the verb.

A plus joins fields required together. Each **or** starts an alternative. A dash means no explicit declaration in this column. The inputs column includes required parameters and a required body, where declared.

| Operation | Authentication | Required inputs |
| --- | --- | --- |
| `GET /Account/Balance` | `header APIKey` **or** `header Authorization (Bearer)` | — |
| `GET /Account/Terminals` | `header APIKey` **or** `header Authorization (Bearer)` | — |
| `GET /Ea/Accounts` | `header APIKey` **or** `header Authorization (Bearer)` | `query platform` |
| `GET /Ea/All` | `header APIKey` **or** `header Authorization (Bearer)` | — |
| `POST /Ea/Attach` | `header APIKey` **or** `header Authorization (Bearer)` | `body` |
| `POST /Ea/DeleteUploaded` | `header APIKey` **or** `header Authorization (Bearer)` | `body` |
| `GET /Ea/Experts` | `header APIKey` **or** `header Authorization (Bearer)` | `query platform`, `query terminalId` |
| `GET /Ea/File` | `header APIKey` **or** `header Authorization (Bearer)` | `query eaId`, `query path` |
| `POST /Ea/File` | `header APIKey` **or** `header Authorization (Bearer)` | `body` |
| `GET /Ea/Files` | `header APIKey` **or** `header Authorization (Bearer)` | `query eaId` |
| `GET /Ea/Library` | `header APIKey` **or** `header Authorization (Bearer)` | — |
| `GET /Ea/Logs` | `header APIKey` **or** `header Authorization (Bearer)` | `query eaId`, `query logType`, `query platform`, `query terminalId` |
| `POST /Ea/Remove` | `header APIKey` **or** `header Authorization (Bearer)` | `body` |
| `POST /Ea/Start` | `header APIKey` **or** `header Authorization (Bearer)` | `body` |
| `POST /Ea/Stop` | `header APIKey` **or** `header Authorization (Bearer)` | `body` |
| `POST /Ea/Upload` | `header APIKey` **or** `header Authorization (Bearer)` | `body` |
| `GET /Ea/WebRequestUrls` | `header APIKey` **or** `header Authorization (Bearer)` | — |
| `POST /Ea/WebRequestUrls` | `header APIKey` **or** `header Authorization (Bearer)` | `body` |
