# Bağlanmadan önce altı API’yi kontrol edin

[MetaRPC](../README.md) · [Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.postman_collection.json) · [Bruno](../bruno) · [.http](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/metarpc.http)

Her GET isteği herkese açık bir OpenAPI belgesi indirir. Anahtar veya aracı kurum giriş bilgileri gerekmez. Bu testler ücretli bağlantı açmaz ve emir göndermez.

1. JSON dosyasını Postman’a aktarın, Bruno’da `bruno` klasörünü veya IDE’nizde .http dosyasını açın. Altı isteği de gönderin.
2. Tablodaki yolu `paths` nesnesinde bulun ve `get` işlemini kontrol edin. HTTP 200 yalnızca belgeye erişildiğini doğrular. Maliyeti hesaplarken cTrader / TradeLocker seçeneğini belirleyin ve yalnızca API kullanıyorsanız kopyalayıcı sayısını sıfır yapın.

### Postman · Newman · Bu istek hangi başlıkları kullanıyor?

[Altı API tanımını kontrol et · Postman](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/api-clients/postman/metarpc-tr.postman_collection.json) · [Newman 6.2.3](../postman/README.md) · 34 ✓

```sh
newman run metarpc-tr.postman_collection.json
```

### Hoppscotch · Bu istek hangi başlıkları kullanıyor?

JSON dosyasını kaydedip aşağıdaki komutu çalıştırın. 34 kontrol, herkese açık altı API tanımını okur. MT4 ve MT5 için `GET /AccountSummary` işleminde `APIKey` ve `id` birlikte kullanılır. Trade Copier için `GET /CopiersByApiKey` işleminde yalnızca `ApiKey` başlığı da kullanılabilir. Bu testte kimlik bilgilerini boş bırakın.

[metarpc-headers-tr.json](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bd20544500b731add48cc67d04d10d3d44a5d02b/api-clients/hoppscotch/metarpc-headers-tr.json) · [Node.js 22+](https://nodejs.org/) · [Hoppscotch CLI](https://docs.hoppscotch.io/documentation/clients/cli/overview)

```sh
npx --yes --package=@hoppscotch/cli@0.31.4 hopp test metarpc-headers-tr.json
```

### Insomnia · [YAML](https://github.com/MetaRPC/MetaRPC/raw/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/tr.yaml) · [OpenAPI](https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/tr.json)

YAML koleksiyonunu indirip Insomnia’ya aktarın. Public ortamını seçip altı isteği de çalıştırın. 22 test herkese açık API tanımlarını denetler. OpenAPI bağlantısı istekleri testler olmadan içe aktarır.

**Insomnia’da aç**

[MT5](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt5.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/tr.json) · [MT4](https://app.insomnia.rest/run?endpoint=GET,/openapi/mt4.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/tr.json) · [Trade Copier](https://app.insomnia.rest/run?endpoint=GET,/openapi/copy.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/tr.json) · [cTrader](https://app.insomnia.rest/run?endpoint=GET,/openapi/ct.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/tr.json) · [TradeLocker](https://app.insomnia.rest/run?endpoint=GET,/openapi/tl.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/tr.json) · [Cloud EA](https://app.insomnia.rest/run?endpoint=GET,/openapi/ea.json&specUrl=https://raw.githubusercontent.com/MetaRPC/MetaRPC/bb9b215a497d002ed1785da68b1b32af5f01accf/api-clients/insomnia/tr.json)

### [C# · Compare.cs](../Compare.cs) · .NET 10 SDK

Son fiyatı nereden alabilirsiniz? MT4 için `GET /Quote`, MT5 için `GET /SymbolInfoTick` yolunu arayın. İki API de anlık fiyat akışı için `GET /OnSymbolTick` sunar. Örnek yalnızca API tanımlarını okur.

```sh
dotnet run --file Compare.cs -- "*" tr
```

| OpenAPI | HTTP | MetaRPC |
|---|---|---|
| [MT4](https://mrpc.pro/openapi/mt4.json) | `GET /AccountSummary` | [Dilinizi ve API’nizi seçin](https://mrpc.pro/api?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt4_tr#sdks-mt4) |
| [MT5](https://mrpc.pro/openapi/mt5.json) | `GET /AccountSummary` | [Dilinizi ve API’nizi seçin](https://mrpc.pro/api?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=mt5_tr#sdks-mt5) |
| [Trade Copier](https://mrpc.pro/openapi/copy.json) | `GET /GetCopier` | [İşlem kopyalayıcı lot hesaplayıcısı](https://mrpc.pro/tools/copier-sizing?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=copy_tr) |
| [cTrader](https://mrpc.pro/openapi/ct.json) | `GET /AccountSummary` | [Barındırılan terminal maliyet hesaplayıcısı](https://mrpc.pro/tools/terminal-cost?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ct_tr) |
| [TradeLocker](https://mrpc.pro/openapi/tl.json) | `GET /AccountSummary` | [Barındırılan terminal maliyet hesaplayıcısı](https://mrpc.pro/tools/terminal-cost?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=tl_tr) |
| [Cloud EA](https://mrpc.pro/openapi/ea.json) | `GET /Account/Terminals` | [Cloud EA](https://mrpc.pro/start/ea?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ea_tr) |

## Salt okunur örnekler

[C#](https://mrpc.pro/sdks/csharp?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_csharp_tr) · [C++](https://mrpc.pro/sdks/cpp?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_cpp_tr) · [Go](https://mrpc.pro/sdks/go?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_go_tr) · [Java](https://mrpc.pro/sdks/java?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_java_tr) · [Node.js](https://mrpc.pro/sdks/node?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_node_tr) · [Python](https://mrpc.pro/sdks/python?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_python_tr) · [Ruby](https://mrpc.pro/sdks/ruby?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_ruby_tr) · [Rust](https://mrpc.pro/sdks/rust?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_rust_tr) · [Trade Copier (cURL)](https://mrpc.pro/sdks/curl?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=sdk_curl_tr#copier)

[Aracı kurum sembol eşleştirme kontrolü](https://mrpc.pro/tools/symbol-mapping?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=symbols_tr) · [Broker sunucularının pingi](https://mrpc.pro/broker-ping?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=api_client_kit&utm_content=ping_tr)
