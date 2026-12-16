#:package MetaRPC.MT4@1.0.2666
#:package MetaRPC.MT5@1.0.2666

// .NET 10 • dotnet run --file AccountSummary.cs
// These messages are synthetic. No API key, broker, network client or trade calls.
using System;
using System.Globalization;
using Google.Protobuf;
using M4 = mt4_term_api;
using M5 = mt5_term_api;

CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
int passed = 0;

// A missing optional flag and an explicit false have different meanings.
// Check message presence separately from the value of a numeric field.
foreach (bool? connected in new bool?[] { null, false, true })
{
    var mt4 = new M4.AccountSummaryData { AccountCurrency = "USD", AccountBalance = 0 };
    var mt5 = new M5.AccountSummaryData {
        AccountCurrency = "EUR", AccountBalance = 1000, AccountEquity = 975,
        AccountMargin = 200, AccountMarginFree = 775
    };
    if (connected is bool flag)
    {
        mt4.TerminalConnected = flag;
        mt5.TerminalConnected = flag;
    }
    string state = connected switch { true => "online", false => "offline", null => "unknown" };
    Check("MT4", Read4(new() { Data = mt4 }), $"{state} | USD | balance 0.00 | equity 0.00 | margin 0.00 | free 0.00");
    Check("MT5", Read5(new() { Data = mt5 }), $"{state} | EUR | balance 1000.00 | equity 975.00 | margin 200.00 | free 775.00");
}
Check("MT4", Read4(new() { Error = new Mt4TermApi.Error { ErrorCode = "DEMO" } }), "error");
Check("MT5", Read5(new() { Error = new Mt5TermApi.Error { ErrorCode = "DEMO" } }), "error");
Check("MT4", Read4(new()), "empty reply");
Check("MT5", Read5(new()), "empty reply");
Console.WriteLine($"{passed} checks passed.");

void Check(string platform, string actual, string expected)
{
    if (actual != expected) throw new InvalidOperationException($"{platform} expected {expected}, got {actual}");
    Console.WriteLine($"{platform} | {actual}");
    passed++;
}

// The generated replies are separate types. Decode with the matching parser.
// In a connected application the SDK helper AccountSummaryAsync returns the data directly.
static string Read4(M4.AccountSummaryReply sample)
{
    var reply = M4.AccountSummaryReply.Parser.ParseFrom(sample.ToByteArray());
    if (reply.Error is not null) return "error";
    if (reply.Data is not { } d) return "empty reply";
    return Row(d.HasTerminalConnected, d.TerminalConnected, d.AccountCurrency,
        d.AccountBalance, d.AccountEquity, d.AccountMargin, d.AccountMarginFree);
}

static string Read5(M5.AccountSummaryReply sample)
{
    var reply = M5.AccountSummaryReply.Parser.ParseFrom(sample.ToByteArray());
    if (reply.Error is not null) return "error";
    if (reply.Data is not { } d) return "empty reply";
    return Row(d.HasTerminalConnected, d.TerminalConnected, d.AccountCurrency,
        d.AccountBalance, d.AccountEquity, d.AccountMargin, d.AccountMarginFree);
}

static string Row(bool hasStatus, bool connected, string currency,
    double balance, double equity, double margin, double free)
{
    var status = !hasStatus ? "unknown" : connected ? "online" : "offline";
    return $"{status} | {currency} | balance {balance:F2} | equity {equity:F2} | margin {margin:F2} | free {free:F2}";
}
