# Go decimals in the cTrader and TradeLocker SDKs

Why does a reply containing `1e3` fail when you send it back? Both Go SDKs accept scientific notation when reading a reply. To build a request, pass plain decimal text such as `1000`. Keep the original text to preserve precision and trailing zeros.

[English](guides/en.md) · [Español](guides/es.md) · [Português](guides/pt.md) · [Русский](guides/ru.md) · [Français](guides/fr.md) · [中文](guides/zh.md) · [日本語](guides/ja.md) · [한국어](guides/ko.md) · [العربية](guides/ar.md) · [हिन्दी](guides/hi.md) · [বাংলা](guides/bn.md) · [اردو](guides/ur.md) · [Bahasa Indonesia](guides/id.md) · [Tiếng Việt](guides/vi.md) · [ไทย](guides/th.md) · [Türkçe](guides/tr.md)

## Run the comparison

[Download the repository](https://github.com/MetaRPC/MetaRPC/archive/refs/heads/main.zip), extract it and open a terminal in **go-decimals**. Use Go 1.26 or later. The first command downloads the pinned SDKs and dependencies. The example runs locally without a key, account or trading connection.

```sh
go mod download
go mod verify
go test ./...
go run .
```

Try your own inputs. Use only sample numbers. Leading minus signs are allowed in the decimal format.

```sh
go run . 1.2300 0 1e3 1,5 9007199254740993.01
```

## Read the output

- **Request** passes each string into the SDK's `Dec` function and reads the result back through `Text`. The output preserves `1.2300` and every digit of `9007199254740993.01`.
- **Reply** passes a simulated provider value into `Text`. A missing value yields an empty string. The example displays it as `missing`. Zero remains `"0"`.
- **Rejected** indicates a format error. The SDK cannot infer the meaning of `1,5`. Decide how your application handles locale-specific input before creating a request.

These checks cover decimal syntax only. They cannot establish valid instrument quantities or lot sizes. Both provider APIs currently support demo accounts only.

[Source](main.go) · [Test cases](main_test.go) · [GoCTrader](https://github.com/MetaRPC/GoCTrader) · [GoTradeLocker](https://github.com/MetaRPC/GoTradeLocker)

The guide links include campaign labels. Running the code sends no telemetry.
