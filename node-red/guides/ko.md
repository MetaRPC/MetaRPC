# Node-RED에서 MT5 대시보드 확인하기

[↓ metarpc-ko.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-ko.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

비어 있는 로컬 작업 공간에 JSON을 가져옵니다. 흐름을 검토한 뒤 Deploy를 누르고 Debug를 열어 각 Inject 버튼을 한 번씩 누릅니다. 예제는 로컬에서 처리됩니다. 비밀번호나 실제 응답을 붙여 넣지 마세요.

MT5 예제에는 대기 주문이 없고 포지션이 두 개 있습니다. 목록이 누락되면 메시지가 두 번째 출력으로 전달됩니다. 복사를 일시 중지해도 대기 주문 복사 설정은 켜져 있을 수 있습니다. 마지막 터미널 목록은 불완전합니다.

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | 요약 | `orderRecords: 2` |
| MT5 | 요약 | `pendingOrders: 0, positions: 2` |
| MT5 · 목록 누락 | 입력 확인 | `incomplete_snapshot` |
| Trade Copier | 요약 | `paused: true, copyPendingOrders: true` |
| cTrader | 요약 | `"0.00" USD` |
| TradeLocker | 요약 | `"1234.5600" EUR` |
| Cloud EA | 입력 확인 | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=ko&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_ko#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=ko&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_ko#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=ko&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_ko) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=ko&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_ko) · [Cloud EA](https://mrpc.pro/start/ea?lang=ko&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_ko)

[MT4 → MT5](../../migration/mt4-mt5-ko.ipynb) · [REST API](../../api-clients/guides/ko.md)
