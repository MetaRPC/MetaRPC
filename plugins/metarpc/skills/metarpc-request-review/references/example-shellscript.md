# cURL · Bash · MetaRPC HTTP examples

Look up the product heading. Each example is independent. Use placeholder values for review. Only run code privately with your own connection. Never paste secrets into a chat. cTrader and TradeLocker use demo accounts here.

## MT5 · GET /AccountSummary

```bash
# Bash · cURL 7.55+
(
  set +x
  set -eu
  check() {
    [[ "$1" =~ [^[:space:]] && "$1" != *$'\r'* && "$1" != *$'\n'* ]] || exit 1
  }
  check "${MRPC_API_KEY:?}"
  check "${MRPC_TERMINAL_ID:?}"
  {
    printf 'APIKey: %s\n' "$MRPC_API_KEY"
    printf 'id: %s\n' "$MRPC_TERMINAL_ID"
  } | curl -q --max-time 15 -sS -H @- -o /dev/null -w '%{http_code}\n' 'https://mt5.mrpc.pro/AccountSummary'
)
```

## MT4 · GET /AccountSummary

```bash
# Bash · cURL 7.55+
(
  set +x
  set -eu
  check() {
    [[ "$1" =~ [^[:space:]] && "$1" != *$'\r'* && "$1" != *$'\n'* ]] || exit 1
  }
  check "${MRPC_API_KEY:?}"
  check "${MRPC_TERMINAL_ID:?}"
  {
    printf 'APIKey: %s\n' "$MRPC_API_KEY"
    printf 'id: %s\n' "$MRPC_TERMINAL_ID"
  } | curl -q --max-time 15 -sS -H @- -o /dev/null -w '%{http_code}\n' 'https://mt4.mrpc.pro/AccountSummary'
)
```

## Trade Copier · GET /CopiersByApiKey

```bash
# Bash · cURL 7.55+
(
  set +x
  set -eu
  check() {
    [[ "$1" =~ [^[:space:]] && "$1" != *$'\r'* && "$1" != *$'\n'* ]] || exit 1
  }
  check "${MRPC_API_KEY:?}"
  {
    printf 'ApiKey: %s\n' "$MRPC_API_KEY"
  } | curl -q --max-time 15 -sS -H @- -o /dev/null -w '%{http_code}\n' 'https://copy.mrpc.pro/CopiersByApiKey'
)
```

## cTrader · GET /AccountSummary

```bash
# Bash · cURL 7.55+
(
  set +x
  set -eu
  check() {
    [[ "$1" =~ [^[:space:]] && "$1" != *$'\r'* && "$1" != *$'\n'* ]] || exit 1
  }
  check "${MRPC_API_KEY:?}"
  check "${MRPC_TERMINAL_ID:?}"
  {
    printf 'APIKey: %s\n' "$MRPC_API_KEY"
    printf 'id: %s\n' "$MRPC_TERMINAL_ID"
  } | curl -q --max-time 15 -sS -H @- -o /dev/null -w '%{http_code}\n' 'https://ct.mrpc.pro/AccountSummary'
)
```

## TradeLocker · GET /AccountSummary

```bash
# Bash · cURL 7.55+
(
  set +x
  set -eu
  check() {
    [[ "$1" =~ [^[:space:]] && "$1" != *$'\r'* && "$1" != *$'\n'* ]] || exit 1
  }
  check "${MRPC_API_KEY:?}"
  check "${MRPC_TERMINAL_ID:?}"
  {
    printf 'APIKey: %s\n' "$MRPC_API_KEY"
    printf 'id: %s\n' "$MRPC_TERMINAL_ID"
  } | curl -q --max-time 15 -sS -H @- -o /dev/null -w '%{http_code}\n' 'https://tl.mrpc.pro/AccountSummary'
)
```

## Cloud EA · GET /Account/Terminals

```bash
# Bash · cURL 7.55+
(
  set +x
  set -eu
  check() {
    [[ "$1" =~ [^[:space:]] && "$1" != *$'\r'* && "$1" != *$'\n'* ]] || exit 1
  }
  check "${MRPC_API_KEY:?}"
  {
    printf 'APIKey: %s\n' "$MRPC_API_KEY"
  } | curl -q --max-time 15 -sS -H @- -o /dev/null -w '%{http_code}\n' 'https://back.mrpc.pro/Account/Terminals'
)
```
