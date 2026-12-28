"""Plan 6: the one high reading of round two, the discoverers' power spectrum test at 350 Mpc on new light.
Here the test is made blind to patchy coverage: from the wave amplitudes of the clouds those of the sightlines, each with its expected number
of clouds, are taken away before squaring. usage: python scale350.py design | clouds | slices | fields SEED N | galaxies"""
from fresh import *
from own_statistics import CLOSE, C0, E1, E2, LC, plane, inside, MEM

DM = PAPER.dc(0.802)


def modes(F=CLOSE):
    Lx, Ly = F[1] - F[0], F[3] - F[2]
    a, b = np.meshgrid(np.arange(-30, 31), np.arange(0, 31), indexing="ij")
    k = ((b > 0) | (a > 0)) & (np.hypot(a / Lx, b / Ly) < 1 / LC.min())
    a, b = a[k], b[k]
    return np.stack([a / Lx, b / Ly]) * 2 * np.pi, np.hypot(a / Lx, b / Ly)


K, INV = modes()
CUTS = [INV < 1 / l for l in LC]  # 270, 200, 350 Mpc


def waves(p, w=None):
    x = np.exp(1j * (p @ K))
    return x.sum(0) if w is None else w @ x


def score(A, n):
    """The discoverers' number for each scale, on amplitudes that are free of the coverage pattern."""
    I = np.abs(A) ** 2 / n
    return np.array([(I[..., c].mean(-1) - 1) * np.sqrt(c.sum()) for c in CUTS])


def test(p, lam, who, rng, n=2000):
    """Reading, and the share of random skies on the same sightlines that read as high, at each scale; and for the best of the three scales."""
    E = waves(p, lam)
    x = np.exp(1j * (p @ K))
    s = score(x[who].sum(0) - E, lam.sum())
    cum = np.cumsum(lam) / lam.sum()
    m = rng.poisson(lam.sum(), n)
    R = np.array([score(x[np.searchsorted(cum, rng.random(k))].sum(0) - E, lam.sum()) for k in m])
    P = (1 + (R >= s).sum(0)) / (n + 1)
    rank = 1 - (np.argsort(np.argsort(R, 0), 0) + 0.5) / n
    best = (1 + (rank.min(1) <= P.min()).sum()) / (n + 1)
    return s, P, best, R


def pick(G, R=np.eye(3)):
    v = G["v"] @ R
    p = plane(v)
    s = np.flatnonzero((v @ C0 > 0.85) & inside(p, CLOSE))
    k = np.flatnonzero(np.isin(G["ap"], s))
    return p[s], G["lam"][s], np.searchsorted(s, G["ap"][k]), s


def unpublished():
    """Clouds of our own search that neither the SDSS lists nor DESI's published list hold, in every DESI quasar."""
    S = All(fresh=True)
    r = S.d["real"]
    i, z = r[:, 0].astype(int), (4400 + 0.8 * r[:, 1]) / own_gas.MG - 1
    M = pd.read_pickle(WORK / "desi_clouds.pkl")
    P = pd.DataFrame(dict(t=S.d["tid"], k=np.arange(len(S.v)))).drop_duplicates("t").set_index("t").k
    M = M[M.TARGETID.isin(P.index)]
    d = cKDTree(np.c_[P[M.TARGETID].values * 1.0, M.Z_MGII.values * 100]).query(np.c_[i * 1.0, z * 100], distance_upper_bound=0.4)[0]
    S.d["real"] = r[~np.isfinite(d)]
    return S


def design():
    rng = np.random.default_rng(5)
    print("waves used at 270, 200, 350 Mpc:", [int(c.sum()) for c in CUTS])
    S = unpublished()
    G = package(S, ZLO, ZHI)
    p, lam, who, s = pick(G)
    print("never published: expected in the rectangle", lam.sum().round(1), "; outside the box", G["cal"][G["ap"]].sum())
    N = new_sightlines(near=MEM, verbose=False)
    for name, g in (("never published", G), ("published, new quasars", N)):
        p, lam, _, s = pick(g)
        E, x, cum = waves(p, lam), np.exp(1j * (p @ K)), np.cumsum(lam) / lam.sum()
        R = np.array([score(x[np.searchsorted(cum, rng.random(rng.poisson(lam.sum())))].sum(0) - E, lam.sum()) for _ in range(1000)])
        print(name, "expected", lam.sum().round(1), "; random clouds read", R.mean(0).round(2), "+-", R.std(0).round(2), "; 99% below", np.quantile(R, 0.99, 0).round(1))


def clouds():
    rng, rows = np.random.default_rng(6), []
    for name, g in (("published lists, new quasars (round two)", new_sightlines(near=MEM, verbose=False)), ("never published, all DESI quasars", package(unpublished(), ZLO, ZHI))):
        p, lam, who, s = pick(g)
        x, P, best, R = test(p, lam, who, rng, 5000)
        rows.append(dict(sample=name, clouds=len(who), expected=round(lam.sum(), 1), at_270=round(x[0], 2), at_200=round(x[1], 2), at_350=round(x[2], 2), share_270=round(P[0], 4), share_200=round(P[1], 4), share_350=round(P[2], 4), best_of_three=round(best, 4)))
        print(rows[-1], flush=True)
    save("scale350_clouds.csv", rows)


def slices():
    rng, rows = np.random.default_rng(7), []
    for name, dz in (("nearer slice", -0.12), ("farther slice", 0.12)):
        g = new_sightlines(ZLO + dz, ZHI + dz, near=MEM, verbose=False)
        p, lam, who, s = pick(g)
        x, P, best, R = test(p, lam, who, rng, 5000)
        rows.append(dict(sample=name, clouds=len(who), expected=round(lam.sum(), 1), at_350=round(x[2], 2), share_270=round(P[0], 4), share_200=round(P[1], 4), share_350=round(P[2], 4), best_of_three=round(best, 4)))
        print(rows[-1], flush=True)
    save("scale350_slices.csv", rows)


def fields(seed, n):
    """The same rectangle laid down at random on the northern sky that DESI has seen, away from its own place."""
    seed, n = int(seed), int(n)
    rng, g, rows = np.random.default_rng(100 + seed), new_sightlines(near=MEM, verbose=False), []
    ra, de = radec(g["v"])
    north = np.flatnonzero((ra > 100) & (ra < 280))
    home = pick(g)[1].sum()
    # the share of the rectangle that is well filled at home, in squares of 150 Mpc
    sq = lambda p, lam: (np.histogram2d(p[:, 0], p[:, 1], bins=(12, 4), range=(CLOSE[:2], CLOSE[2:]), weights=lam)[0] > 0.3 * home / 48).mean()
    need = sq(*pick(g)[:2]) - 0.1
    t = 0
    while len(rows) < n and t < 4000:
        t += 1
        u = g["v"][north[rng.integers(len(north))]]
        R = random_rot(C0, u, rng)
        if (R @ C0) @ C0 > np.cos(np.radians(12)):
            continue
        p, lam, who, s = pick(g, R)
        if lam.sum() < 0.6 * home or sq(p, lam) < need:
            continue
        x, P, best, _ = test(p, lam, who, rng, 1000)
        rows.append(dict(ra=round(float(radec(R @ C0)[0][0]), 2), dec=round(float(radec(R @ C0)[1][0]), 2), clouds=len(who), expected=round(lam.sum(), 1), at_350=round(x[2], 2), share_270=round(P[0], 4), share_200=round(P[1], 4), share_350=round(P[2], 4), best_of_three=round(best, 4)))
    print("tried", t, "kept", len(rows), "need", round(need, 2))
    save(f"scale350_fields_{seed}.csv", rows)


def galaxies():
    """DESI's red galaxies in the same rectangle: their own power at 350 Mpc against 25 simulated universes, and whether their waves run
    in step with those of the clouds."""
    from universes import Sky

    rng, rows = np.random.default_rng(8), []

    def gal(F):
        out = []
        for v, w in ((F.dv, F.dw), (F.rv, F.rw)):
            q = plane(v)
            m = (v @ C0 > 0.85) & inside(q, CLOSE)
            out.append((q[m], w[m]))
        (p, w), (q, u) = out
        A = waves(p, w)
        for a in np.array_split(np.arange(len(q)), 20):
            A = A - waves(q[a], u[a])
        return A, u.sum(), (w**2).sum()

    N = new_sightlines(near=MEM, verbose=False)
    p, lam, who, s = pick(N)
    x = np.exp(1j * (p @ K))
    E = waves(p, lam)
    c = CUTS[2]
    F = Field(read_cat("desi/LRG_NGC_clustering.dat.fits", ZLO, ZHI), read_cat("desi/LRG_NGC_0_clustering.ran.fits", ZLO, ZHI), ZLO, ZHI)
    A, n, w2 = gal(F)
    B = x[who].sum(0) - E
    step = lambda a, b: (a[c] * b[c].conj()).real.sum() / np.sqrt((abs(a[c]) ** 2).sum() * (abs(b[c]) ** 2).sum())
    power = lambda a, n: (abs(a[c]) ** 2).mean() / n**2
    rows.append(dict(sky="real", expected=round(n), power_350=power(A, n), shot=w2 / n**2, in_step=round(step(A, B), 3)))
    cum = np.cumsum(lam) / lam.sum()
    R = np.array([step(A, x[np.searchsorted(cum, rng.random(rng.poisson(lam.sum())))].sum(0) - E) for _ in range(5000)])
    print("real sky", rows[0], "; random clouds in step", R.mean().round(3), "+-", R.std().round(3), "share as high", (R >= rows[0]["in_step"]).mean())
    rows[0]["share_random_as_high"] = round((R >= rows[0]["in_step"]).mean(), 4)
    near = np.flatnonzero(N["v"] @ C0 > np.cos(np.radians(26)))
    H = dict(N, v=N["v"][near], lam=N["lam"][near], sv=N["sv"][near])
    k = np.zeros(len(N["v"]), bool)
    k[s] = True
    inn, pn, every = k[near], plane(H["v"]), []
    for m in range(25):
        S = Sky(str(m), ZLO, ZHI)
        a, n, w2 = gal(S.F)
        S.light(H, 13)
        q, z = [], []
        for t in range(20):
            C = S.draw(H, 0.55, rng)
            i = C["ap"][inn[C["ap"]]]
            b = waves(pn[i]) - E
            q.append(step(a, b))
            z.append(score(b, lam.sum())[2])
        every += q
        rows.append(dict(sky=f"simulated {m}", expected=round(n), power_350=power(a, n), shot=w2 / n**2, in_step=round(np.mean(q), 3), in_step_when_clouds_read_high=round(np.mean(np.array(q)[np.array(z) > 2]), 3) if (np.array(z) > 2).any() else ""))
        print(rows[-1], flush=True)
    # added after the look: how often do clouds that follow ordinary matter run in step with the galaxies as much as the real ones?
    rows[0]["share_simulated_as_high"] = round(float((np.array(every) >= rows[0]["in_step"]).mean()), 4)
    print("in step in simulated skies", np.mean(every).round(3), "+-", np.std(every).round(3), "share as high", rows[0]["share_simulated_as_high"])
    save("scale350_galaxies.csv", rows)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
