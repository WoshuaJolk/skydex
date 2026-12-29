"""Is a Gaia DR4 microlensing event already in the OGLE Galactic-plane list (Mroz et al. 2020, ApJS 249, 16)?
usage: ml_audit.py <gaia_dr4_source_id> <ogle_star> [ztf.csv]
Compares position and time of maximum, and fits the public OGLE photometry with a point lens.
Raw data are kept in memory; only the summary table and a figure are written."""
import io, sys, time, urllib.request, concurrent.futures as cf
import numpy as np, pandas as pd
from scipy.optimize import least_squares
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
SID, STAR = sys.argv[1:3]
O = "https://www.astrouw.edu.pl/ogle/ogle4/galactic_disk_microlensing/"
def get(u, n=3, ok=lambda s: True):
    for i in range(n):
        try:
            s = urllib.request.urlopen(u, timeout=25).read().decode()
            if ok(s): return s
        except Exception as e: err = e
        time.sleep(3)
    raise SystemExit("no answer from " + u[:80])
# Gaia DR4 position; time of maximum (JD) and Einstein time as given in the Skydex entry / gaiadr4.vari_microlensing
EV = {"5944287514233111296": (248.277444, -44.092380, 2455197.5 + 2760.840, 21.135, 238.977, 18.203, .727),
      "4310383754692968832": (284.204562, 8.755089, 2400000.5 + 58537.2, "", 135.3, 10.1, "")}
ra, dec, *G = EV[SID]
with cf.ThreadPoolExecutor(2) as ex:
    c = ex.submit(get, O + "table_B1.txt"); d = ex.submit(get, O + "data/%s.dat" % STAR); c, d = c.result(), d.result()
rows = [l.split() for l in c.splitlines() if l and l[0] != "#"]
P = np.array([[float(r[5]), float(r[6])] for r in rows])
sep = lambda x, y: np.hypot((P[:, 0] - x) * np.cos(np.radians(y)), P[:, 1] - y) * 3600
s = sep(ra, dec); k = s.argmin(); r = rows[k]
off = [int((sep(ra + dx, dec + dy) < 3).sum()) for dx in np.arange(-5, 6) * .05 for dy in np.arange(-5, 6) * .05 if (dx, dy) != (0, 0)]
print("nearest of %d OGLE events: %s at %.2f arcsec; matches at 120 shifted positions: %d" % (len(rows), r[0], s[k], sum(off)))
assert r[0] == STAR
def curve(t, m, e): f = 10 ** (-.4 * (m - 18)); return t, f, f * e * .921
def A(p, t): u = np.sqrt(p[2] ** 2 + ((t - p[0]) / p[1]) ** 2); return (u * u + 2) / u / np.sqrt(u * u + 4)
def fit(cv, fixed):
    t, f, e = cv; best = None
    for te in (120, 250, 450):
        g = lambda p: (p[3] * ((1 if fixed else p[4]) * (A(p, t) - 1) + 1) - f) / e
        q = least_squares(g, [t[f.argmax()], te, .4, np.median(f[f < np.median(f)]), .6], x_scale=[10, 50, .1, .1, .1],
                          bounds=([2456000, 10, .001, 0, .02], [2461000, 1500, 3, np.inf, 1.05]))
        if best is None or q.cost < best.cost: best = q
    err = np.sqrt(np.diag(np.linalg.pinv(best.jac.T @ best.jac)))
    w = 1 / e ** 2; return best.x, err, 2 * best.cost, np.sum(w * (f - np.average(f, weights=w)) ** 2), len(t)
sets = {"OGLE I": curve(*np.loadtxt(io.StringIO(d), unpack=True))}
if len(sys.argv) > 3:   # optional: the ZTF r-band table published with the entry (columns mjd, mag, magerr)
    z = pd.read_csv(sys.argv[3]); sets["ZTF r (entry)"] = curve(z.mjd.values + 2400000.5, z.mag.values, z.magerr.values)
out = [["Gaia DR4, as in the entry", *G, "", "", "", ""]]
out.append(["Mroz+2020 table B1 (blended)", r[14], r[16], r[17], r[19], r[20], r[26], "", "", ""])
fits = {}
for n, cv in sets.items():
    for fx in (True, False):
        x, e, c2, c0, m = fit(cv, fx); fits[n, fx] = x
        out.append([n + (" own fit, no blend" if fx else " own fit, blended"), x[0], e[0], x[1], e[1], abs(x[2]), "1 (fixed)" if fx else x[4], c2, c0, m])
T = pd.DataFrame(out, columns="source t_max_JD t_max_err t_E_days t_E_err u0 source_fraction chi2 chi2_constant n".split())
for q in T.columns[1:-1]: T[q] = T[q].map(lambda v: v if v in ("", "1 (fixed)") else round(float(v), 3))
T.to_csv("events.csv", index=False); print(T.to_string())
fig, ax = plt.subplots(figsize=(8, 4))
for (n, cv), col in zip(sets.items(), ("#0072B2", "#D55E00")):
    x = fits[n, True]; ax.errorbar(cv[0] - 2450000, cv[1] / x[3], cv[2] / x[3], fmt=".", ms=4, lw=.6, color=col, label=n)
    g = np.linspace(cv[0].min(), cv[0].max(), 600); ax.plot(g - 2450000, A(x, g), color=col, lw=1)
ax.axvline(out[0][1] - 2450000, color="0.4", ls=":", lw=1, label="Gaia DR4 time of maximum")
ax.set_xlabel("JD - 2450000"); ax.set_ylabel("Brightness relative to baseline"); ax.legend(fontsize=8)
ax.set_title("OGLE %s = Gaia DR4 %s" % (STAR, SID), fontsize=10, loc="left"); fig.tight_layout(); fig.savefig("lightcurve.png", dpi=95)
