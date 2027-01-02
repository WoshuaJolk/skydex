"""Added in the 2027-01-02 correction; not pre-registered. Does the offset depend on errors in Gaia's temperatures?
Needs apogee.csv, galah.csv, temperature.csv (same folder), numpy, scipy. teff_ref: APOGEE rv_teff or GALAH teff."""
import csv, os
import numpy as np
from scipy.spatial import cKDTree
here = os.path.dirname(os.path.abspath(__file__)); num = lambda s: float(s) if s not in ("", "null") else np.nan
read = lambda f: list(csv.DictReader(open(os.path.join(here, f))))
extra = {(r["survey"], r["source_id"]): (num(r["bp_rp"]), num(r["teff_ref"])) for r in read("temperature.csv")}
def nearest(X, a, b): return cKDTree(X[b]).query(X[a], 5)
def shift(name, X, d, a, b):
    """median offset of stars a minus that of their 5 nearest stars in b, bootstrap error"""
    good = np.isfinite(d) & np.isfinite(X).all(1); a, b = a & good, b & good
    if a.sum() < 15: return
    dist, j = nearest(X, a, b); ok = dist[:, -1] < 1; x, y = d[a][ok], d[b][j[ok]]; n = len(x); rng = np.random.default_rng(1)
    f = lambda i: np.median(x[i]) - np.median(y[i]); B = [f(rng.integers(0, n, n)) for _ in range(4000)]
    print(f"{name:66s} n={n:4d} {f(np.arange(n)):+.2f} +- {np.std(B):.2f}")
for s in ("apogee", "galah"):
    R = [r for r in read(s + ".csv") if r["ref_flag"] == "0"]; col = lambda k: np.array([num(r[k]) for r in R])
    G, T, d = col("g_mag") / .3, col("teff"), col("rv_gaia_dr4") - col("rv_ref"); act = np.array([r["sample"] == "active" for r in R])
    C, Tr = np.array([extra[s, r["source_id"]] for r in R]).T; base, both, ref, colour = (np.stack(v, 1) for v in ((G, T / 150), (G, T / 150, C / .1), (G, Tr / 150), (G, C / .1)))
    print("==", s); shift("active, as published", base, d, act, ~act); shift("matched on the reference survey's temperature", ref, d, act, ~act); shift("matched on colour instead of temperature", colour, d, act, ~act)
    shift("matched on temperature and colour", both, d, act, ~act)
    for lo, hi in ((-9999, 0), (0, 200), (200, 400), (400, 9999)): shift(f"active, Gaia minus reference temperature {lo}..{hi} K", ref, d, act & (T - Tr >= lo) & (T - Tr < hi), ~act)
    q = ~act & np.isfinite(C); j = cKDTree(C[q][:, None]).query(np.nan_to_num(C)[:, None], 25)[1]; hot = np.where(np.isfinite(C), T - np.median(T[q][j], 1), np.nan)
    shift("active, Gaia >= 200 K too hot for the colour", colour, d, act & (hot >= 200), ~act & (abs(hot) < 100)); shift("INACTIVE, Gaia >= 200 K too hot for the colour", colour, d, ~act & (hot >= 200), ~act & (abs(hot) < 100))
