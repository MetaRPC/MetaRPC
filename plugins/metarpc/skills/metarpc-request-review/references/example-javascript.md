# Node.js · MetaRPC HTTP examples

Look up the product heading. Each example is independent. Use placeholder values for review. Only run code privately with your own connection. Never paste secrets into a chat. cTrader and TradeLocker use demo accounts here.

## MT5 · GET /AccountSummary

```javascript
// Node.js 18+ · save as .mjs
const headers = { APIKey: process.env.MRPC_API_KEY };
headers.id = process.env.MRPC_TERMINAL_ID;
if (Object.values(headers).some(value => !value?.trim())) {
  throw Error("Missing MetaRPC variable");
}
const result = await fetch("https://mt5.mrpc.pro/AccountSummary", {
  headers, redirect: "manual", signal: AbortSignal.timeout(15000)
});
console.log(result.status);
await result.body?.cancel();
```

## MT4 · GET /AccountSummary

```javascript
// Node.js 18+ · save as .mjs
const headers = { APIKey: process.env.MRPC_API_KEY };
headers.id = process.env.MRPC_TERMINAL_ID;
if (Object.values(headers).some(value => !value?.trim())) {
  throw Error("Missing MetaRPC variable");
}
const result = await fetch("https://mt4.mrpc.pro/AccountSummary", {
  headers, redirect: "manual", signal: AbortSignal.timeout(15000)
});
console.log(result.status);
await result.body?.cancel();
```

## Trade Copier · GET /CopiersByApiKey

```javascript
// Node.js 18+ · save as .mjs
const headers = { ApiKey: process.env.MRPC_API_KEY };
if (Object.values(headers).some(value => !value?.trim())) {
  throw Error("Missing MetaRPC variable");
}
const result = await fetch("https://copy.mrpc.pro/CopiersByApiKey", {
  headers, redirect: "manual", signal: AbortSignal.timeout(15000)
});
console.log(result.status);
await result.body?.cancel();
```

## cTrader · GET /AccountSummary

```javascript
// Node.js 18+ · save as .mjs
const headers = { APIKey: process.env.MRPC_API_KEY };
headers.id = process.env.MRPC_TERMINAL_ID;
if (Object.values(headers).some(value => !value?.trim())) {
  throw Error("Missing MetaRPC variable");
}
const result = await fetch("https://ct.mrpc.pro/AccountSummary", {
  headers, redirect: "manual", signal: AbortSignal.timeout(15000)
});
console.log(result.status);
await result.body?.cancel();
```

## TradeLocker · GET /AccountSummary

```javascript
// Node.js 18+ · save as .mjs
const headers = { APIKey: process.env.MRPC_API_KEY };
headers.id = process.env.MRPC_TERMINAL_ID;
if (Object.values(headers).some(value => !value?.trim())) {
  throw Error("Missing MetaRPC variable");
}
const result = await fetch("https://tl.mrpc.pro/AccountSummary", {
  headers, redirect: "manual", signal: AbortSignal.timeout(15000)
});
console.log(result.status);
await result.body?.cancel();
```

## Cloud EA · GET /Account/Terminals

```javascript
// Node.js 18+ · save as .mjs
const headers = { APIKey: process.env.MRPC_API_KEY };
if (Object.values(headers).some(value => !value?.trim())) {
  throw Error("Missing MetaRPC variable");
}
const result = await fetch("https://back.mrpc.pro/Account/Terminals", {
  headers, redirect: "manual", signal: AbortSignal.timeout(15000)
});
console.log(result.status);
await result.body?.cancel();
```
