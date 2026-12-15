# 오프라인에서 MT4 및 MT5 API 메서드 찾기

[MetaRPC · MCP](../README.md) · [MT4 가이드 보기](https://mrpc.pro/tutorials/console/mt4-workflow?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_ko) · [복사할 거래량 계산하기](https://mrpc.pro/tools/copier-sizing?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_ko)

이 도구는 로컬 문서만 읽습니다. 계정에 로그인하거나 주문을 전송할 수 없습니다. 키나 비밀번호를 입력하지 마세요.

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
