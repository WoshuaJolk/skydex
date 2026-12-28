"""Plan 6, the controls: does the counting method see giants that are really there?
1. Known matter in place of the arc: half of DESI's red galaxies choose the densest balls of 30 Mpc radius in the arc's slice, and balls are
   put together until they should hold as many gas clouds as the arc's volume. Ten such patchworks, none sharing a ball. Then gas clouds of
   our own list, and the other half of the galaxies, are counted in them exactly as at the arc.
2. The five richest systems of superclusters in the older SDSS survey that DESI has seen, counted in DESI galaxies that the older survey
   does not have.
usage: python control.py design | gas [real|MOCK] | wall design|0..4"""
from fresh import *

RB, NP, GOAL = 30.0, 10, 66.1  # ball radius in Mpc, patchworks, clouds expected in each (the arc's number)
LRG, RAN = "desi/LRG_NGC_clustering.dat.fits", "desi/LRG_NGC_0_clustering.ran.fits"


def gas():  # the list and the sightlines of the arc's own test: quasars outside the discovery sample
    d = Search()
    return own_gas.package(d)


def expected_in_balls(G, C, step=6.0):
    """Clouds expected in every ball, from each sightline's yield and the length of its path inside."""
    e = np.zeros(len(C))
    d = np.linalg.norm(C, axis=1)
    u = C / d[:, None]
    near = G["T"].query_ball_point(u, 2 * np.sin(np.arcsin(RB / d) / 2))
    D = PAPER.dc(G["zg"])
    for a, i in enumerate(near):
        i = np.array(i, int)
        if not len(i):
            continue
        m = G["v"][i] @ C[a]
        h = np.sqrt(np.maximum(RB**2 - (d[a] ** 2 - m**2), 0))
        for k in np.unique(G["sv"][i]):
            q = G["sv"][i] == k
            H = G["H"][k]
            e[a] += (G["lam"][i[q]] * (np.interp(m[q] + h[q], D, H) - np.interp(m[q] - h[q], D, H))).sum()
    return e


def galaxies(which):
    name = LRG if which == "real" else f"mocks/{which}/LRG_NGC_clustering.dat.fits"
    d = read_cat(name, ZLO, ZHI)
    r = read_cat(RAN if which == "real" else "mocks/0/LRG_NGC_0_clustering.ran.fits", ZLO, ZHI)
    return Field(d, r, ZLO, ZHI)


def choose(F, G, rng):
    """Balls by the first half of the galaxies. Nothing about the gas is used but the number of clouds expected."""
    half = rng.random(len(F.dx)) < 0.5
    T, TR = cKDTree(F.dx[half]), cKDTree(F.rx)
    lo, hi = PAPER.dc(ZLO) + RB, PAPER.dc(ZHI) - RB
    d = np.linalg.norm(F.dx, axis=1)
    c = F.dx[half & (d > lo) & (d < hi)]
    c = c + rng.normal(0, 1, c.shape)
    e = np.array([F.rw[i].sum() for i in TR.query_ball_point(c, RB)]) / 2
    ok = e > 0.5 * np.median(e)
    c, e = c[ok], e[ok]
    w = F.dw[half]
    n = np.array([w[i].sum() for i in T.query_ball_point(c, RB)])
    order, took, keep = np.argsort(-(n - e) / np.sqrt(e)), np.zeros(len(c), bool), []
    TC = cKDTree(c)
    for a in order:
        if not took[a]:
            keep.append(a)
            took[TC.query_ball_point(c[a], 2 * RB)] = True
        if len(keep) == 2500:  # more than enough
            break
    keep = np.array(keep)
    return c[keep], n[keep], e[keep], half


def patchworks(G, C):
    C = C[:2500]
    e = expected_in_balls(G, C)
    ok = np.flatnonzero(e > 0.02)
    # balls are dealt to the ten patchworks in turn, best first, until each should hold GOAL clouds
    own, tot = np.full(len(C), -1), np.zeros(NP)
    for a in ok:
        k = np.argmin(tot)
        if tot[k] >= GOAL:
            break
        own[a], tot[k] = k, tot[k] + e[a]
    return own, e


def count(G, F, C, own, e, half, TG=None):
    TA, TD, TR = cKDTree(G["ax"]), cKDTree(F.dx[~half]), cKDTree(F.rx)
    out, w = [], F.dw[~half]
    for k in range(NP):
        q = own == k
        n = sum(len(x) for x in TA.query_ball_point(C[q], RB))
        g = sum(w[x].sum() for x in TD.query_ball_point(C[q], RB))
        r = sum(F.rw[x].sum() for x in TR.query_ball_point(C[q], RB)) / 2
        out.append((q.sum(), n, e[q].sum(), g, r))
    return np.array(out)


def random_balls(G, F, m, rng):
    """Balls at random places of the same map, for the usual scatter."""
    lo, hi = PAPER.dc(ZLO) + RB, PAPER.dc(ZHI) - RB
    d = np.linalg.norm(F.rx, axis=1)
    i = np.flatnonzero((d > lo) & (d < hi))
    c = F.rx[rng.choice(i, m)]
    TR = cKDTree(F.rx)
    e = np.array([F.rw[x].sum() for x in TR.query_ball_point(c, RB)]) / 2
    return c[e > 0.5 * np.median(e)]


def design():
    G, F = gas(), galaxies("0")
    C, n, e0, half = choose(F, G, np.random.default_rng(1))
    own, e = patchworks(G, C)
    print("on a simulated galaxy map:", len(C), "balls;", (own >= 0).sum(), "used; galaxies of the choosing half per ball: expected", np.median(e0[own >= 0]).round(1), "found", np.median(n[own >= 0]).round(1))
    x = count(G, F, C, own, e, half)
    print("other half of the galaxies in the patchworks:", (x[:, 3] / x[:, 4] - 1).round(2), "clouds expected", x[:, 2].round(1))
    print("gas there, unrelated to a simulated map (null control):", x[:, 1].astype(int), "sum", x[:, 1].sum(), "expected", x[:, 2].sum().round(1))


def look(which="real", nran=4000):
    G, F, rng = gas(), galaxies(which), np.random.default_rng(1)
    C, n, e0, half = choose(F, G, rng)
    own, e = patchworks(G, C)
    x = count(G, F, C, own, e, half)
    # scatter: patchworks of random balls, about as many balls in each
    c = random_balls(G, F, int(nran), rng)
    ec = expected_in_balls(G, c)
    nc = np.array([len(q) for q in cKDTree(G["ax"]).query_ball_point(c, RB)])
    ok = np.flatnonzero(ec > 0.02)
    sims = []
    for t in range(1000):
        q = rng.permutation(ok)
        q = q[: np.searchsorted(np.cumsum(ec[q]), GOAL) + 1]
        sims.append(nc[q].sum() / ec[q].sum() - 1)
    s = np.std(sims)
    rows = []
    for k in range(NP):
        b, m, ee, g, r = x[k]
        rows.append(dict(map=which, patchwork=k + 1, balls=int(b), clouds=int(m), expected=round(ee, 1), gas_excess=round(m / ee - 1, 3), scatter=round(s, 3), galaxies=round(g, 1), galaxies_expected=round(r, 1), galaxy_excess=round(g / r - 1, 3)))
        print(rows[-1])
    g = x[:, 1].sum() / x[:, 2].sum() - 1
    print(f"{which}: all ten {x[:, 1].sum():.0f} clouds, {x[:, 2].sum():.1f} expected, {g:+.3f} +- {s / np.sqrt(NP):.3f}: {g / s * np.sqrt(NP):.1f} scatters; one patchwork, median {np.median(x[:, 1] / x[:, 2] - 1) / s:.1f} scatters; galaxies {x[:, 3].sum() / x[:, 4].sum() - 1:+.3f}")
    save(f"control_gas_{which}.csv", rows)


# ---------------------------------------------------------------- the BOSS Great Wall
def walls(n=5):
    """The richest systems of the older survey: CMASS galaxies of redshift 0.42 to 0.53 linked at 14 Mpc, the length that gives back the
    published richness and size of the BOSS Great Wall (830 galaxies, 271 Mpc/h). DESI has seen only a tenth of that wall, so the control
    is made with the richest systems of which DESI has seen at least 80%. Chosen by SDSS galaxies and DESI's random points alone."""
    import fitsio, healpy as hp

    f = WORK / "cmass_ngc.npy"
    if not f.exists():
        d = fitsio.read(str(DATA / "boss/galaxy_DR12v5_CMASS_North.fits.gz"), columns=["RA", "DEC", "Z"])
        np.save(f, d[(d["Z"] > 0.42) & (d["Z"] < 0.53)])
    d, r = np.load(f), read_cat(RAN, 0.42, 0.53)
    v = vec(d["RA"], d["DEC"])
    w = np.bincount(hp.vec2pix(64, *vec(r["RA"], r["DEC"]).T), minlength=hp.nside2npix(64))
    seen = (w > 0.5 * np.median(w[w > 0]))[hp.vec2pix(64, *v.T)]
    X = PAPER.xyz(d["RA"], d["DEC"], d["Z"])
    lab = fof(X, 14.0)
    size, share = np.bincount(lab), np.bincount(lab, weights=seen)
    out = []
    for g in np.argsort(-size):
        if len(out) == n:
            break
        inn = d["Z"][lab == g]
        if len(out) == 0 and size[g] > 500:
            print("  system of", size[g], "at RA", round(float(np.median(d["RA"][lab == g])), 1), "Dec", round(float(np.median(d["DEC"][lab == g])), 1), "seen by DESI", round(share[g] / size[g], 2))
        if share[g] / size[g] >= 0.8 and inn.min() > 0.425 and inn.max() < 0.525:
            out.append(np.flatnonzero(lab == g))
    return d, X, out


def wall(k="design", nplaces=100):
    """DESI's red galaxies that are not in the older list, counted in the tube (14 Mpc around the links) and in the hull of each system."""
    lo, hi = 0.42, 0.53
    d, X, W = walls()
    if k == "design":
        for m in W:
            print("  ", len(m), "galaxies at RA %.1f, Dec %.1f, redshift %.3f, %.0f Mpc long" % (np.median(d["RA"][m]), np.median(d["DEC"][m]), np.median(d["Z"][m]), np.linalg.norm(X[m][:, None] - X[m][None], axis=2).max()))
        return
    m = W[int(k)]
    g, r = read_cat(LRG, lo, hi), read_cat(RAN, lo, hi)
    old = np.isfinite(cKDTree(vec(d["RA"], d["DEC"])).query(vec(g["RA"], g["DEC"]), distance_upper_bound=np.radians(1.5 / 3600))[0])
    F, rng, rows = Field(g[~old], r, lo, hi), np.random.default_rng(3), []
    for name, B in (("tube", Shape([X[m]], "tube", 14.0)), ("hull", Shape([X[m]]))):
        n, P, t = F.excess(B), [], 0
        while len(P) < int(nplaces) and t < 50 * int(nplaces):
            t += 1
            R = random_rot(B.c, F.rv[rng.integers(len(F.rv))], rng)
            if (R @ B.c) @ B.c > np.cos(np.radians(10)):
                continue
            q = F.excess(B, R)
            if q[1] > 0.7 * n[1]:
                P.append(q[0] / q[1] - 1)
        s = np.std(P, ddof=1)
        rows.append(dict(system=int(k) + 1, volume=name, ra=round(float(np.median(d["RA"][m])), 1), dec=round(float(np.median(d["DEC"][m])), 1), z=round(float(np.median(d["Z"][m])), 3), length_mpc=round(float(np.linalg.norm(X[m][:, None] - X[m][None], axis=2).max())), sdss_galaxies=len(m), found=round(n[0], 1), expected=round(n[1], 1), excess=round(n[0] / n[1] - 1, 3), scatter=round(s, 3), sigmas=round((n[0] / n[1] - 1) / s, 1), places=len(P), highest_place=round(max(P), 3)))
        print(rows[-1], flush=True)
    save(f"control_wall_{k}.csv", rows)


if __name__ == "__main__":
    globals()[{"gas": "look"}.get(sys.argv[1], sys.argv[1])](*sys.argv[2:])
