# C# · MetaRPC HTTP examples

Look up the product heading. Each example is independent. Use placeholder values for review. Only run code privately with your own connection. Never paste secrets into a chat. cTrader and TradeLocker use demo accounts here.

## MT5 · GET /AccountSummary

```csharp
using System;
using System.Net.Http;

using var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false });
http.Timeout = TimeSpan.FromSeconds(15);
using var request = new HttpRequestMessage(HttpMethod.Get, "https://mt5.mrpc.pro/AccountSummary");
static string Required(string name) =>
    Environment.GetEnvironmentVariable(name) is string s && !string.IsNullOrWhiteSpace(s)
        ? s : throw new InvalidOperationException(name);
request.Headers.Add("APIKey", Required("MRPC_API_KEY"));
request.Headers.Add("id", Required("MRPC_TERMINAL_ID"));
using var result = await http.SendAsync(request, HttpCompletionOption.ResponseHeadersRead);
Console.WriteLine((int)result.StatusCode);
```

## MT4 · GET /AccountSummary

```csharp
using System;
using System.Net.Http;

using var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false });
http.Timeout = TimeSpan.FromSeconds(15);
using var request = new HttpRequestMessage(HttpMethod.Get, "https://mt4.mrpc.pro/AccountSummary");
static string Required(string name) =>
    Environment.GetEnvironmentVariable(name) is string s && !string.IsNullOrWhiteSpace(s)
        ? s : throw new InvalidOperationException(name);
request.Headers.Add("APIKey", Required("MRPC_API_KEY"));
request.Headers.Add("id", Required("MRPC_TERMINAL_ID"));
using var result = await http.SendAsync(request, HttpCompletionOption.ResponseHeadersRead);
Console.WriteLine((int)result.StatusCode);
```

## Trade Copier · GET /CopiersByApiKey

```csharp
using System;
using System.Net.Http;

using var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false });
http.Timeout = TimeSpan.FromSeconds(15);
using var request = new HttpRequestMessage(HttpMethod.Get, "https://copy.mrpc.pro/CopiersByApiKey");
static string Required(string name) =>
    Environment.GetEnvironmentVariable(name) is string s && !string.IsNullOrWhiteSpace(s)
        ? s : throw new InvalidOperationException(name);
request.Headers.Add("ApiKey", Required("MRPC_API_KEY"));
using var result = await http.SendAsync(request, HttpCompletionOption.ResponseHeadersRead);
Console.WriteLine((int)result.StatusCode);
```

## cTrader · GET /AccountSummary

```csharp
using System;
using System.Net.Http;

using var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false });
http.Timeout = TimeSpan.FromSeconds(15);
using var request = new HttpRequestMessage(HttpMethod.Get, "https://ct.mrpc.pro/AccountSummary");
static string Required(string name) =>
    Environment.GetEnvironmentVariable(name) is string s && !string.IsNullOrWhiteSpace(s)
        ? s : throw new InvalidOperationException(name);
request.Headers.Add("APIKey", Required("MRPC_API_KEY"));
request.Headers.Add("id", Required("MRPC_TERMINAL_ID"));
using var result = await http.SendAsync(request, HttpCompletionOption.ResponseHeadersRead);
Console.WriteLine((int)result.StatusCode);
```

## TradeLocker · GET /AccountSummary

```csharp
using System;
using System.Net.Http;

using var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false });
http.Timeout = TimeSpan.FromSeconds(15);
using var request = new HttpRequestMessage(HttpMethod.Get, "https://tl.mrpc.pro/AccountSummary");
static string Required(string name) =>
    Environment.GetEnvironmentVariable(name) is string s && !string.IsNullOrWhiteSpace(s)
        ? s : throw new InvalidOperationException(name);
request.Headers.Add("APIKey", Required("MRPC_API_KEY"));
request.Headers.Add("id", Required("MRPC_TERMINAL_ID"));
using var result = await http.SendAsync(request, HttpCompletionOption.ResponseHeadersRead);
Console.WriteLine((int)result.StatusCode);
```

## Cloud EA · GET /Account/Terminals

```csharp
using System;
using System.Net.Http;

using var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false });
http.Timeout = TimeSpan.FromSeconds(15);
using var request = new HttpRequestMessage(HttpMethod.Get, "https://back.mrpc.pro/Account/Terminals");
static string Required(string name) =>
    Environment.GetEnvironmentVariable(name) is string s && !string.IsNullOrWhiteSpace(s)
        ? s : throw new InvalidOperationException(name);
request.Headers.Add("APIKey", Required("MRPC_API_KEY"));
using var result = await http.SendAsync(request, HttpCompletionOption.ResponseHeadersRead);
Console.WriteLine((int)result.StatusCode);
```
