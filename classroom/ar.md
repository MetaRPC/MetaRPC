# MetaRPC · العربية

[🌐 16](README.md) · [Moodle XML](metatrader-ar.xml) · [OpenAPI](../api-clients/guides/ar.md) · [MT5 · 10019](../copier-lab/review/ar.md)

YouTube · [تضمين الفيديو](videos/ar.md) · HTML

MT5 · [هل اكتمل الطلب؟](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/classroom/mt5/mt5-ar.pdf) (PDF)

## 1. MT4 / MT5 · GET /AccountSummary

ما ترويسات HTTP المطلوبة معًا لهذه العملية؟

- `APIKey`
- `id`
- `APIKey + id`

<details>
<summary>✓ 1</summary>

**`APIKey + id`**

security → {ApiKey, TerminalId} → APIKey + id

[اختر لغة البرمجة وواجهة API](https://mrpc.pro/api?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ar_q1_0#sdks-mt4)

</details>

## 2. Trade Copier · GET /CopiersByApiKey

أي ترويسة HTTP يمكن استخدامها بمفردها لهذه العملية وفقًا للتوثيق؟

- `Authorization: Bearer …`
- `ApiKey`
- `id`

<details>
<summary>✓ 2</summary>

**`ApiKey`**

security → {ApiKey} → in: header → ApiKey

[Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ar_q2_0#copier)

</details>

## 3. cTrader / TradeLocker · GET /AccountSummary

أي مخطط أمان في OpenAPI يصف ترويسة id؟

- `ConnectionId`
- `TerminalId`
- `ApiKey`

<details>
<summary>✓ 3</summary>

**`ConnectionId`**

security → {ApiKey, ConnectionId} → ConnectionId → in: header → id

[حاسبة تكلفة الطرفيات المستضافة](https://mrpc.pro/tools/terminal-cost?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ar_q3_0)

</details>

## 4. Cloud EA · platform = MT5

ما الطريقة التي تعرض قائمة حسابات EA؟

- `GET /Account/Balance`
- `GET /Ea/Experts`
- `GET /Ea/Accounts`

<details>
<summary>✓ 4</summary>

**`GET /Ea/Accounts`**

GET /Ea/Accounts → platform → accounts

[Cloud EA](https://mrpc.pro/start/ea?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ar_q4_0)

</details>

## 5. MT5

ماذا يعني الخطأ 10019 في MT5؟

- `TRADE_RETCODE_INVALID_STOPS`
- `TRADE_RETCODE_NO_MONEY`
- `TRADE_RETCODE_MARKET_CLOSED`

<details>
<summary>✓ 5</summary>

**`TRADE_RETCODE_NO_MONEY`**

الأموال غير كافية للصفقة. راجع الهامش المتاح في الحساب التابع والحجم المطلوب. TRADE_RETCODE_NO_MONEY

[شاهد بالعربية · 2:11](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ar&t=131&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ar_q5_0)

</details>

## 6. MT5

كم مرة بلغ الحجم المطلوب للتابع مقارنة بحجم الصفقة الأصلية؟  (0.01 → 100)

- `10 000 ×`
- `100 ×`
- `1 000 ×`

<details>
<summary>✓ 6</summary>

**`10 000 ×`**

100 ÷ 0.01 = 10 000 ×  رفض الوسيط الطلب. لم يُفتح مركز بحجم 100 لوت في الحساب التابع.

[شاهد بالعربية · 2:37](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ar&t=157&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ar_q6_0) · [حاسبة حجم اللوت لناسخ الصفقات](https://mrpc.pro/tools/copier-sizing?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=developer_quiz&utm_content=ar_q6_1)

</details>
