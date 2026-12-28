"""Recompute the quoted numbers from the attached tables (standard Python only).

Run from the repository root:  python3 findings/code/k-dwarf-one-off-infrared-burst-2016/recompute.py
"""
import csv, math, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(HERE, n))))
med = st.median

V = rd("visits.csv")
quiet = [v for v in V if float(v["mjd"]) < 57480]   # the four visits before the burst
after = [v for v in V if float(v["mjd"]) > 58200]
burst = [v for v in V if 57480 <= float(v["mjd"]) <= 58200]
q1, q2 = med(float(v["w1_mag"]) for v in quiet), med(float(v["w2_mag"]) for v in quiet)
print(f"level before the burst: W1 {q1:.3f}, W2 {q2:.3f} mag from {len(quiet)} visits")
print(f"level after it ({len(after)} visits, 2018.4-2024.5): W1 {med(float(v['w1_mag']) for v in after):.3f}, W2 {med(float(v['w2_mag']) for v in after):.3f}, W2 scatter {st.pstdev(float(v['w2_mag']) for v in after):.3f} mag")
F1 = lambda m: 309.54 * 10 ** (-.4 * m) * 1e3   # mJy
F2 = lambda m: 171.787 * 10 ** (-.4 * m) * 1e3
h, k, c = 6.626e-34, 1.381e-23, 2.998e8
B = lambda l, T: (c / l) ** 3 / math.expm1(h * c / (l * k * T))
def colour_temp(ratio):  # added flux W2 / W1 -> blackbody temperature
    lo, hi = 150., 4000.
    for _ in range(60):
        mid = (lo + hi) / 2
        if B(4.6028e-6, mid) / B(3.3526e-6, mid) > ratio: lo = mid
        else: hi = mid
    return lo
for v in burst:
    a1, a2 = F1(float(v["w1_mag"])) - F1(q1), F2(float(v["w2_mag"])) - F2(q2)
    t = f"{colour_temp(a2 / a1):.0f} K" if a1 > 0 else "-"
    print(f"  {v['year']}: W1 {100 * (10 ** (.4 * (q1 - float(v['w1_mag']))) - 1):+.0f} %, W2 {100 * (10 ** (.4 * (q2 - float(v['w2_mag']))) - 1):+.0f} % (+-{92.1 * float(v['w2_err']):.0f}), added {a1:.2f} and {a2:.2f} mJy, colour temperature {t}")

G = [g for g in rd("gaia_dr4_epochs.csv") if not 57148 < float(g["mjd"]) < 57158]
g_all = [float(g["g_mag"]) for g in G]
g_ev = [float(g["g_mag"]) for g in G if 57480 <= float(g["mjd"]) <= 58200]
g_out = [float(g["g_mag"]) for g in G if not 57480 <= float(g["mjd"]) <= 58200]
print(f"Gaia G: {len(g_all)} transits {min(float(g['mjd']) for g in G):.0f}-{max(float(g['mjd']) for g in G):.0f}; median during burst {med(g_ev):.3f} (n={len(g_ev)}), outside {med(g_out):.3f}; full range {min(g_all):.3f}-{max(g_all):.3f}")

S = rd("spherex.csv")
def band(lo, hi, cen):
    x = [float(s["flux_mjy"]) * (float(s["wavelength_um"]) / cen) ** 2 for s in S if lo < float(s["wavelength_um"]) < hi]
    return med(x), len(x)
s1, n1 = band(2.95, 3.75, 3.35); s2, n2 = band(4.15, 5.0, 4.6)
print(f"SPHEREx 2025-26 over the pre-burst NEOWISE level: 3.4 micron {s1 / F1(q1):.2f} (n={n1}), 4.6 micron {s2 / F2(q2):.2f} (n={n2})")

C = rd("comparison_stars.csv")
o = sorted(float(x["w2_brightening_mag"]) for x in C if x["is_target"] == "0")
t = [float(x["w2_brightening_mag"]) for x in C if x["is_target"] == "1"]
print(f"comparison stars 250-450 arcsec from the bright neighbour: {len(o)}, median change {med(o):+.3f} mag, largest {o[-1]:+.3f}; target {t[0]:+.3f}")

E = rd("exposures.csv")
ev = [e for e in E if 57480 <= float(e["mjd"]) <= 58200 and e["w2sigmpro"]]
clean = [float(e["w2mpro"]) for e in ev if e["cc_flags"] == "0000"]; flagged = [float(e["w2mpro"]) for e in ev if e["cc_flags"] != "0000"]
print(f"burst exposures: W2 median {med(clean):.3f} in {len(clean)} unflagged and {med(flagged):.3f} in {len(flagged)} flagged frames")
