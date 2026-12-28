"""Plan 6: the clouds that the discoverers of the two rings left out.
The rings were drawn from the list of Anand et al. (2021), cut to quasars of i <= 20.5 and signal-to-noise 4, and to lines of 4 and 2 sigma.
46% of the list fails these cuts and was never used. usage: python leftout.py purity | design"""
from fresh import *
from lib import _classes, _in_box, _package
import fitsio


class LeftOut:
    def __init__(s, s1min=0.0, s2min=0.0):
        S, A = (pd.read_pickle(WORK / f"{n}.pkl") for n in ("sdss_quasars", "sdss_clouds"))
        i = fitsio.read(DATA / "sdss/DR16Q_v4.fits", columns=["PSFMAG"])["PSFMAG"][:, 3]
        a = fitsio.read(DATA / "anand/SDSS_DR16_QSO_based_MgII_Absorber_Catalog.fits")
        s.s1, s.s2 = (np.asarray(a[f"REST_EW_MGII_{k}"] / a[f"ERR_REST_EW_MGII_{k}"], float) for k in (2796, 2803))
        s.v, s.ra, s.dec, s.zq, s.sn = vec(S.RA.values, S.DEC.values), S.RA.values, S.DEC.values, S.Z.values, S.SN_MEDIAN_ALL.values
        s.desi = S.DESI.values
        s.usedq = (i <= 20.5) & (s.sn >= 4)
        s.parent, s.z, s.w = A.parent.values, A.Z_ABS.values, A.REST_EW_MGII_2796.values
        ok = s.parent >= 0
        s.used = ok & (s.s1 >= 4) & (s.s2 >= 2) & s.usedq[s.parent]
        # a cloud that a repeat visit put into the discoverers' sample is not left out
        T = cKDTree(np.c_[s.parent[s.used] * 1.0, s.z[s.used] / 0.004])
        twin = np.isfinite(T.query(np.c_[s.parent * 1.0, s.z / 0.004], distance_upper_bound=1.0)[0]) & ~s.used
        s.ok = ok & ~s.used & ~twin & (s.s1 >= s1min) & (s.s2 >= s2min)

    def package(s, zlo, zhi):
        use = (s.zq > zhi) & reaches(s.zq, zhi) & ~repeat_field(s.v)
        k = np.flatnonzero(s.ok & (s.z >= zlo) & (s.z <= zhi) & use[s.parent])
        k = k[np.lexsort((s.z[k], s.parent[k]))]
        k = k[np.r_[True, (np.diff(s.parent[k]) != 0) | (np.diff(s.z[k]) > 0.003)]]
        ii = np.flatnonzero(use)
        p, z = np.searchsorted(ii, s.parent[k]), s.z[k]
        cal = ~_in_box(s.ra[ii], s.dec[ii], BOX)
        whole, uq = reaches(s.zq[ii], zlo), s.usedq[ii]
        sv, lam, H, g = np.where(whole, 0, 1), np.zeros(len(ii)), [], None
        for a in (0, 1):
            for b in (False, True):  # quasars that the discoverers used and did not use, each in classes of quality
                m = np.flatnonzero((sv == a) & (uq == b))
                idx = np.full(len(ii), -1)
                idx[m] = np.arange(len(m))
                c = idx[p] >= 0
                lam[m] = _classes(s.sn[ii[m]], idx[p[c]], cal[m], 4 if a else 20)
            g, h = _shape_of(z[sv[p] == a], zlo, zhi)
            H.append(h)
        zq = s.zq[ii]
        b = np.clip(np.digitize(zq, np.quantile(zq, np.linspace(0, 1, 21))) - 1, 0, 19)
        lam = lam * (np.bincount(b[p][cal[p]], minlength=20) / np.bincount(b[cal], weights=lam[cal], minlength=20))[b]
        G = _package(s.v[ii], lam, sv, p, z, g, H, ["left out"])
        G.update(cal=cal, ii=ii, zq=zq, k=k)
        return G


def _shape_of(z, lo, hi):
    from lib import _shape

    return _shape(z, lo, hi)


def purity():
    """Are the clouds that were left out real? Strength of the magnesium pair at their place in DESI's own spectra of the same quasars."""
    import finder

    L = LeftOut()
    D = np.load(WORK / "own_search_all.npz")
    tid, dv = D["tid"], vec(D["ra"], D["dec"])
    k = np.flatnonzero((L.ok | L.used) & (L.z > 0.63) & (L.z < 0.98) & ~_in_box(L.ra[L.parent], L.dec[L.parent], BOX))
    d, j = cKDTree(dv).query(L.v[L.parent[k]], distance_upper_bound=1e-5)
    y = np.isfinite(d)
    k, t = k[y], tid[j[y]]
    rng = np.random.default_rng(1)
    q = rng.permutation(len(k))[:9000]
    k, t = k[q], t[q]
    where = {}
    for sub in ("spectra", "spectra_zm"):
        pass
    import healpy as hp

    pix = hp.ang2pix(64, D["ra"][j[y]][q], D["dec"][j[y]][q], nest=True, lonlat=True)
    rows = []
    for p in np.unique(pix):
        m = np.flatnonzero(pix == p)
        for sub in ("spectra", "spectra_zm"):
            f = WORK / sub / f"{p}.npz"
            if not f.exists():
                continue
            d = np.load(f)
            at = {a: b for b, a in enumerate(d["tid"])}
            hit = [a for a in m if t[a] in at]
            if not hit:
                continue
            F, V = d["flux"], d["ivar"]
            for a in hit:
                i = at[t[a]]
                f1, v1 = F[i].astype(float), V[i].astype(float)
                co = finder.continuum(f1, v1)
                W, E = finder.line_strength(f1, v1, co)
                r = []
                for l in (2796.354, 2803.531):
                    c = int(round((l * (1 + L.z[k[a]]) - 4400) / 0.8))
                    w = np.arange(c - 4, c + 5)
                    b = w[np.argmax(W[1, w] / E[1, w])]
                    r += [W[1, b] / (1 + L.z[k[a]]), E[1, b] / (1 + L.z[k[a]])]
                rows.append((L.used[k[a]], L.s1[k[a]], L.s2[k[a]], L.w[k[a]], *r))
    r = np.array(rows, float)
    np.save(WORK / "leftout_purity.npy", r)
    good = np.hypot(r[:, 5], r[:, 7]) < 0.12  # DESI spectrum good enough to see the listed line
    print(len(r), "clouds with a DESI spectrum,", good.sum(), "of them deep enough")
    seen = (r[:, 4] + r[:, 6]) / np.hypot(r[:, 5], r[:, 7]) > 4
    for name, m in (("used by the discoverers", r[:, 0] == 1), ("left out", r[:, 0] == 0)):
        for lo, hi in ((0, 1.5), (1.5, 2), (2, 2.5), (2.5, 3), (3, 4), (4, 99)):
            c = m & good & (r[:, 1] > lo) & (r[:, 1] <= hi)
            if c.sum() > 20:
                print(f"  {name}: first line {lo}-{hi} sigma: {c.sum()} clouds, {100 * seen[c].mean():.0f}% seen by DESI, strength DESI/SDSS {r[c, 4].sum() / r[c, 3].sum():.2f}")


def design():
    rows = []
    for cut in ((0, 0), (2, 1.5), (2.5, 1.5), (3, 2)):
        L, G = LeftOut(*cut), {}
        for name, (A, lo, hi, claim) in volumes().items():
            if name == "Giant Arc":
                continue
            if (lo, hi) not in G:
                G[lo, hi] = L.package(lo, hi)
            g = G[lo, hi]
            s = np.array(g["T"].query_ball_point(A.c, 2 * np.sin(A.rad / 2)), int)
            e = A.expect(g["v"][s], g["lam"][s], g["sv"][s], g["zg"], g["H"])
            rows.append(dict(cut=cut, volume=name, sightlines=int((e > 0).sum()), expected=round(float(e.sum()), 1), in_unused_quasars=round(float(e[~L.usedq[g["ii"][s]]].sum()), 1)))
            print(rows[-1], flush=True)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
