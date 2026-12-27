"""Recomputes the counts, rates and ranges quoted in the entry from the tables beside this file. Python 3 only, under a second.
Taken from our studies and not recomputed: how long the flare search would have to run to see the same with nothing missed (1.48 years, from planted flares),
the known cases that the switch search finds (20 of 55), the ranges that include the errors of these two, and all rates of others."""
import csv, math, os
D = os.path.dirname(os.path.abspath(__file__)); T = lambda n: list(csv.DictReader(open(os.path.join(D, n))))
def exact(n, p=0.025):
    """exact 95% range of a count (Poisson)"""
    cdf = lambda k, m: sum(math.exp(-m + i * math.log(m) - math.lgamma(i + 1)) for i in range(k + 1)) if m > 0 else 1.0
    def solve(f, a=1e-9, b=200.0):
        for _ in range(200):
            c = (a + b) / 2; a, b = (c, b) if f(c) else (a, c)
        return a
    return (solve(lambda m: 1 - cdf(n - 1, m) < p) if n else 0.0), solve(lambda m: cdf(n, m) > p)

F = T('flares.csv'); GAL = 204720; YEARS = 1.48
main = [r for r in F if r['main_count'] == '1']; early = [r for r in F if r['too_early_to_say'] == '1' and not r['why_not_or_note'].startswith(('light not', 'earlier', 'ROSAT'))]
lo, hi = exact(len(main)); k = 1e5 / (GAL * YEARS)
print(f"Flares: {len(main)} of {len(F)} galaxies whose light curves passed; {len(early)} more too early to call")
print(f"  rate {len(main) * k:.2f} per 100,000 galaxies and year, from the count alone {lo * k:.2f} to {hi * k:.2f}; one galaxy every {1e5 / (len(main) * k):,.0f} years")
print(f"  only centers without a listed sign of activity: {sum(r['quiet_before_count'] == '1' for r in F)}")

S = T('switches.csv'); on = sum(r['switched'] == 'on' for r in S); COMPARED = 48560
print(f"Switches: {len(S)} seen, {on} on, {len(S) - on} off; published before by others: {sum('change in no list' not in r['who_knew_it'] and 'change of the lines in no list' not in r['who_knew_it'] for r in S)}")
true = len(S) * 55 / 20; print(f"  found 20 of 55 known cases, so about {true:.0f} in truth, one center in {COMPARED / true:,.0f}")
from datetime import date
y = sorted((date.fromisoformat(r['new_day']) - date.fromisoformat(r['old_day'])).days / 365.25 for r in S); print(f"  years between the two spectra of the 13: {y[0]:.1f} to {y[-1]:.1f}")
for name, n, m in (('listed as active, broad lines', 7, 562), ('listed as active, sharp lines only', 4, 1518), ('not in the list', 2, 46476)):
    a, b = exact(n); print(f"  {name}: {n} of {m:,}, one in {m / n:,.0f} ({m / b:,.0f} to {m / a:,.0f})")

print("Light of the six at 4.6 micrometers, brightest visit from 2021 on against the middle of 2014 to 2020:")
for g in dict.fromkeys(r['pgc'] for r in T('light_six.csv')):
    R = [(float(r['year']), float(r['w2_mag'])) for r in T('light_six.csv') if r['pgc'] == g and r['w2_mag'] != 'nan']
    q = sorted(m for t, m in R if 2014 <= t < 2021); q = (q[(len(q) - 1) // 2] + q[len(q) // 2]) / 2
    print(f"  PGC {g}: {max(10 ** (-0.4 * (m - q)) for t, m in R if t >= 2021):.1f} times")
