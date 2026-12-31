"""Recomputes the numbers in catalog.csv from the plates and tess files, and writes lead_star.csv for the chart. Needs numpy. About a minute.

1. TESS: refit the eclipse depth at the catalogued date and length, with a separate quadratic for each stretch of data.
2. Gaia: date on which the orbit puts the giant in front, carried to the TESS date, against the eclipse seen by TESS.
3. Plates: are the plates faint at the TESS date? Every period within 4 sigma of Gaia's is tried. The same test at 30 other
   places in the orbit is the control."""
import csv, os
import numpy as np

H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(H, f))))
cat = rd("catalog.csv"); pl = rd("plates.csv") + rd("plates_2.csv"); te = rd("tess.csv") + rd("tess_2.csv")   # stars 16 to 23 are in the _2 files
shape = lambda x, T, e: np.clip((T / 2 - abs(x)) / e, 0, 1)


def score(t, m, T0, P, T):
    x = ((t - T0) / P + .5) % 1 * P - P / 2; i = abs(x) < max(T, .5) / 2 * .95; cyc = len(set(np.round((t[i] - T0) / P)))
    if i.sum() < 4 or cyc < 3: return 0, 0, 0, 0
    ph = 2 * np.pi * (t - T0) / P; o = abs(x) >= T * .6
    X = np.c_[np.ones(len(t)), np.cos(ph), np.sin(ph), np.cos(2 * ph), np.sin(2 * ph)]   # the giant's own slow wave
    q = m - X @ np.linalg.lstsq(X[o], m[o], rcond=None)[0]; s = 1.48 * np.median(abs(q[o])); q = np.clip(q, -4 * s, 8 * s)
    return q[i].mean() / (s * 1.1 / np.sqrt(i.sum())), np.median(q[i]), int(i.sum()), cyc


for c in cat:
    P0, eP, P, T, e, T0 = (float(c[k]) for k in ("gaia_period_d", "gaia_period_err_d", "period_d", "tess_length_d", "tess_edge_d", "tess_mid_bjd"))
    r = [q for q in te if q["no"] == c["no"]]; A = []; y = []; col = 0; cols = []
    half = min(7, P / 3 if P > 25 else 3.3) if P < 80 else max(12, 1.1 * T)
    for sec in sorted({q["sector"] for q in r}):
        t = np.array([float(q["bjd"]) for q in r if q["sector"] == sec]); m = np.array([float(q["mag"]) for q in r if q["sector"] == sec])
        x = (t - T0 + P / 2) % P - P / 2; g = np.cumsum(np.r_[0, np.diff(t) > .4])
        for k in np.unique(g):
            j = (g == k) & (abs(x) < half)
            if j.sum() > 18: cols.append((x[j], m[j]))
    n = sum(len(a) for a, _ in cols); X = np.zeros((n, 1 + 3 * len(cols))); y = np.concatenate([b for _, b in cols]); a = 0
    for k, (x, _) in enumerate(cols):
        X[a:a + len(x), 0] = shape(x, T, e); X[a:a + len(x), 1 + 3 * k:4 + 3 * k] = np.vander((x - x.mean()) / 7, 3); a += len(x)
    dep = np.linalg.lstsq(X, y, rcond=None)[0][0]
    tg = float(c["gaia_giant_in_front_bjd"]); dg = T0 - tg - np.round((T0 - tg) / P0) * P0
    v = np.array([(float(q["jd"]), float(q["mag"])) for q in pl if q["no"] == c["no"]]); t, m = v.T
    st = T / 5 / ((T0 - t.min()) / P0); k = int(min(np.ceil(4 * eP / st), 3000)); Ps = P0 + np.arange(-k, k + 1) * st
    f = lambda sh: max((score(t, m, T0 + sh * P0, p, T) + (p,) for p in Ps), key=lambda z: z[0])
    b = f(0); ctl = max(f(s)[0] for s in np.r_[np.arange(.12, .40, .02), np.arange(.60, .89, .02)])
    print(f"{c['no']:>2} {c['name']:<24} TESS depth {dep:.3f} (catalog {c['tess_depth_mag']}); TESS minus Gaia {dg:+.1f} d; "
          f"plates: {b[1]:.2f} mag on {b[2]} plates in {b[3]} cycles, P {b[4]:.3f}, score {b[0]:.1f}, best control {ctl:.1f}")

c = next(c for c in cat if c["name"] == "GSC 03672-00715"); P, T0 = float(c["period_d"]), float(c["tess_mid_bjd"])
v = np.array([(float(q["jd"]), float(q["mag"])) for q in pl if q["no"] == c["no"]]); x = (v[:, 0] - T0 + P / 2) % P - P / 2
j = abs(x) < 20; j[abs(x) < 12] = True; x, m = x[j], v[j, 1]; m = m - np.median(m[abs(x) > 5])
tt = np.array([(float(q["bjd"]) - T0, float(q["mag"])) for q in te if q["no"] == c["no"]])[::4]
with open(os.path.join(H, "lead_star.csv"), "w", newline="") as h:
    w = csv.writer(h); w.writerow(["days", "plate", "tess", "median"])
    for a, b in sorted(zip(x, m)): w.writerow([f"{a:.2f}", f"{b:.2f}", "", ""])
    for a, b in tt: w.writerow([f"{a:.2f}", "", f"{b:.3f}", ""])
    for a in np.arange(-20, 20, 1.):
        k = (x >= a) & (x < a + 1)
        if k.sum() > 4: w.writerow([a + .5, "", "", f"{np.median(m[k]):.3f}"])
