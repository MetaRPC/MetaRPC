# MT5 history in SQL · Why does a $1,061.40 total include only $11.40 from trades?

[Run the four sample rows in Datasette Lite](https://lite.datasette.io/?csv=https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/history-sql/deals.csv#/data?sql=WITH+entries+AS+%28%0A++SELECT+CASE+WHEN+type+IN+%28%27BUY%27%2C+%27SELL%27%29+THEN+%27trades%27%0A++++++++++++++ELSE+%27other%27+END+AS+category%2C%0A+++++++++profit_cents+%2B+commission_cents+%2B+swap_cents+%2B+fee_cents+AS+net_cents%0A++FROM+deals%0A%29%0ASELECT+category%2C+COUNT%28%2A%29+AS+entries%2C+SUM%28net_cents%29+AS+total_cents%0AFROM+entries%0AGROUP+BY+category%0AORDER+BY+category+DESC%3B) · [CSV](deals.csv) · [SQL](report.sql)

The browser loads a public, synthetic CSV. You can edit the SQL without signing in or connecting a broker account. The first run downloads the database engine. Leave private account exports out of shared links.

| category | entries | total_cents | USD |
| --- | ---: | ---: | ---: |
| trades | 2 | 1140 | 11.40 |
| other | 2 | 105000 | 1,050.00 |

The BUY row has zero gross profit and a 40-cent commission. The SELL row contributes 1,250 − 40 − 25 − 5 = 1,180 cents. Add the opening cost to get 1,140 cents. The remaining rows are a deposit and a credit.

**Try a change.** Add `WHERE type <> 'CREDIT'` after `FROM deals` in the query, then run it again. The other total falls to 100,000 cents. The trade total stays at 1,140. If both totals change, check your filter.

## Check the same rows in a chart or C#

[Open the interactive chart in 16 languages](charts/README.md) and switch from trades to all entries. Check the printed totals as the scale changes.

[History.cs](History.cs) accepts the five columns in [deals.csv](deals.csv). Run these commands in this folder with the .NET 10 SDK. The second command also needs Python 3.

```sh
dotnet run --file History.cs
python -m unittest test_report test_history_cs
```

The C# example reports 1,250 cents of gross profit and −110 cents of signed charges across the two trade rows. It rejects blank amounts, invalid column counts and integer overflow before printing a result. It reads a simple exercise file without quoted fields. Normalize an export locally before using it. Do not send account statements to online editors.

[Read account fields in C#](../dotnet/README.md) · [MT5 history export walkthrough](https://mrpc.pro/tutorials/console/history?lang=en&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_chart&utm_content=csharp_history_en)

## MT5 history walkthroughs

| Language | What to check | Tutorial |
| --- | --- | --- |
| English | Run the SQL example. Divide cents by 100. Only $11.40 comes from the two trades. The deposit and credit add $1,050 separately. | [Export MT5 deal history to CSV](https://mrpc.pro/tutorials/console/history?lang=en&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_en) |
| Español | Ejecuta la consulta y divide los centavos entre 100. Las dos operaciones suman 11,40 USD. El depósito y el crédito aportan otros 1050 USD. | [Exportar el historial de operaciones de MT5 a CSV](https://mrpc.pro/tutorials/console/history?lang=es&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_es) |
| Português | Execute a consulta e divida os centavos por 100. As duas negociações resultam em US$ 11,40. O depósito e o crédito somam US$ 1.050 à parte. | [Exportar o histórico de negócios do MT5 para CSV](https://mrpc.pro/tutorials/console/history?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_pt) |
| Français | Exécutez la requête et divisez les centimes par 100. Les deux transactions rapportent 11,40 USD. Le dépôt et le crédit totalisent 1 050 USD à part. | [Exporter l’historique des transactions MT5 en CSV](https://mrpc.pro/tutorials/console/history?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_fr) |
| Русский | Запустите запрос и разделите сумму в центах на 100. Результат двух сделок равен 11,40 доллара. Пополнение и кредит составляют ещё 1 050 долларов. | [Экспорт истории сделок MT5 в CSV](https://mrpc.pro/tutorials/console/history?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_ru) |
| 中文 | 运行查询，将美分除以 100。两笔交易的净额为 11.40 美元。入金和信用额共计 1,050 美元，需单独统计。 | [将 MT5 成交历史导出为 CSV](https://mrpc.pro/tutorials/console/history?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_zh) |
| 日本語 | SQLを実行し、セント単位の合計を100で割ります。2件の約定の損益は11.40米ドルです。入金とクレジットの合計1,050米ドルは別に集計します。 | [MT5の口座履歴をCSVにエクスポートする](https://mrpc.pro/tutorials/console/history?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_ja) |
| 한국어 | 쿼리를 실행한 뒤 센트 단위의 합계를 100으로 나누세요. 두 거래의 순손익은 11.40달러입니다. 입금액과 크레딧의 합계 1,050달러는 따로 집계합니다. | [MT5 체결 내역을 CSV로 내보내기](https://mrpc.pro/tutorials/console/history?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_ko) |
| Tiếng Việt | Chạy truy vấn rồi chia số xu cho 100. Hai giao dịch có lãi ròng 11,40 USD. Tiền nạp và tín dụng được tính riêng, tổng cộng 1.050 USD. | [Xuất lịch sử khớp lệnh MT5 ra CSV](https://mrpc.pro/tutorials/console/history?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_vi) |
| Bahasa Indonesia | Jalankan kueri lalu bagi jumlah sen dengan 100. Hasil bersih dua transaksi adalah 11,40 USD. Setoran dan kredit berjumlah 1.050 USD dan dihitung terpisah. | [Ekspor riwayat transaksi MT5 ke CSV](https://mrpc.pro/tutorials/console/history?lang=id&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_id) |
| ไทย | เรียกใช้คำสั่ง SQL แล้วหารยอดรวมที่เป็นเซนต์ด้วย 100 กำไรสุทธิจากสองรายการคือ 11.40 ดอลลาร์สหรัฐ แยกเงินฝากและเครดิตรวม 1,050 ดอลลาร์สหรัฐออกจากกำไร | [ส่งออกประวัติการซื้อขาย MT5 เป็น CSV](https://mrpc.pro/tutorials/console/history?lang=th&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_th) |
| Türkçe | Sorguyu çalıştırın ve sent cinsinden toplamı 100’e bölün. İki işlemin net sonucu 11,40 USD’dir. Yatırılan para ve kredi toplamı olan 1.050 USD ayrı hesaplanır. | [MT5 işlem geçmişini CSV olarak dışa aktarın](https://mrpc.pro/tutorials/console/history?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_tr) |
| العربية | شغّل الاستعلام واقسم المبلغ بالسنت على 100. صافي الصفقتين 11.40 دولارًا. يُحسب الإيداع والائتمان بشكل منفصل ومجموعهما 1,050 دولارًا. | [تصدير سجل صفقات MT5 إلى CSV](https://mrpc.pro/tutorials/console/history?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_ar) |
| हिन्दी | क्वेरी चलाएँ और सेंट में मिली रकम को 100 से भाग दें। दो ट्रेड का शुद्ध परिणाम 11.40 डॉलर है। जमा राशि और क्रेडिट का कुल 1,050 डॉलर अलग रखें। | [MT5 सौदों का इतिहास CSV में निर्यात करें](https://mrpc.pro/tutorials/console/history?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_hi) |
| বাংলা | কোয়েরি চালিয়ে সেন্টে পাওয়া মোট অঙ্ককে ১০০ দিয়ে ভাগ করুন। দুটি ট্রেডে নিট লাভ ১১.৪০ ডলার। জমা ও ক্রেডিটের মোট ১,০৫০ ডলার আলাদা রাখুন। | [MT5 লেনদেনের ইতিহাস CSV ফাইলে নিন](https://mrpc.pro/tutorials/console/history?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_bn) |
| اردو | کوئری چلائیں اور سینٹ میں حاصل ہونے والی رقم کو 100 سے تقسیم کریں۔ دو ٹریڈز کا خالص منافع 11.40 ڈالر ہے۔ ڈپازٹ اور کریڈٹ کے مجموعی 1,050 ڈالر الگ رکھیں۔ | [MT5 کے سودوں کی تاریخ CSV میں محفوظ کریں](https://mrpc.pro/tutorials/console/history?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=mt5_history_sql&utm_content=deals_ur) |

## Run locally

Download this folder and open a terminal in it. The tests use Python's built-in SQLite engine. They also cover a withdrawal and a positive commission adjustment.

```sh
python test_report.py
```

With the SQLite command line, open a fresh in-memory database using `sqlite3 :memory:` and enter these two lines.

```text
.import --csv deals.csv deals
.read report.sql
```

With DuckDB, open an empty database and run the following in the CLI.

```sql
CREATE VIEW deals AS SELECT * FROM read_csv('deals.csv');
.read report.sql
```

### Scope

This is a normalized USD fixture with complete, signed integer fields. The CSV headers are specific to this exercise. Before using your own data, check currency precision, missing amounts, the report period and how the provider records standalone charges and corrections. Only BUY and SELL count toward the trade subtotal here. Inspect every other type separately before producing a real statement.
