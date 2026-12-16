// MetaRPC | Synthetic quotes in integer points, times in ms. No account needed.
package main

import "fmt"

func check(bid, ask int, ageMs int64) string {
	switch {
	case ageMs < 0:
		return "future"
	case ageMs > 2000:
		return "stale"
	case ask < bid:
		return "crossed"
	}
	return fmt.Sprintf("spread=%d", ask-bid)
}

func main() {
	for _, q := range [][3]int{
		{108420, 108432, 9800}, {108420, 108432, 7999},
		{108432, 108420, 9900}, {108420, 108432, 10001},
		{108420, 108420, 8000},
	} {
		fmt.Println(check(q[0], q[1], 10000-int64(q[2])))
	}
}
