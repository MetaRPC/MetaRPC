# MT4 and MT5 quote age and spread in points

A dashboard receives a quote with bid 108420 and ask 108432. Is it still fresh enough to display? Change one timestamp and compare the results across eight languages and PowerShell.

[English](guides/en.md) · [Español](guides/es.md) · [Русский](guides/ru.md) · [简体中文](guides/zh.md) · [Français](guides/fr.md) · [Português](guides/pt.md) · [日本語](guides/ja.md) · [한국어](guides/ko.md) · [ไทย](guides/th.md) · [Tiếng Việt](guides/vi.md) · [Bahasa Indonesia](guides/id.md) · [Türkçe](guides/tr.md) · [العربية](guides/ar.md) · [हिन्दी](guides/hi.md) · [বাংলা](guides/bn.md) · [اردو](guides/ur.md)

**[Open the examples and local commands](guides/en.md)**. The examples share five synthetic inputs. They make no network calls, require no credentials and never place orders. The browser links open third-party editors with the sample source. Keep keys, account numbers and production data out of those editors. For offline use, run the files locally with the matching runtime. The C# file command requires .NET SDK 10. C++ and Rust commands use a POSIX shell.

## What to check

1. Normalize the feed to a common clock in milliseconds. Use a single instrument and integer prices in its own point units. The sample clock reads 10000.
2. Reject a future timestamp first. Check for clock skew or mixed time units. Then flag ages above 2000 ms. Choose the age threshold for your application and market hours.
3. For a current quote, flag an ask below the bid. Otherwise subtract bid from ask. For these five rows the [expected output](expected.txt) ends in a zero spread exactly at the age boundary.

The example assumes small, validated integers. Check missing fields, instrument identifiers, precision and integer bounds before adapting it. A spread in points is specific to the instrument. A quote alone cannot tell you whether an order can be filled.

## Connecting the example to an API

| Public contract | Fields to inspect |
| --- | --- |
| [MT4](https://mrpc.pro/openapi/mt4.json) GET /Quote | Check the error first. The data object has bid, ask and a dateTimeUtc string. Parse and validate the timestamp before conversion. |
| [MT5](https://mrpc.pro/openapi/mt5.json) GET /SymbolInfoTick | Inspect data.bid, data.ask and data.timeMscUtc. Check that the UTC millisecond value is populated. |
| [cTrader](https://mrpc.pro/openapi/ct.json) and [TradeLocker](https://mrpc.pro/openapi/tl.json) GET /Quote | Demo accounts only. Read timestampMs as a decimal integer string and decode bid and ask with the [provider decimal examples](../go-decimals/README.md). |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) GET /SymbolParamsLite | Check each instrument’s symbol and limits separately. This endpoint supplies symbol parameters, not quote times. |

The linked account examples are a separate step. They require a connected demo terminal and server-side credentials. Your normal service charges can apply. Use the symbol mapping tool before comparing brokers.
