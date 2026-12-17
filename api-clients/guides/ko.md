# 연결하기 전에 API 6개 확인하기

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

각 GET 요청은 공개 OpenAPI 명세를 다운로드합니다. 키나 브로커 로그인 정보가 필요 없으며 유료 연결을 열거나 주문을 내지 않습니다.

1. Postman으로 JSON 파일을 가져오거나 Bruno에서 `bruno` 폴더를 열거나 IDE에서 .http 파일을 엽니다. 요청 6개를 전송합니다.
2. `paths` 객체에서 표에 나온 경로를 찾아 `get` 작업을 확인합니다. HTTP 200은 명세에 접근할 수 있다는 뜻입니다. 비용을 계산하려면 cTrader / TradeLocker를 선택하고 API만 쓰는 경우 복사기 수를 0으로 설정하세요.

### Postman · Newman · 이 요청에는 어떤 헤더가 필요할까요?

[API 정의 6개 확인 · Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-ko.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-ko.postman_collection.json
```

### Hoppscotch · 이 요청에는 어떤 헤더가 필요할까요?

JSON 파일을 저장하고 아래 명령을 실행하세요. 공개 API 정의 6개를 대상으로 34개 항목을 검사합니다. MT4와 MT5의 `GET /AccountSummary`에서는 `APIKey`와 `id`를 함께 사용합니다. Trade Copier의 `GET /CopiersByApiKey`에서는 `ApiKey` 헤더만 사용하는 방법도 있습니다. 이 테스트에서는 인증 정보를 비워 두세요.

[metarpc-headers-ko.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-ko.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-ko.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ko.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ko.json)

YAML 컬렉션을 내려받아 Insomnia로 가져오세요. Public을 선택하고 요청 6개를 모두 실행하세요. 공개 API 정의를 대상으로 22개 항목을 검사합니다. OpenAPI 링크로는 테스트 없이 요청만 가져옵니다.

**Insomnia에서 열기**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ko.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ko.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ko.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ko.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ko.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/ko.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

최신 시세를 확인하려면 MT4에서는 `GET /Quote`를, MT5에서는 `GET /SymbolInfoTick`을 찾으세요. 두 API 모두 실시간 틱 스트림에 `GET /OnSymbolTick`을 제공합니다. 이 예제는 API 정의만 읽습니다.

```sh
dotnet run --file Compare.cs -- "*" ko
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [프로그래밍 언어와 API 선택](https://mrpc.pro/api?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_ko#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [프로그래밍 언어와 API 선택](https://mrpc.pro/api?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_ko#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [거래 복사기 랏 계산기](https://mrpc.pro/tools/copier-sizing?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_ko) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [호스팅 터미널 비용 계산기](https://mrpc.pro/tools/terminal-cost?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_ko) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [호스팅 터미널 비용 계산기](https://mrpc.pro/tools/terminal-cost?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_ko) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_ko) |

## 읽기 전용 예제

[C#](https://mrpc.pro/sdks/csharp?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_ko) · [C++](https://mrpc.pro/sdks/cpp?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_ko) · [Go](https://mrpc.pro/sdks/go?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_ko) · [Java](https://mrpc.pro/sdks/java?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_ko) · [Node.js](https://mrpc.pro/sdks/node?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_ko) · [Python](https://mrpc.pro/sdks/python?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_ko) · [Ruby](https://mrpc.pro/sdks/ruby?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_ko) · [Rust](https://mrpc.pro/sdks/rust?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_ko) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_ko#copier)

[브로커 종목 매핑 검사기](https://mrpc.pro/tools/symbol-mapping?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_ko) · [브로커 서버 핑](https://mrpc.pro/broker-ping?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_ko)
