"""Plan 5, part D: clouds that gather like real ones, in 25 simulated universes made for DESI, on the real quasar sightlines.
usage: python universes.py link MOCK R SHARE      how strongly galaxies gather around the simulated clouds
       python universes.py skies MOCK R SHARE N   the arc's recipe on N draws of clouds, and the same groups in new light
       with SHARE = 0 the clouds ignore the simulated universe: the same sky with chance alone (new light is then left out)
       python universes.py compare                the real groups against the simulated ones, and how often an arc turns up"""
import sys, os
import numpy as np, healpy as hp
from lib import *
from other_groups import SLICES, linking, north


class Sky:
    """One simulated universe in one slice."""

    def __init__(s, mock, zl, zh):
        s.zl, s.zh = zl, zh
        s.F = Field(read_cat(f"mocks/{mock}/LRG_NGC_clustering.dat.fits", zl, zh), read_cat("mocks/0/LRG_NGC_0_clustering.ran.fits", zl, zh), zl, zh)

    def pairs(s, v, tree, X, d, u, w, R):
        """Chords of sightlines through balls of radius R around the points: sightline, point, half length times weight."""
        out = []
        o = np.argsort(d)
        for k in np.array_split(o, 6):  # steps in distance, so that the search angle fits
            r = 2 * np.sin(R / d[k].min() / 2)
            L = tree.query_ball_point(u[k], r, workers=1)
            m = np.array([len(x) for x in L])
            if not m.sum():
                continue
            i, j = np.concatenate([np.asarray(x, int) for x in L if len(x)]), np.repeat(k, m)
            c = np.einsum("ij,ij->i", v[i], X[j])
            h2 = R * R - (d[j] ** 2 - c * c)
            q = h2 > 0
            out.append((i[q], j[q], c[q], np.sqrt(h2[q])))
        return [np.concatenate(x) for x in zip(*out)]

    def light(s, G, R):
        """Link a set of sightlines to this universe. Kept: every chord with its share of the sightline's yield."""
        v = G["v"]
        tree = cKDTree(v)
        zc = 0.5 * (G["zg"][1:] + G["zg"][:-1])
        D = PAPER.dc(zc)
        dens = np.array([np.diff(H) / np.diff(PAPER.dc(G["zg"])) for H in G["H"]])  # chance per Mpc
        f = lambda i, c: np.where((c > PAPER.dc(s.zl)) & (c < PAPER.dc(s.zh)), np.take_along_axis(np.array([np.interp(c, D, y) for y in dens]), G["sv"][i][None], 0)[0], 0)
        F = s.F
        ip = hp.vec2pix(128, *F.rv.T)
        cov = np.bincount(ip, weights=F.rw, minlength=hp.nside2npix(128))  # expected galaxies per pixel: DESI's coverage
        E = cov[hp.vec2pix(128, *v.T)]
        i, j, c, h = s.pairs(v, tree, F.dx, F.dd, F.dv, F.dw, R)
        ok = E > 0.35 * np.median(cov[cov > 0])  # DESI covers this sightline
        p = np.where(ok[i], F.dw[j] * 2 * h * f(i, c) / np.where(ok, E, 1)[i], 0)
        norm = p.sum() / ok.sum()  # mean share per covered sightline, to be 1
        G["cov"], G["pi"], G["pc"], G["ph"], G["pp"] = ok, i, c, h, p / norm

    def draw(s, G, share, rng):
        """Clouds: a share follows the galaxies, the rest is random."""
        lam, ok = G["lam"], G["cov"]
        n = rng.poisson(share * lam[G["pi"]] * G["pp"])
        k = np.repeat(np.arange(len(n)), n)
        i1, d1 = G["pi"][k], G["pc"][k] + rng.uniform(-1, 1, len(k)) * G["ph"][k]
        i2 = np.repeat(np.arange(len(lam)), rng.poisson(np.where(ok, 1 - share, 1) * lam))
        z, x = np.zeros(len(i2)), rng.random(len(i2))
        for q, H in enumerate(G["H"]):
            m = G["sv"][i2] == q
            z[m] = np.interp(x[m], H, G["zg"])
        i, d = np.r_[i1, i2], np.r_[d1, PAPER.dc(z)]
        q = (d > PAPER.dc(s.zl)) & (d < PAPER.dc(s.zh))
        i, d = i[q], d[q]
        _, u = np.unique(np.round(i * 1e5 + d / 12), return_index=True)  # one cloud per 12 Mpc of a sightline
        i, d = i[u], d[u]
        out = dict(G)
        out["ap"], out["az"], out["ax"], out["aT"] = i, PAPER.zof(d), G["v"][i] * d[:, None], cKDTree(G["v"][i])
        return out


def sightlines(which, zl, zh):
    G = discovery_sightlines(zl, zh) if which == "old" else new_sightlines(zlo=zl, zhi=zh, verbose=False)
    ra, de = radec(G["v"])
    k = (ra > 90) & (ra < 300)
    H = dict(G)
    H["v"], H["lam"], H["sv"] = G["v"][k], G["lam"][k] * 1.0, G["sv"][k]
    n = north(G).sum()
    H["lam"] *= n / H["lam"].sum()  # as many clouds as the real sky has
    H["T"], H["n"] = cKDTree(H["v"]), n
    return H


def save(name, rows):
    import csv, pathlib
    p = pathlib.Path(__file__).parent / "tables"
    p.mkdir(exist_ok=True)
    with open(p / name, "w", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print("wrote", name, len(rows))


def link(mock, R, share):
    R, share = float(R), float(share)
    zl, zh = 0.742, 0.862
    S, G, rng = Sky(mock, zl, zh), sightlines("new", zl, zh), np.random.default_rng(1)
    S.light(G, R)
    C = S.draw(G, share, rng)
    X = C["ax"][G["cov"][C["ap"]]]
    X = X[rng.permutation(len(X))[:5000]]
    dd = np.linalg.norm(X, axis=1)
    X = X[(dd > PAPER.dc(zl) + 45) & (dd < PAPER.dc(zh) - 45)]
    T, Tr = cKDTree(S.F.dx), cKDTree(S.F.rx)
    print(mock, R, share, len(X), end=" ")
    for r in (10, 20, 31, 45):
        a = sum(S.F.dw[np.asarray(x, int)].sum() for x in T.query_ball_point(X, r))
        b = sum(S.F.rw[np.asarray(x, int)].sum() for x in Tr.query_ball_point(X, r))
        print(f"{r}: {a / b - 1:+.3f}", end="  ")
    print()


def skies(mock, R, share, N):
    R, share, N = float(R), float(share), int(N)
    rows = []
    for a, (zl, zh) in enumerate(SLICES):
        S, O = Sky(mock, zl, zh), sightlines("old", zl, zh)
        W = sightlines("new", zl, zh) if share > 0 else O  # chance alone needs no second look
        S.light(O, R)
        if share > 0:
            S.light(W, R)
        L = linking(O["n"], zl, zh)
        for t in range(N):
            rng = np.random.default_rng([int(mock), a, t])
            C, D = S.draw(O, share, rng), S.draw(W, share, rng)
            lab = fof(C["ax"], L)
            u, c = np.unique(lab, return_counts=True)
            for g in u[c >= 20]:
                Y = C["ax"][lab == g]
                A = Shape([Y])
                i = np.array(O["T"].query_ball_point(A.c, 2 * np.sin(A.rad / 2)), int)
                cov = O["cov"][i][A.expect(O["v"][i], O["lam"][i], O["sv"][i], O["zg"], O["H"]) > 0].mean()
                (n, e), (n2, e2) = A.count(C), A.count(D)
                (G1, E1, *_) = S.F.excess(A)
                rows.append(dict(universe=mock, z_low=zl, draw=t, clouds=len(Y), length_mpc=round(np.linalg.norm(Y[:, None] - Y[None], axis=2).max()), covered=round(cov, 3),
                                 found=n, expected=round(e, 2), new_found=n2, new_expected=round(e2, 2), galaxies=round(G1, 1), galaxies_expected=round(E1, 1), sky_covered=round(O["cov"].mean(), 3)))  # fmt: skip
    save(f"universes_{mock}.csv" if share > 0 else f"chance_{mock}.csv", rows)


def compare():
    """Real and simulated groups with the same share of sightlines inside DESI's map; errors from drawing whole universes again and again."""
    import pandas as pd, pathlib
    from other_groups import find_groups

    p, rows = pathlib.Path(__file__).parent / "tables", []
    for zl, zh in SLICES:  # the share of covered sightlines for the real groups
        F = Field(read_cat("mocks/0/LRG_NGC_clustering.dat.fits", zl, zh), read_cat("mocks/0/LRG_NGC_0_clustering.ran.fits", zl, zh), zl, zh)
        c = np.bincount(hp.vec2pix(128, *F.rv.T), weights=F.rw, minlength=hp.nside2npix(128))
        ok = c > 0.35 * np.median(c[c > 0])
        G, N, L, X, w, lab, big = find_groups(zl, zh)
        for g in big:
            A = Shape([X[lab == g]])
            i = np.array(G["T"].query_ball_point(A.c, 2 * np.sin(A.rad / 2)), int)
            k = A.expect(G["v"][i], G["lam"][i], G["sv"][i], G["zg"], G["H"]) > 0
            rows.append(dict(z_low=zl, clouds=int((lab == g).sum()), covered=round(ok[hp.vec2pix(128, *G["v"][i][k].T)].mean(), 3)))
    cov = pd.DataFrame(rows)
    assert (cov.clouds.values == real.clouds.values).all()
    real["covered"] = cov.covered
    real = real.rename(columns=dict(discovery_found="found", discovery_expected="expected", galaxies_hull="galaxies", galaxies_hull_expected="galaxies_expected"))
    read = lambda name: pd.concat([pd.read_csv(f) for f in sorted(p.glob(name + "_[0-9]*.csv"))])
    sim, luck, rng, out = read("universes"), read("chance"), np.random.default_rng(1), []
    print("the arc's own share of covered sightlines:", real[real.giant_arc == "yes"].covered.values)
    ex = lambda d, a: d[a].sum() / d[a + "_expected" if a != "found" else "expected"].sum() - 1
    for lo in (0, 0.5, 0.8):
        r, s = real[real.covered >= lo], sim[sim.covered >= lo]
        for a in ("found", "new_found", "galaxies"):
            b = {"found": "expected", "new_found": "new_expected", "galaxies": "galaxies_expected"}[a]
            f = lambda d: d[a].sum() / d[b].sum() - 1
            many = np.array([f(s.iloc[rng.integers(len(s), size=len(r))]) for _ in range(2000)])
            out.append(dict(test=a, covered_from=lo, real_groups=len(r), real_excess=round(f(r), 4), simulated_groups=len(s), simulated_excess=round(f(s), 4),
                            scatter=round(many.std(), 4), scatters_apart=round((f(r) - f(s)) / many.std(), 2)))  # fmt: skip
            print(out[-1])
    save("universes_against_real_groups.csv", out)
    out = []
    for name, d in (("simulated universes", sim), ("chance alone", luck)):
        U, sky = np.unique(d.universe), d.sky_covered.mean()
        draws = 4 * len(SLICES)
        for what, m in (("44 clouds and +121%", (d.clouds >= 44) & (d.found >= 2.21 * d.expected)), ("also 742 Mpc long", (d.clouds >= 44) & (d.found >= 2.21 * d.expected) & (d.length_mpc >= 742))):
            for where, k in (("whole sky", m), ("where DESI's map covers half of it or more", m & (d.covered >= 0.5))):
                n = np.array([(k & (d.universe == u)).sum() for u in U])
                f = 1 if where == "whole sky" else sky
                out.append(dict(clouds=name, group=what, where=where, slice_skies=len(U) * draws, groups=n.sum(), per_100_slice_skies=round(100 * n.mean() / draws / f, 2), error=round(100 * n.std(ddof=1) / len(U) ** 0.5 / draws / f, 2)))  # fmt: skip
                print(out[-1])
    save("universes_how_often.csv", out)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
