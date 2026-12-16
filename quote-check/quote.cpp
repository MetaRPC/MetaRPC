// MetaRPC | Synthetic quotes in integer points, times in ms. No account needed.
#include <iostream>
#include <string>

std::string check(int bid, int ask, long long age_ms) {
    if (age_ms < 0) return "future";
    if (age_ms > 2000) return "stale";
    if (ask < bid) return "crossed";
    return "spread=" + std::to_string(ask - bid);
}

int main() {
    const int ticks[][3] = {
        {108420,108432,9800}, {108420,108432,7999},
        {108432,108420,9900}, {108420,108432,10001},
        {108420,108420,8000}
    };
    for (auto &q : ticks)
        std::cout << check(q[0], q[1], 10000LL - q[2]) << '\n';
}
