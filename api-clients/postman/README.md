# MetaRPC · Check six API contracts in Postman

Choose one language. Import the corresponding JSON into Postman, leave authorization blank and run the collection. Open each request description to see the related SDK guide or calculator. The six public GET requests only fetch API definitions. They do not connect to a terminal or place a trade. Hosted connections are separate paid services.

For example, GET `/AccountSummary` on MT4 and MT5 documents both `APIKey` and `id`. Trade Copier lists `ApiKey` on its own as an option for GET `/CopiersByApiKey`. Inspect the Tests results after the run. A passing result means the definitions match the expectations. It says nothing about your account or terminal status.

The same collection runs locally with Newman 6.2.3. Replace en with your selected language.

```sh
newman run metarpc-en.postman_collection.json
```

| Guide | Import file |
|---|---|
| [Check six APIs before connecting](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/en.md) | [EN](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-en.postman_collection.json) |
| [Как проверить шесть API до подключения](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/ru.md) | [RU](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-ru.postman_collection.json) |
| [连接前检查六个 API](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/zh.md) | [ZH](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-zh.postman_collection.json) |
| [接続前に6つのAPIを確認する](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/ja.md) | [JA](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-ja.postman_collection.json) |
| [연결하기 전에 API 6개 확인하기](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/ko.md) | [KO](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-ko.postman_collection.json) |
| [Comprueba seis API antes de conectarte](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/es.md) | [ES](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-es.postman_collection.json) |
| [कनेक्ट करने से पहले छह API जाँचें](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/hi.md) | [HI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-hi.postman_collection.json) |
| [Vérifier six API avant la connexion](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/fr.md) | [FR](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-fr.postman_collection.json) |
| [اختبر ست واجهات برمجية قبل الاتصال](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/ar.md) | [AR](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-ar.postman_collection.json) |
| [Verifique seis APIs antes de se conectar](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/pt.md) | [PT](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-pt.postman_collection.json) |
| [ตรวจสอบ API ทั้งหกก่อนเชื่อมต่อ](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/th.md) | [TH](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-th.postman_collection.json) |
| [Kiểm tra sáu API trước khi kết nối](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/vi.md) | [VI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-vi.postman_collection.json) |
| [Bağlanmadan önce altı API’yi kontrol edin](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/tr.md) | [TR](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-tr.postman_collection.json) |
| [Periksa enam API sebelum terhubung](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/id.md) | [ID](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-id.postman_collection.json) |
| [সংযোগের আগে ছয়টি API যাচাই করুন](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/bn.md) | [BN](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-bn.postman_collection.json) |
| [کنکشن سے پہلے چھ API کی جانچ کریں](https://github.com/MetaRPC/MetaRPC/blob/main/api-clients/guides/ur.md) | [UR](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-ur.postman_collection.json) |
