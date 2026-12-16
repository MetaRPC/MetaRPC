# MT5 trade copier error 10019

A 0.01-lot master trade led to a **100-lot request** on the follower in this deliberately oversized demo. That is a 10,000-fold difference in requested lots. The follower's broker rejected it with `TRADE_RETCODE_NO_MONEY`. No follower position opened for that ticket.

[English](#en) · [Español](#es) · [Português](#pt) · [Français](#fr) · [Русский](#ru) · [中文](#zh) · [日本語](#ja) · [한국어](#ko) · [العربية](#ar) · [हिन्दी](#hi) · [Bahasa Indonesia](#id) · [Türkçe](#tr) · [Tiếng Việt](#vi) · [ไทย](#th) · [বাংলা](#bn) · [اردو](#ur)

[Test yourself on the rejection and the copied close](review/README.md). Open the questions in your language or import the offline Anki deck. Each answer has the relevant recording time.

## Read the evidence in order

| Check | What the recording shows | What to verify in your integration |
| --- | --- | --- |
| [Sizing rule · 01:11](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=71s) | Fixed lot sets a follower volume. | Compare the configured rule and requested volume with the follower symbol’s minimum, maximum and step. |
| [Failed opening · 01:15](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=75s) | The master filled. The follower had no fill price. | Match the account pair and master ticket, then read the opening error and check the follower’s available margin. |
| [New demo trade · 05:11](https://www.youtube.com/watch?v=dPXta9z0Hg4&t=311s) | A new request filled at 0.01 lots. | Record the new follower ticket, actual volume and execution price. A settings change alone does not establish a fill. |
| [Close · 07:37](https://www.youtube.com/watch?v=T_8lR2hNJ24&t=457s) | The closed row links both tickets. | Confirm each account’s close independently. Ticket numbers and execution prices can differ. |

If a result is missing, check both accounts and the copier history before retrying. An unknown result could still correspond to an open position. A modification or closing error needs its own investigation.

The two videos show the control panel. The notebook previews use sample values and check lot sizing only. Watching and reading are free. Running hosted terminals and copiers incurs service charges even with demo accounts. The volumes shown here describe one test.

<a id="en"></a>

## English · Why did MT5 reject the copy?

Compare the requested follower volume with the master trade. In this demo, a 0.01-lot order triggered a request for 100 lots. The follower had insufficient margin. Check the linked tickets and closing records after a fresh demo test.

[Copier setup](https://mrpc.pro/tutorials/console/copier-gui?lang=en&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_en_setup) · [Why did MT5 reject the copy?](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=en&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_en_errors) · [Read the sizing example](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-en.ipynb) · [PDF](handouts/mt5-copier-en.pdf)

<a id="es"></a>

## Español · ¿Por qué rechazó MT5 la copia?

Compara el volumen solicitado en la cuenta seguidora con el de la cuenta maestra. En la prueba, una operación de 0,01 lotes generó una solicitud de 100 lotes. La cuenta seguidora no tenía margen suficiente. En una nueva prueba demo, comprueba los tickets vinculados y los registros de cierre.

[Configurar el copiador](https://mrpc.pro/tutorials/console/copier-gui?lang=es&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_es_setup) · [¿Por qué rechazó MT5 la copia?](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=es&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_es_errors) · [Ver el ejemplo de cálculo](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-es.ipynb) · [PDF](handouts/mt5-copier-es.pdf)

<a id="pt"></a>

## Português · Por que o MT5 recusou a cópia?

Compare o volume solicitado na conta seguidora com o da conta principal. Na demonstração, uma operação de 0,01 lote gerou uma solicitação de 100 lotes. Faltou margem na conta seguidora. Em um novo teste na conta demo, confira os tickets vinculados e os registros de fechamento.

[Configurar o copiador](https://mrpc.pro/tutorials/console/copier-gui?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_pt_setup) · [Por que o MT5 recusou a cópia?](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_pt_errors) · [Ver o cálculo do volume](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-pt.ipynb) · [PDF](handouts/mt5-copier-pt.pdf)

<a id="fr"></a>

## Français · Pourquoi MT5 a-t-il refusé la copie ?

Comparez le volume demandé sur le compte suiveur à celui du compte maître. Dans la démo, une opération de 0,01 lot a entraîné une demande de 100 lots. La marge du compte suiveur était insuffisante. Lors du nouvel essai en démo, vérifiez les tickets associés et les clôtures.

[Configurer la copie](https://mrpc.pro/tutorials/console/copier-gui?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_fr_setup) · [Pourquoi MT5 a-t-il refusé la copie ?](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_fr_errors) · [Voir le calcul du volume](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-fr.ipynb) · [PDF](handouts/mt5-copier-fr.pdf)

<a id="ru"></a>

## Русский · Почему MT5 отклонил заявку?

Сравните объём сделки на основном счёте с запросом на счёте подписчика. В примере сделка на 0,01 лота вызвала запрос на 100 лотов. На счёте подписчика не хватило свободной маржи. При повторном тесте на демосчетах проверьте связь тикетов и записи о закрытии обеих позиций.

[Настройка копировщика](https://mrpc.pro/tutorials/console/copier-gui?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_ru_setup) · [Почему MT5 отклонил заявку?](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_ru_errors) · [Посмотреть расчёт объёма](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ru.ipynb) · [PDF](handouts/mt5-copier-ru.pdf)

<a id="zh"></a>

## 中文 · 为什么 MT5 拒绝了跟单请求？

请对比主账户的成交量和跟单账户的请求量。演示中，主账户成交 0.01 手，跟单账户却请求了 100 手，导致可用保证金不足。在模拟账户上重新测试后，请核对两笔交易的关联订单号和平仓记录。

[设置跟单](https://mrpc.pro/tutorials/console/copier-gui?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_zh_setup) · [为什么 MT5 拒绝了跟单请求？](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_zh_errors) · [查看手数计算示例](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-zh.ipynb) · [PDF](handouts/mt5-copier-zh.pdf)

<a id="ja"></a>

## 日本語 · MT5 がコピー注文を拒否した理由は？

マスター口座の約定数量とフォロワー口座の注文数量を比べます。このデモでは、0.01 ロットの取引に対して 100 ロットの注文が送信され、フォロワー口座の余剰証拠金が不足しました。デモ口座で再テストしたら、両口座のチケットの対応と決済履歴を確認してください。

[コピーの設定](https://mrpc.pro/tutorials/console/copier-gui?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_ja_setup) · [MT5 がコピー注文を拒否した理由は？](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_ja_errors) · [ロット数の計算例を見る](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ja.ipynb) · [PDF](handouts/mt5-copier-ja.pdf)

<a id="ko"></a>

## 한국어 · MT5가 복사 주문을 거절한 이유는 무엇인가요?

마스터 계좌의 체결 수량과 팔로워 계좌의 주문 수량을 비교하세요. 이 데모에서는 0.01랏 거래에 대해 100랏을 요청해 팔로워 계좌의 증거금이 부족했습니다. 데모 계좌에서 다시 테스트한 후 연결된 티켓과 청산 기록을 확인하세요.

[복사 설정](https://mrpc.pro/tutorials/console/copier-gui?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_ko_setup) · [MT5가 복사 주문을 거절한 이유는 무엇인가요?](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_ko_errors) · [거래 수량 계산 예시 보기](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ko.ipynb) · [PDF](handouts/mt5-copier-ko.pdf)

<a id="ar"></a>

## العربية · لماذا رفضت منصة MT5 أمر النسخ؟

قارن حجم الصفقة في الحساب الرئيسي بالحجم المطلوب في حساب المتابع. في المثال التجريبي، أدت صفقة بحجم 0.01 لوت إلى طلب 100 لوت، فلم يكفِ الهامش المتاح في حساب المتابع. عند تكرار الاختبار على حسابين تجريبيين، تحقق من أرقام التذاكر المرتبطة وسجلات الإغلاق.

[إعداد النسخ](https://mrpc.pro/tutorials/console/copier-gui?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_ar_setup) · [لماذا رفضت منصة MT5 أمر النسخ؟](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_ar_errors) · [عرض مثال لحساب الحجم](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ar.ipynb) · [PDF](handouts/mt5-copier-ar.pdf)

<a id="hi"></a>

## हिन्दी · MT5 ने कॉपी ऑर्डर क्यों अस्वीकार किया?

मास्टर खाते के ट्रेड की मात्रा की तुलना फ़ॉलोअर खाते में माँगी गई मात्रा से करें। इस डेमो में 0.01 लॉट के ट्रेड पर 100 लॉट का अनुरोध गया। फ़ॉलोअर खाते में पर्याप्त मार्जिन नहीं था। डेमो खातों में दोबारा जाँच करते समय दोनों टिकटों का मिलान करें और पोज़िशन बंद होने के रिकॉर्ड देखें।

[कॉपी सेटअप](https://mrpc.pro/tutorials/console/copier-gui?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_hi_setup) · [MT5 ने कॉपी ऑर्डर क्यों अस्वीकार किया?](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_hi_errors) · [लॉट की गणना का उदाहरण देखें](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-hi.ipynb) · [PDF](handouts/mt5-copier-hi.pdf)

<a id="id"></a>

## Bahasa Indonesia · Mengapa MT5 menolak order salinan?

Bandingkan volume transaksi akun utama dengan volume yang diminta di akun pengikut. Dalam demo ini, transaksi 0,01 lot memicu permintaan 100 lot. Margin akun pengikut tidak mencukupi. Saat menguji ulang di akun demo, cocokkan kedua tiket dan periksa catatan penutupan posisi.

[Pengaturan penyalinan](https://mrpc.pro/tutorials/console/copier-gui?lang=id&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_id_setup) · [Mengapa MT5 menolak order salinan?](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=id&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_id_errors) · [Lihat contoh perhitungan lot](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-id.ipynb) · [PDF](handouts/mt5-copier-id.pdf)

<a id="tr"></a>

## Türkçe · MT5 kopyalama emrini neden reddetti?

Ana hesaptaki işlem hacmini takipçi hesapta istenen hacimle karşılaştırın. Bu demoda 0,01 lotluk işlem için 100 lot talep edildi. Takipçi hesabın serbest teminatı yetersiz kaldı. Demo hesaplarda yeniden test ederken eşleşen bilet numaralarını ve kapanış kayıtlarını kontrol edin.

[Kopyalama ayarları](https://mrpc.pro/tutorials/console/copier-gui?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_tr_setup) · [MT5 kopyalama emrini neden reddetti?](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_tr_errors) · [Lot hesaplama örneğini inceleyin](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-tr.ipynb) · [PDF](handouts/mt5-copier-tr.pdf)

<a id="vi"></a>

## Tiếng Việt · Vì sao MT5 từ chối lệnh sao chép?

So sánh khối lượng giao dịch trên tài khoản chính với khối lượng yêu cầu trên tài khoản sao chép. Trong ví dụ này, giao dịch 0,01 lot tạo yêu cầu 100 lot. Tài khoản sao chép không đủ ký quỹ. Khi thử lại trên tài khoản demo, hãy đối chiếu mã lệnh liên kết và lịch sử đóng vị thế.

[Thiết lập sao chép](https://mrpc.pro/tutorials/console/copier-gui?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_vi_setup) · [Vì sao MT5 từ chối lệnh sao chép?](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_vi_errors) · [Xem ví dụ tính khối lượng](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-vi.ipynb) · [PDF](handouts/mt5-copier-vi.pdf)

<a id="th"></a>

## ไทย · ทำไม MT5 จึงปฏิเสธคำสั่งคัดลอก

เปรียบเทียบขนาดการซื้อขายในบัญชีหลักกับขนาดที่ขอในบัญชีผู้ติดตาม ในตัวอย่างนี้ การซื้อขาย 0.01 ล็อตทำให้เกิดคำขอ 100 ล็อต บัญชีผู้ติดตามจึงมีมาร์จิ้นไม่เพียงพอ เมื่อทดสอบอีกครั้งในบัญชีทดลอง ให้ตรวจสอบหมายเลขตั๋วที่เชื่อมโยงกันและประวัติการปิดสถานะ

[ตั้งค่าการคัดลอก](https://mrpc.pro/tutorials/console/copier-gui?lang=th&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_th_setup) · [ทำไม MT5 จึงปฏิเสธคำสั่งคัดลอก](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=th&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_th_errors) · [ดูตัวอย่างการคำนวณขนาดล็อต](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-th.ipynb) · [PDF](handouts/mt5-copier-th.pdf)

<a id="bn"></a>

## বাংলা · MT5 কেন কপি অর্ডার প্রত্যাখ্যান করল?

মূল অ্যাকাউন্টের ট্রেডের পরিমাণের সঙ্গে ফলোয়ার অ্যাকাউন্টে অনুরোধ করা পরিমাণ মিলিয়ে দেখুন। এই ডেমোতে 0.01 লটের ট্রেডের জন্য 100 লটের অনুরোধ গিয়েছিল। ফলোয়ার অ্যাকাউন্টে পর্যাপ্ত মার্জিন ছিল না। ডেমো অ্যাকাউন্টে আবার পরীক্ষা করে সংশ্লিষ্ট টিকিট ও পজিশন বন্ধের রেকর্ড মিলিয়ে দেখুন।

[কপি সেটআপ](https://mrpc.pro/tutorials/console/copier-gui?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_bn_setup) · [MT5 কেন কপি অর্ডার প্রত্যাখ্যান করল?](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_bn_errors) · [লট হিসাবের উদাহরণ দেখুন](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-bn.ipynb) · [PDF](handouts/mt5-copier-bn.pdf)

<a id="ur"></a>

## اردو · MT5 نے کاپی آرڈر کیوں مسترد کیا؟

مرکزی اکاؤنٹ میں ٹریڈ کے حجم کا موازنہ فالوور اکاؤنٹ میں مطلوبہ حجم سے کریں۔ اس ڈیمو میں 0.01 لاٹ کی ٹریڈ پر 100 لاٹ کی درخواست گئی۔ فالوور اکاؤنٹ میں مارجن ناکافی تھا۔ ڈیمو اکاؤنٹس پر دوبارہ جانچ کے بعد دونوں ٹکٹوں کا تعلق اور پوزیشن بند ہونے کا ریکارڈ دیکھیں۔

[کاپی کی ترتیبات](https://mrpc.pro/tutorials/console/copier-gui?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_ur_setup) · [MT5 نے کاپی آرڈر کیوں مسترد کیا؟](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=copier_lessons_dec16&utm_content=copier_lab_ur_errors) · [لاٹ کے حساب کی مثال دیکھیں](https://nbviewer.org/github/MetaRPC/MetaRPC/blob/main/copier-lab/mt4-mt5-lots-ur.ipynb) · [PDF](handouts/mt5-copier-ur.pdf)
