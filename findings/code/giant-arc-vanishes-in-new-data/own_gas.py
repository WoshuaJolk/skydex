"""Plan 5, part A: the arc's volume in our own list of clouds, found by finder.py in DESI's public spectra.
usage: python own_gas.py gather | design | iron | test hull|tube NPLACES [arc|nearer|farther] | discovery_quasars | sdss_v FILE"""
import sys, os, pathlib
import numpy as np, pandas as pd
from lib import *
from lib import _classes, _in_box, _package

MG, REST = 2796.354, 1570.0  # nothing is searched blueward of 1570 Angstrom in the quasar's rest frame (its own broad absorption)
S1, S2 = 4.0, 2.5


def firm(q, a, e, b, d):
    """Rules for a cloud: width number, strength and error of the stronger line, then of the weaker one."""
    with np.errstate(divide="ignore", invalid="ignore"):
        return (q < 1.5) & (a >= S1 * e) & (b >= S2 * d) & (b / a > 0.45) & (b / a < 1.25)


TAB = pathlib.Path(__file__).resolve().parent / "tables"


def gather():
    """All parts of the search in one file. No positions are looked at."""
    N, T, C, X, J = [], [], [], [], []
    Q = pd.read_pickle(WORK / "desi_quasars.pkl").drop_duplicates("TARGETID").set_index("TARGETID")
    n = 0
    for p in sorted((WORK / "found").glob("*.npz")):
        d = np.load(p)
        T.append(d["tid"])
        N.append(d["noise"])
        for tag, out in (("real", C), ("wrong", X)):
            r = d[tag]
            r = r[firm(*r[:, 2:7].T)]
            out.append(np.c_[r[:, 0] + n, r[:, 1:]])
        J.append(np.c_[d["inj"], d["fake"]])
        n += len(d["tid"])
    T = np.concatenate(T)
    q = Q.loc[T]
    np.savez(WORK / "own_search.npz", tid=T, ra=q.TARGET_RA.values, dec=q.TARGET_DEC.values, zq=q.ZMED.values, noise=np.concatenate(N), real=np.concatenate(C), wrong=np.concatenate(X), inj=np.concatenate(J))
    print(n, "spectra")


ZB = np.linspace(0.622, 0.982, 25)


def first_z(zq):  # lowest cloud redshift that is searched in a quasar's spectrum
    return REST * (1 + zq) / MG - 1


class Search:
    def __init__(s):
        d = np.load(WORK / "own_search.npz")
        s.d = {k: d[k] for k in d.files}
        s.v = vec(s.d["ra"], s.d["dec"])
        zq = s.d["zq"]
        s.zmin, s.zmax = first_z(zq), np.minimum(2740 * (1 + zq) / MG - 1, 9)
        s.good = ~repeat_field(s.v)
        s.box = _in_box(s.d["ra"], s.d["dec"], ARC_BOX)
        j = s.d["inj"]
        z, w = j[:, 0], j[:, 1]
        ok = s.good & ~s.box & (z > s.zmin) & (z < s.zmax)
        k = np.clip(np.searchsorted(ZB, z), 1, 24)
        e = s.d["noise"][np.arange(len(z)), k]
        s.x, s.hit = w * (1 + z) / e, (j[:, 4] > 0) & firm(*j[:, 6:11].T)
        s.x, s.hit, s.w = s.x[ok], s.hit[ok], w[ok]
        s.xb = np.r_[0, 2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 30, 1e9]
        b = np.digitize(s.x, s.xb) - 1
        s.C = np.bincount(b, weights=s.hit, minlength=13) / np.maximum(np.bincount(b, minlength=13), 1)

    def clouds(s, tag="real"):
        r = s.d[tag]
        i, z = r[:, 0].astype(int), (4400 + 0.8 * r[:, 1]) / MG - 1
        k = s.good[i] & (z > s.zmin[i]) & (z < s.zmax[i])
        return i[k], z[k], r[k, 3] / (1 + z[k]), r[k, 3] / r[k, 4]

    def reach(s, W0=0.7):
        """Expected number of real clouds per unit redshift at each node, for an exponential distribution of strengths."""
        w = np.linspace(0.05, 6, 120)
        n = np.exp(-w / W0) / W0 * (w[1] - w[0])
        xm = np.r_[0, 0.5 * (s.xb[1:-2] + s.xb[2:-1]), 40]
        C = s.C
        lx = np.linspace(-3, 6, 400)  # log of (1+z)/noise
        g = np.array([(n * np.interp(w * np.exp(a), xm, C)).sum() for a in lx])
        return np.interp(np.log((1 + ZB)[None] / s.d["noise"]), lx, g)


def package(S, zlo=ZLO, zhi=ZHI, near=None, sel=None, tag="real", box=ARC_BOX, ncl=20):
    """Sightlines and clouds in the form that lib.py counts. Quasars that reach only the far part of the slice go in groups by where they start."""
    use = S.good & (S.zmin < zhi - 0.015) & (S.zmax > zhi)
    if sel is not None:
        use &= sel
    if near is not None:
        use &= ~np.isfinite(cKDTree(near).query(S.v, distance_upper_bound=2 * np.sin(np.radians(60 / 3600) / 2))[0])
    R = S.reach()
    edges = np.r_[-1, np.linspace(zlo, zhi - 0.015, 8)]  # start redshifts
    g = np.linspace(zlo, zhi, 241)
    gm = 0.5 * (g[1:] + g[:-1])
    ii = np.flatnonzero(use)
    sv = np.searchsorted(edges[1:], S.zmin[ii])  # 0: whole slice; k: starts before edges[k + 1]
    start = np.r_[zlo, edges[2:]]
    m = (ZB >= zlo - 1e-6) & (ZB <= zhi + 1e-6)
    inb = np.zeros((len(ii), m.sum()))
    zz = ZB[m]
    q = np.array([1.0]) * 0
    Rm = R[ii][:, m] * (zz[None] >= start[sv][:, None] - 1e-9)
    qual = np.trapezoid(Rm, zz, axis=1)
    i, z, w, sn = S.clouds(tag)
    idx = np.full(len(S.v), -1)
    idx[ii] = np.arange(len(ii))
    p = idx[i]
    k = (p >= 0) & (z >= zlo) & (z <= zhi)
    p, z, w = p[k], z[k], w[k]
    k = z >= start[sv[p]]
    p, z, w = p[k], z[k], w[k]
    cal = ~S.box[ii] if box is not None else np.ones(len(ii), bool)
    lam = _classes(qual, p, cal, ncl)
    if box is not None:  # and a second factor by quasar redshift: broad lines in the quasar's own light make some redshifts richer in false pairs
        zq = S.d["zq"][ii]
        b = np.clip(np.digitize(zq, np.quantile(zq, np.linspace(0, 1, 41))) - 1, 0, 39)
        lam = lam * (np.bincount(b[p][cal[p]], minlength=40) / np.bincount(b[cal], weights=lam[cal], minlength=40))[b]
    H = []
    for c in range(len(start)):
        r = np.interp(gm, zz, R[ii[sv == c]][:, m].mean(0)) * (gm >= start[c])
        H.append(np.r_[0, np.cumsum(r)] / r.sum())
    G = _package(S.v[ii], lam, sv, p, z, g, H, ["DESI, own search"])
    G["w"], G["qual"], G["cal"], G["ii"] = w, qual, cal, ii
    return G


def design():
    """Numbers of the search itself. Nothing inside the arc's surroundings is counted."""
    S = Search()
    i, z, w, sn = S.clouds()
    a, b, c, e = S.clouds("wrong")
    o, q = ~S.box[i], ~S.box[a]
    print(len(S.v), "spectra;", o.sum(), "clouds outside the box;", q.sum(), "wrong pairs")
    print("share recovered by strength over noise:", *(f"{l:g}+:{x:.2f}" for l, x in zip(S.xb, S.C)))
    for l, h in ((0.2, 0.5), (0.5, 1), (1, 2), (2, 4)):
        k = (S.w > l) & (S.w < h)
        print(f"  rest strength {l}-{h}: {100 * S.hit[k].mean():.1f}% of {k.sum()} fake clouds found")
    for l, h in ((4, 5), (5, 6), (6, 8), (8, 12), (12, 999)):
        print(f"  signal-to-noise {l}-{h}: {((sn > l) & (sn < h) & o).sum()} clouds, {((e > l) & (e < h) & q).sum()} wrong pairs")
    for lo in (0.622, 0.742, 0.862):
        k, m = o & (z > lo) & (z < lo + 0.12), q & (b > lo) & (b < lo + 0.12)
        print(f"  slice {lo}: {k.sum()} clouds, {m.sum()} wrong pairs")
    M = pd.read_pickle(WORK / "desi_clouds.pkl")
    P = pd.DataFrame(dict(tid=S.d["tid"], k=np.arange(len(S.v)))).drop_duplicates("tid").set_index("tid").k
    M = M[M.TARGETID.isin(P.index)]
    k = P[M.TARGETID].values
    y = S.good[k] & ~S.box[k] & (M.Z_MGII.values > np.maximum(S.zmin[k], 0.625)) & (M.Z_MGII.values < np.minimum(S.zmax[k], 0.979))
    k, zz = k[y], M.Z_MGII.values[y]
    T = cKDTree(np.c_[i * 1.0, z * 100])
    print("published clouds in the same light:", len(k), "of which found here:", np.isfinite(T.query(np.c_[k * 1.0, zz * 100], distance_upper_bound=0.4)[0]).sum())
    G = package(S)
    lam = np.zeros(1)
    for name, t in (("spectrum quality", G["qual"]), ("quasar redshift", S.d["zq"][G["ii"]]), ("galactic latitude (sine)", np.abs(G["v"] @ vec(np.array([192.86]), np.array([27.13]))[0]))):
        ed = np.quantile(t[G["cal"]], np.linspace(0, 1, 9))
        b = np.clip(np.digitize(t, ed) - 1, 0, 7)
        c = G["cal"]
        n = np.bincount(b[G["ap"]][c[G["ap"]]], minlength=8)
        x = np.bincount(b[c], weights=G["lam"][c], minlength=8)
        print("  found/expected by", name, np.round(n / x, 2), "+-", round(1 / np.sqrt(n.mean()), 2))


def iron():
    """Are the clouds real? Mean strength of iron (2600 Angstrom) at the redshift of the clouds, against that of magnesium."""
    import finder

    S = Search()
    i, z, w, sn = S.clouds()
    a, b, c, e = S.clouds("wrong")
    M = pd.read_pickle(WORK / "desi_clouds.pkl")
    P = pd.DataFrame(dict(tid=S.d["tid"], k=np.arange(len(S.v)))).drop_duplicates("tid").set_index("tid").k
    M = M[M.TARGETID.isin(P.index)]
    known = np.isfinite(cKDTree(np.c_[P[M.TARGETID].values * 1.0, M.Z_MGII.values * 100]).query(np.c_[i * 1.0, z * 100], distance_upper_bound=0.4)[0])
    keep = lambda k, z: ~S.box[k] & (z > 0.76) & (z < 0.975) & (2600 * (1 + z) / (1 + S.d["zq"][k]) > 1570)
    rng, start, n = np.random.default_rng(4), {}, 0
    files = sorted((WORK / "found").glob("*.npz"))
    first = np.cumsum([0] + [len(np.load(p)["tid"]) for p in files])
    use = rng.permutation(len(files))[:1500]
    T = {k: [] for k in ("listed", "ours 4-5", "ours 5-6", "ours 6-8", "ours 8+", "wrong 4-5", "wrong 5+")}
    for f in use:
        lo, hi = first[f], first[f + 1]
        m, q = np.flatnonzero((i >= lo) & (i < hi) & keep(i, z)), np.flatnonzero((a >= lo) & (a < hi) & keep(a, b))
        if not len(m) + len(q):
            continue
        d = np.load(WORK / "spectra" / files[f].name)
        F, V = d["flux"].astype(float), d["ivar"].astype(float)
        for src, ks, kk, zz, ww, ss in (("ours", m, i, z, w, sn), ("wrong", q, a, b, c, e)):
            for k in ks:
                j = kk[k] - lo
                co = finder.continuum(F[j], V[j])
                W, E = finder.line_strength(F[j], V[j], co)
                x = lambda lam: int(round((lam * (1 + zz[k]) - 4400) / 0.8))
                r = [W[1, x(l)] / (1 + zz[k]) for l in (2600.17, 2586.65)] + [E[1, x(2600.17)] / (1 + zz[k]), ww[k]]
                if r[2] > 3:
                    continue
                g = "listed" if src == "ours" and known[k] else src + " " + (("4-5" if ss[k] < 5 else "5-6" if ss[k] < 6 else "6-8" if ss[k] < 8 else "8+") if src == "ours" else ("4-5" if ss[k] < 5 else "5+"))
                T[g].append(r)
    for g, r in T.items():
        r = np.array(r)
        u = 1 / (r[:, 2] ** 2 + 0.3**2)
        x = (r[:, 0] * u).sum() / (r[:, 3] * u).sum()
        B = [((r[t, 0] * u[t]).sum() / (r[t, 3] * u[t]).sum()) for t in rng.integers(0, len(r), (300, len(r)))]
        print(f"  {g}: {len(r)} clouds, iron over magnesium {x:.3f} +- {np.std(B):.3f}")


PURITY = 0.74  # share of real clouds in the list, from the iron lines


def save(name, rows):
    import csv

    TAB.mkdir(exist_ok=True)
    with open(TAB / name, "w", newline="") as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print("wrote", name, len(rows))


def moved(dz):
    """The arc's volumes, its clouds all moved by dz in redshift."""
    ra, de, z, main = arc_members()
    X = PAPER.xyz(ra, de, z + dz)
    return [X[main], X[~main]]


PLACES = (("arc", 0.0), ("nearer", -0.12), ("farther", 0.12))


def test(kind="hull", nplaces=500, only=""):
    """The arc's volume, and the same outline in the two neighbouring slices (nearer, farther), where nothing is claimed."""
    S, rows, places = Search(), [], []
    near = vec(*arc_members()[:2])
    for name, dz in [p for p in PLACES if only in ("", p[0])]:
        zl, zh = ZLO + dz, ZHI + dz
        A = Shape(moved(dz), kind)
        G = package(S, zl, zh, near=near)
        n, e = A.count(G)
        s = np.array(G["T"].query_ball_point(A.c, 2 * np.sin(A.rad / 2)), int)
        cross = int((A.expect(G["v"][s], np.ones(len(s)), G["sv"][s], G["zg"], G["H"]) > 0).sum())
        P = random_gas_places(A, G, int(nplaces), np.random.default_rng(11), 20000)
        far = P[P[:, 2] > 25]
        x = far[:, 0] / far[:, 1] - 1
        sd = np.sqrt(np.mean((x - x.mean()) ** 2) * 1.0)
        rng = np.random.default_rng(3)
        k, w = np.repeat(far[:, 0], 50), np.repeat(far[:, 1], 50)
        rec = {a: ((k + rng.poisson(a * PURITY * w)) / w - 1 > 3 * sd).mean() for a in (1.3, 1.0, 0.5)}
        r = n / e - 1
        print(f"{kind} {name}: {cross} sightlines, {n} found, {e:.1f} expected, {r:+.3f} +- {sd:.3f} ({len(far)} places, their mean {x.mean():+.3f}); in real clouds {r / PURITY:+.2f} +- {sd / PURITY:.2f}; 95% limit {r / PURITY + 1.645 * sd / PURITY:+.2f}")
        print(f"    an excess of 1.0 would give {e * (1 + PURITY):.0f}, 1.3 {e * (1 + 1.3 * PURITY):.0f}; the result lies {(PURITY - r) / sd:.1f} scatters below 1.0; share of places with more {np.mean(x >= r):.2f}; planted arcs seen at 3 sigma: " + ", ".join(f"{a}: {100 * b:.1f}%" for a, b in rec.items()), flush=True)
        rows.append(dict(volume=kind, place=name, sightlines=cross, found=n, expected=round(e, 2), scatter=round(sd, 4), places=len(far)))
        places += [dict(volume=kind, place=name, found=int(p[0]), expected=round(p[1], 2), deg_from_arc=round(p[2], 1)) for p in P]
        if dz:
            continue
        # leave out a tenth of the outline at a time; thirds of spectrum quality; only clouds that the published list has, or has not
        ei = A.expect(G["v"][s], G["lam"][s], G["sv"][s], G["zg"], G["H"])
        ins = A.inside(G["ax"])
        fi = np.bincount(np.searchsorted(np.sort(s), G["ap"][ins]), minlength=len(s))
        o = np.argsort(s)
        ei, s2 = ei[o], s[o]
        ra = radec(G["v"][s2])[0]
        ed = np.interp(np.linspace(0, 1, 11), np.cumsum(ei[np.argsort(ra)]) / ei.sum(), np.sort(ra))
        t = np.clip(np.digitize(ra, ed) - 1, 0, 9)
        L = [fi[t != q].sum() / ei[t != q].sum() - 1 for q in range(10)]
        print("    leaving out each tenth in turn:", np.round(L, 2))
        print("    each tenth alone, found/expected:", [f"{fi[t == q].sum()}/{ei[t == q].sum():.0f}" for q in range(10)])
        q = G["qual"][s2]
        ed = np.interp([0, 1 / 3, 2 / 3, 1], np.cumsum(ei[np.argsort(q)]) / ei.sum(), np.sort(q))
        for a in range(3):
            m = (q >= ed[a]) & (q <= ed[a + 1] if a == 2 else q < ed[a + 1])
            rows.append(dict(volume=kind, place=f"arc, spectra of quality third {a + 1}", sightlines=int(m.sum()), found=int(fi[m].sum()), expected=round(ei[m].sum(), 2), scatter="", places=""))
            print(f"    quality third {a + 1}: {m.sum()} spectra, {fi[m].sum()} found, {ei[m].sum():.1f} expected")
        # quasars behind the outline against the same outline elsewhere
        zq, lam = S.d["zq"][G["ii"]], G["lam"]
        T, rot, R = G["T"], np.random.default_rng(5), []
        hit = lambda U: A.expect(U, np.ones(len(U)), np.zeros(len(U), int), G["zg"], [np.linspace(0, 1, len(G["zg"]))]) > 0
        here = s2[ei > 0]
        for _ in range(400):
            u = G["v"][rot.integers(len(G["v"]))]
            Q = random_rot(A.c, u, rot)
            j = np.array(T.query_ball_point(u, 2 * np.sin(A.rad / 2)), int)
            j = j[hit(G["v"][j] @ Q)]
            if len(j) > 0.5 * len(here):
                R.append((len(j), np.median(zq[j]), lam[j].mean() * 1e3))
        R = np.array(R)
        print(f"    quasars behind the outline: {len(here)} (elsewhere {np.median(R[:, 0]):.0f} +- {R[:, 0].std():.0f}), median redshift {np.median(zq[here]):.3f} ({R[:, 1].mean():.3f} +- {R[:, 1].std():.3f}), clouds expected per 1000 quasars {lam[here].mean() * 1e3:.2f} ({R[:, 2].mean():.2f} +- {R[:, 2].std():.2f})", flush=True)
    tag = f"{kind}_{only}" if only else kind
    save(f"own_search_{tag}.csv", rows)
    save(f"own_search_places_{tag}.csv", places)


def discovery_quasars():
    """Are the discovery quasars behind the arc special? Number, redshift and spectrum quality against the same outline elsewhere."""
    Q = np.load(WORK / "zm_quasars.npz")
    v = vec(Q["ra"], Q["dec"])
    use = (Q["zq"] > ZHI) & reaches(Q["zq"], ZHI) & ~repeat_field(v)
    G, v = discovery_sightlines(), v[use]
    x, rows = dict(redshift=Q["zq"][use], spectrum_quality=Q["sn"][use], expected_clouds=G["lam"]), []
    for kind in ("hull", "tube"):
        A, T, rng, R = Shape(moved(0), kind), G["T"], np.random.default_rng(5), []
        hit = lambda U: A.expect(U, np.ones(len(U)), np.zeros(len(U), int), G["zg"], [np.linspace(0, 1, len(G["zg"]))]) > 0
        look = lambda j: [len(j)] + [y[j].mean() if k == "expected_clouds" else np.median(y[j]) for k, y in x.items()]
        j = np.array(T.query_ball_point(A.c, 2 * np.sin(A.rad / 2)), int)
        me = look(j[hit(v[j])])
        for _ in range(600):
            u = v[rng.integers(len(v))]
            back = random_rot(A.c, u, rng)
            j = np.array(T.query_ball_point(u, 2 * np.sin(A.rad / 2)), int)
            j = j[hit(v[j] @ back)]
            if len(j) > 0.5 * me[0]:
                R.append(look(j))
        R = np.array(R)
        for q, (name, m) in enumerate(zip(["quasars", *x], me)):
            rows.append(dict(volume=kind, what=name, at_the_arc=round(m, 5), elsewhere=round(R[:, q].mean(), 5), scatter=round(R[:, q].std(), 5), places=len(R), share_with_more=round(np.mean(R[:, q] > m), 3)))  # fmt: skip
            print(rows[-1])
    save("discovery_quasars.csv", rows)


def sdss_v(name):
    """Part B: how many of the SDSS-V quasars (data release 20) are new and stand behind the arc?"""
    from astropy.io import fits

    d = fits.getdata(name, 1)
    z = np.asarray(d["Z_SYS"], float)
    v = vec(np.asarray(d["RA"], float), np.asarray(d["DEC"], float))
    P, S = pd.read_pickle(WORK / "desi_quasars.pkl"), pd.read_pickle(WORK / "sdss_quasars.pkl")
    old = cKDTree(np.r_[vec(P.TARGET_RA.values, P.TARGET_DEC.values), vec(S.RA.values, S.DEC.values)])
    new = ~np.isfinite(old.query(v, distance_upper_bound=2 * np.sin(np.radians(1.5 / 3600) / 2))[0]) & (z > ZHI + 0.02) & (z < 3)
    u = np.unique(np.round(v[new], 5), axis=0)  # one entry per quasar
    u /= np.linalg.norm(u, axis=1)[:, None]
    grid = np.linspace(ZLO, ZHI, 200)
    cross = {k: int((Shape(moved(0), k).expect(u, np.ones(len(u)), np.zeros(len(u), int), grid, [np.linspace(0, 1, 200)]) > 0).sum()) for k in ("hull", "tube")}
    print(len(d), "spectra;", len(u), "new quasars beyond the slice;", cross)
    save("sdss_v.csv", [dict(entries=len(d), new_quasars_beyond_the_slice=len(u), behind_hull=cross["hull"], behind_tube=cross["tube"])])


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
