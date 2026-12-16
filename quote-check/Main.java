// MetaRPC | Synthetic quotes in integer points, times in ms. No account needed.
class Main {
    static String check(int bid, int ask, long ageMs) {
        if (ageMs < 0) return "future";
        if (ageMs > 2000) return "stale";
        if (ask < bid) return "crossed";
        return "spread=" + (ask - bid);
    }

    public static void main(String[] args) {
        int[][] ticks = {
            {108420,108432,9800}, {108420,108432,7999},
            {108432,108420,9900}, {108420,108432,10001},
            {108420,108420,8000}
        };
        for (int[] q : ticks)
            System.out.println(check(q[0], q[1], 10000L - q[2]));
    }
}
