# Ruby · MetaRPC HTTP examples

Look up the product heading. Each example is independent. Use placeholder values for review. Only run code privately with your own connection. Never paste secrets into a chat. cTrader and TradeLocker use demo accounts here.

## MT5 · GET /AccountSummary

```ruby
require "net/http"

uri = URI("https://mt5.mrpc.pro/AccountSummary")
request = Net::HTTP::Get.new(uri)
def required(name)
  ENV.fetch(name).tap { |s| abort(name) if s.strip.empty? }
end
request["APIKey"] = required("MRPC_API_KEY")
request["id"] = required("MRPC_TERMINAL_ID")
Net::HTTP.start(uri.host, uri.port, use_ssl: uri.scheme == "https",
                open_timeout: 15, read_timeout: 15) do |http|
  http.request(request) { |response| puts response.code }
end
```

## MT4 · GET /AccountSummary

```ruby
require "net/http"

uri = URI("https://mt4.mrpc.pro/AccountSummary")
request = Net::HTTP::Get.new(uri)
def required(name)
  ENV.fetch(name).tap { |s| abort(name) if s.strip.empty? }
end
request["APIKey"] = required("MRPC_API_KEY")
request["id"] = required("MRPC_TERMINAL_ID")
Net::HTTP.start(uri.host, uri.port, use_ssl: uri.scheme == "https",
                open_timeout: 15, read_timeout: 15) do |http|
  http.request(request) { |response| puts response.code }
end
```

## Trade Copier · GET /CopiersByApiKey

```ruby
require "net/http"

uri = URI("https://copy.mrpc.pro/CopiersByApiKey")
request = Net::HTTP::Get.new(uri)
def required(name)
  ENV.fetch(name).tap { |s| abort(name) if s.strip.empty? }
end
request["ApiKey"] = required("MRPC_API_KEY")
Net::HTTP.start(uri.host, uri.port, use_ssl: uri.scheme == "https",
                open_timeout: 15, read_timeout: 15) do |http|
  http.request(request) { |response| puts response.code }
end
```

## cTrader · GET /AccountSummary

```ruby
require "net/http"

uri = URI("https://ct.mrpc.pro/AccountSummary")
request = Net::HTTP::Get.new(uri)
def required(name)
  ENV.fetch(name).tap { |s| abort(name) if s.strip.empty? }
end
request["APIKey"] = required("MRPC_API_KEY")
request["id"] = required("MRPC_TERMINAL_ID")
Net::HTTP.start(uri.host, uri.port, use_ssl: uri.scheme == "https",
                open_timeout: 15, read_timeout: 15) do |http|
  http.request(request) { |response| puts response.code }
end
```

## TradeLocker · GET /AccountSummary

```ruby
require "net/http"

uri = URI("https://tl.mrpc.pro/AccountSummary")
request = Net::HTTP::Get.new(uri)
def required(name)
  ENV.fetch(name).tap { |s| abort(name) if s.strip.empty? }
end
request["APIKey"] = required("MRPC_API_KEY")
request["id"] = required("MRPC_TERMINAL_ID")
Net::HTTP.start(uri.host, uri.port, use_ssl: uri.scheme == "https",
                open_timeout: 15, read_timeout: 15) do |http|
  http.request(request) { |response| puts response.code }
end
```

## Cloud EA · GET /Account/Terminals

```ruby
require "net/http"

uri = URI("https://back.mrpc.pro/Account/Terminals")
request = Net::HTTP::Get.new(uri)
def required(name)
  ENV.fetch(name).tap { |s| abort(name) if s.strip.empty? }
end
request["APIKey"] = required("MRPC_API_KEY")
Net::HTTP.start(uri.host, uri.port, use_ssl: uri.scheme == "https",
                open_timeout: 15, read_timeout: 15) do |http|
  http.request(request) { |response| puts response.code }
end
```
