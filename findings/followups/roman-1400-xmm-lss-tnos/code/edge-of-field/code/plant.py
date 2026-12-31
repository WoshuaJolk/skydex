"""Chance of detection from stationary point sources, and planted moving objects.
usage: plant.py detprob <table.npz> <near.npz> <out.json>
       plant.py plant <table.npz> <near.npz> <detprob.json> <out.json> <n> <seed> [asteroid [<brightest> <faintest F087 mag>]]"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_search import select  # noqa: E402

ARC = 206264.80624709636
EDGE = np.array([0, 3, 4, 4.5, 5, 5.5, 6, 7, 8, 10, 13, 17, 25, 40, 80, 200])
COLOUR = np.array([0.0, -0.35, 0.0, -0.35, -0.3, -0.1, -0.3, -0.1, -0.35, -0.4, -0.4])
CURVE = np.array([0, 1, 0, 1, 0, 0, 0, 0, 1, 0, 0])  # detection curve of F087 or F146, as a function of S/N
from run_search import EPS, NE  # noqa: E402  # mag relative to F087, close to the development chains; only sets the relative depth


def tan_poly(e):
    from load import tan
    p = np.array(e["poly"]); return np.c_[tan(p[:, 0], p[:, 1])]


def inside(P, x, y):
    s = np.array([(P[(i + 1) % 4, 0] - P[i, 0]) * (y - P[i, 1]) - (P[(i + 1) % 4, 1] - P[i, 1]) * (x - P[i, 0]) for i in range(4)])
    return (s > 0).all(0) | (s < 0).all(0)


def main_detprob(tab, nearf, out):
    Z = np.load(tab); T = {k: Z[k] for k in Z.files}; X = json.load(open(tab.replace(".npz", "_exp.json")))
    near = np.load(nearf)["near"]; sn = T["psf_flux"] / T["psf_flux_err"]; xy = np.c_[T["x"], T["y"]]
    good = select(T, np.full(len(near), 9.0))            # shape cuts only
    epi = np.array([e["epoch"] for e in X]); polys = [tan_poly(e) for e in X]
    sig = np.array([np.median(T["psf_flux_err"][(T["img"] == i) & (sn < 10)]) if ((T["img"] == i) & (sn < 10)).any() else np.nan for i in range(len(X))])
    num, den = np.zeros((2, len(EDGE) - 1)), np.zeros((2, len(EDGE) - 1))
    for a, b, f in ((0, 2, 0), (2, 0, 0), (1, 3, 1), (3, 1, 1)):  # stars of epoch a (seen twice or more, point-like) looked for in b
        i = np.where((T["ep"] == a) & good & (T["psf_gof"] < 1.6) & (near < 0.05))[0]
        tr = cKDTree(xy[i]); g = tr.query_ball_point(xy[i], 0.04); n = np.array([len(v) for v in g])
        first = np.array([min(v) for v in g]) == np.arange(len(i)); keep = np.where(first & (n >= 2))[0]
        flux = np.array([T["psf_flux"][i[g[q]]].mean() for q in keep]); pos = np.array([xy[i[g[q]]].mean(0) for q in keep])
        for im in np.where(epi == b)[0]:
            P = polys[im]; c = P.mean(0); Q = c + (P - c) * 0.985
            m = np.where((abs(pos[:, 0] - c[0]) < 400) & (abs(pos[:, 1] - c[1]) < 400))[0]; m = m[inside(Q, pos[m, 0], pos[m, 1])]
            j = np.where((T["img"] == im) & good)[0]
            if len(m) == 0 or len(j) == 0:
                continue
            d, _ = cKDTree(xy[j]).query(pos[m], distance_upper_bound=0.08)
            k = np.clip(np.digitize(flux[m] / sig[im], EDGE) - 1, 0, len(EDGE) - 2)
            np.add.at(den[f], k, 1); np.add.at(num[f], k, np.isfinite(d))
    s = np.hypot(T["ra_psf_err"], T["dec_psf_err"]) / np.sqrt(2); u = good & (T["psf_gof"] < 1.6)
    spos = [float(np.median((s * sn)[u & (T["ep"] == e) & (sn > 5) & (sn < 30)])) for e in range(NE)]
    r = dict(edge=EDGE.tolist(), p=(num / np.maximum(den, 1)).round(4).tolist(), n=den.astype(int).tolist(), sig=[None if np.isnan(v) else round(float(v), 4) for v in sig], spos_times_sn=spos)
    json.dump(r, open(out, "w"))
    for f in (0, 1): print(["F087", "F146"][f], [(float(EDGE[q]), round(num[f, q] / max(den[f, q], 1), 3), int(den[f, q])) for q in range(len(EDGE) - 1)])
    print("sigma per epoch (nJy)", [round(float(np.nanmedian(sig[epi == e])), 2) for e in range(NE)], "pos err x S/N", np.round(spos, 3))


def orbits(n, rng, xr, yr, dr=(10, 150)):
    """positions and velocities near the field: transverse speed from orbits of eccentricity 0-0.5, inclination up to 60 deg"""
    from link import DE0, GM, RA0
    a, b = np.radians(RA0), np.radians(DE0)
    ea = np.array([-np.sin(a), np.cos(a), 0]); ed = np.array([-np.sin(b) * np.cos(a), -np.sin(b) * np.sin(a), np.cos(b)])
    los = np.array([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)])
    d = np.exp(rng.uniform(np.log(dr[0]), np.log(dr[1]), n)); x, y = rng.uniform(*xr, n), rng.uniform(*yr, n)
    u = los + np.outer(x / ARC, ea) + np.outer(y / ARC, ed); u /= np.linalg.norm(u, axis=1)[:, None]
    return d, x, y, u, ea, ed, los


def asteroids(n, rng, O0, u):
    """main belt (a 2.1-3.3 au), Hildas (3.97) and Jupiter Trojans (5.2) on the lines of sight u: distance and velocity"""
    from link import GM
    k = rng.uniform(size=n); a = np.where(k < 0.75, rng.uniform(2.1, 3.3, n), np.where(k < 0.8, 3.97, rng.normal(5.2, 0.03, n)))
    e = rng.uniform(0, 0.3, n) * np.where(a > 5, 0.5, 1); f = rng.uniform(0, 2 * np.pi, n); p = a * (1 - e ** 2); R = p / (1 + e * np.cos(f))
    b = u @ O0; d = -b + np.sqrt(b * b - (O0 @ O0 - R * R)); r = O0 + u * d[:, None]; rh = r / R[:, None]
    eps = np.radians(23.439291); pole = np.array([0, -np.sin(eps), np.cos(eps)]); sb = rh @ pole
    east = np.cross(pole, rh); east /= np.linalg.norm(east, axis=1)[:, None]; nor = np.cross(rh, east)
    inc = np.degrees(np.arcsin(np.abs(sb))) + np.abs(rng.normal(0, 8, n)); ci = np.clip(np.cos(np.radians(inc)) / np.sqrt(1 - sb ** 2), -1, 1)
    ang = np.arccos(ci) * rng.choice([-1, 1], n)
    V = (np.sqrt(GM / p) * e * np.sin(f))[:, None] * rh + (np.sqrt(GM / p) * (1 + e * np.cos(f)))[:, None] * (np.cos(ang)[:, None] * east + np.sin(ang)[:, None] * nor)
    return d, V, a


def region(x, y):
    """zone A, zone B, development area or outside, for places x, y (arcsec)"""
    from link import DE0, RA0
    from load import grid
    d = np.radians(DE0); X_, Y_ = x / ARC, y / ARC; q = np.cos(d) - Y_ * np.sin(d); a, b = RA0 + np.degrees(np.arctan2(X_, q)), np.degrees(np.arctan2(np.sin(d) + Y_ * np.cos(d), np.hypot(X_, q)))
    return np.where(grid("ZA", a, b), "A", np.where(grid("ZB", a, b), "B", np.where(grid("W", a, b), "dev", "out")))


def main_plant(tab, nearf, dp, out, n, seed, kind="distant"):
    from link import GM, MJD0, OBS, TREF, UTC2TDB
    from scipy.interpolate import CubicSpline
    rng = np.random.default_rng(seed)
    Z = np.load(tab); T = {k: Z[k] for k in Z.files}; X = json.load(open(tab.replace(".npz", "_exp.json"))); near = np.load(nearf)["near"]
    D = json.load(open(dp)); P = np.array(D["p"]); sig = np.array([np.nan if v is None else v for v in D["sig"]])
    d, x, y, u, ea, ed, los = orbits(12 * n, rng, (T["x"].min() + 60, T["x"].max() - 60), (T["y"].min() + 60, T["y"].max() - 60)); q = np.where(region(x, y) != "out")[0][:n]; d, x, y, u = d[q], x[q], y[q], u[q]; assert len(q) == n
    o = np.loadtxt(OBS, delimiter=",", skiprows=1); O = CubicSpline(o[:, 0] - 2400000.5 - MJD0, o[:, 1:4])
    r0 = O(TREF) + u * d[:, None]; R = np.linalg.norm(r0, axis=1); rh = r0 / R[:, None]
    e = rng.uniform(0, 0.5, n); q = R / (1 + e * rng.uniform(-1, 1, n)); sma = np.maximum(q, R / (1 + e) * 1.001)
    v = np.sqrt(GM * (2 / R - 1 / sma)); fr = rng.uniform(-1, 1, n) * np.minimum(e, 0.5); vt = v * np.sqrt(1 - fr ** 2)
    eps = np.radians(23.439291); pole = np.array([0, -np.sin(eps), np.cos(eps)])
    east = np.cross(pole, rh); east /= np.linalg.norm(east, axis=1)[:, None]; nor = np.cross(rh, east)
    ang = rng.uniform(-np.radians(60), np.radians(60), n)
    V = (v * fr)[:, None] * rh + vt[:, None] * (np.cos(ang)[:, None] * east + np.sin(ang)[:, None] * nor)
    if kind == "asteroid":
        m = 400 * n                                     # most are faster than 6 arcsec/h: keep the slow ones
        _, x, y, u, *_ = orbits(m, rng, (T["x"].min() + 60, T["x"].max() - 60), (T["y"].min() + 60, T["y"].max() - 60))
        d, V, a = asteroids(m, rng, O(TREF), u); r0 = O(TREF) + u * d[:, None]; w0 = V - (O(TREF + .5) - O(TREF - .5)); w0 -= (w0 * u).sum(1)[:, None] * u
        rt = np.linalg.norm(w0, axis=1) / d * ARC / 24; print("asteroids drawn", m, "slower than 6 arcsec/h: %.4f, than 2.5: %.4f" % ((rt < 6).mean(), (rt < 2.5).mean()))
        q = np.where((rt < 6.5) & (region(x, y) != "out"))[0][:n]; x, y, u, d, V, r0, n = x[q], y[q], u[q], d[q], V[q], r0[q], len(q); R = np.linalg.norm(r0, axis=1); rh = r0 / R[:, None]
        print("planted", n, "of which beyond 4.5 au", int((d > 4.5).sum()))
    acc = -GM * rh / R[:, None] ** 2; mag = rng.uniform(*(map(float, sys.argv[9:11]) if len(sys.argv) > 10 else (22.5, 28 if kind == "distant" else 26)), n); amp = np.abs(rng.normal(0, 0.1, n)); ph = rng.uniform(0, 6.3, n); per = rng.uniform(0.15, 0.8, n)
    new = {k: [] for k in ("x", "y", "t", "ep", "img", "psf_flux", "psf_flux_err", "ra_psf_err", "dec_psf_err", "obj")}; cover = np.zeros((n, NE), int)
    rate = np.zeros(n)
    trees = {k: cKDTree(np.c_[T["x"], T["y"]][T["ep"] == k]) for k in range(NE) if (T["ep"] == k).any()}
    for im, ex in enumerate(X):
        t = ex["t"]
        if np.isnan(sig[im]) or ex["epoch"] not in EPS: continue
        def pos(tt):
            w = r0 + V * (tt - TREF) + 0.5 * acc * (tt - TREF) ** 2 - O(tt + UTC2TDB); w = w / (w @ los)[:, None]
            return w @ ea * ARC, w @ ed * ARC
        X1, Y1 = pos(t); Q = tan_poly(ex); c = Q.mean(0); inn = inside(c + (Q - c) * 0.985, X1, Y1)
        if not inn.any(): continue
        k = ex["epoch"]; i = np.where(inn)[0]; cover[i, k] += 1
        X2, Y2 = pos(t + ex["dt"] / 86400); trail = np.hypot(X2 - X1, Y2 - Y1)[i]; rate[i] = trail / ex["dt"] * 3600
        m = mag[i] + COLOUR[k] + amp[i] * np.sin(2 * np.pi * t / per[i] + ph[i])
        s0 = 0.055                                          # arcsec, Gaussian width of the PSF core
        loss = np.sqrt(s0 ** 2 / (s0 ** 2 + trail ** 2 / 12)) ** 0.5  # S/N loss of a point-source fit to a trail, second moments
        flux = 10 ** (0.4 * (31.4 - m)) * loss
        p = P[CURVE[k]][np.clip(np.digitize(flux / sig[im], EDGE) - 1, 0, len(EDGE) - 2)]
        ferr = np.hypot(sig[im], 0.015 * flux); sp = D["spos_times_sn"][k] * ferr / flux
        ok = rng.uniform(size=len(i)) < p
        xx, yy = X1[i] + rng.normal(0, np.hypot(sp, 0.009)), Y1[i] + rng.normal(0, np.hypot(sp, 0.009))
        for o_, tr_ in trees.items():
            if o_ != k: ok &= ~np.isfinite(tr_.query(np.c_[xx, yy], distance_upper_bound=0.15)[0])
        j = i[ok]; new["obj"].append(j); new["x"].append(xx[ok]); new["y"].append(yy[ok]); new["t"].append(np.full(len(j), t)); new["ep"].append(np.full(len(j), k)); new["img"].append(np.full(len(j), im))
        new["psf_flux"].append(np.maximum(flux[ok] + rng.normal(0, ferr[ok]), 3 * ferr[ok])); new["psf_flux_err"].append(ferr[ok]); new["ra_psf_err"].append(sp[ok]); new["dec_psf_err"].append(sp[ok])
    new = {k: np.concatenate(v) for k, v in new.items()}
    from link import Linker
    k = select(T, near); C = {c: np.concatenate([T[c][k], new[c]]) for c in new if c != "obj"}; obj = np.concatenate([np.full(k.sum(), -1), new["obj"]])
    L = Linker(C["t"], C["x"], C["y"], np.hypot(C["ra_psf_err"], C["dec_psf_err"]) / np.sqrt(2), C["psf_flux"], C["psf_flux_err"], C["img"].astype(int), C["ep"], np.array([e["t"] for e in X]), 0.009)
    _, chains = L.run(); rec = np.zeros(n, int); nep = np.zeros(n, int); mixed = 0; dist = np.zeros(n); chi = np.full(n, np.nan)
    from link import DIST
    for ids, f in chains:
        a = obj[list(ids)]; b = np.bincount(a[a >= 0], minlength=1)
        if b.sum() == 0: continue
        w = b.argmax()
        if len(ids) >= 6 and len(np.unique(C["ep"][list(ids)])) >= 3:
            mixed += b[w] < len(ids); rec[w], nep[w], dist[w], chi[w] = len(ids), len(np.unique(C["ep"][list(ids)])), DIST[int(f[1])], f[0] / (2 * len(ids) - 5)
    ne = (cover >= 2).sum(1)
    from freedist import distance_range as _dr
    s_ = np.hypot(np.hypot(C["ra_psf_err"], C["dec_psf_err"]) / np.sqrt(2), 0.009); fscale, flo, own = np.full(n, np.nan), np.full(n, np.nan), np.zeros(n, int); pts = {}
    keep = lambda i, w: dict(t=C['t'][i].tolist(), x=C['x'][i].tolist(), y=C['y'][i].tolist(), s=s_[i].tolist(), ep=C['ep'][i].tolist(), mine=(obj[i] == w).tolist())
    if kind != "asteroid":
        for ids, f in chains:
            i = np.array(ids); a = obj[i]
            if (a >= 0).any() and len(i) >= 6 and len(np.unique(C["ep"][i])) >= 3:
                w = np.bincount(a[a >= 0]).argmax(); r = _dr(C["t"][i], C["x"][i], C["y"][i], s_[i]); fscale[w], flo[w], own[w] = r["chi2"] / max(2 * len(i) - 6, 1), r["lo"], (a == w).sum(); pts[int(w)] = keep(i, w)
    if kind == "asteroid":
        from freedist import distance_range
        s = np.hypot(np.hypot(C["ra_psf_err"], C["dec_psf_err"]) / np.sqrt(2), 0.009); rows = []
        for ids, f in chains:
            i = np.array(ids); a = obj[i]; k = len(np.unique(C["ep"][i]))
            if (a >= 0).any() and (a >= 0).sum() >= 2:
                rows.append(dict(pts=keep(i, a[a >= 0][0]), reg=str(region(x[a[a >= 0][0]], y[a[a >= 0][0]])), obj=int(a[a >= 0][0]), n=len(i), nep=k, own=int((a == a[a >= 0][0]).sum()), other_planted=int(((a >= 0) & (a != a[a >= 0][0])).sum()), real=int((a < 0).sum()), chi2dof=float(f[0] / (2 * len(i) - 5)), linker_d=float(DIST[int(f[1])]), true_d=float(d[a[a >= 0][0]]),
                                 free=distance_range(C["t"][i], C["x"][i], C["y"][i], s[i]) if len(i) >= 5 else None))
        nd = np.array([np.bincount(new["ep"][new["obj"] == j], minlength=NE) for j in range(n)]); rg = region(x, y); json.dump(dict(rows=rows, testable={g: int(((nd.sum(1) >= 6) & ((nd > 0).sum(1) >= 3) & (rg == g)).sum()) for g in ("A", "B", "dev")}, n=int(n)), open(out, "w")); acc3 = [q for q in rows if q["n"] >= 6 and q["nep"] >= 3 and q["chi2dof"] < 4.5]
        print("with 6+ detections in 3+ epochs available:", int(((np.array([np.bincount(new["ep"][new["obj"] == j], minlength=NE) for j in range(n)]) > 0).sum(1) >= 3).sum()))
        print("chains containing planted asteroids", len(rows), "ACCEPTED", len(acc3), "| accepted before the chi2 cut", sum(q["n"] >= 6 and q["nep"] >= 3 for q in rows))
        for q in (): print("  ", q)
        two = [q for q in rows if q["nep"] == 2 and q["n"] >= 5]; print("2-epoch chains, 5+ detections:", len(two), "| free range reaches below 6 au:", sum(q["free"]["lo"] < 6 for q in two), "| true distance inside free range:", sum(q["free"]["lo"] <= q["true_d"] <= q["free"]["hi"] for q in two))
        return
    json.dump(dict(nd=[np.bincount(new['ep'][new['obj'] == j], minlength=NE).tolist() for j in range(n)], pts=pts, fscale=fscale.tolist(), flo=flo.tolist(), own=own.tolist(), reg=region(x, y).tolist(), ndet=np.bincount(new["obj"], minlength=n).tolist(), mag=mag.tolist(), d=d.tolist(), cover=cover.tolist(), rec=rec.tolist(), nep=nep.tolist(), fit_d=dist.tolist(), chi2dof=chi.tolist(), rate=rate.tolist(), x=x.tolist(), y=y.tolist()), open(out, "w"))
    print("planted", n, "detections", len(new["x"]), "recovered (>=6 det, >=3 epochs)", int((rec > 0).sum()), "chains with a wrong member", int(mixed), "median chi2/dof", round(float(np.nanmedian(chi)), 2))
    for lo in np.arange(22.5, 28, 0.5):
        for nm, c in (("4+ epochs covered", ne >= 4), ("3+ covered", ne >= 3), ("all", ne >= 0)):
            z = c & (mag >= lo) & (mag < lo + 0.5) & (d > 10); print("F087 AB %.1f-%.1f" % (lo, lo + .5) if nm[0] == "4" else "   ", nm, int(z.sum()), "%.2f" % (rec[z] > 0).mean(), end="  ")
        print()
    z = (ne >= 4) & (mag >= 24) & (mag < 25); print("GATE AB 24-25, 4+ epochs with 2+ exposures: %.3f of %d" % ((rec[z] > 0).mean(), z.sum()))
    for a, b in ((10, 15), (15, 25), (25, 40), (40, 70), (70, 150)):
        q = z & (d >= a) & (d < b); w = q & (rec > 0); print("  distance", a, b, "%.2f of %d" % ((rec[q] > 0).mean(), q.sum()), "fit/true distance", np.round(np.percentile(dist[w] / d[w], [5, 50, 95]), 2) if w.any() else "")


if __name__ == "__main__":
    a = sys.argv
    main_detprob(*a[2:5]) if a[1] == "detprob" else main_plant(*a[2:6], int(a[6]), int(a[7]), *a[8:9])
