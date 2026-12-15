# Tra cứu các phương thức API của MT4 và MT5 khi ngoại tuyến

[MetaRPC · MCP](../README.md) · [Mở hướng dẫn MT4](https://mrpc.pro/tutorials/console/mt4-workflow?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_vi) · [Tính khối lượng sao chép](https://mrpc.pro/tools/copier-sizing?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_vi)

Công cụ đọc bản sao tài liệu trên máy. Công cụ không thể đăng nhập hay đặt lệnh. Không nhập khóa hoặc mật khẩu.

## AccountSummary · MT4 / MT5

> So sánh các tiêu đề yêu cầu AccountSummary của MT4 và MT5. Trường nào xác định thiết bị đầu cuối?

```sh
python lookup.py --method AccountSummary --lang vi
```

| API | HTTP | Header | Header |
| --- | --- | --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | `APIKey` | `id` |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | `APIKey` | `id` |

## Go · Rust

> Tìm ví dụ Go cho MT4 và hướng dẫn Rust cho Trade Copier.

```sh
python lookup.py --product mt4 --sdk go --lang vi
python lookup.py --product copy --sdk rust --lang vi
```

[MT4 · Go](https://mrpc.pro/sdks/go?lang=vi&platform=mt4&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=mt4_go_vi#mt4) · [Trade Copier · Rust](https://mrpc.pro/sdks/rust?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=docs_lookup&utm_content=copy_rust_vi#copier) · [Postman / Bruno](../../api-clients/guides/vi.md)
