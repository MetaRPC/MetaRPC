# Check MT4 and MT5 trade copier lot sizes

A master order of 0.10 lots produces a request for 0.05 lots when the follower has half the balance, both contracts match and the balance multiplier is one. A follower minimum of 0.10 rejects that size in this check. Try changing the minimum, the lot step and the contract sizes separately.

[Practice eight troubleshooting questions in 16 languages](review/README.md). Reveal each answer on GitHub or download an offline Anki deck. Compare the master volume, the follower request and the actual fill.

## Put a lot calculator in your own guide

[Choose a standalone file or an embed snippet](widget/README.md). Check a follower request against its minimum, maximum and lot step. All 16 versions work offline and keep inputs in the browser.

## Check 12 symbols in Excel

[Download the free workbook](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/mt4-mt5-copier-lots.xlsx). Choose the tab in your language. The tabs are independent. Edit the yellow cells in columns B through G. In column H you’ll see the requested lots. Column I shows the first volume rule that fails.

Try changing the step for USDJPY in cell G11 from 0.02 to 0.01. The request stays at 0.05 lots. The step check now passes because five increments of 0.01 make 0.05. Change the minimum in E11 to 0.10 and the same request falls below the minimum.

The workbook uses only `LotMultiplier` with contract adjustment off. Specify positive values up to 999 with up to four decimal places. It checks multiples of the step from zero, without moving the volume to the next valid size. It uses fictional limits, sends no orders and contains no macros or data connections. The optional links in row 31 open the calculator, setup guide and SDK examples in your language. They contain only fixed campaign and language parameters. Keep credentials and personal information out of the workbook.

SHA-256 for the download is `845461af9d9f7b013f799ce9e544a06258ada44a341d0634e6c868edfff7cacb`.

## What if the volume passes but MT5 rejects the copy?

The worksheet checks volume limits. The broker also checks available margin. [Follow the MT5 error 10019 case in 16 languages](mt5-error-10019.md) to compare the requested volume with the actual fill. Each language includes a read-only Jupyter preview that opens without a notebook runtime.

## Excel and notebook examples by language

Choose the Excel tab listed under Language, or use the notebook for other sizing modes. Read the worked results on GitHub, run the cells in Google Colab, or download a notebook for local Jupyter. The examples use Python 3 and the standard library. The cells work offline and make no network requests. Use sample values only. Keep credentials and real account data out of notebooks.

| Language | Worked example | Run | [Excel](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/mt4-mt5-copier-lots.xlsx) |
| --- | --- | --- | --- |
| English | [Why can a request for 0.05 lots fail?](mt4-mt5-lots-en.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-en.ipynb) | Check several symbols in Excel |
| Español | [¿Por qué puede fallar una solicitud de 0,05 lotes?](mt4-mt5-lots-es.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-es.ipynb) | Comprobar varios símbolos en Excel |
| Português | [Por que uma solicitação de 0,05 lote pode falhar?](mt4-mt5-lots-pt.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-pt.ipynb) | Verificar vários símbolos no Excel |
| Français | [Pourquoi une demande de 0,05 lot peut-elle échouer ?](mt4-mt5-lots-fr.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-fr.ipynb) | Vérifier plusieurs symboles dans Excel |
| Русский | [Почему заявку на 0,05 лота могут отклонить?](mt4-mt5-lots-ru.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ru.ipynb) | Проверить несколько символов в Excel |
| 中文 | [为什么申请复制 0.05 手可能会失败？](mt4-mt5-lots-zh.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-zh.ipynb) | 用 Excel 批量检查多个品种 |
| 日本語 | [0.05 ロットの注文が拒否されるのはなぜ？](mt4-mt5-lots-ja.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ja.ipynb) | Excel で複数の銘柄を確認する |
| 한국어 | [0.05랏 주문이 거절될 수 있는 이유는 무엇일까요?](mt4-mt5-lots-ko.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ko.ipynb) | Excel에서 여러 종목 확인하기 |
| العربية | [لماذا قد يُرفض طلب بحجم 0.05 لوت؟](mt4-mt5-lots-ar.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ar.ipynb) | فحص عدة رموز في Excel |
| हिन्दी | [0.05 लॉट का अनुरोध क्यों अस्वीकार हो सकता है?](mt4-mt5-lots-hi.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-hi.ipynb) | Excel में कई सिंबल जाँचें |
| Bahasa Indonesia | [Mengapa permintaan 0,05 lot bisa ditolak?](mt4-mt5-lots-id.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-id.ipynb) | Periksa beberapa simbol di Excel |
| Türkçe | [0,05 lotluk bir istek neden reddedilebilir?](mt4-mt5-lots-tr.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-tr.ipynb) | Excel’de birden fazla sembolü kontrol edin |
| Tiếng Việt | [Vì sao yêu cầu 0,05 lô có thể bị từ chối?](mt4-mt5-lots-vi.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-vi.ipynb) | Kiểm tra nhiều mã trong Excel |
| ไทย | [ทำไมคำขอ 0.05 ล็อตจึงอาจถูกปฏิเสธ](mt4-mt5-lots-th.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-th.ipynb) | ตรวจสอบหลายสัญลักษณ์ใน Excel |
| বাংলা | [০.০৫ লটের অনুরোধ কেন প্রত্যাখ্যাত হতে পারে?](mt4-mt5-lots-bn.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-bn.ipynb) | Excel-এ একাধিক সিম্বল যাচাই করুন |
| اردو | [0.05 لاٹ کی درخواست کیوں مسترد ہو سکتی ہے؟](mt4-mt5-lots-ur.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ur.ipynb) | Excel میں کئی علامات کی جانچ کریں |

## Reuse the fixtures in any client

Read [cases.json](cases.json) or [cases.csv](cases.csv). The 16 rows are identical in both formats. Keep amounts as decimal strings until converting to exact numbers. In CSV parse `align` explicitly as `true` or `false`. The `requested` and `status` columns are expected outputs. No SDK, key or connection is needed to evaluate them.

- `FixedLot` uses `value` as lots.
- `LotMultiplier` multiplies master lots by `value` and applies the master/follower contract ratio only when `align` is true.
- `BalanceMultiplier` and `EquityMultiplier` multiply master lots by `value`, follower/master funds and master/follower contract sizes. Supply comparable balances or equities in the same currency.
- Check the lower and upper limits first (`below`, `above`). Within the interval, report `off_step` unless the size is a multiple of the step from zero. Otherwise report `ok`.

This exercise matches the public calculator on these fixtures. It uses positive decimal strings with up to 12 fractional places and exact fractional arithmetic. It does not simulate broker execution, currency conversion, copier rounding or overrides. Fractional results outside these fixtures may differ from finite-precision implementations. The output cannot predict order acceptance or monetary risk.

[See all SDKs](../README.md#sdk-documentation) · [Check the public API definitions](../api-clients/README.md)
