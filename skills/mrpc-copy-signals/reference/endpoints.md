# copy.mrpc.pro endpoints used by `scripts/mrpc_signals.py`

Host: `https://copy.mrpc.pro`. JSON in and out; times are UTC (ISO 8601).

Conventions:
- The `ApiKey` header goes on every call. The key is never put in a URL.
- Two answer conventions:
  - **Signal API** (`/Signals/...`): success is `200`. A refusal uses a real HTTP status (400, 401, 403, 404, 409, 500,
    503) with the body `{"message": "<CODE>: ...", "code": "<CODE>", "stackTrace": null}`. A bare `404` with no `code`
    on every `/Signals` route means the signal API is off on that host.
  - **Copier API** (`/StartCopier`, `/CopiersByApiKey`, `/UpdateCopier`, `/CopierPause`): success is `200`. A refusal
    from inside the call is HTTP **`201`** with `{message, code}` (`code` can be `null`). Calls that name a copier by id
    first check that it is the key's own: `401 API_KEY_REQUIRED`, `403 ACCESS_DENIED`, `503 ACCESS_CHECK_UNAVAILABLE`.

## Calls per command

| Command | Method and path | Body / query |
|---|---|---|
| `sources` | `GET /Signals/Sources` | - |
| `source` | `GET /Signals/{sourceId}` | - |
| `create-source` | `POST /Signals/Source` | `name`?, `referenceBalance`, `currency`, `leverage`?, `symbols[]` (`name`, `contractSize`, `digits`?, `lotMin`?, `lotStep`?), `requireRefPrice`? |
| `update-source` | `PUT /Signals/{sourceId}` | any of `name`, `referenceBalance`, `currency`, `enabled` |
| `equity` | `PUT /Signals/{sourceId}/Equity` | `equity` |
| `open` | `POST /Signals/{sourceId}/Open` | `signalId`, `symbol`, `side` (`BUY`/`SELL`), `lots`, `sl`?, `tp`?, `refPrice`?, `magic`?, `comment`?, `maxDelaySec`? |
| `partial --remaining` | `POST /Signals/{sourceId}/{signalId}/PartialClose` | `remainingLots`, `refPrice`? |
| `partial --lots` | `POST /Signals/{sourceId}/{signalId}/PartialClose` + header `Idempotency-Key` | `lots`, `refPrice`? |
| `modify` | (`GET /Signals/{sourceId}/{signalId}` when one level is not given, then) `POST /Signals/{sourceId}/{signalId}/Modify` | `sl`, `tp` (both, absolute; 0 = none) |
| `close` | `POST /Signals/{sourceId}/{signalId}/Close` | `refPrice`? (no body without it) |
| `signal` | `GET /Signals/{sourceId}/{signalId}` | - |
| `results` | `GET /Signals/{sourceId}/{signalId}/Results` | - |
| `subscribe` | `POST /StartCopier` | `masterPlatform` `"SIGNAL"`, `masterApiId` (the source id), `slavePlatform` (`MT4_MRPC`/`MT5_MRPC`), `slaveApiId` (from `MRPC_SUBSCRIBER_TERMINAL_ID`), `riskType`, `riskValue`, `copySL`, `copyTP`, `fixedMasterBalance`?, `forceMinLot`?, `closeOnly`?, `copyExistingTrades`? |
| `copiers` | `GET /CopiersByApiKey` | - (the `ApiKey` header names the owner; `/UserCopiers` is not used because it needs `userKey` in the URL) |
| `close-only` | `GET /UpdateCopier` | `id`, `closeOnly=true\|false` |
| `pause`, `resume` | `GET /CopierPause` | `id`, `paused=true\|false` |
| any command with `--preview` | none (offline) | |

## Limits checked before sending

| Value | Rule |
|---|---|
| Signal id, operation id | 1-64 characters of `A-Z a-z 0-9 . _ : -` |
| Source id | `sig_` + 24 hex digits |
| Lots | above 0, at most 1,000,000; `open` also at most `MRPC_MAX_SIGNAL_LOTS` when set |
| `sl`, `tp` | 0 or more |
| `refPrice` | above 0 |
| `comment` | at most 31 characters, not starting with `__<digits>_` |
| `maxDelaySec` | 1-60 |
| Symbols on create | 1-500, names 1-32 characters with no spaces, unique ignoring case; contract size above 0; digits 0-10 |
| `currency` | 3 letters |

The API checks the rest (declared symbols, declared lot step and minimum, state of the signal).

## Answers

- Signal object: `signalId`, `ticket`, `symbol`, `side`, `lots` (open now), `openLots`, `refPrice`, `sl`, `tp`,
  `magic`, `comment`, `maxDelaySec`, `openTimeUtc` (server time), `state` (`Open`/`Closed`), `closeTimeUtc`,
  `closePrice`.
- Source: `sourceId`, `name`, `masterPlatform`, `masterApiId`, `syntheticLogin`, `server`, `referenceBalance`,
  `referenceEquity`, `currency`, `leverage`, `requireRefPrice`, `symbols[]`, `enabled`, `createdUtc`, `deletedUtc`,
  `callbackUrl`, `openSignals` (on `GET /Signals/{sourceId}`).
- Result row (as printed): `action` (`open`, `partial_close`, `modify`, `close`), `copierId`, `slaveLogin`,
  `slaveServer`, `slaveType`, `success`, `code`, `message`, `slaveTicket`, `masterLots`, `calculatedLots`,
  `executedLots`, `price`, `attempts`, `actionTimeUtc`, `fillTimeUtc`, `executionMs`. Dropped: `slaveApiId` (a
  terminal id) and the legacy `slaveLots`, `slavePrice`, `timeUtc`.
- `StartCopier`: `{copierId, masterAccountId, slaveAccountId, srcId, dstId}`; only `copierId` is printed.
- Copier (as printed): `id`, `masterType`, `masterApiId` (signal sources only), `slaveType`, `slaveUser`,
  `slaveServer`, `paused`, `pauseReason`, `closeOnly`, `riskType`, `riskValue`, `copySL`, `copyTP`.

## Retry table

| Call | Sent again automatically? | Why it is safe |
|---|---|---|
| `GET` reads | Yes | Reads change nothing. |
| `Open` | Yes, same id and body | The same id and body answer the same signal; subscribers open it once. |
| `Close` | Yes | A closed signal answers as closed. |
| `Modify` | Yes, same values | Absolute SL/TP. |
| `PartialClose` `remainingLots` | Yes | Absolute. |
| `PartialClose` `lots` | Yes, same operation id | The first answer is replayed for 24 h; the close happens once. |
| `PUT` source, equity | Yes | Absolute values. |
| `POST /Signals/Source` | No | Each call creates a new source. |
| Copier calls | No | Not covered by the signal API's idempotency. |

Resent on: network errors and timeouts, `503 SIGNAL_STORE_UNAVAILABLE`, `503 ACCESS_CHECK_UNAVAILABLE`,
`409 SIGNAL_BUSY`, `500 SIGNAL_API_FAILED` (and any other 5xx). At most 3 resends, after 1, 2 and 4 seconds; the
HTTP timeout per call is 30 s.
