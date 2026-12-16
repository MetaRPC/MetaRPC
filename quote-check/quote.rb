# MetaRPC | Synthetic quotes in integer points, times in ms. No account needed.
def check(bid, ask, age_ms)
  return 'future' if age_ms < 0
  return 'stale' if age_ms > 2000
  return 'crossed' if ask < bid

  "spread=#{ask - bid}"
end

[
  [108420, 108432, 9800], [108420, 108432, 7999],
  [108432, 108420, 9900], [108420, 108432, 10001],
  [108420, 108420, 8000]
].each do |bid, ask, time|
  puts check(bid, ask, 10000 - time)
end
