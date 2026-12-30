"""Which change of the printed time brings the asteroids back to their computed places? See RULES.md.

several(): nights on which at least two asteroids need the same change.   alone(): one asteroid, one observatory, one night.
Both are repeated with the offset of every place turned by 60 to 300 degrees or mirrored (controls: no real time error can survive that)."""
import collections, pickle, sys
import numpy as np
from scipy.stats import chi2
from ephem import *
HOUR, TURNS = 1 / 24., (60, 90, 120, 240, 270, 300, "mirror")


def refine(T, own, n, s):
    """one change of the time per group (own = group of every row), by least squares; returns change, error (days), chi2"""
    p, j = T.p, np.arange(len(T.rows)); sx, sy = p.sx[T.rows], p.sy[T.rows]
    for _ in range(8):
        a, b, c = T(j, s[own] - .01), T(j, s[own] + .01), T(j, s[own]); vx, vy = (b[0] - a[0]) / .02, (b[1] - a[1]) / .02; W = np.bincount(own, (vx / sx) ** 2 + (vy / sy) ** 2, n)
        s = np.clip(s - np.clip(np.bincount(own, c[0] * vx / sx ** 2 + c[1] * vy / sy ** 2, n) / W, -.2, .2), -3, 3)
    c = T(j, s[own]); return s, 1 / np.sqrt(W), np.bincount(own, (c[0] / sx) ** 2 + (c[1] / sy) ** 2, n)


def judge(p, G, turn=0):
    """G = [(rows, change to start from)]: the common change of each group, and how well a shift of the whole plate or a wrong equinox fits instead"""
    own = np.repeat(np.arange(len(G)), [len(q) for q, _ in G]); t = Tracks(p, np.concatenate([q for q, _ in G]), turn); s, es, ct = refine(t, own, len(G), np.array([g for _, g in G])); ev = []
    x, y = t(np.arange(len(own)), 0.); sx, sy = p.sx[t.rows], p.sy[t.rows]; a, d = np.radians(p.ra[t.rows]), np.radians(p.de[t.rows]); px, py = 46.1 * np.cos(d) + 20.04 * np.sin(a) * np.sin(d), 20.04 * np.cos(a)
    _, one = np.unique(own * 10 ** 7 + p.num[t.rows], return_inverse=True); s1, e1, _ = refine(t, one, one.max() + 1, s[own][np.unique(one, return_index=True)[1]])                       # every asteroid for itself
    left = np.hypot(*t(np.arange(len(own)), s[own])) / p.sigma[t.rows]; _, plate = np.unique(np.stack([own, np.rint(p.ut[t.rows] * 1e5)]), axis=1, return_inverse=True); plate = plate.ravel()
    lone = np.array([len(set(one[plate == z])) == 1 for z in range(plate.max() + 1)])[plate] & (left > 3)                                                                                 # alone at its printed time, and still off
    for e in range(len(G)):
        k = own == e; X, Y, U, V, A, B = x[k], y[k], 1 / sx[k] ** 2, 1 / sy[k] ** 2, px[k], py[k]; cx, cy = (X * U).sum() / U.sum(), (Y * V).sum() / V.sum(); w = (X * A * U + Y * B * V).sum() / (A * A * U + B * B * V).sum()
        n = int(k.sum()); ev.append(dict(rows=[int(i) for i in t.rows[k]], s=float(s[e]), es=float(es[e] * max(1, (ct[e] / (2 * n - 1)) ** .5)), fit=float(ct[e]), printed=float((X * X * U + Y * Y * V).sum()), offset=float(((X - cx) ** 2 * U + (Y - cy) ** 2 * V).sum()),
                                         equinox=float(((X - w * A) ** 2 * U + (Y - w * B) ** 2 * V).sum()), n=n, asteroids=len(set(p.num[t.rows[k]])), chance=float(chi2.sf(ct[e], 2 * n - 1)), odd=[int(i) for i, c, z in zip(t.rows[k], one[k], lone[k]) if z or abs(s1[c] - s[e]) > 3 * np.hypot(e1[c], es[e])]))
    return ev


def several(p, turn=0):
    G = collections.defaultdict(list)
    for i in np.where(p.off & ~p.rough)[0]: G[p.code[i], p.night[i]].append(i)
    G = [k for k in G.values() if len(set(p.num[k])) > 1]; rows = np.array([i for k in G for i in k]); T = Tracks(p, rows, turn); j = np.arange(len(rows)); sx, sy = p.sx[rows], p.sy[rows]; grid = np.arange(-72, 72.05, .1) * HOUR
    chi = lambda t: (lambda x, y: (x / sx) ** 2 + (y / sy) ** 2)(*T(j, t)); C, C0 = np.stack([chi(g) for g in grid], 1).astype("f4"), chi(0.); out = []; at = 0
    for k in G:
        q = np.arange(at, at + len(k)); at += len(k); left = np.ones(len(k), bool); own = np.unique(p.num[k], return_inverse=True)[1]
        while True:
            gain = np.where((C[q] < 16) & left[:, None], np.minimum(C0[q], 400)[:, None] - C[q], 0).clip(0); n = sum((gain[own == a] > 0).any(0) for a in range(own.max() + 1)); tot = np.where((n > 1) & (abs(grid) > .099 * HOUR), gain.sum(0), 0)
            if tot.max() <= 0: break
            g = tot.argmax(); m = gain[:, g] > 0; left &= ~m; out.append((rows[q[m]], grid[g]))
    ev = judge(p, out, turn); bad = [v for v in ev if v["odd"]]; keep = [(np.array([i for i in v["rows"] if i not in v["odd"]], int), v["s"]) for v in bad]; keep = [(k, s) for k, s in keep if len(set(p.num[k])) > 1]                 # an asteroid that needs another change by more than 3 errors goes
    return [v for v in ev if not v["odd"]] + (judge(p, keep, turn) if keep else [])


def best(T, own, n):
    """the change within 3 days that fits each group best, its error (days) and chi2"""
    j = np.arange(len(own)); sx, sy = T.p.sx[T.rows], T.p.sy[T.rows]; grid = np.arange(-72, 73) * HOUR; C = np.stack([np.bincount(own, (x / sx) ** 2 + (y / sy) ** 2) for x, y in (T(j, g) for g in grid)], 1); top = None
    for q in np.argsort(C, 1)[:, :5].T:
        r = refine(T, own, n, grid[q].copy())
        if top is None: top = [z.copy() for z in r]
        else:
            u = r[2] < top[2] - .5
            for a, b in zip(top, r): a[u] = b[u]
    return top


def alone(p, turn=0):
    G = collections.defaultdict(list)
    for i in np.where(p.ok & ~p.rough)[0]: G[p.code[i], p.night[i], p.num[i]].append(i)
    G = [k for k in G.values() if p.off[k].all()]; T = Tracks(p, np.concatenate(G), turn); s, es, c = best(T, np.repeat(np.arange(len(G)), [len(k) for k in G]), len(G))
    n = np.array([len(k) for k in G]); es = es * np.sqrt(np.maximum(1, c / np.maximum(2 * n - 1, 1))); pr = chi2.sf(c, 2 * n - 1)
    return [dict(rows=[int(i) for i in G[e]], s=float(s[e]), es=float(es[e]), fit=float(c[e]), n=int(n[e]), asteroids=1, chance=float(pr[e])) for e in np.where((pr > 1e-3) & (abs(s) >= HOUR / 6) & (abs(s) >= 12 * es))[0] if abs(s[e]) > p.step[G[e]].max()], len(G)


def twice(p):
    """measurements that the archive also has from another publication, under another time: same asteroid and observatory, same place within 1.5 arcsec, 6 minutes to 3 days apart.
    Returns the cases in which the other time fits (within 3 sigma), and all pairs (this line, the other line)"""
    G = collections.defaultdict(list); out, pairs = {}, []
    for i in np.where(p.ok)[0]: G[p.num[i], p.code[i]].append(i)
    for k in G.values():
        k = np.array(k); fits = p.r[k] < 3 * p.sigma[k]
        for i in k[p.off[k] & ~p.rough[k]]:
            t = p.ut[k] - p.ut[i]; m = np.hypot(wrap(p.ra[k] - p.ra[i]) * np.cos(np.radians(p.de[i])), p.de[k] - p.de[i]) * 3600; m = np.where((abs(t) > max(HOUR / 10, p.step[i])) & (abs(t) < 3) & (p.ref[k] != p.ref[i]) & (m < 1.5), m - 9. * fits, 9); j = m.argmin()
            if m[j] < 9: pairs.append((int(i), int(k[j])))
            if m[j] < 0: out.setdefault((p.num[i], p.code[i], p.night[i], round(t[j] * 100)), []).append((int(i), float(t[j]), int(k[j])))
    return [dict(rows=[a[0] for a in v], s=float(np.mean([a[1] for a in v])), es=1 / 1440., n=len(v), asteroids=1, again=[a[2] for a in v]) for v in out.values()], pairs


def neighbours(p, ev, turn=0):
    """the company of every case: other asteroids with the same printed time within 8 degrees. with: the change brings them back, too; quiet: they fit the changed time anyway;
    against: they fit the printed time and not the changed one; neither: they fit none. A case is contradicted if more than one in five is against, or if with is outnumbered by the last two"""
    T = collections.defaultdict(list); P = []; KIND = ("with", "quiet", "against", "neither")
    for i in np.where(p.ok)[0]: T[p.code[i], round(p.ut[i] * 1e5)].append(i)
    rad = lambda i: (np.radians(p.ra[i]), np.radians(p.de[i]))
    for e, v in enumerate(ev):
        v.update({k: [] for k in KIND}); a, d = rad(v["rows"]); own = set(p.num[v["rows"]])
        for i in {i for r in v["rows"] for u in (-1, 0, 1) for i in T.get((p.code[r], round(p.ut[r] * 1e5) + u), []) if p.num[i] not in own}:
            b, f = rad(i)
            if (np.sin(d) * np.sin(f) + np.cos(d) * np.cos(f) * np.cos(a - b)).max() > np.cos(np.radians(8)): P.append((e, i))
    if P:
        t = Tracks(p, [i for _, i in P], turn); j = np.arange(len(P)); c = [(x / p.sx[t.rows]) ** 2 + (y / p.sy[t.rows]) ** 2 for x, y in (t(j, 0.), t(j, np.array([ev[e]["s"] for e, _ in P])))]
        for (e, i), a, b in zip(P, *c): ev[e]["against" if a < 9 and b > 25 else "with" if b < 9 and a > b + 9 else "quiet" if b < 16 else "neither"].append(int(i))
    for v in ev: n = lambda *k: len({x for q in k for x in p.num[v[q]]}); v["contradicted"] = n("against") * 5 > n("rows", "with") or n("against", "neither") >= n("rows", "with")
    return ev


def confirmed(p, v):
    """rule 1 of RULES.md"""
    return v["chance"] > 1e-3 and abs(v["s"]) >= max(HOUR / 6, 12 * v["es"], p.step[v["rows"]].max()) and min(v["offset"], v["equinox"]) - v["fit"] >= 10 and not v["contradicted"]


def whole(v):
    """number of hours (or 24 per day) if the change is a whole number of hours or days, else 0"""
    h, k, d = v["s"] * 24, round(v["s"] * 24), round(v["s"])
    if d and abs(v["s"] - d) <= max(.02, 2 * v["es"]) and v["es"] < .05: return d * 24
    return k if k and v["es"] < .06 * HOUR and abs(h - k) <= .07 else 0


if __name__ == "__main__":
    p = Positions(); print(len(p.ut), "positions,", p.ok.sum(), "with a computed place;", p.off.sum(), "are off by more than 5 sigma and 6 arcsec"); R = {}
    for turn in (0,) + TURNS:
        A, (B, n) = several(p, turn), alone(p, turn); R[turn] = A, B; f = np.array([v["s"] * 24 for v in B if abs(v["s"] * 24) > .8 and v["es"] * 24 < .06])
        print("real  " if turn == 0 else "turned", turn, "| one asteroid:", len(B), "of", n, "fit a changed time; whole hours", sum(0 < abs(whole(v)) < 24 for v in B), "whole days", sum(abs(whole(v)) >= 24 for v in B), "| minutes from the whole hour", np.histogram((f - np.rint(f)) * 60, np.arange(-30, 31, 6))[0], flush=True)
    pickle.dump(R, open(path("search.pkl"), "wb"))
