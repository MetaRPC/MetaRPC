# MetaRPC · API 참조 · 한국어

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ko.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ko.tgz) · [SHA-256](../SHA256SUMS)

XML 피드 주소를 Dash 또는 Zeal에 붙여 넣으세요. 브라우저에서 보려면 TGZ 압축을 풀고 다음 파일을 여세요.

`MetaRPC_ko.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_ko.xml
```

이 도구는 로컬 문서만 읽습니다. 계정에 로그인하거나 주문을 전송할 수 없습니다. 키나 비밀번호를 입력하지 마세요.

## 예제

```http
GET /AccountSummary
```

| API | 인증 |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

+로 연결된 필드는 모두 필요하며 |는 대안을 구분합니다. ∅는 인증 방식이 명시되지 않았다는 뜻입니다. 가능하면 헤더를 사용하고 요청 전에 OpenAPI 정의를 확인하세요.

전체 사양에서 조건에 따라 필요한 입력값과 권한을 확인하세요.

**cTrader · TradeLocker** — 데모 전용

[← MetaRPC · 16](../README.md) · [온라인에서 열기 ↗](https://mrpc.pro/api?lang=ko&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_ko#sdk-directory)
