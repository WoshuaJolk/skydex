"""Recomputes the numbers of the entry from the tables beside it (numpy, scipy; under a minute, no network).
six_hours.csv: one row per 6 hours from 2013-10-01 00:00 UTC (Oulu and Moscow rates, summed magnitudes of earthquakes M >= 4).
auger_daily.csv: one row per day from the same date. old_windows.csv: the four windows of the published paper.
"python check.py --chart" also writes chart.csv again."""
import csv, datetime as dt, os, sys
import numpy as np
from scipy.stats import binom

H = os.path.dirname(os.path.abspath(__file__)); T0 = dt.date(2013, 10, 1); N = 335   # bins of 5 days
num = lambda s: float(s) if s else np.nan
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
six = rd("six_hours.csv")
CR = {"Oulu": np.array([num(r["oulu_per_min"]) for r in six]), "Moscow": np.array([num(r["moscow_per_s"]) for r in six])}
EQ = np.array([float(r["magnitude_sum"]) for r in six])
au = np.array([num(r["auger_rate"]) for r in rd("auger_daily.csv")])
CR["Auger"] = np.full(len(EQ), np.nan); CR["Auger"][:4 * len(au)] = np.repeat(au, 4)
at = lambda s: 4 * (dt.date.fromisoformat(s) - T0).days


def rays(mon, i, n=N):
    """Is the change of the mean rate between neighbouring bins above (+1) or below (-1) its median?"""
    x = CR[mon][i:i + 20 * n].reshape(n, 20); g = np.isfinite(x); c = np.where(g.any(1), np.where(g, x, 0).sum(1) / np.maximum(g.sum(1), 1), np.nan)
    return sides(c)


def sides(c):
    d = abs(np.diff(c)); ok = np.isfinite(d) & (d > 0); return np.sign(d[ok] - np.median(d[ok])), ok


def count(s, ok, q):
    """Bins on the same side and on opposite sides; q holds the magnitude sums of bins 2, 3, ..."""
    z = np.sign(q[..., ok] - np.median(q[..., ok], -1, keepdims=True)) * s; return (z > 0).sum(-1), (z < 0).sum(-1)


def best(mon, start, n=N, offs=range(0, 20, 4), control=True):
    """Best of several bin starts (offsets in units of 6 h), and the same search with the earthquakes shifted in a circle."""
    i = at(start); L = 20 * n + 20; e = EQ[i + 60:i + 60 + L]; R = [rays(mon, i + o, n) for o in offs]
    def f(E):
        r = np.array([count(s, ok, E[..., o:o + 20 * n].reshape(*E.shape[:-1], n, 20).sum(-1)[..., 1:]) for o, (s, ok) in zip(offs, R)]); return r, r[:, 0] / r.sum(1)
    r, sh = f(e); k = sh.argmax(); a, b = r[k]; p = 2 * binom.sf(a - 1, a + b, .5)
    if not control: return sh[k], a, b
    c = f(np.stack([np.roll(e, 4 * s) for s in range(30, L // 4 - 29)]))[1].max(0)
    return sh[k], a, b, min(p, 1), (1 + (c >= sh[k] - 1e-9).sum()) / (1 + len(c)), np.quantile(c, .99)


good = True
print("1. Published windows again (same side / opposite side)")
W = rd("old_windows.csv")
for w, pub in (("Auger 2014-04-02 22:07:12", (202, 92)), ("Oulu 2014-01-04 23:37:12", (220, 112)), ("Moscow 2014-04-02 22:07:12", (199, 132)), ("Moscow 2013-11-14 07:00:00", (218, 113))):
    r = [x for x in W if x["window"] == w]; a, b = count(*sides(np.array([num(x["mean_rate"]) for x in r])), np.array([float(x["magnitude_sum_15d_later"]) for x in r])[1:])
    print("   %-28s %d / %d = %.3f   published %d / %d" % (w, a, b, a / (a + b), *pub)); good &= abs(a - pub[0]) <= 6 or "11-14" in w
for h in [best("Moscow", "2013-11-10", offs=range(0, 20), control=False)]: print("   Moscow, best of 20 starts from 2013-11-10: %d / %d = %.3f" % (h[1], h[2], h[0]))

LINE = lambda s, p, c: s >= .60 and p < .01 and s > c
def show(t, a): print("   %-26s %.4f (%d / %d)  binomial p %.1e  control p %.4f  99%% of controls below %.3f  %s" % (t, *a, "LINK" if LINE(a[0], a[3], a[5]) else "no link"))
print("2. Old windows against shifted earthquakes")
for m, s in (("Oulu", "2014-01-01"), ("Moscow", "2013-11-12"), ("Auger", "2014-04-01")):
    a = best(m, s); show(m + " " + s, a); good &= LINE(a[0], a[3], a[5])
print("3. Windows after 2018, five bin starts")
for m, s, n in (("Oulu", "2019-01-01", N), ("Oulu", "2021-01-01", N), ("Oulu", "2022-03-29", N), ("Moscow", "2019-01-01", N), ("Moscow", "2021-01-01", 308), ("Moscow", "2020-08-19", N), ("Auger", "2019-01-01", 140)):
    a = best(m, s, n); show("%s %s (%d)" % (m, s, n), a); good &= not LINE(a[0], a[3], a[5])
print("   the same with 20 bin starts")
for m, s in (("Oulu", "2019-01-01"), ("Oulu", "2022-03-29"), ("Moscow", "2019-01-01"), ("Moscow", "2020-08-19")):
    a = best(m, s, offs=range(20)); show(m + " " + s, a); good &= not LINE(a[0], a[3], a[5])

print("4. Every later window, one-day steps (the scans from August 2018 were added after the chart was seen)")
day = EQ.reshape(-1, 4).sum(1)
for m, first, last, step in (("Oulu", "2019-01-01", "2022-05-16", 30), ("Moscow", "2019-01-01", "2020-08-19", 30), ("Oulu", "2018-08-21", "2022-05-16", 30), ("Moscow", "2018-08-21", "2020-08-19", 30)):
    i = at(first) // 4; nd = at(last) // 4 - i + 1; L = nd - 1 + 5 * N; e = day[i + 15:i + 15 + L]; R = [rays(m, 4 * (i + o)) for o in range(nd)]
    def f(E):
        c = np.concatenate([[0], np.cumsum(E)]); q = c[5:] - c[:-5]; r = [count(s, ok, q[o + 5:o + 5 * N:5]) for o, (s, ok) in enumerate(R)]; return np.array([a / (a + b) for a, b in r])
    r = f(e); C = [f(np.roll(e, s)) for s in range(30, L - 29, step)]; hi, lo = np.array([c.max() for c in C]), np.array([c.min() for c in C])
    p1, p2 = [(1 + k) / (1 + len(C)) for k in ((hi >= r.max() - 1e-9).sum(), (lo <= r.min() + 1e-9).sum())]
    print("   %s from %s, %d windows: largest share %.4f (p %.2f), smallest %.4f (p %.2f), %d shifts" % (m, first, nd, r.max(), p1, r.min(), p2, len(C))); good &= p1 > .01 and p2 > .01

print("5. Could the old effect have been seen? Effect put into shifted earthquakes, Oulu 2019-01-01")
rng = np.random.default_rng(5); i = at("2019-01-01"); L = 5 * N + 4; e = day[i // 4 + 15:i // 4 + 15 + L]; R = [rays("Oulu", i + 4 * o) for o in range(5)]
def one(E, o):
    c = np.concatenate([np.zeros(E.shape[:-1] + (1,)), np.cumsum(E, -1)], -1)[..., o::5][..., :N + 1]; a, b = count(*R[o], np.diff(c, axis=-1)[..., 1:]); return a, b
def put(s, o, a, half=False):
    g = R[o][0].copy(); g[N // 2:] *= not half; f = np.ones(L); f[o + 5:o + 5 * N] = np.repeat(1 + a * g, 5); return np.roll(e, s) * f
S = np.arange(30, L - 29)
for a, half in ((.0727, True), (.0533, False), (.0630, False), (.0727, False)):
    m = np.mean([x / (x + y) for x, y in (one(put(s, o, a, half), o) for s in S[::12] for o in (0, 2, 4))]); seen = 0
    for _ in range(300):
        E = put(rng.choice(S), rng.integers(5), a, half); r = [one(E, o) for o in range(5)]; x, y = max(r, key=lambda z: z[0] / sum(z))
        K = np.stack([np.roll(E, s) for s in S[::12]]); c = np.max([(lambda z: z[0] / (z[0] + z[1]))(one(K, o)) for o in range(5)], 0)
        seen += LINE(x / (x + y), 2 * binom.sf(x - 1, x + y, .5), np.quantile(c, .99))
    print("   magnitude sums changed by %.1f%%%s: mean share %.3f, link seen in %d of 300 trials" % (100 * a, " in the first half only" if half else "", m, seen))
good &= seen >= 270
print("PASS" if good else "FAIL")

if "--chart" in sys.argv:
    with open(os.path.join(H, "chart.csv"), "w", newline="\n") as h:
        h.write("start_year,oulu,moscow,line\n")
        for d in range(0, at("2022-05-12") // 4 + 1, 10):
            s = (T0 + dt.timedelta(d)).isoformat(); mo = "%.4f" % best("Moscow", s, control=False)[0] if s <= "2020-08-19" else ""
            h.write("%.3f,%.4f,%s,0.6\n" % (2013 + (d + 273) / 365.25, best("Oulu", s, control=False)[0], mo))
raise SystemExit(not good)
