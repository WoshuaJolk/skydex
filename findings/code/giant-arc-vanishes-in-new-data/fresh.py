"""Plan 6: gas clouds that no list behind the arc or the rings has ever held.
Our finder (finder.py) went through every DESI DR1 quasar spectrum of the northern sky, now also those of the quasars that Zhu & Menard had
searched. Clouds that the SDSS lists already hold (Zhu & Menard 2013, Anand et al. 2021) are taken out. What is left is new light, or lines too weak
for the older spectra. If clouds are scattered at random over the matter, those that a list holds and those that it misses are independent
draws, so a pattern that came about by chance in the lists does not come back here, and real matter does.
usage: python fresh.py gather | iron | design | test VOLUME NPLACES SEED"""
import sys, pathlib

import numpy as np, pandas as pd
from lib import *
from lib import _classes, _in_box, _package
import own_gas
from own_gas import Search, ZB, firm

TAB = pathlib.Path(__file__).resolve().parent / "tables"
BOX = (180, 250, 28, 64)  # the arc and both rings; no yield is measured here


def save(name, rows):
    import csv

    TAB.mkdir(exist_ok=True)
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(TAB / name, "w", newline="") as f:
        w = csv.DictWriter(f, keys, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print("wrote", name, len(rows))


def gather():
    """Both parts of the search in one file, with a mark on clouds that an SDSS list holds. No positions are looked at."""
    old = np.load(WORK / "own_search.npz")
    Q = pd.read_pickle(WORK / "desi_quasars.pkl").drop_duplicates("TARGETID").set_index("TARGETID")
    T, N, C, X, J, n = [old["tid"]], [old["noise"]], [old["real"]], [old["wrong"]], [old["inj"]], len(old["tid"])
    for p in sorted((WORK / "found_zm").glob("*.npz")):
        d = np.load(p)
        T.append(d["tid"])
        N.append(d["noise"])
        for tag, out in (("real", C), ("wrong", X)):
            r = d[tag]
            r = r[firm(*r[:, 2:7].T)]
            out.append(np.c_[r[:, 0] + n, r[:, 1:]])
        J.append(np.c_[d["inj"], d["fake"]])
        n += len(d["tid"])
    T, C = np.concatenate(T), np.concatenate(C)
    q = Q.loc[T]
    v = vec(q.TARGET_RA.values, q.TARGET_DEC.values)
    # what the SDSS lists hold: every entry, whatever its strength
    A, Z = pd.read_pickle(WORK / "sdss_clouds.pkl"), np.load(WORK / "zm_clouds.npz")
    kv = np.r_[vec(A.RA_QSO.values, A.DEC_QSO.values), vec(Z["ra"], Z["dec"])]
    kz = np.r_[A.Z_ABS.values, Z["z"]]
    i, z = C[:, 0].astype(int), (4400 + 0.8 * C[:, 1]) / own_gas.MG - 1
    a = 2 * np.radians(2.0 / 3600) / 2
    f = 0.004 / a  # 2 arcsec on the sky, 0.004 in redshift
    known = np.isfinite(cKDTree(np.c_[kv, kz / f]).query(np.c_[v[i], z / f], distance_upper_bound=a, p=np.inf)[0])
    # the SDSS spectrum of the same quasar, if there is one, and its quality
    S = pd.read_pickle(WORK / "sdss_quasars.pkl")
    d, j = cKDTree(vec(S.RA.values, S.DEC.values)).query(v, distance_upper_bound=a)
    sn = np.where(np.isfinite(d), S.SN_MEDIAN_ALL.values[np.minimum(j, len(S) - 1)], -1.0)
    print(n, "spectra,", len(C), "clouds,", known.sum(), "of them in an SDSS list;", (sn >= 0).sum(), "quasars with an SDSS spectrum")
    np.savez(WORK / "own_search_all.npz", tid=T, ra=q.TARGET_RA.values, dec=q.TARGET_DEC.values, zq=q.ZMED.values, zm=q.ZM.values, sdss=sn, noise=np.concatenate(N), real=C, known=known, wrong=np.concatenate(X), inj=np.concatenate(J))


class All(Search):
    """own_gas.Search on the whole list. fresh: only the clouds that no SDSS list holds."""

    def __init__(s, fresh=True):
        keep, load = own_gas.np.load, np.load
        own_gas.np.load = lambda f, **k: load(str(f).replace("own_search.npz", "own_search_all.npz"), **k)
        try:
            super().__init__()
        finally:
            own_gas.np.load = keep
        if fresh:
            s.d["real"] = s.d["real"][~s.d["known"]]
        s.box = _in_box(s.d["ra"], s.d["dec"], BOX)
        sn = s.d["sdss"]
        e = np.quantile(sn[sn >= 0], np.linspace(0, 1, 11)[1:-1])
        s.group = np.where(sn < 0, 0, 1 + np.digitize(sn, e) + 10 * s.d["zm"])  # no SDSS spectrum, or tenths of its quality, searched in 2013 or not


def package(S, zlo, zhi, sel=None):
    """Sightlines and clouds in the form that lib.py counts. The yield of a sightline is the product of three factors: how weak a line its DESI
    spectrum can show, the quasar's redshift, and which part of the clouds the SDSS lists hold already. All are measured outside BOX."""
    use = S.good & (S.zmin < zhi - 0.015) & (S.zmax > zhi)
    if sel is not None:
        use &= sel
    R, g = S.reach(), np.linspace(zlo, zhi, 241)
    gm, ii = 0.5 * (g[1:] + g[:-1]), np.flatnonzero(use)
    edges = np.linspace(zlo, zhi - 0.015, 8)
    sv = np.where(S.zmin[ii] <= zlo, 0, np.searchsorted(edges, S.zmin[ii]))
    start = edges  # group k starts at edges[k]
    zz = np.linspace(zlo, zhi, 9)
    Rz = np.stack([[np.interp(x, ZB, np.arange(len(ZB)))] for x in zz])[:, 0]
    lo = np.floor(Rz).astype(int)
    lo = np.minimum(lo, len(ZB) - 2)
    Rm = R[ii][:, lo] * (1 - (Rz - lo)) + R[ii][:, lo + 1] * (Rz - lo)
    qual = np.trapezoid(Rm, zz, axis=1) * (zhi - start[sv]) / (zhi - zlo)
    i, z, w, sn = S.clouds()
    idx = np.full(len(S.v), -1)
    idx[ii] = np.arange(len(ii))
    p = idx[i]
    k = (p >= 0) & (z >= zlo) & (z <= zhi)
    p, z, w, sn = p[k], z[k], w[k], sn[k]
    k = z >= start[sv[p]]
    p, z, w, sn = p[k], z[k], w[k], sn[k]
    cal = ~S.box[ii]
    zq = S.d["zq"][ii]
    a = np.digitize(qual, np.quantile(np.sort(qual[p]), np.linspace(0, 1, 21)[1:-1]))
    b = np.clip(np.digitize(zq, np.quantile(zq, np.linspace(0, 1, 41))) - 1, 0, 39)
    lam = np.ones(len(ii))
    for _ in range(12):  # raking
        for c in (a, b, S.group[ii]):
            n, e = np.bincount(c[p][cal[p]], minlength=c.max() + 1), np.bincount(c[cal], weights=lam[cal], minlength=c.max() + 1)
            lam = lam * (n / np.maximum(e, 1e-9))[c]
    H = []
    for c in range(len(start)):
        r = np.interp(gm, zz, Rm[sv == c].mean(0)) * (gm >= start[c])
        H.append(np.r_[0, np.cumsum(r)] / r.sum())
    G = _package(S.v[ii], lam, sv, p, z, g, H, ["DESI, fresh clouds"])
    G.update(w=w, sn=sn, qual=qual, cal=cal, ii=ii, zq=zq)
    return G


def volumes():
    """The claims that are tested, with the slice of each and the extra density claimed."""
    import giant_ring, weigh

    R = giant_ring.regions()
    lo, hi = giant_ring.LOW, giant_ring.HIGH
    V = {
        "Giant Ring": (R["predicted ring"], lo, hi, 0.40),
        "Giant Ring, seen by eye": (R["ring seen by eye"], lo, hi, 0.51),
        "Giant Ring, best fit": (R["best-fitting ring"], lo, hi, 0.56),
        "Giant Ring without the arc": (R["predicted ring without the arc"], lo, hi, 0.40),
        "Big Ring": (weigh.big_ring(), ZLO, ZHI, 0.75),
        "Giant Arc": (Shape(arc_parts()), ZLO, ZHI, 1.30),
    }
    return V


def design():
    """How strong is the test? Only expected numbers inside the volumes; clouds are counted outside BOX alone."""
    S = All()
    print("sightlines", len(S.v), "outside the box", (~S.box).sum())
    G, rows = {}, []
    for name, (A, lo, hi, claim) in volumes().items():
        if (lo, hi) not in G:
            G[lo, hi] = package(S, lo, hi)
            g = G[lo, hi]
            print(f"slice {lo}-{hi}: {len(g['v'])} sightlines, {g['cal'][g['ap']].sum()} clouds outside the box, {g['lam'][g['cal']].sum():.0f} expected there; inside the box {g['lam'][~g['cal']].sum():.0f} expected")
        g = G[lo, hi]
        s = np.array(g["T"].query_ball_point(A.c, 2 * np.sin(A.rad / 2)), int)
        e = A.expect(g["v"][s], g["lam"][s], g["sv"][s], g["zg"], g["H"])
        k = S.group[g["ii"][s]]
        rows.append(dict(volume=name, claimed=claim, sightlines=int((e > 0).sum()), expected=round(e.sum(), 1), no_sdss=round(e[k == 0].sum(), 1), sdss_not_2013=round(e[(k > 0) & (k < 11)].sum(), 1), sdss_2013=round(e[k >= 11].sum(), 1)))
        print(rows[-1], flush=True)
    save("fresh_design.csv", rows)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
