"""Independent check of ZTF18accdoui = SDSS J111329.68+531338.7.
Reads public data only: IRSA ZTF PSF light curves (target + comparison stars) and VizieR tables.
Raw data are kept in memory, only window medians are written."""
import io, sys, urllib.request, concurrent.futures as cf
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
RA, DEC = 168.373719, 53.227436
Z = "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?BAD_CATFLAGS_MASK=32768&FORMAT=CSV&POS=CIRCLE+%s+%s+" % (RA, DEC)
V = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-c=%s+%s&-c.rs=5&-out.all&-source=" % (RA, DEC)
get = lambda u: urllib.request.urlopen(u, timeout=100).read().decode()
cat = {"MacLeod+2019 table2": "J/ApJ/874/8/table2", "Graham+2020 tablea1": "J/MNRAS/491/4925/tablea1", "Green+2022": "J/ApJ/933/180"}
with cf.ThreadPoolExecutor(5) as ex:
    ft = ex.submit(get, Z + "0.0005"); fc = ex.submit(get, Z + "0.06&BANDNAME=g&NOBS_MIN=500&MAG=16+19.5")
    fv = {k: ex.submit(get, V + s) for k, s in cat.items()}
t = pd.read_csv(io.StringIO(ft.result())); c = pd.read_csv(io.StringIO(fc.result()))
for k, f in fv.items():
    rows = [l for l in f.result().splitlines() if l and l[0] != "#"]
    print("==", k); [print("  ", l) for l in rows[:1] + rows[3:]]
W = [("2018-03/04", 58200, 58235), ("2018-11/12", 58410, 58470), ("2019-05/06", 58596, 58640), ("2019-12/2020-01", 58800, 58860),
     ("2020-03", 58900, 58920), ("2020-05/06", 58980, 59030), ("2021-02", 59225, 59260), ("2021-05/06", 59340, 59370),
     ("2023", 59945, 60309), ("2024-08/2025-06", 60600, 60840)]
def med(s, a, b):
    m = s[(s.mjd > a) & (s.mjd < b)].mag
    return (round(m.median(), 3), round(1.253 * m.std() / max(1, len(m)) ** .5, 3), len(m))
t, c = t[t.catflags == 0], c[c.catflags == 0]
G, R = t[t.filtercode == "zg"], t[t.filtercode == "zr"]
out = []
for n, a, b in W:
    comp = [med(s, a, b)[0] - s.mag.median() for _, s in c.groupby("oid")]
    g, r = med(G, a, b), med(R, a, b)
    out.append([n, a, b, *g, *r, round(np.nanmedian(comp), 3), round(np.nanmax(np.abs(comp)), 3), len(comp)])
T = pd.DataFrame(out, columns="window mjd0 mjd1 g g_err g_n r r_err r_n comp_star_median_offset_g comp_star_max_abs_offset_g comp_stars".split())
T.to_csv("windows.csv", index=False); print(T.to_string())
fig, ax = plt.subplots(figsize=(8, 4.2))
for s, col, l in ((G, "#0072B2", "ZTF g"), (R, "#D55E00", "ZTF r")):
    n = s.assign(d=s.mjd.round()).groupby("d").mag.median(); ax.plot(n.index, n, ".", ms=4, color=col, label=l + " (nightly median)")
ax.set_ylim(20.5, 17.9); ax.set_xlabel("MJD"); ax.set_ylabel("PSF magnitude")
for x, l in ((58610, "May 2019"), (58910, "Mar 2020"), (59240, "Feb 2021")):
    ax.axvline(x, color="0.6", lw=.8, ls=":"); ax.text(x + 8, 18.0, l, fontsize=8, va="top")
ax.set_title("SDSS J111329.68+531338.7: three maxima, not one smooth decay", fontsize=10, loc="left")
ax.legend(fontsize=8, loc="upper right"); fig.tight_layout(); fig.savefig("lightcurve.png", dpi=110)
