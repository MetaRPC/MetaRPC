# MetaRPC · API 参考 · 中文

[Dash](https://kapeli.com/dash) · [Zeal](https://zealdocs.org/usage.html) · [XML](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_zh.xml) · [TGZ](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_zh.tgz) · [SHA-256](../SHA256SUMS)

将 XML 订阅地址复制到 Dash 或 Zeal。若要在浏览器中查阅，请解压 TGZ 文件并打开

`MetaRPC_zh.docset/Contents/Resources/Documents/index.html`

```text
https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/docsets/MetaRPC_zh.xml
```

此工具仅读取本地文档，无法登录账户或下单。请勿输入密钥或密码。

## 示例

```http
GET /AccountSummary
```

| API | 身份验证 |
| --- | --- |
| MT4 · MT5 · cTrader · TradeLocker | `header APIKey + header id` |
| Trade Copier | `header ApiKey \| header X-User-Key \| query userKey \| header X-Manager-Key \| query managerKey \| query apiKey` |

加号（+）连接必须同时提供的字段，竖线（|）分隔可选方案。∅ 表示未指定验证方式。请优先使用请求头，发送前核对 OpenAPI 定义。

请查阅完整规范，确认有条件要求的输入项和权限。

**cTrader · TradeLocker** — 仅限模拟账户

[← MetaRPC · 16](../README.md) · [在线查看 ↗](https://mrpc.pro/api?lang=zh&utm_source=docset&utm_medium=referral&utm_campaign=offline_reference&utm_content=guide_zh#sdk-directory)
