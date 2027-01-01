"""Recompute the follow-up's summary numbers from the attached tables (standard library only)."""
import csv, os, math
H = os.path.dirname(os.path.abspath(__file__))
P = list(csv.DictReader(open(os.path.join(H, "plates.csv"))))
EVENT = {"QZ Vul": "1925-09", "MAXI J0637-430": "1940-02-1", "GU Mus": "1923-04", "MM Vel": "1902-05-29"}
for s, when in EVENT.items():
    q = [r for r in P if r["system"] == s and r["deep_enough"] == "1"]
    ev = [r for r in q if r["start_ut"].startswith(when)]
    no = sorted((r for r in q if r not in ev), key=lambda r: -float(r["signal_to_noise"]))
    print(f"{s}: {len(q)} plates deep enough; outburst plates:")
    for r in sorted(ev, key=lambda r: r["start_ut"]):
        print(f"   {r['plate']} {r['start_ut']} S/N {float(r['signal_to_noise']):.1f} B {r['B_equivalent'] or '-'} blank positions as high {r['blank_positions_as_high']}/{r['blank_positions']}")
    print(f"   highest S/N on the other {len(no)}: {no[0]['plate']} {no[0]['start_ut'][:10]} {float(no[0]['signal_to_noise']):.1f}")

def cdf(n, m):
    return sum(math.exp(-m) * m**i / math.factorial(i) for i in range(n + 1))
def solve(f, target, lo=1e-6, hi=100.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > target else (lo, mid)
    return lo
R = list(csv.DictReader(open(os.path.join(H, "rate_exposure.csv"))))
nine = [r for r in R if r["key"] not in ("QZVul", "J0637")]
for name, n, col in (("any plate", 8, "yr_1night"), ("two nights", 6, "yr_2nights"), ("peaks 0.5 mag fainter", 8, "yr_faint"),
                     ("peaks 0.5 mag brighter", 8, "yr_bright"), ("fast decline", 8, "yr_fast"), ("slow decline", 8, "yr_slow")):
    T = sum(float(r[col]) for r in nine)
    lo, hi = solve(lambda m: 1 - 0 - (1 - cdf(n - 1, m)), .975), solve(lambda m: cdf(n, m), .025)
    print(f"rate, nine systems, {name}: {n} in {T:.0f} yr = 1 per {T/n:.0f} yr (95% {T/hi:.0f} to {T/lo:.0f})")
