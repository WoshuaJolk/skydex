"""The date of every plate from the motions of its stars. See RULES.md."""
import collections, sys
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from stars import *
OUT = os.environ.get("OUT", HERE); CAP = 60.                                                    # mas/yr: a faster star doesn't weigh more, so that no single star decides
ZONES = {1: "Algiers", 2: "Toulouse", 3: "Bordeaux", 4: "Paris", 5: "Oxford"}


def residuals(s):
    """old place minus Gaia's place at the listed date (mas), and the star's motion (mas/yr)"""
    ok = np.where(s["i"] >= 0)[0]; j = s["i"][ok]; g = GAIA; dt = s["ep"][ok] - 2016; X = np.full((5, len(s["i"])), np.nan)
    X[0, ok] = wrap(s["ra"][ok] - g["ra"][j] - g["pr"][j] * dt / MAS / cosd(g["de"][j])) * cosd(s["de"][ok]) * MAS; X[1, ok] = (s["de"][ok] - g["de"][j] - g["pd"][j] * dt / MAS) * MAS; X[2, ok], X[3, ok], X[4, ok] = g["pr"][j], g["pd"][j], g["mag"][j]; return X


def fit(ra, de, X):
    """true minus listed date (years) with its error: slope of the residuals against the motions, next to an offset, a linear distortion and a brightness term of the plate"""
    k = np.isfinite(X[0]); n = k.sum()
    if n < 10: return None
    ra, de, (x, y, mx, my, mag) = ra[k], de[k], X[:, k]; u = wrap(ra - ra[0]) * cosd(de); part = np.unique(((u - u.min()) / 2.4).astype(int), return_inverse=True)[1]; m = part.max() + 1; B = np.zeros((n, 3 * m + 1)); B[:, -1] = (mag - mag.mean()) if n >= 30 else 0
    for c in range(m):
        w = part == c; B[w, 3 * c] = 1
        if w.sum() >= 8: B[w, 3 * c + 1], B[w, 3 * c + 2] = u[w] - u[w].mean(), de[w] - de[w].mean()
    B = B[:, B.any(0)]; q = B.shape[1]; D = np.zeros((2 * n, 2 * q + 1)); D[:n, :q] = D[n:, q:-1] = B; D[:, -1] = np.r_[mx, my]; z = np.r_[x, y]; cap = np.tile(np.minimum(1, CAP / np.maximum(np.hypot(mx, my), 1e-6)), 2); W = cap
    for _ in range(25):
        S = np.linalg.lstsq(D * W[:, None], z * W, rcond=None)[0]; R = z - D @ S; sg = max(80., 1.4826 * np.median(abs(R))); V = np.tile(np.clip(1 - (np.hypot(R[:n], R[n:]) / sg / 5.5) ** 2, 0, 1), 2) * cap; done = abs(V - W).max() < 1e-3; W = V
        if done: break
    used = int((W[:n] > .05 * cap[:n]).sum())
    if used < 8 or 2 * used <= 2 * q + 1: return None
    C = np.linalg.pinv((D * W[:, None]).T @ (D * W[:, None])); return S[-1], np.sqrt(((R * W) ** 2).sum() / max(1, (W ** 2).sum() - 2 * q - 1) * C[-1, -1]), used


def split(key):
    """rows of equal key"""
    o = np.argsort(key, kind="stable"); return np.split(o, np.where(np.diff(key[o]))[0] + 1)


def groups(s, n):
    """AC 2000.2: stars seen on n plates, with the same (mean) date and within 0.8 degrees of one another"""
    k = np.where(s["num"] == n)[0]; out = []
    for r in split(np.rint(s["ep"][k] * 1000).astype(int)):
        r = k[r]; p = cKDTree(xyz(s["ra"][r], s["de"][r])).query_pairs(np.radians(.8), output_type="ndarray"); l = connected_components(coo_matrix((np.ones(len(p)), (p[:, 0], p[:, 1])), (len(r), len(r))), False)[1]; out += [r[q] for q in split(l)]
    return out


USED = collections.defaultdict(list)                                                             # for every plate of the last run of ac2000: (its stars, their share of its error), one entry per group


def ac2000(X):
    """AC 2000.2 plate by plate. A plate is known by the stars that are on no other plate. Stars on two plates p and q have the mean date f Tp + (1-f) Tq; they show f times the error of p, if q is right."""
    G1, G2 = groups(AC, 1), groups(AC, 2); mid = lambda G: (lambda c: c / np.linalg.norm(c, axis=1)[:, None])(np.array([xyz(AC["ra"][g], AC["de"][g]).mean(0) for g in G])); c, d = mid(G1), mid(G2); T = np.array([AC["ep"][g[0]] for g in G1]); size = np.array([len(g) for g in G1]); L = collections.defaultdict(list); USED.clear()
    F = lambda g: fit(AC["ra"][g], AC["de"][g], X[:, g])
    for p, g in enumerate(G1):
        f = F(g) if len(g) >= 12 else None
        if f: L[p].append((1., f[0], max(f[1], .4), f[2])); USED[p].append((g, 1.))
    for k, near in enumerate(cKDTree(c).query_ball_point(d, 2 * np.sin(np.radians(.95)))):
        if len(G2[k]) < 12: continue
        near = [p for p in near if size[p] > 1]; m = AC["ep"][G2[k][0]]; best = []
        for a in range(len(near)):
            for b in range(a):
                p, q = near[a], near[b]; dT = T[p] - T[q]; f = (m - T[q]) / dT if abs(dT) >= .02 else .5 if abs(m - T[p]) < .012 else 0
                if .3 < f < .7: v = c[p] + c[q]; best.append((abs(f - .5) / .08 + np.degrees(np.arccos(min(1, v @ d[k] / np.linalg.norm(v)))) / .3, p, q, f))
        best.sort()
        if not best or best[0][0] > 4 or len(best) > 1 and best[1][0] < best[0][0] + .4: continue
        f = F(G2[k])
        if f: _, p, q, w = best[0]; L[p].append((w, f[0], max(f[1], .4), f[2])); L[q].append((1 - w, f[0], max(f[1], .4), f[2])); USED[p].append((G2[k], w)); USED[q].append((G2[k], 1 - w))
    out = []
    for p, l in L.items(): w, e, s, n = np.array(l).T; W = w * w / s ** 2; E = (w * e / s ** 2).sum() / W.sum(); out.append((T[p], np.degrees(np.arctan2(c[p, 1], c[p, 0])) % 360, np.degrees(np.arcsin(c[p, 2])), E, W.sum() ** -.5, len(l), n.sum(), ((e - w * E) ** 2 / s ** 2).sum(), p))
    return np.array(out)


def turned(X, a):
    """control: the stars' motions turned by a degrees, only where the slope is looked for"""
    a = np.radians(a); Y = X.copy(); Y[2], Y[3] = X[2] * np.cos(a) - X[3] * np.sin(a), X[2] * np.sin(a) + X[3] * np.cos(a); return Y


if __name__ == "__main__":
    write = lambda n, head, rows: (lambda f: (csv.writer(f, lineterminator="\n").writerows([head.split(",")] + rows), f.close()))(open(os.path.join(OUT, n), "w", newline="")); XR, XA = residuals(ROESER), residuals(AC); ctl = []
    P = split(ROESER["tab"] * 10 ** 6 + (ROESER["zone"] + 10) * 1000 + ROESER["plate"]); one = (AC["num"] == 1) & (abs(AC["de"] - 14.5) < 19.5); k1 = np.where(one)[0]; d, j = cKDTree(xyz(AC["ra"][k1], AC["de"][k1])).query(xyz(ROESER["ra"], ROESER["de"]), workers=2); same = np.where(d * 206264.8 < 2, AC["ep"][k1[j]], 0.)
    for a in (0, 90):
        X = turned(XR, a); rows = []
        for g in P:
            r = {k: ROESER[k][g[0]] for k in ("tab", "zone", "plate", "ep")}; f = fit(ROESER["ra"][g], ROESER["de"][g], X[:, g]); c = collections.Counter(np.round(same[g][same[g] > 0], 3).tolist()).most_common(3); e, n = next(((x, y) for x, y in c if abs(x - r["ep"]) < .0151), c[0] if c else ("", 0))
            if f: rows.append([ZONES[r["tab"]], "%+03d" % r["zone"], r["plate"], round(float(np.degrees(np.arctan2(*xyz(ROESER["ra"][g], ROESER["de"][g]).mean(0)[[1, 0]])) % 360), 2), round(float(ROESER["de"][g].mean()), 2), "%.2f" % r["ep"], round(f[0], 2), round(f[1], 2), f[2], e, n])
        s = np.array([abs(r[6] / r[7]) for r in rows]); m = np.array([r[8] for r in rows]) >= 100; ctl.append(["zones -2 to +31, plate by plate", a, len(rows), round(float(np.median([r[7] for r in rows])), 2)] + [int((s > x).sum()) for x in (3, 4, 5, 6)] + [int(m.sum()), int((s[m] > 5).sum()), round(float(s[m].max()), 2)]); print(ctl[-1], flush=True)
        if a == 0: S = strasbourg(); name = {v: k for k, v in ZONES.items()}; write("plates_roeser.csv", "observatory,zone,plate,ra,dec,listed_date,true_minus_listed_years,error,stars,date_in_ac2000,stars_with_that_date,date_in_strasbourg_version", [r + [S.get((name[r[0]], int(r[1]), int(r[2])), "")] for r in rows])
    for a in (0, 90):
        R = ac2000(turned(XA, a)); s = abs(R[:, 3] / R[:, 4]); m = R[:, 6] >= 100; ctl.append(["AC 2000.2, whole sky", a, len(R), round(float(np.median(R[:, 4])), 2)] + [int((s > x).sum()) for x in (3, 4, 5, 6)] + [int(m.sum()), int((s[m] > 5).sum()), round(float(s[m].max()), 2)]); print(ctl[-1], flush=True)
        for n, half in (("north", R[:, 2] >= 0), ("south", R[:, 2] < 0)):
            if a == 0: write(f"plates_ac2000_{n}.csv", "listed_date,ra,dec,true_minus_listed_years,error,groups,stars,chi2", [["%.3f" % r[0], round(r[1], 2), round(r[2], 2), round(r[3], 2), round(r[4], 2), int(r[5]), int(r[6]), round(r[7], 1)] for r in R[half][np.argsort(R[half][:, 0])]])
    write("controls.csv", "test,motions_turned_by,plates,median_error_years,over_3_sigma,over_4_sigma,over_5_sigma,over_6_sigma,plates_with_100_stars,of_these_over_5_sigma,largest_of_these_in_sigma", ctl)
