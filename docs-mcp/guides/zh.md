# 离线查询 MT4 和 MT5 的 API 方法

[MetaRPC · MCP](../README.md) · [查看 MT4 指南](https://mrpc.pro/tutorials/console/mt4-workflow?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_zh) · [计算跟单手数](https://mrpc.pro/tools/copier-sizing?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_zh)

此工具仅读取本地文档，无法登录账户或下单。请勿输入密钥或密码。

## AccountSummary · MT4 / MT5

> 比较 MT4 和 MT5 的 AccountSummary 请求头。哪个字段用于标识终端？

```sh
python lookup.py --method AccountSummary --lang zh
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> 查找 MT4 的 Go 示例和 Trade Copier 的 Rust 指南。

```sh
python lookup.py --product mt4 --sdk go --lang zh
python lookup.py --product copy --sdk rust --lang zh
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=zh&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_zh#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_zh#copier) · [Postman / Bruno](../../api-clients/guides/zh.md)
