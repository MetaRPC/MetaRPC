# MT5 ট্রেড কপিয়ার · বাংলা

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-bn.apkg) · [PDF](../handouts/mt5-copier-bn.pdf)

শুধু ডেমো অ্যাকাউন্ট ব্যবহার করুন। ক্লাউড পরিষেবার জন্য চার্জ লাগতে পারে।

<details>
<summary>1. কোন অ্যাকাউন্ট মূল ট্রেড পাঠায়?</summary>

মাস্টার অ্যাকাউন্ট ট্রেড পাঠায় এবং ফলোয়ার তার কপি পায়।

[বাংলায় দেখুন · 0:16](https://mrpc.pro/tutorials/console/copier-gui?lang=bn&t=16&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=bn_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. মাস্টারের পরিমাণ বদলালে কি নির্দিষ্ট লট বদলায়?</summary>

না। প্রতিটি কপির জন্য নির্ধারিত পরিমাণ চাওয়া হয়। ব্রোকারের সীমা প্রযোজ্য থাকে।

[বাংলায় দেখুন · 1:30](https://mrpc.pro/tutorials/console/copier-gui?lang=bn&t=90&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=bn_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. MT5 ত্রুটি 10019 কী বোঝায়?</summary>

ট্রেডের জন্য যথেষ্ট অর্থ নেই। ফলোয়ারের ফ্রি মার্জিন ও অনুরোধ করা পরিমাণ দেখুন। TRADE_RETCODE_NO_MONEY

[বাংলায় দেখুন · 2:31](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=bn&t=151&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=bn_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. ফলোয়ারের জন্য চাওয়া পরিমাণ মূল ট্রেডের কত গুণ ছিল?  (0.01 → 100)</summary>

100 ÷ 0.01 = 10 000 ×  ব্রোকার অনুরোধ প্রত্যাখ্যান করেছে। ফলোয়ারের অ্যাকাউন্টে 100 লটের পজিশন খোলেনি।

[বাংলায় দেখুন · 3:05](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=bn&t=185&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=bn_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. নির্দিষ্ট লট বদলালে কি ব্যর্থ অর্ডার নিজে থেকেই আবার যায়?</summary>

এমনটা ধরে নেবেন না। খোলা পজিশন দেখে আলাদা টিকিটের নতুন ডেমো অর্ডার দিয়ে পরীক্ষা করুন।

[বাংলায় দেখুন · 6:41](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=bn&t=401&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=bn_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. দুই অ্যাকাউন্টের টিকিট নম্বর কি একই হতে হবে?</summary>

না। সংযুক্ত রেকর্ড খুঁজে সিম্বল, দিক ও বাস্তবে সম্পন্ন পরিমাণ মিলিয়ে দেখুন।

[বাংলায় দেখুন · 7:15](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=bn&t=435&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=bn_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. মাস্টারের পজিশন বন্ধ হলেও কি ফলোয়ারের পজিশন খোলা থাকতে পারে?</summary>

হ্যাঁ। Strict close চালু থাকলে শুধু মাস্টারের পজিশন বন্ধ করলে কপি বন্ধ হয় না।

[বাংলায় দেখুন · 4:03](https://mrpc.pro/tutorials/console/copier-gui?lang=bn&t=243&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=bn_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. কপি বন্ধ হয়েছে কীভাবে নিশ্চিত করবেন?</summary>

দুই অ্যাকাউন্ট দেখুন। ফলাফল রিফ্রেশ করে বন্ধ ট্রেডের তালিকায় সংযুক্ত রেকর্ড খুলুন।

[বাংলায় দেখুন · 8:46](https://mrpc.pro/tutorials/console/copier-gui?lang=bn&t=526&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=bn_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[দুটি ডেমো অ্যাকাউন্টে কপি পরীক্ষা করুন](../mt5-error-10019.md#bn) · [Jupyter](../mt4-mt5-lots-bn.ipynb)
