# MetaRPC | Synthetic quotes in integer points, times in ms. No account needed.
def check(bid, ask, age_ms):
    if age_ms < 0:
        return "future"
    if age_ms > 2000:
        return "stale"
    if ask < bid:
        return "crossed"
    return f"spread={ask - bid}"


for bid, ask, time in [
    (108420, 108432, 9800), (108420, 108432, 7999),
    (108432, 108420, 9900), (108420, 108432, 10001),
    (108420, 108420, 8000),
]:
    print(check(bid, ask, 10000 - time))
