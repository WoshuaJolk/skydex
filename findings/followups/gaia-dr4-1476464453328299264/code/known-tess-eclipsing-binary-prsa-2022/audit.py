"""Is the 2.3445 d eclipsing binary Gaia DR4 1476464453328299264 already in the TESS Eclipsing Binary Catalog (Prsa et al. 2022)?
Reads the catalogue row (VizieR J/ApJS/258/16) and measures the eclipses in three public TESS 2-minute light curves
(sectors 22, 49, 76), which are independent of the ZTF data used in the entry. Raw data stay in memory."""
import io, urllib.request, concurrent.futures as cf
import numpy as np, pandas as pd
from astropy.io import fits
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
RA, DEC, PE, TE = 200.168724, 39.0579095, 2.344458, 2459500.0684      # position and r-band ephemeris of the entry
S = ["tess2020049080258-s0022-0000000180670276-0174-s", "tess2022057073128-s0049-0000000180670276-0221-s", "tess2024058030222-s0076-0000000180670276-0271-s"]
get = lambda u: urllib.request.urlopen(u, timeout=60).read()
with cf.ThreadPoolExecutor(4) as ex:
    v = ex.submit(get, f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJS/258/16&-c={RA}%2B{DEC}&-c.rs=5&-out.all")
    F = [ex.submit(get, f"https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:TESS/product/{s}_lc.fits") for s in S]
L = [l.split("\t") for l in v.result().decode().splitlines() if l and l[0] != "#"]; R = {k: x.strip() for k, x in zip(L[0], L[3])}
print({k: R[k] for k in ("_r", "TIC", "UpDate", "Per", "e_Per", "BJD0", "Dp-pf", "Ds-pf", "Phis-pf", "Sectors")})
T, Y, Q = [], [], []
for f in F:
    h = fits.open(io.BytesIO(f.result())); d = h[1].data; print("sector", h[0].header["SECTOR"], "TIC", h[0].header["TICID"], "CROWDSAP %.3f" % h[1].header["CROWDSAP"])
    ok = (d["QUALITY"] == 0) & np.isfinite(d["PDCSAP_FLUX"]); t, y = d["TIME"][ok] + 2457000., d["PDCSAP_FLUX"][ok].astype(float)
    y /= pd.Series(y).rolling(541, center=True, min_periods=50).quantile(.7).values
    T.append(t); Y.append(y); Q.append(np.full(len(t), h[0].header["SECTOR"]))
t, y, q = map(np.concatenate, (T, Y, Q))
def gain(p, t=t, y=y - np.median(y)):   # two-dip box search, 80 phase bins
    b = (((t - TE) / p) % 1 * 80).astype(int); n = np.bincount(b, minlength=80); s = np.bincount(b, y, 80)
    n2 = n + np.roll(n, 40); s2 = s + np.roll(s, 40); n2 = n2 + np.roll(n2, 1); s2 = s2 + np.roll(s2, 1); return np.max(np.where(s2 < 0, s2 ** 2 / np.maximum(n2, 1), 0))
m = q == 22; g = np.arange(1.5, 4.5, .002); o = np.array([gain(p, t[m], y[m] - np.median(y[m])) for p in g]); print("sector 22 alone, blind search 1.5-4.5 d: best period %.3f d" % g[o.argmax()])
# individual eclipse times: centroid of the dip near each predicted time
ec = []
for k in range(int((t.min() - TE) / PE) - 1, int((t.max() - TE) / PE) + 2):
    for h, n in ((0., "primary"), (.5, "secondary")):
        c = TE + (k + h) * PE; w = abs(t - c) < .12; o = w & (abs(t - c) > .07)
        if w.sum() < 100 or o.sum() < 20 or (abs(t - c) < .03).sum() < 30: continue
        z = np.median(y[o]) - y; z = np.where(z > .03, z, 0); i = abs(t - c) < .06
        if z[i].sum() == 0: continue
        ec.append((q[w][0], n, k, round(np.sum(z[i] * t[i]) / z[i].sum(), 5), round(np.median(z[abs(t - np.sum(z[i] * t[i]) / z[i].sum()) < .006]), 4)))
E = pd.DataFrame(ec, columns="sector eclipse cycle bjd depth".split()); E.to_csv("eclipses.csv", index=False)
print(E.groupby(["sector", "eclipse"]).agg(n=("depth", "size"), depth=("depth", "median")))
P = E[E.eclipse == "primary"]; c = np.polyfit(P.cycle, P.bjd - TE, 1); r = P.bjd - TE - np.polyval(c, P.cycle)
print("own TESS period %.6f d (scatter %.4f d, %d primary eclipses); entry %.6f; Prsa+2022 %.7f +- %s" % (c[0], r.std(), len(P), PE, float(R["Per"]), R["e_Per"]))
print("offset of TESS primaries from the entry's ephemeris: %.4f d" % (P.bjd - TE - P.cycle * PE).median())
T0 = float(R["BJD0"]) + 2457000; k = round((T0 - TE) / PE); print("catalogue epoch minus entry ephemeris: %.4f d after %d cycles" % (T0 - TE - k * PE, k))
fig, ax = plt.subplots(figsize=(8, 3.8)); ph = ((t - TE) / PE + .25) % 1 - .25
for s, col, o in ((22, "#0072B2", 0), (49, "#D55E00", -.12), (76, "#009E73", -.24)): ax.plot(ph[q == s], y[q == s] + o, ".", ms=1.2, color=col, label="TESS sector %d" % s)
ax.set_ylim(.4, 1.12); ax.set_xlabel("Phase on the entry's own ephemeris (P = 2.344458 d)"); ax.set_ylabel("Relative flux (shifted by sector)")
ax.set_title("TIC 180670276 = Gaia DR4 1476464453328299264", fontsize=10, loc="left"); ax.legend(fontsize=8, markerscale=6, loc="lower right"); fig.tight_layout(); fig.savefig("fold.png", dpi=85)
