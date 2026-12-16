# Que devient 1.2300 en Go ?

**cTrader · TradeLocker** &nbsp; / &nbsp; [Go 1.26+](../README.md) · [main.go](../main.go) · [main_test.go](../main_test.go)

Les deux SDK conservent les zéros finaux. Une chaîne vide dans la réponse indique une valeur manquante. Le zéro est une valeur numérique. Dans les requêtes, utilisez le point décimal et évitez la notation scientifique.

Après le téléchargement des modules Go, cet exemple fonctionne en local sans clé ni compte. MetaRPC prend uniquement en charge les comptes de démonstration de ces deux plateformes.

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

[Explorer les API](https://mrpc.pro/api?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=explore_fr) · [Connecter un compte de démonstration](https://mrpc.pro/start/api?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=go_decimal_examples&utm_content=connect_fr)
