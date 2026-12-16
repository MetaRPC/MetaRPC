# ¿Qué ocurre con 1.2300 en Go?

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

Ambos SDK conservan los ceros finales. Una respuesta vacía indica que falta el valor. El 0 sí es un número. Para las solicitudes, usa el punto decimal y evita la notación científica.

Tras descargar los módulos de Go, el ejemplo se ejecuta en tu equipo sin clave ni cuenta. MetaRPC solo admite cuentas demo con estos dos proveedores.

```sh
go mod download
go test ./...
go run .
```

| Go | `Dec` → `Text` | `Text` |
| --- | --- | --- |
| `"1.2300"` | `"1.2300"` | `"1.2300"` |
| `"0"` | `"0"` | `"0"` |
| `""` | `rejected` | `missing` |
| `"1e3"` | `rejected` | `"1e3"` |
| `"1,5"` | `rejected` | `rejected` |

```sh
go run . 0.00000001 9007199254740993.01 1E-7
```

[Explorar las API](https://mrpc.pro/api?lang=es&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_es) · [Conectar una cuenta demo](https://mrpc.pro/start/api?lang=es&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_es)
