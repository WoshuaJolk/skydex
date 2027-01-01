"""Fit all TESS eclipses, then leave parts out, change the assumptions, redraw the residuals and time every eclipse."""
import csv, json, os, sys
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize_scalar
import orbit as O

HERE = os.path.dirname(os.path.abspath(__file__))


def prepared(**kw):
    D, F = O.read(**kw)
    c, p = O.fit(D, F)
    O.scale_errors(D, F, p)
    return D, F, O.fit(D, F, p)


def variant(job):
    name, rd, ft, tweak = job
    if tweak == "ld_linear":                                  # the earlier follow-up's edge darkening
        O.U_PRIOR = (.5, 0., 1e-4)
    if tweak == "ld_plus":
        O.U_PRIOR = (.33, .28, .02)
    if tweak == "ld_minus":
        O.U_PRIOR = (.17, .28, .02)
    D, F = O.read(**rd)
    if tweak == "bin30":                                      # 30-minute points taken as instants, as before
        for d in D:
            b = np.floor(d["t"] * 48).astype(int)
            u, i, n = np.unique(b, return_inverse=True, return_counts=True)
            for k in ("t", "y", "sky"):
                d[k] = np.bincount(i, d[k]) / n
            d["e"] = np.full(len(u), d["e"][0] / np.sqrt(np.median(n)))
    c, p = O.fit(D, F, **ft)
    O.scale_errors(D, F, p)
    c, p = O.fit(D, F, p, **ft)
    q = O.describe(p) | O.phases(p)
    return name, sum(len(d["t"]) for d in D), c, {k: float(v) for k, v in q.items()}, (p[10:] / F).round(3).tolist()


def redraw(seed):
    """Residuals moved in 2-hour blocks within each eclipse, then refitted."""
    r = np.random.default_rng(seed)
    D2 = []
    for d, m, res in BASE:
        n = max(2, int(round(2 / 24 / d["w"])))
        k = len(res)
        idx = np.concatenate([(np.arange(n) + s) % k for s in r.integers(0, k, k // n + 1)])[:k]
        D2.append(d | dict(y=m + res[idx] * r.choice([-1, 1])))
    pr = O.U_PRIOR
    O.U_PRIOR = (r.normal(.25, .04), r.normal(.28, .04), pr[2])
    F2 = F0 * (1 + r.normal(0, .02, 5))
    p = O.fit(D2, F2, P0)[1]
    O.U_PRIOR = pr
    q = O.describe(p) | O.phases(p)
    return {k: float(v) for k, v in q.items()}


def timing(job):
    i, seed = job
    d, m, res = BASE[i]
    y = d["y"]
    if seed:
        r = np.random.default_rng(seed)
        n = max(2, int(round(2 / 24 / d["w"])))
        k = len(res)
        idx = np.concatenate([(np.arange(n) + s) % k for s in r.integers(0, k, k // n + 1)])[:k]
        y = m + res[idx] * r.choice([-1, 1])
    f = lambda dt: np.sum(2 * 9 * (np.sqrt(1 + O.residuals(P0, [d | dict(y=y)], F0, split=True, dts=[dt])[0] ** 2 / 9) - 1))
    return i, seed, minimize_scalar(f, bounds=(-.03, .03), method="bounded", options=dict(xatol=1e-6)).x * 1440


D, F0, (cost, P0) = prepared()
BASE = []
for d, r in zip(D, O.residuals(P0, D, F0, split=True)):
    r = r * d["e"]
    BASE.append((d, d["y"] - r, r))                           # model plus fitted drift, residual

if __name__ == "__main__":
    np.save(os.path.join(HERE, "best.npy"), P0)
    out = dict(best={k: float(v) for k, v in (O.describe(P0) | O.phases(P0)).items()}, params=dict(zip(O.NAMES, P0.tolist())), measured_flux=F0.tolist(),
               events=[dict(key=list(d["key"]), n=len(d["t"]), scatter=round(float(d["rms"]), 2), beta=round(float(d["beta"]), 2)) for d in D])
    q0 = {"clean_only": True}
    jobs = [("everything", {}, {}, ""), ("sectors 38 and 65 only (both eclipses on the same pixels)", dict(drop=((12, "B"), (102, "A"), (103, "B"), (103, "A"))), {}, ""),
            ("sector 38 only", dict(drop=((12, "B"), (65, "A"), (65, "B"), (102, "A"), (103, "B"), (103, "A"))), {}, ""),
            ("no stray-light frames", q0, {}, ""), ("no stray-light frames, star flux free", q0, dict(fprior=False), ""),
            ("star flux free", {}, dict(fprior=False), ""), ("plain 3x3 pixel sums", dict(column="loss_3x3"), {}, ""),
            ("linear edge darkening 0.5", {}, {}, "ld_linear"), ("edges darker", {}, {}, "ld_plus"), ("edges less dark", {}, {}, "ld_minus"),
            ("edge darkening free", {}, dict(uprior=False), ""), ("30-minute points as instants", {}, dict(smear=False), "bin30")]
    jobs += [(f"without sector {k[0]} {k[1]}", dict(drop=(k[:2],)), {}, "") for k in (d["key"] for d in D)]
    with Pool(4, maxtasksperchild=1) as p:
        out["variants"] = p.map(variant, jobs, chunksize=1)
    with Pool(4) as p:
        B = p.map(redraw, range(1, 201), chunksize=5)
        tm = p.map(timing, [(i, s) for i in range(len(D)) for s in range(61)], chunksize=20)
    out["redraws"] = {k: np.percentile([b[k] for b in B], [2.5, 16, 50, 84, 97.5]).tolist() for k in B[0]}
    np.save(os.path.join(HERE, "redraws.npy"), np.array([[b[k] for k in ("rsum", "r1", "r2", "J", "e", "w", "incl", "P")] for b in B]))
    out["timing"] = [dict(key=list(D[i]["key"]), minutes=[x[2] for x in tm if x[0] == i and x[1] == 0][0],
                          error=float(np.std([x[2] for x in tm if x[0] == i and x[1]]))) for i in range(len(D))]
    json.dump(out, open(os.path.join(HERE, "fit.json"), "w"), indent=1)
    print(json.dumps({k: out[k] for k in ("best", "events", "timing")}, indent=0))
    for v in out["variants"]:
        g = v[3]
        print("%-58s n %4d misfit %7.1f e %.4f w %.2f rsum %.5f k %.3f incl %.2f J %.3f light %.3f dB %.4f wA %.2f wB %.2f flux/measured %s" % (v[0], v[1], v[2], g["e"], g["w"], g["rsum"], g["k"], g["incl"], g["J"], g["light"], g["dB"], g["wA"], g["wB"], v[4]))
    for k, v in out["redraws"].items():
        print(k, " ".join("%.6g" % x for x in v))
