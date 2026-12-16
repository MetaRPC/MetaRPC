// Compare request and reply decimals using the public SDKs. No connection is opened.
package main

import (
	"fmt"
	"os"
	"strconv"

	"github.com/MetaRPC/GoCTrader/ctrader"
	ct "github.com/MetaRPC/GoCTrader/package"
	tl "github.com/MetaRPC/GoTradeLocker/package"
	"github.com/MetaRPC/GoTradeLocker/tradelocker"
)

type result struct{ request, reply string }

// Keep empty text distinct from zero. Never parse an SDK decimal as a float.
func inspect[T any](raw string, encode func(string) (*T, error), decode func(*T) (string, error), sample *T) result {
	var out result
	if v, err := encode(raw); err != nil {
		out.request = "rejected"
	} else {
		s, err := decode(v)
		if err != nil || s != raw {
			out.request = "round-trip error"
		} else {
			out.request = strconv.Quote(s)
		}
	}
	if s, err := decode(sample); err != nil {
		out.reply = "rejected"
	} else if s == "" {
		out.reply = "missing"
	} else {
		out.reply = strconv.Quote(s)
	}
	return out
}

func compare(raw string) (result, result) {
	return inspect(raw, ctrader.Dec, ctrader.Text, &ct.DecimalValue{Value: raw}),
		inspect(raw, tradelocker.Dec, tradelocker.Text, &tl.DecimalValue{Value: raw})
}

func main() {
	values := os.Args[1:]
	if len(values) == 0 {
		values = []string{"1.2300", "9007199254740993.01", "0", "", "1e3", "1,5"}
	}
	fmt.Printf("%-24s %-14s %-24s %s\n", "Input", "SDK", "Request", "Reply")
	for _, raw := range values {
		a, b := compare(raw)
		fmt.Printf("%-24s %-14s %-24s %s\n", strconv.Quote(raw), "cTrader", a.request, a.reply)
		fmt.Printf("%-24s %-14s %-24s %s\n", strconv.Quote(raw), "TradeLocker", b.request, b.reply)
	}
}
