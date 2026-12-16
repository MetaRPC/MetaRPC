# نسخ الصفقات في MT5 · العربية

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-ar.apkg) · [PDF](../handouts/mt5-copier-ar.pdf)

استخدم حسابات تجريبية فقط. قد تُطبّق رسوم على الخدمات السحابية.

<details>
<summary>1. أي حساب يرسل الصفقة الأصلية؟</summary>

يرسلها الحساب الرئيسي ويتلقى الحساب التابع النسخة.

[شاهد بالعربية · 0:14](https://mrpc.pro/tutorials/console/copier-gui?lang=ar&t=14&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ar_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. هل يتغير اللوت الثابت مع حجم صفقة الحساب الرئيسي؟</summary>

لا. يُطلب الحجم المحدد لكل نسخة وتظل حدود الوسيط سارية.

[شاهد بالعربية · 1:23](https://mrpc.pro/tutorials/console/copier-gui?lang=ar&t=83&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ar_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. ماذا يعني الخطأ 10019 في MT5؟</summary>

الأموال غير كافية للصفقة. راجع الهامش المتاح في الحساب التابع والحجم المطلوب. TRADE_RETCODE_NO_MONEY

[شاهد بالعربية · 2:11](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ar&t=131&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ar_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. كم مرة بلغ الحجم المطلوب للتابع مقارنة بحجم الصفقة الأصلية؟  (0.01 → 100)</summary>

100 ÷ 0.01 = 10 000 ×  رفض الوسيط الطلب. لم يُفتح مركز بحجم 100 لوت في الحساب التابع.

[شاهد بالعربية · 2:37](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ar&t=157&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ar_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. هل يعاد الطلب المرفوض تلقائيًا عند حفظ لوت ثابت جديد؟</summary>

لا تفترض ذلك. افحص المراكز المفتوحة واختبر أمرًا تجريبيًا جديدًا برقم مختلف.

[شاهد بالعربية · 5:37](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ar&t=337&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ar_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. هل يجب تطابق رقمي التذكرة في الحسابين؟</summary>

لا. ابحث عن السجلين المرتبطين وتحقق من الرمز والاتجاه والحجم المنفذ.

[شاهد بالعربية · 6:03](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ar&t=363&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ar_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. هل يمكن أن يبقى مركز التابع مفتوحًا بعد إغلاق المركز الرئيسي؟</summary>

نعم. عند تفعيل Strict close لا يكفي إغلاق المركز الرئيسي وحده لإغلاق النسخة.

[شاهد بالعربية · 3:35](https://mrpc.pro/tutorials/console/copier-gui?lang=ar&t=215&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ar_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. كيف تتحقق من إغلاق النسخة؟</summary>

راجع الحسابين وحدّث النتائج وافتح تفاصيل الصفقة المرتبطة في قائمة الصفقات المغلقة.

[شاهد بالعربية · 8:13](https://mrpc.pro/tutorials/console/copier-gui?lang=ar&t=493&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ar_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[اختبر النسخ بين حسابين تجريبيين](../mt5-error-10019.md#ar) · [Jupyter](../mt4-mt5-lots-ar.ipynb)
