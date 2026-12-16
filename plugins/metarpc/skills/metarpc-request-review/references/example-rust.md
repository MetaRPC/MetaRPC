# Rust · MetaRPC HTTP examples

Look up the product heading. Each example is independent. Use placeholder values for review. Only run code privately with your own connection. Never paste secrets into a chat. cTrader and TradeLocker use demo accounts here.

## MT5 · GET /AccountSummary

```rust
// cargo add reqwest@0.13 --no-default-features --features blocking,native-tls
use std::{env, time::Duration};

fn required(name: &str) -> String {
    env::var(name).ok().filter(|v| !v.trim().is_empty()).expect(name)
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = reqwest::blocking::Client::builder()
        .redirect(reqwest::redirect::Policy::none())
        .timeout(Duration::from_secs(15)).build()?;
    let result = client.get("https://mt5.mrpc.pro/AccountSummary")
        .header("APIKey", required("MRPC_API_KEY"))
        .header("id", required("MRPC_TERMINAL_ID"))
        .send()?;
    println!("{}", result.status().as_u16());
    Ok(())
}
```

## MT4 · GET /AccountSummary

```rust
// cargo add reqwest@0.13 --no-default-features --features blocking,native-tls
use std::{env, time::Duration};

fn required(name: &str) -> String {
    env::var(name).ok().filter(|v| !v.trim().is_empty()).expect(name)
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = reqwest::blocking::Client::builder()
        .redirect(reqwest::redirect::Policy::none())
        .timeout(Duration::from_secs(15)).build()?;
    let result = client.get("https://mt4.mrpc.pro/AccountSummary")
        .header("APIKey", required("MRPC_API_KEY"))
        .header("id", required("MRPC_TERMINAL_ID"))
        .send()?;
    println!("{}", result.status().as_u16());
    Ok(())
}
```

## Trade Copier · GET /CopiersByApiKey

```rust
// cargo add reqwest@0.13 --no-default-features --features blocking,native-tls
use std::{env, time::Duration};

fn required(name: &str) -> String {
    env::var(name).ok().filter(|v| !v.trim().is_empty()).expect(name)
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = reqwest::blocking::Client::builder()
        .redirect(reqwest::redirect::Policy::none())
        .timeout(Duration::from_secs(15)).build()?;
    let result = client.get("https://copy.mrpc.pro/CopiersByApiKey")
        .header("ApiKey", required("MRPC_API_KEY"))
        .send()?;
    println!("{}", result.status().as_u16());
    Ok(())
}
```

## cTrader · GET /AccountSummary

```rust
// cargo add reqwest@0.13 --no-default-features --features blocking,native-tls
use std::{env, time::Duration};

fn required(name: &str) -> String {
    env::var(name).ok().filter(|v| !v.trim().is_empty()).expect(name)
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = reqwest::blocking::Client::builder()
        .redirect(reqwest::redirect::Policy::none())
        .timeout(Duration::from_secs(15)).build()?;
    let result = client.get("https://ct.mrpc.pro/AccountSummary")
        .header("APIKey", required("MRPC_API_KEY"))
        .header("id", required("MRPC_TERMINAL_ID"))
        .send()?;
    println!("{}", result.status().as_u16());
    Ok(())
}
```

## TradeLocker · GET /AccountSummary

```rust
// cargo add reqwest@0.13 --no-default-features --features blocking,native-tls
use std::{env, time::Duration};

fn required(name: &str) -> String {
    env::var(name).ok().filter(|v| !v.trim().is_empty()).expect(name)
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = reqwest::blocking::Client::builder()
        .redirect(reqwest::redirect::Policy::none())
        .timeout(Duration::from_secs(15)).build()?;
    let result = client.get("https://tl.mrpc.pro/AccountSummary")
        .header("APIKey", required("MRPC_API_KEY"))
        .header("id", required("MRPC_TERMINAL_ID"))
        .send()?;
    println!("{}", result.status().as_u16());
    Ok(())
}
```

## Cloud EA · GET /Account/Terminals

```rust
// cargo add reqwest@0.13 --no-default-features --features blocking,native-tls
use std::{env, time::Duration};

fn required(name: &str) -> String {
    env::var(name).ok().filter(|v| !v.trim().is_empty()).expect(name)
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = reqwest::blocking::Client::builder()
        .redirect(reqwest::redirect::Policy::none())
        .timeout(Duration::from_secs(15)).build()?;
    let result = client.get("https://back.mrpc.pro/Account/Terminals")
        .header("APIKey", required("MRPC_API_KEY"))
        .send()?;
    println!("{}", result.status().as_u16());
    Ok(())
}
```
