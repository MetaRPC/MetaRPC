# Java · MetaRPC HTTP examples

Look up the product heading. Each example is independent. Use placeholder values for review. Only run code privately with your own connection. Never paste secrets into a chat. cTrader and TradeLocker use demo accounts here.

## MT5 · GET /AccountSummary

```java
// JDK 11+ · CheckAccess.java
import java.net.URI;
import java.net.http.*;
import java.time.Duration;

class CheckAccess {
    static String required(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) throw new IllegalStateException(name);
        return value;
    }

    public static void main(String[] args) throws Exception {
        var request = HttpRequest.newBuilder(URI.create("https://mt5.mrpc.pro/AccountSummary"))
            .timeout(Duration.ofSeconds(15))
            .header("APIKey", required("MRPC_API_KEY"))
            .header("id", required("MRPC_TERMINAL_ID"))
            .GET().build();
        var result = HttpClient.newHttpClient().send(request, HttpResponse.BodyHandlers.discarding());
        System.out.println(result.statusCode());
    }
}
```

## MT4 · GET /AccountSummary

```java
// JDK 11+ · CheckAccess.java
import java.net.URI;
import java.net.http.*;
import java.time.Duration;

class CheckAccess {
    static String required(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) throw new IllegalStateException(name);
        return value;
    }

    public static void main(String[] args) throws Exception {
        var request = HttpRequest.newBuilder(URI.create("https://mt4.mrpc.pro/AccountSummary"))
            .timeout(Duration.ofSeconds(15))
            .header("APIKey", required("MRPC_API_KEY"))
            .header("id", required("MRPC_TERMINAL_ID"))
            .GET().build();
        var result = HttpClient.newHttpClient().send(request, HttpResponse.BodyHandlers.discarding());
        System.out.println(result.statusCode());
    }
}
```

## Trade Copier · GET /CopiersByApiKey

```java
// JDK 11+ · CheckAccess.java
import java.net.URI;
import java.net.http.*;
import java.time.Duration;

class CheckAccess {
    static String required(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) throw new IllegalStateException(name);
        return value;
    }

    public static void main(String[] args) throws Exception {
        var request = HttpRequest.newBuilder(URI.create("https://copy.mrpc.pro/CopiersByApiKey"))
            .timeout(Duration.ofSeconds(15))
            .header("ApiKey", required("MRPC_API_KEY"))
            .GET().build();
        var result = HttpClient.newHttpClient().send(request, HttpResponse.BodyHandlers.discarding());
        System.out.println(result.statusCode());
    }
}
```

## cTrader · GET /AccountSummary

```java
// JDK 11+ · CheckAccess.java
import java.net.URI;
import java.net.http.*;
import java.time.Duration;

class CheckAccess {
    static String required(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) throw new IllegalStateException(name);
        return value;
    }

    public static void main(String[] args) throws Exception {
        var request = HttpRequest.newBuilder(URI.create("https://ct.mrpc.pro/AccountSummary"))
            .timeout(Duration.ofSeconds(15))
            .header("APIKey", required("MRPC_API_KEY"))
            .header("id", required("MRPC_TERMINAL_ID"))
            .GET().build();
        var result = HttpClient.newHttpClient().send(request, HttpResponse.BodyHandlers.discarding());
        System.out.println(result.statusCode());
    }
}
```

## TradeLocker · GET /AccountSummary

```java
// JDK 11+ · CheckAccess.java
import java.net.URI;
import java.net.http.*;
import java.time.Duration;

class CheckAccess {
    static String required(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) throw new IllegalStateException(name);
        return value;
    }

    public static void main(String[] args) throws Exception {
        var request = HttpRequest.newBuilder(URI.create("https://tl.mrpc.pro/AccountSummary"))
            .timeout(Duration.ofSeconds(15))
            .header("APIKey", required("MRPC_API_KEY"))
            .header("id", required("MRPC_TERMINAL_ID"))
            .GET().build();
        var result = HttpClient.newHttpClient().send(request, HttpResponse.BodyHandlers.discarding());
        System.out.println(result.statusCode());
    }
}
```

## Cloud EA · GET /Account/Terminals

```java
// JDK 11+ · CheckAccess.java
import java.net.URI;
import java.net.http.*;
import java.time.Duration;

class CheckAccess {
    static String required(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) throw new IllegalStateException(name);
        return value;
    }

    public static void main(String[] args) throws Exception {
        var request = HttpRequest.newBuilder(URI.create("https://back.mrpc.pro/Account/Terminals"))
            .timeout(Duration.ofSeconds(15))
            .header("APIKey", required("MRPC_API_KEY"))
            .GET().build();
        var result = HttpClient.newHttpClient().send(request, HttpResponse.BodyHandlers.discarding());
        System.out.println(result.statusCode());
    }
}
```
