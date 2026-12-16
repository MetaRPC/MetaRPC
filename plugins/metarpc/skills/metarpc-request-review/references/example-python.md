# Python · MetaRPC HTTP examples

Look up the product heading. Each example is independent. Use placeholder values for review. Only run code privately with your own connection. Never paste secrets into a chat. cTrader and TradeLocker use demo accounts here.

## MT5 · GET /AccountSummary

```python
import os
from urllib.request import build_opener, HTTPRedirectHandler, Request
from urllib.error import HTTPError


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


headers = {"APIKey": os.environ["MRPC_API_KEY"]}
headers["id"] = os.environ["MRPC_TERMINAL_ID"]
if not all(value.strip() for value in headers.values()):
    raise SystemExit("Empty MetaRPC variable")
request = Request("https://mt5.mrpc.pro/AccountSummary", headers=headers)
try:
    with build_opener(NoRedirect).open(request, timeout=15) as result:
        print(result.status)
except HTTPError as error:
    print(error.code)
    error.close()
```

## MT4 · GET /AccountSummary

```python
import os
from urllib.request import build_opener, HTTPRedirectHandler, Request
from urllib.error import HTTPError


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


headers = {"APIKey": os.environ["MRPC_API_KEY"]}
headers["id"] = os.environ["MRPC_TERMINAL_ID"]
if not all(value.strip() for value in headers.values()):
    raise SystemExit("Empty MetaRPC variable")
request = Request("https://mt4.mrpc.pro/AccountSummary", headers=headers)
try:
    with build_opener(NoRedirect).open(request, timeout=15) as result:
        print(result.status)
except HTTPError as error:
    print(error.code)
    error.close()
```

## Trade Copier · GET /CopiersByApiKey

```python
import os
from urllib.request import build_opener, HTTPRedirectHandler, Request
from urllib.error import HTTPError


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


headers = {"ApiKey": os.environ["MRPC_API_KEY"]}
if not all(value.strip() for value in headers.values()):
    raise SystemExit("Empty MetaRPC variable")
request = Request("https://copy.mrpc.pro/CopiersByApiKey", headers=headers)
try:
    with build_opener(NoRedirect).open(request, timeout=15) as result:
        print(result.status)
except HTTPError as error:
    print(error.code)
    error.close()
```

## cTrader · GET /AccountSummary

```python
import os
from urllib.request import build_opener, HTTPRedirectHandler, Request
from urllib.error import HTTPError


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


headers = {"APIKey": os.environ["MRPC_API_KEY"]}
headers["id"] = os.environ["MRPC_TERMINAL_ID"]
if not all(value.strip() for value in headers.values()):
    raise SystemExit("Empty MetaRPC variable")
request = Request("https://ct.mrpc.pro/AccountSummary", headers=headers)
try:
    with build_opener(NoRedirect).open(request, timeout=15) as result:
        print(result.status)
except HTTPError as error:
    print(error.code)
    error.close()
```

## TradeLocker · GET /AccountSummary

```python
import os
from urllib.request import build_opener, HTTPRedirectHandler, Request
from urllib.error import HTTPError


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


headers = {"APIKey": os.environ["MRPC_API_KEY"]}
headers["id"] = os.environ["MRPC_TERMINAL_ID"]
if not all(value.strip() for value in headers.values()):
    raise SystemExit("Empty MetaRPC variable")
request = Request("https://tl.mrpc.pro/AccountSummary", headers=headers)
try:
    with build_opener(NoRedirect).open(request, timeout=15) as result:
        print(result.status)
except HTTPError as error:
    print(error.code)
    error.close()
```

## Cloud EA · GET /Account/Terminals

```python
import os
from urllib.request import build_opener, HTTPRedirectHandler, Request
from urllib.error import HTTPError


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


headers = {"APIKey": os.environ["MRPC_API_KEY"]}
if not all(value.strip() for value in headers.values()):
    raise SystemExit("Empty MetaRPC variable")
request = Request("https://back.mrpc.pro/Account/Terminals", headers=headers)
try:
    with build_opener(NoRedirect).open(request, timeout=15) as result:
        print(result.status)
except HTTPError as error:
    print(error.code)
    error.close()
```
