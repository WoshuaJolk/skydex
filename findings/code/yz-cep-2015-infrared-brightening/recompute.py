"""Recompute the quoted numbers from the attached tables (standard Python only).

Run from the repository root:  python3 findings/code/yz-cep-2015-infrared-brightening/recompute.py
"""
import csv, math, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(HERE, n))))
med = st.median
year = lambda m: 2000 + (m - 51544.5) / 365.25

V = rd("visits.csv")
pre = [v for v in V if float(v["mjd"]) < 57300]
q1, q2 = med(float(v["w1_mag"]) for v in pre), med(float(v["w2_mag"]) for v in pre)
print(f"level before the jump ({len(pre)} visits, {pre[0]['year']}-{pre[-1]['year']}): W1 {q1:.3f}, W2 {q2:.3f} mag")
F1 = lambda m: 309.54 * 10 ** (-.4 * m) * 1e3   # mJy
F2 = lambda m: 171.787 * 10 ** (-.4 * m) * 1e3
h, k, c = 6.626e-34, 1.381e-23, 2.998e8
B = lambda l, T: (c / l) ** 3 / math.expm1(h * c / (l * k * T))
def colour_temp(ratio):
    lo, hi = 150., 4000.
    for _ in range(60):
        mid = (lo + hi) / 2
        if B(4.6028e-6, mid) / B(3.3526e-6, mid) > ratio: lo = mid
        else: hi = mid
    return lo
for v in V:
    if float(v["mjd"]) < 57300: continue
    a1, a2 = F1(float(v["w1_mag"])) - F1(q1), F2(float(v["w2_mag"])) - F2(q2)
    t = f"{colour_temp(a2 / a1):.0f} K" if a1 > 0.5 else "-"
    print(f"  {v['year']}: W1 {100 * (10 ** (.4 * (q1 - float(v['w1_mag']))) - 1):+.0f} %, W2 {100 * (10 ** (.4 * (q2 - float(v['w2_mag']))) - 1):+.0f} % (+-{92.1 * float(v['w2_err']):.0f}), added {a1:.1f} and {a2:.1f} mJy, {t}")

G = [(float(g["mjd"]), float(g["g_mag"]), float(g["bp_mag"] or "nan") - float(g["rp_mag"] or "nan")) for g in rd("gaia_dr4_epochs.csv") if not 57148 < float(g["mjd"]) < 57158]
base = med(g[1] for g in G if g[0] < 57295); col = med(g[2] for g in G if g[0] < 57295 and g[2] == g[2])
print(f"Gaia G before 2015.73: median {base:.3f}, range {min(g[1] for g in G if g[0] < 57295):.3f}-{max(g[1] for g in G if g[0] < 57295):.3f} (n={sum(g[0] < 57295 for g in G)}), BP-RP {col:.3f}")
for g in G:
    if 57295 <= g[0] < 57480: print(f"  {year(g[0]):.3f} (MJD {g[0]:.1f}): {g[1] - base:+.3f} mag, BP-RP {g[2] - col:+.3f}")
late = [g for g in G if g[0] >= 57480]
print(f"after 2016.25: {len(late)} transits, {sum(g[1] - base > .05 for g in late)} fainter than normal by > 0.05 mag, deepest {max(g[1] for g in late) - base:+.3f}, last transit {year(late[-1][0]):.2f}")

S = rd("spherex.csv")
def band(lo, hi, cen, t0=0, t1=1e9):
    x = [float(s["flux_mjy"]) * (float(s["wavelength_um"]) / cen) ** 2 for s in S if lo < float(s["wavelength_um"]) < hi and t0 <= float(s["mjd"]) < t1]
    return med(x), len(x)
print(f"SPHEREx 2025-26 over the pre-jump level: 3.4 micron {band(2.95, 3.75, 3.35)[0] / F1(q1):.2f}, 4.6 micron {band(4.15, 5.0, 4.6)[0] / F2(q2):.2f}")
for a, b in ((60800, 60940), (60940, 61120), (61120, 61300)):
    m, n = band(4.15, 5.0, 4.6, a, b)
    print(f"  4.6 micron, MJD {a}-{b}: {m:.1f} mJy (n={n})")

C = rd("centroid.csv")
f = lambda r, k: float(r[k])
ev = [r for r in C if 57300 < f(r, "mjd") < 58200]; late = [r for r in C if f(r, "mjd") >= 58200]
for name, R in (("2015.99-2017.96", ev), ("2018.5-2024.5", late)):
    n = len(R)
    print(f"photocentre shift {name}: {st.mean(f(r, 'target_dra_arcsec') for r in R):+.3f} E, {st.mean(f(r, 'target_ddec_arcsec') for r in R):+.3f} N arcsec (+-{st.mean(f(r, 'target_err_arcsec') for r in R) / math.sqrt(n):.3f}); "
          f"{C[0]['n_comparison']}+ comparison stars: {st.mean(f(r, 'comparison_median_dra') for r in R):+.3f}, {st.mean(f(r, 'comparison_median_ddec') for r in R):+.3f}, star-to-star scatter {st.mean(f(r, 'comparison_scatter_dra') for r in R):.3f}")
