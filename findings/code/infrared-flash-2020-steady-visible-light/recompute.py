"""Recompute the quoted numbers from the attached tables (standard Python only).

Run from the repository root:  python3 findings/code/infrared-flash-2020-steady-visible-light/recompute.py
"""
import csv, datetime, math, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(HERE, n))))
med = st.median
date = lambda m: (datetime.date(1858, 11, 17) + datetime.timedelta(days=int(m))).isoformat()
PC, LSUN, SB = 3.086e16, 3.828e26, 5.670e-8
DIST = 1000 / 1.156   # pc, Gaia DR4 parallax

V = rd("visits.csv")
pre = [v for v in V if float(v["mjd"]) < 59100]
q1, q2 = med(float(v["w1_mag"]) for v in pre), med(float(v["w2_mag"]) for v in pre)
print(f"level before the flash ({len(pre)} visits, {pre[0]['year']}-{pre[-1]['year']}): W1 {q1:.3f}, W2 {q2:.3f} mag; W2 scatter {st.pstdev(float(v['w2_mag']) for v in pre):.3f}")
F1 = lambda m: 309.54 * 10 ** (-.4 * m) * 1e3   # mJy
F2 = lambda m: 171.787 * 10 ** (-.4 * m) * 1e3
h, k, c = 6.626e-34, 1.381e-23, 2.998e8
B = lambda l, T: 2 * h * (c / l) ** 3 / c ** 2 / math.expm1(h * c / (l * k * T))
def colour_temp(ratio):
    lo, hi = 150., 4000.
    for _ in range(60):
        mid = (lo + hi) / 2
        if B(4.6028e-6, mid) / B(3.3526e-6, mid) > ratio: lo = mid
        else: hi = mid
    return lo
for v in V:
    if float(v["mjd"]) < 59100: continue
    a1, a2 = F1(float(v["w1_mag"])) - F1(q1), F2(float(v["w2_mag"])) - F2(q2)
    s = ""
    if a1 > .3 and a2 > .3:
        T = colour_temp(a2 / a1); area = a2 * 1e-29 / B(4.6028e-6, T) * (DIST * PC) ** 2
        s = f", {T:.0f} K, dust luminosity {4 * area * SB * T ** 4 / LSUN:.2f} Lsun"
    print(f"  {v['year']} ({date(float(v['mjd']))}): W1 x{10 ** (.4 * (q1 - float(v['w1_mag']))):.2f}, W2 x{10 ** (.4 * (q2 - float(v['w2_mag']))):.2f}, added {a1:.1f} and {a2:.1f} mJy{s}")
print(f"last quiet visit {date(float(pre[-1]['mjd']))}")

Z = rd("ztf.csv")
for f in ("zg", "zr"):
    x = [(float(z["mjd"]), float(z["mag"])) for z in Z if z["filter"] == f]
    m = med(v for _, v in x); sd = 1.4826 * med(abs(v - m) for _, v in x)
    w = [(t, v) for t, v in x if 58950 < t < 59800]
    near = [v for t, v in x if 59130 < t < 59230]
    print(f"ZTF {f}: {len(x)} points, median {m:.3f}, scatter {sd:.3f}; 2020.3-2022.6: {len(w)} points, range {min(v for _, v in w) - m:+.3f} to {max(v for _, v in w) - m:+.3f}; within 50 d of the flash visit: {len(near)} points, median {med(near) - m:+.3f}; last point before the flash visit {date(max(t for t, _ in x if t < 59161))}, first after {date(min(t for t, _ in x if t > 59161))}")

G = [float(g["g_mag"]) for g in rd("gaia_dr4_epochs.csv") if not 57148 < float(g["mjd"]) < 57158]
print(f"Gaia DR4 G (2014.6-2020.0): {len(G)} transits, median {med(G):.3f}, range {min(G):.3f}-{max(G):.3f}")

S = rd("spherex.csv")
def band(lo, hi, cen, t0, t1):
    x = [float(s["flux_mjy"]) * (float(s["wavelength_um"]) / cen) ** 2 for s in S if lo < float(s["wavelength_um"]) < hi and t0 <= float(s["mjd"]) < t1]
    return (med(x), 1.253 * 1.4826 * med(abs(v - med(x)) for v in x) / math.sqrt(len(x)), len(x)) if len(x) > 4 else (float("nan"), float("nan"), len(x))
for a, b in ((60750, 60900), (60900, 61080), (61080, 61270), (61270, 61450)):
    k_, w1_, w2_ = band(2.03, 2.29, 2.16, a, b), band(2.95, 3.75, 3.35, a, b), band(4.15, 5.0, 4.6, a, b)
    print(f"SPHEREx {date(a)[:7]} to {date(b)[:7]}: 2.2 micron {k_[0]:.2f} mJy (n={k_[2]}), 3.4 micron {w1_[0] / F1(q1):.2f} x old level (+-{w1_[1] / F1(q1):.2f}, n={w1_[2]}), 4.6 micron {w2_[0] / F2(q2):.2f} x (+-{w2_[1] / F2(q2):.2f}, n={w2_[2]})")

C = rd("comparison_stars.csv")
t = next(x for x in C if x["is_target"] == "1"); o = [x for x in C if x["is_target"] == "0"]
f = lambda k: [float(x[k]) for x in o]
print(f"photocentre at the flash visit: target {float(t['shift_east_arcsec']):+.3f} E {float(t['shift_north_arcsec']):+.3f} N; {len(o)} comparison stars median {med(f('shift_east_arcsec')):+.3f} {med(f('shift_north_arcsec')):+.3f}, scatter {1.4826 * med(abs(v - med(f('shift_east_arcsec'))) for v in f('shift_east_arcsec')):.3f} {1.4826 * med(abs(v - med(f('shift_north_arcsec'))) for v in f('shift_north_arcsec')):.3f}")
print(f"W2 change at the flash visit: target {float(t['w2_brightening_mag']):+.3f} mag; comparison stars median {med(f('w2_brightening_mag')):+.3f}, largest {max(f('w2_brightening_mag')):+.3f}")
E = [e for e in rd("exposures.csv") if 59140 < float(e["mjd"]) < 59180 and e["w2sigmpro"]]
t = sorted(float(e["mjd"]) for e in E); w = [float(e["w2mpro"]) for e in E]
print(f"flash visit: {len(E)} exposures over {t[-1] - t[0]:.1f} days, W2 {min(w):.2f} to {max(w):.2f}, flags {sorted(set(e['cc_flags'] for e in E))}, first half {med(w[:len(w)//2]):.3f}, second half {med(w[len(w)//2:]):.3f}")
