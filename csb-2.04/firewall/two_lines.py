# Run after the rate-rule listing, in the same session: mix_a and
# mix_b are reused. Two ways to draw the flagging line over the
# same 24 windows. Simple statistics first: the mean plus twice
# the standard deviation. Then an isolation-style line: the median
# plus five median distances (the median absolute deviation) --
# the beginner form of the isolation idea, checkable by hand.
import statistics

counts = [n for _, n in mix_a] + [n for _, n in mix_b]
mean = statistics.mean(counts)
sd = statistics.pstdev(counts)
print("Windows:", len(counts), "| total:", sum(counts))
print("Mean:", round(mean, 2), "| population stdev:", round(sd, 2))
thr = mean + 2 * sd
print("Mean + 2 stdev line:", round(thr, 2))
print("Simple-stats flags (above line):", [c for c in counts if c > thr])

med = statistics.median(counts)
devs = [abs(c - med) for c in counts]
mad = statistics.median(devs)
print("Median:", med, "| MAD:", mad)
rthr = med + 5 * mad
print("Median + 5 MAD line:", rthr)
print("Isolation-style flags (above line):", [c for c in counts if c > rthr])
