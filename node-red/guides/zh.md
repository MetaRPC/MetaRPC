# 在 Node-RED 中检查 MT5 仪表板

[↓ metarpc-zh.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/node-red/flows/metarpc-zh.json) · [Node-RED Import](https://nodered.org/docs/user-guide/editor/workspace/import-export) · [MetaRPC](../README.md)

将 JSON 文件导入空白的本地工作区。检查流程，点击 Deploy，打开 Debug，然后依次点击每个 Inject 按钮。示例数据仅在本地处理。请勿粘贴密码或真实的 API 响应。

MT5 示例中有零个挂单和两个持仓。如果缺少列表，消息会从第二个端口输出。跟单器暂停后，复制挂单的选项仍可处于开启状态。最后一个示例的终端列表不完整。

| Inject | Debug | msg.payload |
|---|---|---|
| MT4 | 摘要 | `orderRecords: 2` |
| MT5 | 摘要 | `pendingOrders: 0, positions: 2` |
| MT5 · 缺少列表 | 检查输入 | `incomplete_snapshot` |
| Trade Copier | 摘要 | `paused: true, copyPendingOrders: true` |
| cTrader | 摘要 | `"0.00" USD` |
| TradeLocker | 摘要 | `"1234.5600" EUR` |
| Cloud EA | 检查输入 | `incomplete_inventory` |

[MT4](https://mrpc.pro/api?lang=zh&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt4_zh#sdks-mt4) · [MT5](https://mrpc.pro/api?lang=zh&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=mt5_zh#sdks-mt5) · [Trade Copier](https://mrpc.pro/start/copier?lang=zh&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=copy_zh) · [cTrader / TradeLocker](https://mrpc.pro/tools/terminal-cost?lang=zh&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ct_tl_zh) · [Cloud EA](https://mrpc.pro/start/ea?lang=zh&utm_source=node_red&utm_medium=referral&utm_campaign=dashboard_checks&utm_content=ea_zh)

[MT4 → MT5](../../migration/mt4-mt5-zh.ipynb) · [REST API](../../api-clients/guides/zh.md)
