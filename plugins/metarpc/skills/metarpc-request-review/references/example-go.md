# Go · MetaRPC HTTP examples

Look up the product heading. Each example is independent. Use placeholder values for review. Only run code privately with your own connection. Never paste secrets into a chat. cTrader and TradeLocker use demo accounts here.

## MT5 · GET /AccountSummary

```go
package main

import (
    "fmt"
    "net/http"
    "os"
    "strings"
    "time"
)

func required(name string) string {
    value := os.Getenv(name)
    if strings.TrimSpace(value) == "" { panic(name) }
    return value
}

func main() {
    client := http.Client{Timeout: 15*time.Second, CheckRedirect: func(*http.Request, []*http.Request) error {
        return http.ErrUseLastResponse
    }}
    req, err := http.NewRequest("GET", "https://mt5.mrpc.pro/AccountSummary", nil)
    if err != nil { panic(err) }
    req.Header.Set("APIKey", required("MRPC_API_KEY"))
    req.Header.Set("id", required("MRPC_TERMINAL_ID"))
    res, err := client.Do(req)
    if err != nil { panic(err) }
    defer res.Body.Close()
    fmt.Println(res.StatusCode)
}
```

## MT4 · GET /AccountSummary

```go
package main

import (
    "fmt"
    "net/http"
    "os"
    "strings"
    "time"
)

func required(name string) string {
    value := os.Getenv(name)
    if strings.TrimSpace(value) == "" { panic(name) }
    return value
}

func main() {
    client := http.Client{Timeout: 15*time.Second, CheckRedirect: func(*http.Request, []*http.Request) error {
        return http.ErrUseLastResponse
    }}
    req, err := http.NewRequest("GET", "https://mt4.mrpc.pro/AccountSummary", nil)
    if err != nil { panic(err) }
    req.Header.Set("APIKey", required("MRPC_API_KEY"))
    req.Header.Set("id", required("MRPC_TERMINAL_ID"))
    res, err := client.Do(req)
    if err != nil { panic(err) }
    defer res.Body.Close()
    fmt.Println(res.StatusCode)
}
```

## Trade Copier · GET /CopiersByApiKey

```go
package main

import (
    "fmt"
    "net/http"
    "os"
    "strings"
    "time"
)

func required(name string) string {
    value := os.Getenv(name)
    if strings.TrimSpace(value) == "" { panic(name) }
    return value
}

func main() {
    client := http.Client{Timeout: 15*time.Second, CheckRedirect: func(*http.Request, []*http.Request) error {
        return http.ErrUseLastResponse
    }}
    req, err := http.NewRequest("GET", "https://copy.mrpc.pro/CopiersByApiKey", nil)
    if err != nil { panic(err) }
    req.Header.Set("ApiKey", required("MRPC_API_KEY"))
    res, err := client.Do(req)
    if err != nil { panic(err) }
    defer res.Body.Close()
    fmt.Println(res.StatusCode)
}
```

## cTrader · GET /AccountSummary

```go
package main

import (
    "fmt"
    "net/http"
    "os"
    "strings"
    "time"
)

func required(name string) string {
    value := os.Getenv(name)
    if strings.TrimSpace(value) == "" { panic(name) }
    return value
}

func main() {
    client := http.Client{Timeout: 15*time.Second, CheckRedirect: func(*http.Request, []*http.Request) error {
        return http.ErrUseLastResponse
    }}
    req, err := http.NewRequest("GET", "https://ct.mrpc.pro/AccountSummary", nil)
    if err != nil { panic(err) }
    req.Header.Set("APIKey", required("MRPC_API_KEY"))
    req.Header.Set("id", required("MRPC_TERMINAL_ID"))
    res, err := client.Do(req)
    if err != nil { panic(err) }
    defer res.Body.Close()
    fmt.Println(res.StatusCode)
}
```

## TradeLocker · GET /AccountSummary

```go
package main

import (
    "fmt"
    "net/http"
    "os"
    "strings"
    "time"
)

func required(name string) string {
    value := os.Getenv(name)
    if strings.TrimSpace(value) == "" { panic(name) }
    return value
}

func main() {
    client := http.Client{Timeout: 15*time.Second, CheckRedirect: func(*http.Request, []*http.Request) error {
        return http.ErrUseLastResponse
    }}
    req, err := http.NewRequest("GET", "https://tl.mrpc.pro/AccountSummary", nil)
    if err != nil { panic(err) }
    req.Header.Set("APIKey", required("MRPC_API_KEY"))
    req.Header.Set("id", required("MRPC_TERMINAL_ID"))
    res, err := client.Do(req)
    if err != nil { panic(err) }
    defer res.Body.Close()
    fmt.Println(res.StatusCode)
}
```

## Cloud EA · GET /Account/Terminals

```go
package main

import (
    "fmt"
    "net/http"
    "os"
    "strings"
    "time"
)

func required(name string) string {
    value := os.Getenv(name)
    if strings.TrimSpace(value) == "" { panic(name) }
    return value
}

func main() {
    client := http.Client{Timeout: 15*time.Second, CheckRedirect: func(*http.Request, []*http.Request) error {
        return http.ErrUseLastResponse
    }}
    req, err := http.NewRequest("GET", "https://back.mrpc.pro/Account/Terminals", nil)
    if err != nil { panic(err) }
    req.Header.Set("APIKey", required("MRPC_API_KEY"))
    res, err := client.Do(req)
    if err != nil { panic(err) }
    defer res.Body.Close()
    fmt.Println(res.StatusCode)
}
```
