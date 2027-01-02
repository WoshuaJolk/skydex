"""Separate check of the 59 periastron dates, and a search for errors of another kind. Needs numpy and scipy, under a minute.
Run from the repository root. Shares no code with the parent's reproduce.py, which shifts all dates together; here each planet is fitted alone."""
import collections, csv, math, os, random
import numpy as np
from scipy.optimize import lsq_linear
here = os.path.dirname(os.path.abspath(__file__)); up = os.path.join(here, *[".."] * 4, "code", "exoplanet-archive-periastron-dates-wrong-decade")
read = lambda d, f: list(csv.DictReader(open(os.path.join(d, f), encoding="utf8"))); num = lambda s: float(s) if s else 0.0
wrap = lambda x: (x + .5) % 1 - .5
DATES = read(up, "dates.csv"); ARCH = read(here, "archive_dates.csv"); key = lambda n, t: (n, round(float(t), 2))
row = {key(r["planet"], r["date_jd"]): r for r in ARCH}; bad = {key(d["planet"], d["listed_jd"]) for d in DATES}
print(f"1. Archive: {len(ARCH)} dates; listed values found again: {sum(k in row for k in bad)} of {len(DATES)}; in the composite table: {sum(row[k]['in_composite_table'] == '1' for k in bad)}")

def shape(t, P, T, e, w):
    M = (2 * np.pi * (t - T) / P + np.pi) % (2 * np.pi) - np.pi; lo, hi = np.full_like(M, -np.pi), np.full_like(M, np.pi)
    for _ in range(46): m = (lo + hi) / 2; f = m - e * np.sin(m) - M; lo, hi = np.where(f < 0, m, lo), np.where(f < 0, hi, m)
    E = (lo + hi) / 2; return np.cos(2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2)) + w) + e * np.cos(w)
def misfit(t, v, s, pl, T, base):
    """chi-squared with amplitudes (not negative), zero points and a trend free"""
    A = np.column_stack([shape(t, p["P"], x, p["e"], p["w"]) for p, x in zip(pl, T)] + [base]) / s[:, None]
    return 2 * lsq_linear(A, v / s, bounds=(np.r_[np.zeros(len(pl)), np.full(base.shape[1], -np.inf)], np.inf)).cost

# 2. each Ment et al. planet on its own: where in the orbit do the velocities put periastron?
V = collections.defaultdict(list); H = collections.defaultdict(list); out = []
for r in read(up, "velocities_ment2018.csv"): V[r["host"]].append([float(r[k]) for k in ("jd", "rv_m_s", "error_m_s")])
for d in DATES:
    if d["source"].startswith("Ment"):
        a = row[key(d["planet"], d["listed_jd"])]; H[d["planet"].rsplit(" ", 1)[0]].append(dict(n=d["planet"], P=num(a["period_days"]), e=num(a["eccentricity"]), w=np.radians(num(a["omega_deg"])), T=float(a["date_jd"]) - 10000))
for h, pl in H.items():
    t, v, s = np.array(V[h]).T; s = np.hypot(s, 3); base = np.column_stack([np.ones_like(t), (t - t.mean()) / 1000])
    for i, p in enumerate(pl):
        c = lambda x: misfit(t, v, s, pl, [q["T"] + (x * q["P"] if j == i else 0) for j, q in enumerate(pl)], base)
        g = np.arange(-50, 50) / 100; b = g[np.argmin([c(x) for x in g])]; g = b + np.arange(-10, 11) / 1000; b = g[np.argmin([c(x) for x in g])]
        out.append(dict(planet=p["n"], period_days=p["P"], velocities=len(t), listed=round(float(wrap(10000 / p["P"] - b)), 3), corrected=round(float(wrap(-b)), 3)))
w = csv.DictWriter(open(os.path.join(here, "planets.csv"), "w", newline=""), out[0], lineterminator="\n"); w.writeheader(); w.writerows(out)
n = lambda k, x: sum(abs(o[k]) <= x for o in out)
print(f"2. Velocities, {len(out)} planets fitted one at a time: within 0.01 orbit of periastron: {n('corrected', .0105)} corrected, {n('listed', .0105)} as listed; within 0.1: {n('corrected', .1)} and {n('listed', .1)}")
print("   corrected date off by more than 0.01 orbit:", [(o["planet"], o["corrected"], o["velocities"]) for o in out if abs(o["corrected"]) > .0105])
q = [o for o in out if o["period_days"] < 7 and o["velocities"] > 7]; print(f"   largest offset among {len(q)} planets with periods under 7 days: {max(abs(o['corrected'] * o['period_days']) for o in q):.3f} d, so no half-day (MJD) slip")

# 3. dates of the same planets in other papers
pairs = collections.defaultdict(list)
for d in DATES:
    a = row[key(d["planet"], d["listed_jd"])]
    for b in ARCH:
        if b["planet"] != d["planet"] or b["source"] == a["source"] or key(b["planet"], b["date_jd"]) in bad or not (b["period_days"] and a["omega_deg"] and b["omega_deg"]): continue
        x = min((a, b), key=lambda r: num(r["period_error"]) or 9e9); P, sP = num(x["period_days"]), num(x["period_error"]); dw = (num(a["omega_deg"]) - num(b["omega_deg"])) / 360
        st = math.hypot(num(a["date_error_plus"]), num(b["date_error_plus"])) / P if max(num(a["eccentricity"]), num(b["eccentricity"])) > .3 else .03
        r = [(wrap(k / P - dw), math.hypot(st, k * sP / P ** 2)) for k in (float(d[c]) - float(b["date_jd"]) for c in ("corrected_jd", "listed_jd"))]
        if r[1][1] <= .12: pairs[d["planet"]].append((b["source"], *r))
ok = lambda r: abs(r[0]) < max(.1, 3 * r[1]); every = [x for v in pairs.values() for x in v]
print(f"3. Other papers: {len(pairs)} planets, {len(every)} comparisons; agree within 0.1 orbit or 3 sigma: {sum(ok(x[1]) for x in every)} corrected, {sum(ok(x[2]) for x in every)} as listed")
print("   still disagree:", [(k, x[0], round(x[1][0], 2)) for k, v in pairs.items() for x in v if not ok(x[1])])
for k in ("HD 219828 b", "HD 219828 c", "HD 79498 b"): print("  ", k, [(x[0], f"corrected {x[1][0]:+.3f} +- {x[1][1]:.3f}", f"listed {x[2][0]:+.3f} +- {x[2][1]:.3f}") for x in pairs[k]])

# 4. how sure is the quarter-orbit count?
E = [d for d in DATES if d["used_in_composite_table"] == "1" and d["status"] == "confirmed" and num(d["eccentricity"]) >= .1]; random.seed(1)
E = [(float(d["shift_days"]), num(row[key(d["planet"], d["listed_jd"])]["period_days"]), num(row[key(d["planet"], d["listed_jd"])]["period_error"])) for d in E]
S = sorted(sum(abs(wrap(a / random.gauss(P, sP))) > .25 for a, P, sP in E) for _ in range(20000)); print(f"4. Composite table, e >= 0.1: {sum(abs(wrap(a / P)) > .25 for a, P, _ in E)} of {len(E)} off by more than a quarter orbit; 95% range with period errors {S[500]} to {S[19500]}")
u = [(d["planet"], round(abs(float(d["shift_days"])) * num(row[key(d["planet"], d["listed_jd"])]["period_error"]) / float(d["period_days"]) ** 2, 2)) for d in DATES]; print("   orbit_fraction_off uncertain by more than 0.4 orbit:", [x for x in u if x[1] > .4])

# 5. odd dates in Luhn et al. 2019 that the parent left out
L = collections.defaultdict(list); O = collections.defaultdict(list); SH = (0, -15000, -10000, -5000, 5000, 10000, 15000); print("5. Luhn et al. 2019, share of velocity scatter unexplained, as listed / best of", SH[1:])
for r in read(here, "luhn2019_velocities.csv"): L[r["host"]].append(r)
for r in read(here, "luhn2019_orbits.csv"): O[r["host"]].append(dict(P=float(r["period_days"]), T=float(r["date_jd"]), e=float(r["eccentricity"]), w=np.radians(float(r["omega_deg"]))))
for h, r in L.items():
    t, v, s = np.array([[float(x[k]) for k in ("jd", "rv_m_s", "error_m_s")] for x in r]).T; s = np.hypot(s, 5); tel = sorted({x["telescope"] for x in r})
    base = np.column_stack([[float(x["telescope"] == k) for x in r] for k in tel] + [(t - t.mean()) / 1000]); c0 = misfit(t, v, s, [], [], base); c = [misfit(t, v, s, O[h], [p["T"] + o for p in O[h]], base) / c0 for o in SH]
    print(f"   {h}: {len(t)} velocities, {c[0]:.2f} / {min(c[1:]):.2f}")

# 6. one date printed for several planets
F = collections.defaultdict(list); hosts = collections.Counter(h for h, _ in {(r["host"], r["companion"]) for r in read(here, "feng2022_table3.csv")})
for r in read(here, "feng2022_table3.csv"): F[(r["host"], r["date_bjd_minus_2400000"], r["date_error_minus"], r["date_error_plus"])].append(r)
F = {k: v for k, v in F.items() if len({x["period_days"] for x in v}) > 1}; print(f"6. Feng et al. 2022, table 3: {len(F)} of {sum(c > 1 for c in hosts.values())} hosts with several companions repeat one date and both its errors")
for k, v in F.items():
    print("  ", k[0], k[1], f"-{k[2]} +{k[3]}", [(x["companion"], float(x["period_days"])) for x in v], "| archive, composite:", [(a["planet"], a["in_composite_table"]) for a in ARCH if a["source"].startswith("Feng et al. 2022") and abs(float(a["date_jd"]) - 2400000 - float(k[1])) < .001])
for p, src in (("HD 204313 b", "Xiao"), ("HD 183263 b", "Feng et al. 2015"), ("HD 217786 b", "Xiao"), ("HD 183263 c", "Feng et al. 2015"), ("HD 183263 c", "Bryan")):
    a, b = [next(r for r in ARCH if r["planet"] == p and r["source"].startswith(z)) for z in ("Feng et al. 2022", src)]; P = num(a["period_days"]); print(f"   {p} against {src}: {wrap((float(a['date_jd']) - float(b['date_jd'])) / P - (num(a['omega_deg']) - num(b['omega_deg'])) / 360):+.2f} orbit")
# 7. Fit epochs listed as periastron dates. Lee et al. 2006 (astro-ph/0512551): JD 2451185.1; Rein 2015 (arXiv 1501.00980): JD 2450983.83. Mean anomalies in degrees from those papers.
print("7. Fit epochs listed as periastron dates:")
for p, src, P, M in (("HD 82943 c", "Lee", 219.3, 353), ("HD 82943 b", "Lee", 441.2, 207), ("HD 128311 b", "Rein", 460.1, 259.2), ("HD 128311 c", "Rein", 910.7, 184.2)):
    a = next(r for r in ARCH if r["planet"] == p and r["source"].startswith(src)); off = abs(wrap(M / 360)); print(f"   {p}, {a['source']}: listed {a['date_jd']}, the paper's own angle puts periastron {off * P:.0f} d away ({off:.2f} orbit)")
