"""Recounts the numbers of this entry that rest on the table events.csv (Python 3, nothing else needed)."""
import csv, math, os
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "events.csv"), encoding="utf8")))
n = lambda r, k: int(r[k]); B, D = "n_bright_in_event", "n_bright_in_event_dropped"
IN = [r for r in R if r["in_gaia_dr4_microlensing"] == "True"]; OUT = [r for r in R if r["in_gaia_dr4_microlensing"] == "False"]
CUT = [r for r in IN if float(r["ogle_tE_d"]) >= 20 and float(r["gaia_G"]) < 19]
def fisher(a, b, c, d):   # one-sided: the first group has the larger share
    f = lambda x: math.lgamma(x + 1); N = a + b + c + d
    p = lambda k: math.exp(f(a + b) + f(c + d) + f(a + c) + f(b + d) - f(N) - f(k) - f(a + b - k) - f(a + c - k) - f(d - a + k))
    return sum(p(k) for k in range(a, min(a + b, a + c) + 1))
print(f"events: {len(R)}, in Gaia's lensing table {len(IN)} ({len(CUT)} with timescale 20 days or more and G < 19), not in it {len(OUT)}")
def show(name, rows):
    e = [r for r in rows if n(r, B)]; d, b = sum(n(r, D) for r in rows), sum(n(r, B) for r in rows); one = sum(n(r, D) > 0 for r in e); every = sum(n(r, D) == n(r, B) for r in e)
    print(f"{name}: bright peak visits dropped {d} of {b} ({100 * d / b:.1f} %); events that lose at least one {one} of {len(e)}, all {every} of {len(e)}"); return one, len(e) - one
a = show("not in the table", OUT); b = show("in the table, same range", CUT); show("in the table, all", IN)
print(f"per event, not in the table against same range: one-sided Fisher p = {fisher(*a, *b):.1e}")
for lo, hi in ((0, 17), (17, 18), (18, 19)):
    s = [sum(n(r, D) for r in g if lo <= float(r["gaia_G"]) < hi) / sum(n(r, B) for r in g if lo <= float(r["gaia_G"]) < hi) for g in (OUT, CUT)]
    print(f"G {lo or 'under'}-{hi}: {100 * s[0]:.0f} % against {100 * s[1]:.0f} %")
one = {r["gaia_dr4_source_id"]: r for r in OUT}
print(f"not in the table: {len(one)} different Gaia stars; each star once: {sum(n(r, D) for r in one.values())} of {sum(n(r, B) for r in one.values())} bright peak visits dropped")
