# 오프라인에서 MT4 및 MT5 API 메서드 찾기

[MetaRPC · MCP](../README.md) · [MT4 가이드 보기](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_ko) · [복사할 거래량 계산하기](https://mrpc.pro/tools/copier-sizing?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_ko)

이 도구는 로컬 문서만 읽습니다. 계정에 로그인하거나 주문을 전송할 수 없습니다. 키나 비밀번호를 입력하지 마세요.

## VS Code용 MetaTrader 문서 MCP 서버

[VS Code · `servers`](../README.md#vs-code) · [`mcpServers`](../README.md#connect-an-mcp-client) · [`client_config.py`](../client_config.py)

> MT4와 MT5의 시세 조회 메서드를 비교해 주세요. 각각 어떤 헤더가 필요한가요? 요청을 보내지 말고 경로만 보여 주세요.

| MetaTrader | `lookup_method` | HTTP | Auth |
| --- | --- | --- | --- |
| MT4 | `Quote` | `GET /Quote` | `APIKey` + `id` |
| MT5 | `SymbolInfoTick` | `GET /SymbolInfoTick` | `APIKey` + `id` |

[**MT5 콘솔 동영상 가이드**](https://mrpc.pro/tutorials/console/workflow?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=mcp_quote_lookup&utm_content=vscode_ko) · [MT4](https://mrpc.pro/openapi/mt4.json) · [MT5](https://mrpc.pro/openapi/mt5.json)

## AccountSummary · MT4 / MT5

> MT4와 MT5의 AccountSummary 요청 헤더를 비교해 주세요. 어떤 필드가 터미널을 식별하나요?

```sh
python lookup.py --method AccountSummary --lang ko
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> MT4용 Go 예제와 Trade Copier용 Rust 가이드를 찾아 주세요.

```sh
python lookup.py --product mt4 --sdk go --lang ko
python lookup.py --product copy --sdk rust --lang ko
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=ko&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_ko#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_ko#copier) · [Postman / Bruno](../../api-clients/guides/ko.md)

## MCP 서버 없이 코딩 도우미 사용하기

[metarpc-api-reference](../../skills/metarpc-api-reference/SKILL.md) · 폴더 내용을 확인한 뒤 도우미의 스킬 디렉터리에 복사하세요. 다음 질문으로 시작해 보세요.

> MT5와 Trade Copier의 `GET /AccountSummary`를 비교해 주세요. 어느 쪽에 터미널 ID가 필요한가요? MT5의 Java 예제도 보여 주세요.

[MT5 Java 예제 보기](https://mrpc.pro/sdks/java?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=agent_skill&utm_content=mt5_java_ko#request) · [MT5](../../skills/metarpc-api-reference/references/mt5.md) · [Trade Copier](../../skills/metarpc-api-reference/references/copy.md)

## 편집기에서 요청 검토하기

[**설치 방법** · Codex / Claude Code / GitHub Copilot CLI](../../plugins/metarpc/README.md#install) · [metarpc-request-review](../../plugins/metarpc/skills/metarpc-request-review/SKILL.md)

설치 전에 플러그인 파일을 확인하고 요청에서 민감한 정보를 지우세요. 도우미가 원격 서버에서 텍스트를 처리할 수 있습니다.

> MT5의 `GET /AccountSummary`에 `ApiKey` 헤더만 넣었습니다. 무엇이 빠졌나요? Trade Copier의 `GET /CopiersByApiKey`와 비교하고 요청을 보내지 말고 두 가지 `C#` 예제를 보여 주세요.

MT5에는 터미널 식별자를 담은 `id` 헤더도 필요합니다. 복사기 목록을 가져올 때는 `ApiKey`만 있으면 됩니다. 대소문자를 바꿔도 누락된 헤더는 추가되지 않습니다.

[MT5 · C#](https://mrpc.pro/sdks/csharp?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=request_ko#request) · [Trade Copier · C#](https://mrpc.pro/sdks/csharp?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=request_review&utm_content=copier_ko#copier) · [C++ / Go / Java / Node.js / Python / Ruby / Rust / cURL](../../plugins/metarpc/README.md#examples)

## Gemini CLI

### Gemini CLI에서 시세 처리 확인하기

[설치 및 검토](../../GEMINI-CLI.md) · [TOML](../../commands/metarpc/quotes.toml)

제품 이름만 입력하세요. Gemini가 원격 서버에서 요청을 처리할 수 있습니다. 인증 정보는 입력하지 마세요.

```text
/metarpc:quotes MT4 MT5 한국어
/metarpc:headers MT5 Trade Copier 한국어
/metarpc:sdk ct rust 한국어
```

| Bid | Ask | Ask − Bid |
| ---: | ---: | ---: |
| 1.1000 | 1.1002 | 0.0002 |
| 1.1000 | — | — |

첫 호가의 스프레드는 0.0002입니다. 두 번째 호가에는 매도 호가(ask)가 없으므로 0을 넣지 말고 스프레드를 미확정으로 처리하세요.

[MT4 · MT5 · cTrader · TradeLocker](https://mrpc.pro/api?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=products_ko#sdk-directory) · [Trade Copier](https://mrpc.pro/start/copier?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=copier_ko) · [Cloud EA](https://mrpc.pro/start/ea?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=gemini_cli_examples&utm_content=ea_ko)
