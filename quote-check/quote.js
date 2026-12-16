// MetaRPC | Synthetic quotes in integer points, times in ms. No account needed.
function check(bid, ask, ageMs) {
    if (ageMs < 0) return "future";
    if (ageMs > 2000) return "stale";
    if (ask < bid) return "crossed";
    return "spread=" + (ask - bid);
}

for (const [bid, ask, time] of [
    [108420, 108432, 9800], [108420, 108432, 7999],
    [108432, 108420, 9900], [108420, 108432, 10001],
    [108420, 108420, 8000],
]) {
    console.log(check(bid, ask, 10000 - time));
}
