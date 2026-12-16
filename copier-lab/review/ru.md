# Копировщик сделок MT5 · Русский

[🌐 16](README.md) · [Anki · .apkg](https://github.com/MetaRPC/MetaRPC/raw/refs/heads/main/copier-lab/review/mt5-copier-ru.apkg) · [PDF](../handouts/mt5-copier-ru.pdf)

Только для демосчетов. Облачные услуги могут быть платными.

<details>
<summary>1. С какого счёта поступает исходная сделка?</summary>

С ведущего. На ведомом счёте открывается копия.

[Смотреть на русском · 0:12](https://mrpc.pro/tutorials/console/copier-gui?lang=ru&t=12&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ru_accounts) · [YouTube · EN + CC · 0:09](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=9s)

</details>

<details>
<summary>2. Зависит ли фиксированный лот от объёма ведущей сделки?</summary>

Нет. Для каждой копии запрашивается заданный объём. Ограничения брокера сохраняются.

[Смотреть на русском · 1:36](https://mrpc.pro/tutorials/console/copier-gui?lang=ru&t=96&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ru_fixed) · [YouTube · EN + CC · 1:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s)

</details>

<details>
<summary>3. Что означает ошибка MT5 10019?</summary>

Недостаточно средств для сделки. Проверьте свободную маржу на ведомом счёте и запрошенный объём. TRADE_RETCODE_NO_MONEY

[Смотреть на русском · 1:57](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ru&t=117&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ru_margin) · [YouTube · EN + CC · 1:36](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=96s)

</details>

<details>
<summary>4. Во сколько раз запрошенный объём на ведомом счёте превысил исходный?  (0,01 → 100)</summary>

100 ÷ 0,01 = 10 000 ×  Брокер отклонил запрос. Позиция на 100 лотов не открылась.

[Смотреть на русском · 2:23](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ru&t=143&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ru_ratio) · [YouTube · EN + CC · 1:57](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=117s)

</details>

<details>
<summary>5. Повторится ли отклонённая заявка после изменения фиксированного лота?</summary>

Не рассчитывайте на повтор. Проверьте открытые позиции и используйте новую заявку на демосчёте с другим тикетом.

[Смотреть на русском · 5:30](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ru&t=330&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ru_retry) · [YouTube · EN + CC · 4:33](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=273s)

</details>

<details>
<summary>6. Должны ли совпадать тикеты на двух счетах?</summary>

Нет. Найдите связанные записи и сверьте символ, направление и фактический объём.

[Смотреть на русском · 5:55](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ru&t=355&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ru_tickets) · [YouTube · EN + CC · 4:52](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=292s)

</details>

<details>
<summary>7. Может ли копия остаться открытой после закрытия ведущей позиции?</summary>

Да. При включённом Strict close закрытие ведущей позиции само по себе не закрывает копию.

[Смотреть на русском · 4:16](https://mrpc.pro/tutorials/console/copier-gui?lang=ru&t=256&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ru_strict) · [YouTube · EN + CC · 3:18](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=198s)

</details>

<details>
<summary>8. Как проверить закрытие копии?</summary>

Проверьте оба счёта. Обновите результаты и разверните связанную запись в списке закрытых сделок.

[Смотреть на русском · 9:23](https://mrpc.pro/tutorials/console/copier-gui?lang=ru&t=563&utm_source=github&utm_medium=referral&utm_campaign=copier_review&utm_content=ru_closed) · [YouTube · EN + CC · 7:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s)

</details>

---

[Проверьте копирование на двух демосчетах](../mt5-error-10019.md#ru) · [Jupyter](../mt4-mt5-lots-ru.ipynb)
