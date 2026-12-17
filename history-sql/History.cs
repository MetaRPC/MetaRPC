// .NET 10 SDK. Run from history-sql with dotnet run --file History.cs
// This parser accepts only the normalized, unquoted five-column exercise format.
using System.Globalization;
using System.Text.Json;

if (args.Length > 1)
{
    Console.Error.WriteLine("Usage: dotnet run --file History.cs -- [deals.csv]");
    return 2;
}

try
{
    var path = args.FirstOrDefault() ?? "deals.csv";
    using var file = File.OpenText(path);
    if (file.ReadLine() != "type,profit_cents,commission_cents,swap_cents,fee_cents")
        throw new FormatException("Unexpected header. Use the exercise schema.");
    long gross = 0, charges = 0, other = 0;
    int rows = 0, tradeRows = 0;
    checked
    {
        while (file.ReadLine() is { } line)
        {
            rows++;
            var fields = line.Split(',');
            if (fields.Length != 5 || fields[0].Length == 0 ||
                !fields[0].All(c => c is >= 'A' and <= 'Z' or '_'))
                throw new FormatException($"Row {rows} has an invalid type or column count.");
            long Cents(int index) =>
                long.TryParse(fields[index], NumberStyles.AllowLeadingSign,
                    CultureInfo.InvariantCulture, out var value) ? value :
                throw new FormatException($"Row {rows}, column {index + 1} needs signed integer cents.");
            var profit = Cents(1);
            // The input already supplies signs. A commission rebate can be positive.
            var costs = Cents(2) + Cents(3) + Cents(4);
            if (fields[0] is "BUY" or "SELL")
            {
                gross += profit;
                charges += costs;
                tradeRows++;
            }
            else
                other += profit + costs;
        }
        if (rows == 0) throw new FormatException("The report contains no data rows.");
        var net = gross + charges;
        var total = net + other;
        using var output = new Utf8JsonWriter(Console.OpenStandardOutput());
        output.WriteStartObject();
        output.WriteNumber("trade_rows", tradeRows);
        output.WriteNumber("other_rows", rows - tradeRows);
        output.WriteNumber("trade_gross_cents", gross);
        output.WriteNumber("signed_trade_charges_cents", charges);
        output.WriteNumber("trade_net_cents", net);
        output.WriteNumber("other_cents", other);
        output.WriteNumber("total_cents", total);
        output.WriteEndObject();
        output.Flush();
        Console.WriteLine();
    }
    return 0;
}
catch (Exception error) when (error is IOException or UnauthorizedAccessException or FormatException or OverflowException)
{
    Console.Error.WriteLine(error.Message);
    return 1;
}
