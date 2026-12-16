// MetaRPC | Synthetic quotes in integer points, times in ms. No account needed.
using System;

class Quote
{
    static string Check(int bid, int ask, long ageMs)
    {
        if (ageMs < 0) return "future";
        if (ageMs > 2000) return "stale";
        if (ask < bid) return "crossed";
        return $"spread={ask - bid}";
    }

    static void Main()
    {
        foreach (var (bid, ask, time) in new[] {
            (108420,108432,9800), (108420,108432,7999),
            (108432,108420,9900), (108420,108432,10001),
            (108420,108420,8000)
        })
            Console.WriteLine(Check(bid, ask, 10000L - time));
    }
}
