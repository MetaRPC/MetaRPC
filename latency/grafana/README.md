# MT4 and MT5 broker latency in Grafana

**What if a broker answers in 1 ms from both Germany and Singapore?** You may be seeing two different gateways. This dashboard sets ambiguous results aside so you can compare network response times across two regions without assuming where the broker executes orders.

![Grafana panels showing server counts by region and the effect of changing the latency threshold](preview.png)

## Import a dashboard

1. Save a raw JSON file from the first column below, or open its source and copy the JSON. Pick a language. Each file includes the same counts from **15 December 2026**.
2. In your own Grafana instance, select an existing [TestData source](https://grafana.com/docs/grafana/latest/datasources/testdata/) during import. If none exists, ask an administrator to configure the bundled TestData source first.
3. Go to **Dashboards → New → Import** and [upload the file or paste the JSON](https://grafana.com/docs/grafana/latest/visualizations/dashboards/build-dashboards/import-dashboards/). Choose TestData and click **Import**. The first two panels with counts should show **3097** and **1353**.

Each data panel contains its own CSV. Changing the Grafana time range leaves the snapshot unchanged. No broker account, API key, trading terminal or third-party data source plugin is required. The optional links open MetaRPC in your browser with fixed language and referral tags. They contain no measurements from your own system.

| Raw JSON | Source | Import | Server lookup |
| --- | --- | --- | --- |
| [English ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/en.json) | [`en.json`](en.json) | Choose TestData on import. The dashboard uses a fixed snapshot. No broker login is needed. | [Check ping](https://mrpc.pro/broker-ping?lang=en&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_en) |
| [Español ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/es.json) | [`es.json`](es.json) | Elige TestData al importar. El panel usa una captura fija y no requiere acceso a la cuenta del bróker. | [Ver ping](https://mrpc.pro/broker-ping?lang=es&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_es) |
| [Português ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/pt.json) | [`pt.json`](pt.json) | Selecione TestData na importação. O painel usa dados fixos e dispensa o login na corretora. | [Ver ping](https://mrpc.pro/broker-ping?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_pt) |
| [Français ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/fr.json) | [`fr.json`](fr.json) | Choisissez TestData lors de l’importation. Le tableau utilise un relevé fixe, sans connexion au compte du courtier. | [Voir le ping](https://mrpc.pro/broker-ping?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_fr) |
| [Русский ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/ru.json) | [`ru.json`](ru.json) | При импорте выберите TestData. Панель использует сохранённые замеры. Вход в аккаунт брокера не нужен. | [Узнать пинг](https://mrpc.pro/broker-ping?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_ru) |
| [中文 ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/zh.json) | [`zh.json`](zh.json) | 导入时请选择 TestData。面板使用固定的测量数据，无需登录经纪商账户。 | [查询延迟](https://mrpc.pro/broker-ping?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_zh) |
| [日本語 ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/ja.json) | [`ja.json`](ja.json) | インポート時に TestData を選択してください。保存済みの測定値を使用するため、取引口座へのログインは不要です。 | [Pingを確認](https://mrpc.pro/broker-ping?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_ja) |
| [한국어 ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/ko.json) | [`ko.json`](ko.json) | 가져올 때 TestData를 선택하세요. 저장된 측정값을 사용하므로 브로커 계정에 로그인할 필요가 없습니다. | [핑 확인](https://mrpc.pro/broker-ping?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_ko) |
| [Tiếng Việt ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/vi.json) | [`vi.json`](vi.json) | Chọn TestData khi nhập. Bảng dùng dữ liệu đã lưu nên không cần đăng nhập tài khoản môi giới. | [Kiểm tra ping](https://mrpc.pro/broker-ping?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_vi) |
| [Bahasa Indonesia ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/id.json) | [`id.json`](id.json) | Pilih TestData saat mengimpor. Dasbor memakai data pengukuran tersimpan tanpa perlu masuk ke akun broker. | [Cek ping](https://mrpc.pro/broker-ping?lang=id&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_id) |
| [ไทย ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/th.json) | [`th.json`](th.json) | เลือก TestData เมื่อนำเข้า แดชบอร์ดใช้ผลการวัดที่บันทึกไว้โดยไม่ต้องเข้าสู่ระบบบัญชีโบรกเกอร์ | [เช็กปิง](https://mrpc.pro/broker-ping?lang=th&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_th) |
| [Türkçe ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/tr.json) | [`tr.json`](tr.json) | İçe aktarırken TestData seçin. Panel kayıtlı ölçümleri kullanır. Aracı kurum hesabınıza giriş yapmanız gerekmez. | [Pingi gör](https://mrpc.pro/broker-ping?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_tr) |
| [العربية ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/ar.json) | [`ar.json`](ar.json) | اختر TestData عند الاستيراد. تستخدم اللوحة قياسات محفوظة ولا تتطلب تسجيل الدخول إلى حساب الوسيط. | [فحص البينغ](https://mrpc.pro/broker-ping?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_ar) |
| [हिन्दी ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/hi.json) | [`hi.json`](hi.json) | इंपोर्ट करते समय TestData चुनें। डैशबोर्ड सहेजे हुए माप दिखाता है। ब्रोकर खाते में लॉग इन करने की ज़रूरत नहीं है। | [पिंग जाँचें](https://mrpc.pro/broker-ping?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_hi) |
| [বাংলা ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/bn.json) | [`bn.json`](bn.json) | ইমপোর্ট করার সময় TestData বেছে নিন। ড্যাশবোর্ডে সংরক্ষিত পরিমাপ দেখানো হয়। ব্রোকার অ্যাকাউন্টে লগইন করতে হয় না। | [পিং দেখুন](https://mrpc.pro/broker-ping?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_bn) |
| [اردو ↗](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/latency/grafana/ur.json) | [`ur.json`](ur.json) | درآمد کرتے وقت TestData منتخب کریں۔ ڈیش بورڈ محفوظ شدہ پیمائش دکھاتا ہے۔ بروکر اکاؤنٹ میں لاگ ان کرنے کی ضرورت نہیں۔ | [پنگ چیک کریں](https://mrpc.pro/broker-ping?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=latency_regions&utm_content=guide_ur) |

## Read the two charts

The [aggregate CSV](../gaps.csv) counts 7,311 server listings that responded from at least one location. One broker can have several listings. This snapshot omits 1,644 listings with no response at either location.

| Classification | MT4 | MT5 | Total |
| --- | ---: | ---: | ---: |
| Lower ping from Germany | 1,114 | 1,983 | 3,097 |
| Lower ping from Singapore | 753 | 600 | 1,353 |
| Possible multiple gateways | 1,660 | 1,145 | 2,805 |
| Reply from only one region | 47 | 9 | 56 |

A sum below 100 ms for the two replies is a heuristic for possible multiple gateways. It cannot establish the broker's location. Network response time excludes the broker's time to execute an order.

The second chart covers the **4,450 comparable listings** in the first two rows. Each bar counts all listings whose absolute difference is at or below its threshold. The bars overlap, so adding them double-counts listings.

**Try it.** Hover over 10 ms and then 50 ms. The MT4 count goes from 20 to 97 and MT5 from 6 to 46. A 40 ms wider margin adds 117 listings. To try your own margin, [open the notebooks in 16 languages](../README.md).

## Check the data

Run `python verify.py` from this directory. The standard-library test recomputes all six data panels for every language from `../gaps.csv` and checks the links. The Classic JSON files were tested with Grafana OSS 13.4.0.
