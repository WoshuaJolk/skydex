"""Look for each candidate along every place its orbits allow, in the source lists of Roman's exposures.
usage: search.py <input folder> <work folder> <folder with the r01400*_cat source lists>     writes found.csv, exposures.csv in the work folder
Area: circle that holds 99.9 per cent of the orbits, 10 per cent larger, at least 0.5 arcmin. Moving object = sources that are not at a fixed place, keep step with the predicted path (drift below 0.35 arcsec/h, within 0.6 arcsec of a line),
in 4 or more epochs (pass and filter) and 60 per cent of the exposures that cover the track, magnitude scatter below 0.35, from 2 mag brighter to 3 mag fainter than expected. The same search at shifted places shows how often chance does this."""
import csv, json, math, re, sys, numpy as np, pyarrow.parquet as pq, orbits as O
from pathlib import Path
from astropy.time import Time
from matplotlib.path import Path as Poly
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
inp, wk, lists = map(Path, sys.argv[1:4]); O.setup(inp); E = []
for f in sorted(lists.glob("r01400*.parquet")):
    m = pq.read_schema(f).metadata; g = lambda k: m[("roman.meta." + k).encode()].decode(); p = np.array(re.findall(r"-?\d+\.\d+", g("wcsinfo.s_region")), float).reshape(-1, 2)
    E.append(dict(file=f, name=f.stem.removesuffix("_cat"), t=Time(g("exposure.start_time")).mjd + float(g("exposure.exposure_time")) / 2 / 86400, epoch=g("observation.pass") + " " + g("instrument.optical_element"), poly=Poly(p), cen=p.mean(0)))
E = [e for e in E if e["t"] < 61401.6]; T = np.array([e["t"] for e in E]); cen = np.array([e["cen"] for e in E]); print(len(E), "exposures", T.min(), T.max()); CAT = {}
def sources(j):
    if j not in CAT:
        q = pq.read_table(E[j]["file"], columns=["ra_psf", "dec_psf", "psf_flux", "psf_flux_err"]); a = [np.array(q[c].to_pylist(), float) for c in q.column_names]
        with np.errstate(all="ignore"): z = np.c_[a[0], a[1], 31.4 - 2.5 * np.log10(a[2]), a[2] / a[3]]
        CAT[j] = z[np.isfinite(z).all(1) & (z[:, 3] > 5)]
    return CAT[j]
def search(fa, fb, R, V, sh=(0, 0)):
    c = math.cos(math.radians(float(fb(O.T)))); pa, pb = fa(T) + sh[0] / 60 / c, fb(T) + sh[1] / 60; k = [j for j in range(len(E)) if math.hypot((cen[j, 0] - pa[j]) * c, cen[j, 1] - pb[j]) < .1 + R / 60]; S = []
    for j in k:
        q = sources(j); dx = (q[:, 0] - pa[j]) * c * 3600; dy = (q[:, 1] - pb[j]) * 3600; w = np.hypot(dx, dy) < R * 60 + 20; S.append(np.c_[np.full(w.sum(), j), np.full(w.sum(), T[j]), dx[w], dy[w], q[w, 0] * c * 3600, q[w, 1] * 3600, q[w, 2]])
    S = np.concatenate(S) if S else np.zeros((0, 7))
    if not len(S): return []
    nb = cKDTree(S[:, 4:6]).query_ball_point(S[:, 4:6], .12); fixed = np.array([any(abs(S[z, 1] - S[y, 1]) > .125 for z in n) for y, n in enumerate(nb)]); M = S[~fixed & (S[:, 6] > V - 2) & (S[:, 6] < V + 3)]; best = []
    for y in np.where(np.hypot(M[:, 2], M[:, 3]) < R * 60)[0]:
        dt = M[:, 1] - M[y, 1]; D = M[:, 2:4] - M[y, 2:4]
        for q in np.where((dt > .3) & (np.hypot(*D.T) < .35 * 24 * dt + .3) & (abs(M[:, 6] - M[y, 6]) < 1))[0]:
            s = D[q] / dt[q]; h = np.hypot(*(D - dt[:, None] * s).T) < .6; h &= abs(M[:, 6] - np.median(M[h, 6])) < .8; js = {int(x) for x in M[h, 0]}; ne = len({E[j]["epoch"] for j in js})
            if ne < 4: continue
            cov = [j for j in k if E[j]["poly"].contains_point((pa[j] + (M[y, 2] + (T[j] - M[y, 1]) * s[0]) / 3600 / c, pb[j] + (M[y, 3] + (T[j] - M[y, 1]) * s[1]) / 3600))]; sd = float(np.std(M[h, 6])); at = M[y, 2:4] + (O.T - M[y, 1]) * s
            if len(js) >= .6 * len(cov) and sd < .35: best.append(dict(epochs=ne, exposures=len(js), exposures_covering=len(cov), mag_ab=round(float(np.median(M[h, 6])), 2), mag_scatter=round(sd, 2), from_prediction_arcsec=round(float(np.hypot(*at)), 1), ra_deg=round(float(fa(O.T)) + (sh[0] * 60 + at[0]) / 3600 / c, 5), dec_deg=round(float(fb(O.T)) + (sh[1] * 60 + at[1]) / 3600, 5)))
    best.sort(key=lambda x: -x["exposures"]); out = []
    for b in best:
        if not any(math.hypot((b["ra_deg"] - x["ra_deg"]) * c, b["dec_deg"] - x["dec_deg"]) * 3600 < 4 for x in out): out.append(b)
    return out
F, X, summary = [], [], []; g = np.linspace(T.min() - .01, 61401.6, 40); rng = np.random.default_rng(2)
for i, v in json.load(open(wk / "cloud.json")).items():
    a, b, _ = O.sky(v["t0"], np.array(v["states"]), g); A, B = CubicSpline(g, a, axis=1), CubicSpline(g, b, axis=1); fa, fb = CubicSpline(g, a[0]), CubicSpline(g, b[0]); c = math.cos(math.radians(b[0, 0])); R = max(.5, 1.1 * float(np.percentile(np.hypot((a - a[0]) * c, b - b[0]).max(1) * 60, 99.9)))
    k = [j for j in range(len(E)) if math.hypot((cen[j, 0] - fa(T[j])) * c, cen[j, 1] - fb(T[j])) < .1 + R / 60]; cov = np.array([E[j]["poly"].contains_points(np.c_[A(T[j]), B(T[j])]) for j in k]).T; ep = np.array([E[j]["epoch"] for j in k]); ne = [len(set(ep[r])) for r in cov]; nx = cov.sum(1)
    X += [dict(id=i, exposure=E[j]["name"], mjd_utc_mid=round(T[j], 6), epoch=E[j]["epoch"], predicted_ra_deg=round(float(fa(T[j])), 5), predicted_dec_deg=round(float(fb(T[j])), 5)) for m, j in enumerate(k) if cov[0, m]]
    F += [dict(id=i, place="predicted", **x) for x in search(fa, fb, R, v["v"])]; n = 12 if R < 3 else 6
    for m in range(n): r, th = rng.uniform(R + 3, 25), rng.uniform(0, 2 * math.pi); F += [dict(id=i, place=f"shifted {m + 1}", **x) for x in search(fa, fb, R, v["v"], (r * math.cos(th), r * math.sin(th)))]
    summary.append(dict(id=i, search_radius_arcmin=round(R, 2), exposures_at_best_place=int(nx[0]), epochs_at_best_place=ne[0], fewest_exposures_any_orbit=int(nx.min()), fewest_epochs_any_orbit=min(ne), shifted_places=n)); print(summary[-1], [x for x in F if x["id"] == i], flush=True)
for n, L in (("found.csv", F), ("exposures.csv", X), ("coverage.csv", summary)): f = open(wk / n, "w", newline="", encoding="utf-8"); w = csv.DictWriter(f, L[0], lineterminator="\n"); w.writeheader(); w.writerows(L); f.close()
