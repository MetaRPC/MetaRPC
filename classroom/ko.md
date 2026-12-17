# MetaRPC · 한국어

[🌐 16](README.md) · [Moodle XML](metatrader-ko.xml) · [OpenAPI](../api-clients/guides/ko.md) · [MT5 · 10019](../copier-lab/review/ko.md)

YouTube · [동영상 삽입](videos/ko.md) · HTML

MT5 · [요청이 완료됐나요?](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-ko.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

이 작업에 함께 필요한 HTTP 헤더는 무엇인가요?

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[프로그래밍 언어와 API 선택](https://mrpc.pro/api?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ko_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

문서에 따르면 이 작업에 단독으로 사용할 수 있는 HTTP 헤더는 무엇인가요?

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ko_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

id 헤더를 설명하는 OpenAPI 보안 스키마는 무엇인가요?

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[호스팅 터미널 비용 계산기](https://mrpc.pro/tools/terminal-cost?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ko_q3_0)

</details>

## 4. Cloud EA · platform = MT5

EA 계좌 목록을 조회하는 메서드는 무엇인가요?

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ko_q4_0)

</details>

## 5. MT5

MT5 오류 10019는 무슨 뜻인가요?

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

해당 주문에 필요한 자금이 부족합니다. 팔로워의 가용 증거금과 요청 수량을 확인하세요. TRADE_RETCODE_NO_MONEY

[한국어로 보기 · 2:03](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ko&t=123&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ko_q5_0)

</details>

## 6. MT5

팔로워의 요청 수량은 마스터 체결 수량의 몇 배였나요?  (0.01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0.01 = 10 000 ×  브로커가 주문을 거절했습니다. 팔로워에 100랏 포지션이 열리지 않았습니다.

[한국어로 보기 · 2:32](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ko&t=152&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ko_q6_0) · [거래 복사기 랏 계산기](https://mrpc.pro/tools/copier-sizing?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ko_q6_1)

</details>
