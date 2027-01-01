"""Recomputes the numbers of the entry from the tables beside it. Needs numpy. A few seconds."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
ok = True
for name, label in (("slits_pal2.csv", "Palomar 2, 2008-08-03"), ("slits_m2.csv", "M2 (NGC 7089), 2014-05-28")):
    s = [r for r in rd(name) if r["member"] == "1"]
    v = np.array([float(r["v_topocentric"]) for r in s]); c = float(s[0]["heliocentric_correction"])
    print("%s: %d stars, as observed median %.1f; correction %+.2f; heliocentric median %.1f, mean %.1f +/- %.1f (sd %.1f)"
          % (label, len(v), np.median(v), c, np.median(v) + c, v.mean() + c, v.std(ddof=1) / len(v) ** .5, v.std(ddof=1)))
    if name == "slits_pal2.csv":
        ok &= abs(np.median(v) + c + 112.6) < .2 and abs(np.median(v) + 135.97) < 3
    else:
        ok &= abs(np.median(v) + c + 3.78) < 3

g = [r for r in rd("gaia_dr4.csv") if r["pmra"] and abs(float(r["pmra"]) - 1.1) < .3 and abs(float(r["pmdec"]) + 1.5) < .3 and float(r["r_arcmin"]) < 5]
v = np.array([float(r["radial_velocity"]) for r in g]); e = np.array([float(r["radial_velocity_error"]) for r in g])
w = e ** -2; m = (w * v).sum() / w.sum(); em = w.sum() ** -.5
chi = lambda x: (((v - x) / e) ** 2).sum()
print("Gaia DR4 RVS: %d stars, weighted mean %.1f +/- %.1f; chi-square %.0f at the mean, %.0f at -111.7, %.0f at -135.97" % (len(v), m, em, chi(m), chi(-111.7), chi(-135.97)))
print("distance from -135.97: %.1f of the formal errors" % ((m + 135.97) / em))
ok &= len(v) == 9 and abs(m + 108.6) < .2

d = np.array([float(r["geha_kms"]) - float(r["baumgardt_table_kms"]) for r in rd("other_clusters.csv")])
print("other table: %d clusters with a Geha velocity; median difference %.1f; within 3 km/s %d, within 6 km/s %d; largest %.1f" % (len(d), np.median(d), (abs(d) < 3).sum(), (abs(d) < 6).sum(), d.max()))
ok &= len(d) == 32 and (abs(d) < 6).sum() == 31

# Star by star: the table's own star list (all Keck stars at MJD 54681.62) against our slits
q = [r for r in rd("listed_stars.csv") if r["used"] == "1" and r["member"] == "1"]
x = np.array([float(r["v_listed"]) - float(r["v_topocentric_ours"]) for r in q])
print("same stars: %d; listed minus ours as observed: median %+.1f, mean %+.1f +/- %.1f (a corrected list would give +24.85)" % (len(x), np.median(x), x.mean(), x.std(ddof=1) / len(x) ** .5))
ok &= len(x) == 11 and abs(np.median(x) - 4.7) < .1

# Other clusters in the same star lists, night by night (5 or more member stars; Omega Centauri left out)
n = rd("other_nights.csv"); x = np.array([abs(float(r["difference_kms"])) for r in n])
print("other clusters: %d nights in %d clusters; %d differ by over 10 km/s, largest %.1f" % (len(n), len({r["cluster"] for r in n}), (x > 10).sum(), x.max()))
ok &= x.max() < 13

# Gaia DR4 at the same signal strength in six clusters of known velocity (5 km/s added to each error)
near = 0
for k in sorted({r["cluster"] for r in rd("gaia_controls.csv")}):
    s = [r for r in rd("gaia_controls.csv") if r["cluster"] == k]
    v = np.array([float(r["radial_velocity"]) for r in s]); w = 1 / (np.array([float(r["radial_velocity_error"]) for r in s]) ** 2 + 25)
    x = (w * v).sum() / w.sum() - float(s[0]["table_kms"]); near += abs(x) < 6
    print("Gaia control %s: %d stars, %+.1f +/- %.1f from the table" % (k, len(s), x, w.sum() ** -.5))
ok &= near == 5

# Orbit: 10 Gyr leapfrog in a copy of Bovy (2015) MWPotential2014 (bulge, Miyamoto-Nagai disc, NFW halo)
R0, V0, Z0, VSUN = 8.122, 229.0, 0.0208, np.array([12.9, 245.6, 7.78])
A = np.array([[-0.0548755604, -0.8734370902, -0.4838350155], [0.4941094279, -0.4448296300, 0.7469822445], [-0.8676661490, -0.1980763734, 0.4559837762]])
rr = np.linspace(1e-4, 12, 200000); mass = np.cumsum(rr ** 0.2 * np.exp(-(rr / 1.9) ** 2)); mass /= mass[-1]


def parts(x):
    R2 = x[0] ** 2 + x[1] ** 2; z = x[2]; r = np.sqrt(R2 + z * z)
    bulge = -np.interp(r, rr, mass) * x / r ** 3
    B = np.sqrt(z * z + 0.28 ** 2); D = (R2 + (3.0 + B) ** 2) ** 1.5
    disc = -np.array([x[0], x[1], z * (3.0 + B) / B]) / D
    halo = -(np.log(1 + r / 16) - (r / 16) / (1 + r / 16)) * x / r ** 3
    return bulge, disc, halo


x0 = np.array([R0, 0, 0.])
amp = [f * V0 ** 2 / R0 / -p[0] for f, p in zip((0.05, 0.60, 0.35), parts(x0))]
acc = lambda x: sum(a * p for a, p in zip(amp, parts(x)))


def orbits(rv, erv, n=400, seed=1):
    rng = np.random.default_rng(seed)
    ra, dec = np.radians(71.52462), np.radians(31.38150)
    dist = rng.normal(26.17, 1.28, n); pmra = rng.normal(1.229, 0.054, n); pmde = rng.normal(-1.533, 0.043, n); vr = rng.normal(rv, erv, n)
    dist[0], pmra[0], pmde[0], vr[0] = 26.17, 1.229, -1.533, rv
    u = np.array([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)])
    ea = np.array([-np.sin(ra), np.cos(ra), 0]); ed = np.array([-np.sin(dec) * np.cos(ra), -np.sin(dec) * np.sin(ra), np.cos(dec)])
    x = (A @ u)[:, None] * dist
    v = (A @ u)[:, None] * vr + (A @ ea)[:, None] * (4.74047 * pmra * dist) + (A @ ed)[:, None] * (4.74047 * pmde * dist)
    x = x + np.array([-R0, 0, Z0])[:, None]; v = v + VSUN[:, None]
    Lz = np.abs(x[0] * v[1] - x[1] * v[0]); vR = (x[0] * v[0] + x[1] * v[1]) / np.hypot(x[0], x[1])
    k, dt = 1.022712165, 0.001
    lo = hi = np.linalg.norm(x, axis=0); a = acc(x)
    for i in range(10000):
        v = v + 0.5 * dt * k * a; x = x + dt * k * v; a = acc(x); v = v + 0.5 * dt * k * a
        r = np.linalg.norm(x, axis=0); lo = np.minimum(lo, r); hi = np.maximum(hi, r)
    return {"radial velocity about the Galaxy, km/s": vR, "Lz, kpc km/s": Lz, "nearest approach, kpc": lo, "farthest point, kpc": hi}


old, new = orbits(-135.97, 1.55), orbits(-111.7, 1.3)
for key in old:
    out = []
    for o in (old, new):
        lo16, mid, hi84 = np.percentile(o[key], [16, 50, 84])
        out.append("%.1f (16-84%%: %.1f to %.1f)" % (o[key][0], lo16, hi84))
    print("%s: with -135.97 %s; with -111.7 %s" % (key, out[0], out[1]))
print("ALL CHECKS PASS" if ok else "A CHECK FAILED")
raise SystemExit(0 if ok else 1)
