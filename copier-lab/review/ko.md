# MT5 거래 복사 · 한국어

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-ko.apkg) · [PDF](../handouts/mt5-copier-ko.pdf)

데모 계좌만 사용하세요. 클라우드 서비스 이용료가 발생할 수 있습니다.

<details>
<summary>1. 원래 거래를 보내는 계좌는 무엇인가요?</summary>

마스터 계좌가 거래를 보내고 팔로워 계좌가 복사본을 받습니다.

[한국어로 보기 · 0:11](https://mrpc.pro/tutorials/console/copier-gui?lang=ko&t=11&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ko_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. 고정 랏은 마스터의 거래량에 따라 달라지나요?</summary>

아니요. 복사할 때마다 설정한 수량을 요청합니다. 브로커의 수량 제한도 적용됩니다.

[한국어로 보기 · 1:16](https://mrpc.pro/tutorials/console/copier-gui?lang=ko&t=76&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ko_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. MT5 오류 10019는 무슨 뜻인가요?</summary>

해당 주문에 필요한 자금이 부족합니다. 팔로워의 가용 증거금과 요청 수량을 확인하세요. TRADE_RETCODE_NO_MONEY

[한국어로 보기 · 2:03](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ko&t=123&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ko_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. 팔로워의 요청 수량은 마스터 체결 수량의 몇 배였나요?  (0.01 → 100)</summary>

100 ÷ 0.01 = 10 000 ×  브로커가 주문을 거절했습니다. 팔로워에 100랏 포지션이 열리지 않았습니다.

[한국어로 보기 · 2:32](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ko&t=152&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ko_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. 고정 랏을 변경하면 실패한 주문이 자동으로 재시도되나요?</summary>

자동 재시도를 가정하지 마세요. 보유 포지션을 확인하고 새 티켓의 데모 주문으로 테스트하세요.

[한국어로 보기 · 5:49](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ko&t=349&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ko_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. 두 계좌의 티켓 번호가 같아야 하나요?</summary>

아니요. 연결된 기록을 찾아 종목, 방향, 실제 체결 수량을 확인하세요.

[한국어로 보기 · 6:16](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ko&t=376&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ko_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. 마스터가 청산해도 팔로워 포지션이 남을 수 있나요?</summary>

네. Strict close가 켜져 있으면 마스터의 청산만으로는 팔로워 포지션이 닫히지 않습니다.

[한국어로 보기 · 3:27](https://mrpc.pro/tutorials/console/copier-gui?lang=ko&t=207&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ko_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. 복사된 거래의 청산은 어떻게 확인하나요?</summary>

두 계좌를 확인하고 결과를 새로 고친 후 청산 목록에서 연결된 거래를 펼쳐 보세요.

[한국어로 보기 · 7:40](https://mrpc.pro/tutorials/console/copier-gui?lang=ko&t=460&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ko_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[데모 계좌 두 개로 복사 테스트](../mt5-error-10019.md#ko) · [Jupyter](../mt4-mt5-lots-ko.ipynb)
