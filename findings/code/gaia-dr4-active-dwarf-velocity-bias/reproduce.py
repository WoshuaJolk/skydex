"""Recomputes every number in the entry from apogee.csv and galah.csv (same folder). Needs numpy and scipy.

shift = median(Gaia - reference) of active stars minus the median of their 5 nearest inactive stars in (G / 0.3 mag, Teff / 150 K).
Errors: bootstrap over active stars. 'explore' stars suggested the effect; 'confirm' stars tested it."""
import csv, json, os
import numpy as np
from scipy.spatial import cKDTree
from scipy.stats import spearmanr
here = os.path.dirname(os.path.abspath(__file__))
num = lambda s: float(s) if s not in ("", "null") else np.nan
def load(f):
    R = list(csv.DictReader(open(os.path.join(here, f))))
    t = {k: np.array([num(r[k]) for r in R]) for k in ("young", "g_mag", "teff", "activityindex", "rv_gaia_dr4", "rv_gaia_dr3", "rv_ref", "ref_flag", "ra", "dec")}
    t["id"] = np.array([r["source_id"] for r in R]); t["active"] = np.array([r["sample"] == "active" for r in R]); t["confirm"] = np.array([r["half"] == "confirm" for r in R]); return t
def shift(t, a, b, col="rv_gaia_dr4", nb=4000):
    rng = np.random.default_rng(1); xy = np.stack([t["g_mag"] / .3, t["teff"] / 150], 1); d = t[col] - t["rv_ref"]; a = a & np.isfinite(d); b = b & np.isfinite(d)
    dist, j = cKDTree(xy[b]).query(xy[a], 5); ok = dist[:, -1] < 1; x, y = d[a][ok], d[b][j[ok]]; n = len(x); f = lambda i: np.median(x[i]) - np.median(y[i])
    B = [f(rng.integers(0, n, n)) for _ in range(nb)]; return dict(n=n, shift=round(float(f(np.arange(n))), 2), se=round(float(np.std(B)), 2), lo99=round(float(np.percentile(B, .5)), 2), hi99=round(float(np.percentile(B, 99.5)), 2))
ap, ga = load("apogee.csv"), load("galah.csv"); out = {}; A, I = ap["active"], ~ap["active"]; ok = ga["ref_flag"] == 0; GA, GI = ga["active"] & ok, ~ga["active"] & ok
for half, m in (("explore", ~ap["confirm"]), ("confirm", ap["confirm"])):
    out[f"APOGEE {half} active"] = shift(ap, A & m, I & m); out[f"APOGEE {half} young"] = shift(ap, A & m & (ap["young"] == 1), I & m)
    r = spearmanr(ap["activityindex"][A & m], (ap["rv_gaia_dr4"] - ap["rv_ref"])[A & m]); out[f"APOGEE {half} Spearman"] = [round(float(r[0]), 2), float(f"{r[1]:.1e}")]
h = np.random.default_rng(2).random(len(A)) < .15; out["APOGEE inactive vs inactive (null)"] = shift(ap, I & h, I & ~h)
out["APOGEE all active"] = shift(ap, A, I); out["GALAH active"] = shift(ga, GA, GI); out["GALAH active, incl. flag_sp > 0"] = shift(ga, ga["active"], ~ga["active"])
hg = np.random.default_rng(2).random(len(GA)) < .15; out["GALAH inactive vs inactive (null)"] = shift(ga, GI & hg, GI & ~hg)
out["GALAH active, Gaia DR3"] = shift(ga, GA & np.isfinite(ga["rv_gaia_dr3"]), GI & np.isfinite(ga["rv_gaia_dr3"]), "rv_gaia_dr3"); out["GALAH active, Gaia DR4, same stars"] = shift(ga, GA & np.isfinite(ga["rv_gaia_dr3"]), GI & np.isfinite(ga["rv_gaia_dr3"]))
g = {s: i for i, s in enumerate(ga["id"])}; three = [(i, g[s]) for i, s in enumerate(ap["id"]) if s in g]
for nm, v in (("active", True), ("inactive", False)):
    p = np.array([(ap["rv_gaia_dr4"][i], ap["rv_ref"][i], ga["rv_ref"][k]) for i, k in three if ap["active"][i] == v]); e = lambda d: round(float(1.2533 * 1.4826 * np.median(np.abs(d - np.median(d))) / len(d) ** .5), 2)
    out[f"in all three surveys, {nm}"] = dict(n=len(p), GALAH_minus_APOGEE=round(float(np.median(p[:, 2] - p[:, 1])), 2), se1=e(p[:, 2] - p[:, 1]), Gaia_minus_GALAH=round(float(np.median(p[:, 0] - p[:, 2])), 2), se2=e(p[:, 0] - p[:, 2]), Gaia_minus_APOGEE=round(float(np.median(p[:, 0] - p[:, 1])), 2), se3=e(p[:, 0] - p[:, 1]))
# sky-clustered error: resample 20-degree cells instead of stars
def cell_se(t, a, b, nb=2000):
    rng = np.random.default_rng(3); xy = np.stack([t["g_mag"] / .3, t["teff"] / 150], 1); d = t["rv_gaia_dr4"] - t["rv_ref"]; dist, j = cKDTree(xy[b]).query(xy[a], 5); ok = dist[:, -1] < 1
    x, y = d[a][ok], d[b][j[ok]]; c = np.unique(np.floor(np.stack([t["ra"][a][ok] * np.cos(np.radians(t["dec"][a][ok])), t["dec"][a][ok]], 1) / 20), axis=0, return_inverse=True)[1].ravel(); G = [np.where(c == k)[0] for k in range(c.max() + 1)]; B = []
    for _ in range(nb): i = np.concatenate([G[k] for k in rng.integers(0, len(G), len(G))]); B.append(np.median(x[i]) - np.median(y[i]))
    return round(float(np.std(B)), 2)
out["sky-clustered error, APOGEE / GALAH"] = [cell_se(ap, A, I), cell_se(ga, GA, GI)]
r = spearmanr(ga["activityindex"][GA], (ga["rv_gaia_dr4"] - ga["rv_ref"])[GA]); out["GALAH Spearman"] = [round(float(r[0]), 2), float(f"{r[1]:.1e}")]
O = ap["dec"] < 15; O &= (ap["dec"] > -12) & (ap["ra"] > 75) & (ap["ra"] < 90); out["APOGEE active, without the Orion region"] = shift(ap, A & ~O, I)
# stars chosen by GALAH H-alpha filling, no Gaia activity used
H = list(csv.DictReader(open(os.path.join(here, "halpha.csv")))); ha = {k: np.array([num(r[k]) for r in H]) for k in ("halpha_percentile", "g_mag", "teff", "rv_gaia_dr4", "rv_galah", "gaia_activityindex")}; ha["rv_ref"] = ha["rv_galah"]; p = ha["halpha_percentile"]; low = p < .03; quiet = p > .2
out["H-alpha most active 3%"] = shift(ha, low, quiet); out["H-alpha most active 3%, Gaia index >= 0.05"] = shift(ha, low & (ha["gaia_activityindex"] >= .05), quiet); out["H-alpha most active 3%, Gaia index < 0.03"] = shift(ha, low & (ha["gaia_activityindex"] < .03), quiet)
rows = []
for lo, hi in ((.05, .055), (.055, .06), (.06, .07), (.07, .08), (.08, .5)):
    u = shift(ap, A & (ap["activityindex"] >= lo) & (ap["activityindex"] < hi), I); w = shift(ga, GA & (ga["activityindex"] >= lo) & (ga["activityindex"] < hi), GI)
    rows.append([round(float(np.median(ap["activityindex"][A & (ap["activityindex"] >= lo) & (ap["activityindex"] < hi)])), 4), u["shift"], w["shift"], u["se"], u["n"], w["se"], w["n"]])
w = csv.writer(open(os.path.join(here, "chart.csv"), "w", newline="")); w.writerow(["activity", "shift", "error", "survey", "stars"])
for r in rows: w.writerow([r[0], r[1], r[3], "APOGEE", r[4]]); r[6] >= 20 and w.writerow([r[0], r[2], r[5], "GALAH", r[6]])
for k, v in out.items(): print(f"{k:40s}", v)
for r in rows: print(r)
json.dump(out, open(os.path.join(here, "results.json"), "w"), indent=1)
