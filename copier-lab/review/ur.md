# MT5 ٹریڈ کاپیئر · اردو

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-ur.apkg) · [PDF](../handouts/mt5-copier-ur.pdf)

صرف ڈیمو اکاؤنٹس استعمال کریں۔ کلاؤڈ سروس کی فیس لاگو ہو سکتی ہے۔

<details>
<summary>1. اصل ٹریڈ کون سا اکاؤنٹ بھیجتا ہے؟</summary>

ماسٹر اکاؤنٹ ٹریڈ بھیجتا ہے اور فالوور کو اس کی نقل ملتی ہے۔

[اردو میں دیکھیں · 0:13](https://mrpc.pro/tutorials/console/copier-gui?lang=ur&t=13&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ur_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. کیا فکسڈ لاٹ ماسٹر کے حجم کے ساتھ بدلتا ہے؟</summary>

نہیں۔ ہر نقل کے لیے مقررہ حجم کی درخواست ہوتی ہے۔ بروکر کی حدود بھی لاگو ہوتی ہیں۔

[اردو میں دیکھیں · 1:20](https://mrpc.pro/tutorials/console/copier-gui?lang=ur&t=80&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ur_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. MT5 میں خرابی 10019 کا کیا مطلب ہے؟</summary>

اس ٹریڈ کے لیے رقم ناکافی ہے۔ فالوور کا دستیاب مارجن اور مطلوبہ حجم دیکھیں۔ TRADE_RETCODE_NO_MONEY

[اردو میں دیکھیں · 2:18](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ur&t=138&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ur_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. فالوور کے لیے مانگا گیا حجم اصل ٹریڈ سے کتنے گنا تھا؟  (0.01 → 100)</summary>

100 ÷ 0.01 = 10 000 ×  بروکر نے درخواست مسترد کی۔ فالوور کے اکاؤنٹ میں 100 لاٹ کی پوزیشن نہیں کھلی۔

[اردو میں دیکھیں · 2:53](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ur&t=173&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ur_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. کیا فکسڈ لاٹ بدلنے سے ناکام آرڈر خود بخود دوبارہ بھیجا جاتا ہے؟</summary>

ایسا فرض نہ کریں۔ کھلی پوزیشنیں دیکھیں اور الگ ٹکٹ والے نئے ڈیمو آرڈر سے جانچیں۔

[اردو میں دیکھیں · 6:11](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ur&t=371&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ur_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. کیا دونوں اکاؤنٹس کے ٹکٹ نمبر یکساں ہونے چاہئیں؟</summary>

نہیں۔ منسلک ریکارڈ تلاش کریں اور علامت، سمت اور عمل میں آنے والے حجم کی تصدیق کریں۔

[اردو میں دیکھیں · 6:40](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ur&t=400&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ur_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. کیا ماسٹر کی پوزیشن بند ہونے پر بھی فالوور کی پوزیشن کھلی رہ سکتی ہے؟</summary>

جی ہاں۔ Strict close فعال ہو تو صرف ماسٹر کی پوزیشن بند کرنے سے نقل بند نہیں ہوتی۔

[اردو میں دیکھیں · 3:39](https://mrpc.pro/tutorials/console/copier-gui?lang=ur&t=219&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ur_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. نقل بند ہونے کی تصدیق کیسے کریں؟</summary>

دونوں اکاؤنٹس دیکھیں۔ نتائج تازہ کریں اور بند ٹریڈز کی فہرست میں منسلک ریکارڈ کھولیں۔

[اردو میں دیکھیں · 8:00](https://mrpc.pro/tutorials/console/copier-gui?lang=ur&t=480&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ur_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[دو ڈیمو اکاؤنٹس پر کاپی آزمائیں](../mt5-error-10019.md#ur) · [Jupyter](../mt4-mt5-lots-ur.ipynb)
