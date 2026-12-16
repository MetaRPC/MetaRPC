# MT4 → MT5 REST API migration lab

Your MT5 terminal shows two positions. Your ported dashboard shows zero. Start with the shape of the reply to `GET /OpenedOrders`.

| Path inside a successful reply | MT4 | MT5 |
|---|---|---|
| `data.orderInfos` | Order list | Absent from this schema |
| `data.openedOrders` | Absent from this schema | Pending orders |
| `data.positionInfos` | Absent from this schema | Positions |
| Sort parameter in the request | `sortType` | `inputSortMode` |

Returning an empty list for every missing field can hide a migration bug. The example uses an empty pending-order list and two sample positions. It reports **0** pending orders, **2** positions and **unknown** for the missing MT4 field. Check the error field and validate each item before processing real responses.

## Choose a language

Read the saved results on GitHub, download a notebook for local Jupyter, or open a copy in Google Colab. The cells use built-in Python types only. They never connect to MetaRPC, require credentials or install a package.

| Language | Read on GitHub | Run |
|---|---|---|
| English | [Migrating an MT4 order reader to MT5](mt4-mt5-en.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-en.ipynb) |
| Español | [Migrar un lector de órdenes de MT4 a MT5](mt4-mt5-es.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-es.ipynb) |
| Português | [Migrar a leitura de ordens do MT4 para o MT5](mt4-mt5-pt.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-pt.ipynb) |
| Français | [Adapter la lecture des ordres de MT4 à MT5](mt4-mt5-fr.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-fr.ipynb) |
| Русский | [Как перенести чтение ордеров с MT4 на MT5](mt4-mt5-ru.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-ru.ipynb) |
| 中文 | [从 MT4 迁移到 MT5 时如何读取订单](mt4-mt5-zh.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-zh.ipynb) |
| 日本語 | [MT4 の注文読み取り処理を MT5 に移行する](mt4-mt5-ja.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-ja.ipynb) |
| 한국어 | [MT4 주문 조회 코드를 MT5로 옮기기](mt4-mt5-ko.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-ko.ipynb) |
| Tiếng Việt | [Chuyển mã đọc lệnh từ MT4 sang MT5](mt4-mt5-vi.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-vi.ipynb) |
| Bahasa Indonesia | [Memindahkan pembaca order dari MT4 ke MT5](mt4-mt5-id.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-id.ipynb) |
| ไทย | [ย้ายโค้ดอ่านคำสั่งจาก MT4 ไปยัง MT5](mt4-mt5-th.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-th.ipynb) |
| Türkçe | [MT4 emir okuma kodunu MT5’e taşıma](mt4-mt5-tr.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-tr.ipynb) |
| العربية | [نقل قارئ الأوامر من MT4 إلى MT5](mt4-mt5-ar.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-ar.ipynb) |
| हिन्दी | [MT4 का ऑर्डर रीडर MT5 पर कैसे ले जाएँ](mt4-mt5-hi.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-hi.ipynb) |
| বাংলা | [MT4 থেকে MT5-এ অর্ডার পড়ার কোড স্থানান্তর](mt4-mt5-bn.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-bn.ipynb) |
| اردو | [آرڈر پڑھنے کا کوڈ MT4 سے MT5 پر منتقل کریں](mt4-mt5-ur.ipynb) | [Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/migration/mt4-mt5-ur.ipynb) |

## Compare another request

Run the cells in order. Change `case` in the last code cell and rerun that cell. The output shows which query parameter names and top-level fields under `data` are unique to each service and which appear in both.

| Case | MT4 GET | MT5 GET | Check before porting |
|---|---|---|---|
| 1 | `/OpenedOrders` | `/OpenedOrders` | Keep pending orders and positions separate. |
| 2 | `/Quote` | `/SymbolInfoTick` | Review the timestamp fields before comparing quotes. |
| 3 | `/Symbols` | `/SymbolList` | Preserve the capitalization of the response keys. |
| 4 | `/AccountSummary` | `/AccountSummary` | Check server time offsets and optional fields. |
| 5 | `/OrdersHistory` | `/OrderHistory` | Check the collection key and pagination. |
| 6 | `/QuoteHistory/Bars` | `/QuoteHistory/Bars` | Inspect individual bars even if the top-level names match. |

The pairs are starting points for comparison. Matching names alone cannot establish compatible types, time units, nested fields or behavior. The final notebook cell links to the corresponding examples for C#, C++, Go, Java, Node.js, Python, Ruby and Rust. For Trade Copier, review the [separate sizing exercise](../copier-lab/README.md).

## Rebuild from the specifications

The snapshot uses the public [MT4](https://mrpc.pro/openapi/mt4.json) and [MT5](https://mrpc.pro/openapi/mt5.json) specifications checked December 16, 2026 UTC. Save the two files as `mt4.json` and `mt5.json` in a local directory. From a checkout of this repository, run `python migration/build.py PATH_TO_DIRECTORY`. Review the changes to the specifications and translated examples before updating the snapshot date.
