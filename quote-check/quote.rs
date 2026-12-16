// MetaRPC | Synthetic quotes in integer points, times in ms. No account needed.
fn check(bid: i32, ask: i32, age_ms: i64) -> String {
    if age_ms < 0 { return "future".into(); }
    if age_ms > 2000 { return "stale".into(); }
    if ask < bid { return "crossed".into(); }
    format!("spread={}", ask - bid)
}

fn main() {
    for (bid, ask, time) in [
        (108420,108432,9800), (108420,108432,7999),
        (108432,108420,9900), (108420,108432,10001),
        (108420,108420,8000),
    ] {
        println!("{}", check(bid, ask, 10000 - time));
    }
}
