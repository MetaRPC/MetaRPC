# MT4 · MT5 · Trade Copier — 기록을 조회할 때 어떤 ID가 필요한가요?

[Claude Code · MCP](README.md) · [SDK](../guides/ko.md) · [Python](../test_history.py)

이 도구는 로컬 문서만 읽습니다. 계정에 로그인하거나 주문을 전송할 수 없습니다. 키나 비밀번호를 입력하지 마세요.

> lookup_method만 사용해 아래 네 행을 비교하고 각 ID를 어디에 넣는지 설명하세요. HTTP 요청은 보내지 마세요.

```text
mt4   OrdersHistory
mt5   DealsHistory
copy  TradeLogs
copy  Logs
```

MT4와 MT5에서는 터미널 ID를 헤더에 넣습니다. 복사기의 거래 로그에서 일반 로그로 전환하면 쿼리 매개변수가 `copierId`에서 `id`로 바뀝니다. 프롬프트에 인증 정보를 입력하지 마세요.

| API | HTTP | Header | ID |
| --- | --- | --- | --- |
| MT4 | `GET /OrdersHistory` | `APIKey` | Header `id` |
| MT5 | `GET /DealsHistory` | `APIKey` | Header `id` |
| Trade Copier | `GET /TradeLogs` | `ApiKey` | Query `copierId` |
| Trade Copier | `GET /Logs` | `ApiKey` | Query `id` |

[MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt4_ko) · [MT5](https://mrpc.pro/tutorials/console/history?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=mt5_ko) · [Trade Copier](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=mcp_history&utm_content=copy_ko)
