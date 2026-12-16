// .NET 10 SDK. Run: dotnet run --file Compare.cs -- /Quote en
// Only the six fixed public OpenAPI URLs are fetched. Input stays local.
using System.Net.Http;
using System.Text.Json;

string[] services = ["mt4", "mt5", "copy", "ct", "tl", "ea"];
string[] examples = ["/AccountSummary", "/Quote", "/SymbolInfoTick", "/OnSymbolTick", "/GetCopier", "/Account/Terminals"];
string[] locales = "en ru ar ur pt zh ja fr es hi bn id tr th vi ko".Split(' ');
var locale = args.ElementAtOrDefault(1) ?? "en";
if (args.Length > 2 || !locales.Contains(locale) ||
    args.Length > 0 && args[0] != "*" && !System.Text.RegularExpressions.Regex.IsMatch(args[0], @"\A/[A-Za-z0-9_{}./-]{1,100}\z"))
{
    Console.Error.WriteLine("Usage: dotnet run --file Compare.cs -- /Quote en");
    return 2;
}

var rows = args.Length == 0 || args[0] == "*" ? examples : [args[0]];
using var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false })
{
    Timeout = TimeSpan.FromSeconds(15),
    MaxResponseContentBufferSize = 8 * 1024 * 1024
};
http.DefaultRequestHeaders.UserAgent.ParseAdd("MetaRPC-OpenAPI-Compare/1.0");
var operations = new Dictionary<string, HashSet<string>>();
foreach (var service in services)
{
    try
    {
        var bytes = await http.GetByteArrayAsync($"https://mrpc.pro/openapi/{service}.json");
        using var doc = JsonDocument.Parse(bytes);
        var root = doc.RootElement;
        if (!root.TryGetProperty("openapi", out var version) || version.GetString()?.StartsWith("3.") != true ||
            !root.TryGetProperty("paths", out var paths) || paths.ValueKind != JsonValueKind.Object)
            throw new JsonException();
        var found = new HashSet<string>(StringComparer.Ordinal);
        foreach (var path in paths.EnumerateObject())
            if (path.Value.TryGetProperty("get", out var operation) && operation.ValueKind == JsonValueKind.Object)
                found.Add(path.Name);
        if (found.Count == 0) throw new JsonException();
        operations[service] = found;
    }
    catch (Exception ex) when (ex is HttpRequestException or TaskCanceledException or JsonException or InvalidOperationException)
    {
        Console.Error.WriteLine($"{service}: {ex.GetType().Name} (unknown)");
    }
}

Console.WriteLine("| GET | " + string.Join(" | ", services) + " |");
Console.WriteLine("| --- |" + string.Concat(services.Select(_ => " --- |")));
foreach (var path in rows)
{
    var cells = services.Select(s => !operations.TryGetValue(s, out var set) ? "?" : set.Contains(path) ? "+" : "-");
    Console.WriteLine($"| {path} | " + string.Join(" | ", cells) + " |");
}

Console.WriteLine();
Console.WriteLine($"https://mrpc.pro/sdks/csharp?lang={locale}&utm_source=dotnet&utm_medium=referral&utm_campaign=contract_compare&utm_content=csharp_{locale}");
return operations.Count == services.Length ? 0 : 1;
