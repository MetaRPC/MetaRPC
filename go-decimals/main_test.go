package main

import (
	"github.com/MetaRPC/GoCTrader/ctrader"
	"github.com/MetaRPC/GoTradeLocker/tradelocker"
	"strconv"
	"testing"
)

func TestBothSDKs(t *testing.T) {
	for _, s := range []string{"0", "-0.00", "0.00000001", "1.2300", "9007199254740993.01", "0012", "-10.50"} {
		check(t, s, result{strconv.Quote(s), strconv.Quote(s)})
	}
	for _, s := range []string{"1e3", "1E-7", "+2.50"} {
		check(t, s, result{"rejected", strconv.Quote(s)})
	}
	for _, s := range []string{"NaN", "1,5", ".2", " 1", "1 ", "1.", "1e", "1\n", "Inf"} {
		check(t, s, result{"rejected", "rejected"})
	}
	check(t, "", result{"rejected", "missing"})
	if s, err := ctrader.Text(nil); s != "" || err != nil {
		t.Fatalf("cTrader absent value %q %v", s, err)
	}
	if s, err := tradelocker.Text(nil); s != "" || err != nil {
		t.Fatalf("TradeLocker absent value %q %v", s, err)
	}
}

func check(t *testing.T, raw string, want result) {
	t.Helper()
	a, b := compare(raw)
	if a != want || b != want {
		t.Errorf("%q expected %+v, cTrader %+v, TradeLocker %+v", raw, want, a, b)
	}
}
