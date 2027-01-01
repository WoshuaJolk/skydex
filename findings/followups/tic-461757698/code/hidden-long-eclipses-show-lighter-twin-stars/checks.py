"""Checks on the fit: cycles, Gaia and ASAS-SN points it never saw, TESS clock, control positions, drift, next eclipses."""
import csv, glob, json, os
import numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import SkyCoord, get_body_barycentric
import astropy.units as u
import orbit as O
import phot as H
from scipy.optimize import least_squares, minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.environ.get("PARENT_TABLES") or os.path.join(HERE, *[".."] * 4, "code", "tic-461757698")
p = np.load(os.path.join(HERE, "best.npy"))
dB = O.phases(p)["dB"]
out = {}
fold = lambda t, c, P: (t - c + P / 2) % P - P / 2

print("1. Odd and even cycles (cycle 0 = short eclipse at BTJD 3080.879)")
g = [(r["source_id"], float(r["g_obs_time"]) - 1802.5, float(r["g_mag"])) for r in csv.DictReader(open(os.path.join(PARENT, "gaia.csv"))) if r["g_mag"]]
a = [(float(r["t"]) - 1802.5, float(r["flux"]), float(r["err"]), int(float(r["n"]))) for r in csv.DictReader(open(os.path.join(PARENT, "ground.csv")))]
A = np.array(a)
tab = {}
for name, off, half in (("A", 0, 2.0), ("B", dB, 6.0)):
    x = fold(A[:, 0], p[0] + off, p[1]) * 24
    n = np.round((A[:, 0] - p[0] - off) / p[1]).astype(int)
    k = np.abs(x) < half
    for par in (0, 1):
        j = k & (n % 2 == par)
        m = 1 - O.lost(p, A[j, 0])
        tab[name, par] = (int(j.sum()), len(set(n[j])), float(np.mean(A[j, 1])), float(np.mean(m)), float(np.std(A[j, 1] - m) / np.sqrt(max(j.sum(), 1))))
        print("  ASAS-SN %s within %.0f h, %s cycles: %d nights in %d cycles, mean flux %.3f, model %.3f, mean difference %+.3f +- %.3f" %
              (name, half, ("even", "odd")[par], tab[name, par][0], tab[name, par][1], tab[name, par][2], tab[name, par][3], tab[name, par][2] - tab[name, par][3], tab[name, par][4]))
out["parity"] = {f"{k[0]}{k[1]}": v for k, v in tab.items()}

print("2. Gaia G points inside eclipses, predicted by the TESS fit alone")
ids = "5998833190887565952"
G = np.array([(t, m) for s, t, m in g if s == ids])
base = np.median(G[:, 1][O.lost(p, G[:, 0]) < 1e-6])
fr = 10 ** (-.4 * (G[:, 1] - base))
L = O.lost(p, G[:, 0])
quiet = fr[L < 1e-6]
print("  outside eclipses: %d visits, scatter %.4f, lowest %.4f" % (len(quiet), 1.4826 * np.median(np.abs(quiet - 1)), quiet.min()))
out["gaia"] = []
for t, f, l in zip(G[:, 0], fr, L):
    if l > 1e-6 or f < .98:
        n = int(np.round((t - p[0] - dB) / p[1]))
        x = (t - p[0] - dB - n * p[1]) * 24
        out["gaia"].append([n, x, 1 - f, l])
        print("  cycle %+d (long eclipse), %+.2f h: Gaia loss %.3f, TESS model %.3f" % (n, x, 1 - f, l))
deep = O.lost(p, A[:, 0]) > .05
r = A[deep, 1] / np.median(A[~deep, 1]) - (1 - O.lost(p, A[deep, 0]))
print("  ASAS-SN nights with predicted loss over 5%%: %d, mean difference %+.4f, scatter %.4f" % (deep.sum(), r.mean(), r.std()))
out["asassn"] = [int(deep.sum()), float(r.mean()), float(r.std())]

print("3. TESS barycentre correction: file value (camera chip) against the star itself")
star = SkyCoord(231.79488 * u.deg, -47.588349 * u.deg).cartesian.xyz.value
out["clock"] = {}
for s in O.SEC:
    d = fits.open(glob.glob(os.path.join(HERE, "data", f"s{s}", "*.fits"))[0])[1].data
    t, c = np.array(d["TIME"], float), np.array(d["TIMECORR"], float)
    ok = np.isfinite(t) & (np.array(d["QUALITY"]) == 0)
    t, c = t[ok][:: max(1, ok.sum() // 40)], c[ok][:: max(1, ok.sum() // 40)]
    T = Time(2457000 + t - c, format="jd", scale="tdb")
    e = get_body_barycentric("earth", T).xyz.to(u.au).value
    want = star @ e * 499.004784
    out["clock"][s] = [float(np.min(want - c * 86400)), float(np.max(want - c * 86400))]
    print("  sector %d: star minus file %.1f to %.1f s" % (s, *out["clock"][s]))

print("4. Strength of every TESS eclipse against one common model (1 = as predicted, 0 = no eclipse)")
D, F = O.read()
O.scale_errors(D, F, p)
out["strength"] = []
for d in D:
    m = O.smeared(p, d["t"], d["w"]) * p[10 + O.SEC.index(d["key"][0])]
    X = np.stack([m, np.ones(len(m)), d["t"] - d["t"].mean()], -1) / d["e"][:, None]
    b = np.linalg.lstsq(X, d["y"] / d["e"], rcond=None)[0]
    s = np.sqrt(np.linalg.inv(X.T @ X)[0, 0])
    x = (d["t"] - p[0] - d["key"][2] * p[1] - (dB if d["key"][1] == "B" else 0)) * 24
    out["strength"].append([*d["key"], float(b[0]), float(s), float(x[m > 1].min()), float(x[m > 1].max())])
    print("  sector %d %s cycle %+d (%s): %.3f +- %.3f, eclipse covered %.1f to %.1f h" % (*d["key"], "odd" if d["key"][2] % 2 else "even", b[0], s, x[m > 1].min(), x[m > 1].max()))

print("5. Where the light vanishes: 3x3 centroid from the star, and control positions 4 to 7 pixels away")
Z = {s: H.load(s) for s in (38, 65)}
out["control"] = {}
for s, cyc in ((38, -23), (65, 0)):
    a = H.event(Z[s], "A", -22 if s == 38 else 0)
    b = H.event(Z[s], "B", cyc, a["psf"], H.MAXBG[s, "B"])
    amp = []
    r0 = np.hypot(H.xx - Z[s]["x"], H.yy - Z[s]["y"])
    for i in range(-6, 7):
        for j in range(-6, 7):
            r = np.hypot(i, j)
            if not (4 <= r <= 7 and 1 <= Z[s]["x"] + i <= 13 and 1 <= Z[s]["y"] + j <= 13):
                continue
            q = np.roll(np.roll(a["psf"], j, 0), i, 1)
            use = np.minimum(r0, np.hypot(H.xx - Z[s]["x"] - i, H.yy - Z[s]["y"] - j)) < 4
            X = np.stack([a["psf"], q, np.ones_like(q), H.xx - 7.0, H.yy - 7.0], -1)[use]
            k = np.linalg.lstsq(X, b["diff"][use], rcond=None)[0]
            amp.append(k[1] / k[0])
    amp = np.array(amp)
    off = np.hypot(b["off"][0] - a["off"][0], b["off"][1] - a["off"][1]) * 21
    out["control"][s] = dict(n=len(amp), rms=float(np.std(amp)), largest=float(np.abs(amp).max()), long_minus_short_arcsec=float(off))
    print("  sector %d: long and short eclipse centroids %.1f arcsec apart; %d control positions, scatter %.1f%% of the eclipse, largest %.1f%%" % (s, off, len(amp), 100 * np.std(amp), 100 * np.abs(amp).max()))

print("6. The entry's own trapezoid, applied to the first complete long eclipse (sector 38)")
d = next(d for d in D if d["key"][:2] == (38, "B"))
x = d["t"] - p[0] + 23 * p[1] - dB


def trapezoid(q):
    c, half, ing, depth, base, tilt = q
    return base + tilt * x + depth * np.clip((half - np.abs(x - c)) / (half * ing), 0, 1)


q = least_squares(lambda q: (trapezoid(q) - d["y"]) / d["e"], [0, .43, .95, 370, 0, 0], loss="soft_l1", x_scale=[.01, .05, .1, 30, 3, 3], bounds=([-.2, .2, .1, 100, -50, -50], [.2, .8, 1, 800, 50, 50])).x
out["trapezoid_h"] = float(q[1] * 48)
print("  %.1f hours (entry: 20.8 from half of sector 12, 20.2 from ASAS-SN)" % (q[1] * 48))

print("7. Separate clocks for the two eclipses")
tm = json.load(open(os.path.join(HERE, "fit.json")))["timing"]
sl = {}
for kind in "AB":
    v = np.array([(t["key"][2], t["minutes"], t["error"]) for t in tm if t["key"][1] == kind])
    X = np.stack([np.ones(len(v)), v[:, 0]], -1) / v[:, 2:]
    cov = np.linalg.inv(X.T @ X)
    b = cov @ X.T @ (v[:, 1] / v[:, 2])
    chi2 = float(np.sum((v[:, 1] - b[0] - b[1] * v[:, 0]) ** 2 / v[:, 2] ** 2))
    err = np.sqrt(cov[1, 1] * max(1, chi2 / (len(v) - 2)))          # errors grow when the scatter asks for it
    sl[kind] = (b[1], err, chi2, len(v))
    print("  %s: period %.5f +- %.5f d from %d eclipses, chi2 %.1f" % (kind, p[1] + b[1] / 1440, err / 1440, len(v), chi2))
dif, err = sl["B"][0] - sl["A"][0], np.hypot(sl["A"][1], sl["B"][1])
q = p.copy()
w, e = np.arctan2(p[6], p[5]), np.hypot(p[5], p[6])
q[5], q[6] = e * np.cos(w + np.radians(.1)), e * np.sin(w + np.radians(.1))
per_deg = (O.phases(q)["dB"] - dB) * 1440 / .1
yr = 365.25 / p[1]
M = json.load(open(os.path.join(HERE, "mass.json")))["solutions"]["Z=0.014"] if os.path.exists(os.path.join(HERE, "mass.json")) else None
gr = np.degrees(6 * np.pi * 1.32712e20 * M["total"][0] / (M["separation"][0] * 6.957e8 * 2.998e8 ** 2 * (1 - e * e))) * yr if M else np.nan
out["turning"] = dict(deg_per_year=float(dif / per_deg * yr), error=float(abs(err / per_deg) * yr), relativity=float(gr), minutes_per_degree=float(per_deg))
print("  long minus short drift %.3f +- %.3f min per cycle: the ellipse turns %.4f +- %.4f deg per year (relativity alone: %.4f)" % (dif, err, dif / per_deg * yr, abs(err / per_deg) * yr, gr))

print("8. Next eclipses (barycentric dynamical time) and the best dates for spectra")
fj = json.load(open(os.path.join(HERE, "fit.json")))["redraws"]
sP, sT, sB = ((fj[k][3] - fj[k][1]) / 2 for k in ("P", "tA", "dB"))
out["next"] = []
for k in range(40, 44):
    for n, x in (("short", 0), ("long", dB)):
        t = p[0] + k * p[1] + x
        s = np.sqrt(sT ** 2 + (k * sP) ** 2 + (sB ** 2 if x else 0)) * 1440
        iso = Time(2457000 + t, format="jd", scale="tdb").iso[:16]
        out["next"].append([n, k, iso, float(s)])
        print("  %s %s +- %.1f min" % (n, iso, s))
t = p[0] + np.linspace(0, p[1], 20001)
E0 = 2 * np.arctan(np.sqrt((1 - e) / (1 + e)) * np.tan((np.pi / 2 - w) / 2))
Mn = E0 - e * np.sin(E0) + 2 * np.pi * (t - p[0]) / p[1]
E = Mn.copy()
for _ in range(50):
    E = E - (E - e * np.sin(E) - Mn) / (1 - e * np.cos(E))
v = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
rv = np.cos(v + w) + e * np.cos(w)
for name, i in (("largest", np.argmax(np.abs(rv))), ("other side", np.argmax(-rv * np.sign(rv[np.argmax(np.abs(rv))])))):
    print("  %s line separation: %.2f x (K1+K2) = %.0f km/s, %.1f days after a short eclipse" % (name, abs(rv[i]), abs(rv[i]) * (M["K1+K2"][0] if M else np.nan), t[i] - p[0]))
    out.setdefault("spectra", []).append([float(abs(rv[i])), float(t[i] - p[0])])
json.dump(out, open(os.path.join(HERE, "checks.json"), "w"), indent=1)
