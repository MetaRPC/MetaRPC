# Check MT4 and MT5 trade copier lot sizes

A master order of 0.10 lots produces a request for 0.05 lots when the follower has half the balance, both contracts match and the balance multiplier is one. A follower minimum of 0.10 rejects that size in this check. Try changing the minimum, the lot step and the contract sizes separately.

Choose a language below. Read the worked results on GitHub, run the cells in Google Colab, or download a notebook for local Jupyter. The examples use Python 3 and the standard library. The cells work offline and make no network requests. Use sample values only. Keep credentials and real account data out of notebooks.

| Language | Worked example | Run |
| --- | --- | --- |
| English | [Why can a request for 0.05 lots fail?](mt4-mt5-lots-en.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-en.ipynb) |
| Español | [¿Por qué puede fallar una solicitud de 0,05 lotes?](mt4-mt5-lots-es.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-es.ipynb) |
| Português | [Por que uma solicitação de 0,05 lote pode falhar?](mt4-mt5-lots-pt.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-pt.ipynb) |
| Français | [Pourquoi une demande de 0,05 lot peut-elle échouer ?](mt4-mt5-lots-fr.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-fr.ipynb) |
| Русский | [Почему заявку на 0,05 лота могут отклонить?](mt4-mt5-lots-ru.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ru.ipynb) |
| 中文 | [为什么申请复制 0.05 手可能会失败？](mt4-mt5-lots-zh.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-zh.ipynb) |
| 日本語 | [0.05 ロットの注文が拒否されるのはなぜ？](mt4-mt5-lots-ja.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ja.ipynb) |
| 한국어 | [0.05랏 주문이 거절될 수 있는 이유는 무엇일까요?](mt4-mt5-lots-ko.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ko.ipynb) |
| العربية | [لماذا قد يُرفض طلب بحجم 0.05 لوت؟](mt4-mt5-lots-ar.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ar.ipynb) |
| हिन्दी | [0.05 लॉट का अनुरोध क्यों अस्वीकार हो सकता है?](mt4-mt5-lots-hi.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-hi.ipynb) |
| Bahasa Indonesia | [Mengapa permintaan 0,05 lot bisa ditolak?](mt4-mt5-lots-id.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-id.ipynb) |
| Türkçe | [0,05 lotluk bir istek neden reddedilebilir?](mt4-mt5-lots-tr.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-tr.ipynb) |
| Tiếng Việt | [Vì sao yêu cầu 0,05 lô có thể bị từ chối?](mt4-mt5-lots-vi.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-vi.ipynb) |
| ไทย | [ทำไมคำขอ 0.05 ล็อตจึงอาจถูกปฏิเสธ](mt4-mt5-lots-th.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-th.ipynb) |
| বাংলা | [০.০৫ লটের অনুরোধ কেন প্রত্যাখ্যাত হতে পারে?](mt4-mt5-lots-bn.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-bn.ipynb) |
| اردو | [0.05 لاٹ کی درخواست کیوں مسترد ہو سکتی ہے؟](mt4-mt5-lots-ur.ipynb) | [Open in Colab](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ur.ipynb) |

## Reuse the fixtures in any client

Read [cases.json](cases.json) or [cases.csv](cases.csv). The 16 rows are identical in both formats. Keep amounts as decimal strings until converting to exact numbers. In CSV parse `align` explicitly as `true` or `false`. The `requested` and `status` columns are expected outputs. No SDK, key or connection is needed to evaluate them.

- `FixedLot` uses `value` as lots.
- `LotMultiplier` multiplies master lots by `value` and applies the master/follower contract ratio only when `align` is true.
- `BalanceMultiplier` and `EquityMultiplier` multiply master lots by `value`, follower/master funds and master/follower contract sizes. Supply comparable balances or equities in the same currency.
- Check the lower and upper limits first (`below`, `above`). Within the interval, report `off_step` unless the size is a multiple of the step from zero. Otherwise report `ok`.

This exercise matches the public calculator on these fixtures. It uses positive decimal strings with up to 12 fractional places and exact fractional arithmetic. It does not simulate broker execution, currency conversion, copier rounding or overrides. Fractional results outside these fixtures may differ from finite-precision implementations. The output cannot predict order acceptance or monetary risk.

[See all SDKs](../README.md#sdk-documentation) · [Check the public API definitions](../api-clients/README.md)
