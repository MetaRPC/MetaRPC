# MetaRPC | Synthetic quotes in integer points, times in ms. No account needed.
function Test-SampleQuote([int]$Bid, [int]$Ask, [long]$AgeMs) {
    if ($AgeMs -lt 0) { return 'future' }
    if ($AgeMs -gt 2000) { return 'stale' }
    if ($Ask -lt $Bid) { return 'crossed' }
    return "spread=$($Ask - $Bid)"
}

$quotes = @(
    (108420,108432,9800), (108420,108432,7999),
    (108432,108420,9900), (108420,108432,10001),
    (108420,108420,8000)
)
foreach ($q in $quotes) {
    Test-SampleQuote -Bid $q[0] -Ask $q[1] -AgeMs (10000 - $q[2])
}
