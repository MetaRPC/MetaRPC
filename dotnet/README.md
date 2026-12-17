# MT4 and MT5 account summaries in C#

A dashboard shows **Offline** after a successful read. Did the terminal disconnect, or did the reply omit the connection flag? Compare both cases using the generated gRPC types for [MetaRPC.MT4](https://www.nuget.org/packages/MetaRPC.MT4/1.0.2666) and [MetaRPC.MT5](https://www.nuget.org/packages/MetaRPC.MT5/1.0.2666).

For an account history example, [compare signed costs in C# and SQL](../history-sql/README.md). Two trade rows contribute $11.40 to a $1,061.40 balance change. [Switch between trades, funding and the combined amount](../history-sql/charts/README.md).

## Run ten checks

[Review the source](AccountSummary.cs) and [download AccountSummary.cs](https://raw.githubusercontent.com/MetaRPC/MetaRPC/main/dotnet/AccountSummary.cs). Save it in an empty directory. From that directory, use the .NET 10 SDK on Windows, macOS or Linux.

```sh
dotnet run --file AccountSummary.cs
```

The first run restores the two NuGet packages and their dependencies. The example uses synthetic messages only. It needs no credentials, broker account or terminal. The last line should say `10 checks passed.`

## Read the result

| What arrives | What to display |
| --- | --- |
| Data with `HasTerminalConnected == false` | Unknown. A missing optional flag reads as `false` if you skip the presence check. |
| Data with the flag present and `TerminalConnected == false` | Offline as of that snapshot. |
| Data with the flag present and `TerminalConnected == true` | Online as of that snapshot. This alone says nothing about trading permission. |
| Error response | A failed read. Keep any earlier data clearly marked as stale. |
| Neither data nor error | An empty reply. Avoid creating a fictitious account with a zero balance. |

Each row runs once per platform. The program serializes and parses each message, then checks the result. The MT4 sample has a zero balance. The MT5 sample has a balance of EUR 1,000, equity of EUR 975, margin of EUR 200 and free margin of EUR 775. The example reads all four numbers from the reply. The scalar amounts have no individual presence flag, so a decoded zero alone cannot prove the server supplied that field.

**Try a change.** Remove `mt5.TerminalConnected = flag;` and rerun. The first MT5 case still passes. The second fails because the field is now missing, even though its default value is `false`. Restore the line to pass all ten checks.

## Use a connected account

The low-level examples for [MT4](https://github.com/MetaRPC/CSharpMT4/blob/main/examples/LowLevel/1_LowLevel.cs) and [MT5](https://github.com/MetaRPC/CSharpMT5/blob/main/Examples/LowLevel/Program.LowLevel.cs) show how to read a connected terminal. For the NuGet packages used here, import `mt4_term_api` for `MT4Account` and `MetaRPC.CSharpMT5` for `MT5Account`. The MT4 source checkout uses `MetaRPC.CSharpMT4`. The client helper returns `AccountSummaryData` directly. Handle connection and request exceptions separately. In a method where `acc` is your connected client, use the same check for either SDK.

```csharp
var data = await acc.AccountSummaryAsync();
if (data is null) throw new InvalidOperationException("Missing account summary");
var state = !data.HasTerminalConnected ? "unknown"
          : data.TerminalConnected ? "online" : "offline";
Console.WriteLine($"{state} | {data.AccountCurrency} | equity {data.AccountEquity:F2}");
```

Use a demo terminal for development. Hosted terminals may incur service charges. Keep keys, account numbers and raw replies out of shared logs.

## C# SDK guides

Choose a platform for the installation instructions. The interactive HTTP example on the site uses REST. The downloadable C# file above uses the gRPC message types.

| Language | Reading the connection flag | SDK |
| --- | --- | --- |
| English | An absent flag means the connection state is unknown. | [MT4](https://mrpc.pro/sdks/csharp?lang=en&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_en&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=en&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_en&platform=mt5#mt5) |
| Español | Si falta el indicador, se desconoce el estado de la conexión. | [MT4](https://mrpc.pro/sdks/csharp?lang=es&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_es&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=es&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_es&platform=mt5#mt5) |
| Português | Se o campo estiver ausente, o estado da conexão é desconhecido. | [MT4](https://mrpc.pro/sdks/csharp?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_pt&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=pt&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_pt&platform=mt5#mt5) |
| Français | Si le champ est absent, l’état de la connexion est inconnu. | [MT4](https://mrpc.pro/sdks/csharp?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_fr&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=fr&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_fr&platform=mt5#mt5) |
| Русский | Если поле отсутствует, статус подключения неизвестен. | [MT4](https://mrpc.pro/sdks/csharp?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_ru&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=ru&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_ru&platform=mt5#mt5) |
| 中文 | 如果回复中没有该字段，则连接状态未知。 | [MT4](https://mrpc.pro/sdks/csharp?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_zh&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=zh&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_zh&platform=mt5#mt5) |
| 日本語 | このフィールドがない場合、接続状態は不明です。 | [MT4](https://mrpc.pro/sdks/csharp?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_ja&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=ja&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_ja&platform=mt5#mt5) |
| 한국어 | 이 필드가 없으면 연결 상태를 알 수 없습니다. | [MT4](https://mrpc.pro/sdks/csharp?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_ko&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=ko&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_ko&platform=mt5#mt5) |
| العربية | إذا غاب هذا الحقل، فحالة الاتصال غير معروفة. | [MT4](https://mrpc.pro/sdks/csharp?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_ar&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=ar&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_ar&platform=mt5#mt5) |
| हिन्दी | अगर यह फ़ील्ड मौजूद नहीं है, तो कनेक्शन की स्थिति अज्ञात है। | [MT4](https://mrpc.pro/sdks/csharp?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_hi&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=hi&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_hi&platform=mt5#mt5) |
| Bahasa Indonesia | Jika kolom ini tidak ada, status koneksi tidak diketahui. | [MT4](https://mrpc.pro/sdks/csharp?lang=id&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_id&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=id&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_id&platform=mt5#mt5) |
| Türkçe | Bu alan yoksa bağlantı durumu bilinmiyor. | [MT4](https://mrpc.pro/sdks/csharp?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_tr&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=tr&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_tr&platform=mt5#mt5) |
| Tiếng Việt | Nếu thiếu trường này thì chưa xác định được trạng thái kết nối. | [MT4](https://mrpc.pro/sdks/csharp?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_vi&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=vi&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_vi&platform=mt5#mt5) |
| ไทย | หากไม่มีฟิลด์นี้ จะไม่ทราบสถานะการเชื่อมต่อ | [MT4](https://mrpc.pro/sdks/csharp?lang=th&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_th&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=th&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_th&platform=mt5#mt5) |
| বাংলা | এই ফিল্ডটি না থাকলে সংযোগের অবস্থা জানা যায় না। | [MT4](https://mrpc.pro/sdks/csharp?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_bn&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=bn&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_bn&platform=mt5#mt5) |
| اردو | اگر یہ فیلڈ موجود نہیں ہے تو کنکشن کی حالت معلوم نہیں ہے۔ | [MT4](https://mrpc.pro/sdks/csharp?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt4_ur&platform=mt4#mt4) · [MT5](https://mrpc.pro/sdks/csharp?lang=ur&utm_source=github&utm_medium=referral&utm_campaign=dotnet_summary&utm_content=lab_mt5_ur&platform=mt5#mt5) |
