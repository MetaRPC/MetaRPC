# Diagnose an MT4 or MT5 trade copier in n8n

A copier shows `loaded: true`, yet it skips new trades. What else should you check? Import a manual workflow with five synthetic examples and inspect the two independent flags in the [MetaRPC copier API](https://mrpc.pro/openapi/copy.json).

## Try it in a new workflow

1. Save a JSON file below. Import it from file into a **new, empty** n8n workflow. Review the manual trigger and two Code nodes. The sticky note includes an optional link to our troubleshooting tutorial.
2. Execute once and open the final node's JSON output. Compare the first and third rows.
3. In the first Code node, change the first row's `paused: true` to `paused: false`. Execute again. Both rows should now report `LOADED_UNPAUSED`. Try the string `"false"` instead. It should produce `UNKNOWN`.

| Row | Output | Interpretation |
| --- | --- | --- |
| 1 | `PAUSED` | The copier has loaded. New copies are paused. |
| 2 | `NOT_LOADED` | The copier has not started in the cluster. |
| 3 | `LOADED_UNPAUSED` | Both flags permit further investigation. Check logs to confirm what happened to any individual order. |
| 4 | `UNKNOWN` | The loaded flag is missing. Check the response shape. |
| 5 | `NOT_LOADED`, `LOAD_ERROR` | A load error is present. Inspect the reason privately. The output omits the error text. |

The examples use three fields from `CopyService`. They cannot read an account, change the copier or submit orders. Use synthetic values only. Keep real API responses, passwords and API keys out of workflow inputs, execution logs and shared exports. This workflow has no network nodes, credentials, schedule or third-party packages.

## Choose a language

The node names and exercise instructions are localized. The input field names and output signals stay the same so dashboards can compare results across languages.

| Download workflow | Exercise | Video guide |
| --- | --- | --- |
| [English](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-en.json) | Why is the MT5 trade copier idle? | [Troubleshooting](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=en&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_en) |
| [Español](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-es.json) | ¿Por qué no copia operaciones MT5? | [Diagnóstico](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=es&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_es) |
| [Português](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-pt.json) | Por que o copiador do MT5 não copia operações? | [Diagnóstico](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_pt) |
| [Français](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-fr.json) | Pourquoi le copieur MT5 ne copie-t-il aucune opération ? | [Diagnostic](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_fr) |
| [Русский](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-ru.json) | Почему не копируются сделки в MT5? | [Диагностика](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_ru) |
| [中文](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-zh.json) | 为什么 MT5 没有复制交易？ | [故障排查](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_zh) |
| [日本語](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-ja.json) | MT5 で取引がコピーされないのはなぜ？ | [トラブルシューティング](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_ja) |
| [한국어](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-ko.json) | MT5에서 거래가 복사되지 않는 이유는 무엇인가요? | [문제 해결](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_ko) |
| [Tiếng Việt](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-vi.json) | Vì sao MT5 không sao chép giao dịch? | [Khắc phục sự cố](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_vi) |
| [Bahasa Indonesia](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-id.json) | Mengapa transaksi MT5 tidak tersalin? | [Pemecahan masalah](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=id&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_id) |
| [ไทย](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-th.json) | ทำไม MT5 จึงไม่คัดลอกคำสั่งซื้อขาย | [แก้ไขปัญหา](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=th&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_th) |
| [Türkçe](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-tr.json) | MT5 neden işlemleri kopyalamıyor? | [Sorun giderme](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_tr) |
| [العربية](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-ar.json) | لماذا لا تُنسخ الصفقات في MT5؟ | [استكشاف الأخطاء](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_ar) |
| [हिन्दी](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-hi.json) | MT5 में ट्रेड कॉपी क्यों नहीं हो रहे हैं? | [समस्या का समाधान](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_hi) |
| [বাংলা](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-bn.json) | MT5-এ ট্রেড কপি হচ্ছে না কেন? | [সমস্যার সমাধান](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_bn) |
| [اردو](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/n8n/flows/copier-ur.json) | MT5 میں ٹریڈز کاپی کیوں نہیں ہو رہیں؟ | [مسئلے کا حل](https://mrpc.pro/tutorials/console/copier-troubleshooting?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=copier_flags&utm_content=guide_ur) |

[Compare the dashboard example for Node-RED](../node-red) · [Test copier lot sizes](../copier-lab)
