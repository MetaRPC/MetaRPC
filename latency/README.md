# MT4 and MT5 broker latency in Jupyter and Google Colab

A broker server answers in **1 ms from both Germany and Singapore**. Should your dashboard label the two locations equally fast? First check what responded. Two nearby gateways can answer for the same broker. The measurement alone cannot locate the trading server or predict order execution time.

These notebooks use a frozen summary of the [MetaRPC network measurements](https://mrpc.pro/broker-ping?lang=en&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_en) from **15 December 2026**. Each row represents a server listing. Brokers may have several listings. The 7,311 rows include 56 with just one response. Another 1,644 silent entries were excluded. Old addresses may have changed hands.

## Prefer Grafana?

[Import a broker latency dashboard in 16 languages](grafana/README.md). See the two platforms side by side, then compare how many listings fall within 10 ms and 50 ms. It uses the same fixed data and the built-in TestData source.

## Try changing one assumption

1. Open a notebook below. You can read the tables on GitHub, download the file for Jupyter or run it in Colab with a Google account. Use only the bundled numbers. No broker account, API key, installation cell, file upload or network request is needed by the code.
2. Run the cells. The first uses five example pairs. The second uses precomputed counts for the full snapshot.
3. Change `margin_ms` from 10 to 50. The number of comparable listings within that tolerance rises from **26 to 143**. The classification of missing and multiple access points stays the same.

| Read or download | Google Colab | MetaRPC |
| --- | --- | --- |
| [English](mt4-mt5-en.ipynb) | [Open notebook ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-en.ipynb) | [Check ping](https://mrpc.pro/broker-ping?lang=en&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_en) |
| [Español](mt4-mt5-es.ipynb) | [Abrir cuaderno ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-es.ipynb) | [Ver ping](https://mrpc.pro/broker-ping?lang=es&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_es) |
| [Português](mt4-mt5-pt.ipynb) | [Abrir notebook ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-pt.ipynb) | [Ver ping](https://mrpc.pro/broker-ping?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_pt) |
| [Français](mt4-mt5-fr.ipynb) | [Ouvrir le notebook ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-fr.ipynb) | [Voir le ping](https://mrpc.pro/broker-ping?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_fr) |
| [Русский](mt4-mt5-ru.ipynb) | [Открыть блокнот ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-ru.ipynb) | [Узнать пинг](https://mrpc.pro/broker-ping?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_ru) |
| [中文](mt4-mt5-zh.ipynb) | [打开笔记本 ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-zh.ipynb) | [查询延迟](https://mrpc.pro/broker-ping?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_zh) |
| [日本語](mt4-mt5-ja.ipynb) | [ノートブックを開く ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-ja.ipynb) | [Pingを確認](https://mrpc.pro/broker-ping?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_ja) |
| [한국어](mt4-mt5-ko.ipynb) | [노트북 열기 ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-ko.ipynb) | [핑 확인](https://mrpc.pro/broker-ping?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_ko) |
| [Tiếng Việt](mt4-mt5-vi.ipynb) | [Mở sổ tay ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-vi.ipynb) | [Kiểm tra ping](https://mrpc.pro/broker-ping?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_vi) |
| [Bahasa Indonesia](mt4-mt5-id.ipynb) | [Buka notebook ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-id.ipynb) | [Cek ping](https://mrpc.pro/broker-ping?lang=id&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_id) |
| [ไทย](mt4-mt5-th.ipynb) | [เปิดสมุดบันทึก ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-th.ipynb) | [เช็กปิง](https://mrpc.pro/broker-ping?lang=th&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_th) |
| [Türkçe](mt4-mt5-tr.ipynb) | [Not defterini aç ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-tr.ipynb) | [Pingi gör](https://mrpc.pro/broker-ping?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_tr) |
| [العربية](mt4-mt5-ar.ipynb) | [فتح الدفتر ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-ar.ipynb) | [فحص البينغ](https://mrpc.pro/broker-ping?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_ar) |
| [हिन्दी](mt4-mt5-hi.ipynb) | [नोटबुक खोलें ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-hi.ipynb) | [पिंग जाँचें](https://mrpc.pro/broker-ping?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_hi) |
| [বাংলা](mt4-mt5-bn.ipynb) | [নোটবুক খুলুন ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-bn.ipynb) | [পিং দেখুন](https://mrpc.pro/broker-ping?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_bn) |
| [اردو](mt4-mt5-ur.ipynb) | [نوٹ بک کھولیں ↗](https://colab.research.google.com/github/MetaRPC/MetaRPC/blob/main/latency/mt4-mt5-ur.ipynb) | [پنگ چیک کریں](https://mrpc.pro/broker-ping?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=broker_latency&utm_content=table_ur) |

## Reproduce the result in another language

Use [gaps.csv](gaps.csv) in a spreadsheet, SQL or any SDK project. The rows contain frequencies. Sum the `servers` column instead of counting rows. No account data, IP addresses or server names are included.

- `missing` means a location did not respond. Keep it separate from a genuine zero.
- `multiple` flags two responses whose sum was under 100 ms. This is the heuristic for this pair of regions. The two endpoints may differ.
- `de` and `sg` identify the lower round-trip time for the remaining pairs. `gap_ms` is the absolute difference. Include a difference equal to your margin in the close group. There were no exact ties in these comparable pairs.
- The margin is an adjustable display rule. There is no distribution of repeated measurements per server here.

```sql
SELECT platform,
       SUM(CASE WHEN "group" IN ('de', 'sg')
                    AND CAST(gap_ms AS INTEGER) <= 10
                THEN servers ELSE 0 END) AS within_10_ms,
       SUM(servers) AS total
FROM gaps
GROUP BY platform
ORDER BY platform;
```

Expected results are `MT4 20 3574` and `MT5 6 3737`. [Choose an SDK](https://github.com/MetaRPC/MetaRPC#sdk-documentation) for the next step.
