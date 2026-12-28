"""Plan 5, part C: the statistics of the discoverers (arXiv 2201.06875) on their data and on new light, and one fit instead of a count.
usage: python own_statistics.py linking|nearest|power|universes|fit LIST [SEED]      LIST: old (their data), new (published lists, quasars they never had), own (our search)"""
import sys, os, pathlib, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lib import *
from lib import _in_box

TAB = pathlib.Path(__file__).resolve().parent / "tables"
RHO0 = 504 / 841e6
ra0, de0, z0, main0 = arc_members()
MEM = vec(ra0, de0)


def load(which):
    if which == "old":
        return discovery_sightlines()
    if which == "new":
        return new_sightlines(near=MEM, verbose=False)
    from own_gas import Search, package, PURITY

    G = package(Search(), near=MEM)
    G["purity"] = PURITY
    return G


C0 = MEM.mean(0) / np.linalg.norm(MEM.mean(0))
E1 = np.cross([0, 0, 1.0], C0) / np.linalg.norm(np.cross([0, 0, 1.0], C0))
E2 = np.cross(C0, E1)
DM = PAPER.dc(0.802)


def plane(v):  # Mpc on the sky plane around the arc
    c = v @ C0
    return np.stack([v @ E1 / c, v @ E2 / c], 1) * DM


XM = plane(MEM)
WIDE = (-650, 650, -420, 420)  # Mpc: the field around the arc
CLOSE = (-870, 1000, -248, 317)  # the rectangle that the authors used for their second and third test (their Figure 9a), read off the figure
inside = lambda p, F: (p[:, 0] > F[0]) & (p[:, 0] < F[1]) & (p[:, 1] > F[2]) & (p[:, 1] < F[3])


def field(G, F):
    """Sightlines and clouds of the field; and each sightline's share of path in the arc's hull and tube."""
    p = plane(G["v"])
    s = np.flatnonzero((G["v"] @ C0 > 0.9) & inside(p, F))
    k = np.flatnonzero(np.isin(G["ap"], s))
    return dict(p=p[s], s=s, lam=G["lam"][s], who=np.searchsorted(s, G["ap"][k]), x=G["ax"][k], z=G["az"][k])


def arcs():
    P = arc_parts()
    return Shape(P), Shape(P, "tube")


def random_clouds(G, D, rng, lam=None):
    """Clouds without structure on the field's sightlines."""
    lam = D["lam"] if lam is None else lam
    i = np.repeat(np.arange(len(lam)), rng.poisson(lam))
    sv, u, z = G["sv"][D["s"]][i], rng.random(len(i)), np.zeros(len(i))
    for q in np.unique(sv):
        z[sv == q] = np.interp(u[sv == q], G["H"][q], G["zg"])
    return i, G["v"][D["s"]][i] * PAPER.dc(z)[:, None]


def planted(G, D, A, T, strength, rng, chain=True):
    """Extra clouds of the claimed number: strength times the real clouds that the hull holds on average, spread evenly over the hull or,
    kinder to the claim, all laid along the chain (the tube)."""
    v, sv = G["v"][D["s"]], G["sv"][D["s"]]
    if "hull" not in D:
        D["hull"] = A.expect(v, D["lam"], sv, G["zg"], G["H"]).sum()
    n = rng.poisson(strength * D["hull"] * G.get("purity", 1.0))
    i, x = [], []
    if "tube" not in D:
        D["tube"], D["path"] = (B.expect(v, D["lam"], sv, G["zg"], G["H"]) for B in (T, A))
    where, B = (D["tube"], T) if chain else (D["path"], A)
    pick = iter(rng.choice(len(v), 3 * n + 50, p=where / where.sum()))
    while len(i) < n:
        a = next(pick)
        q = v[a] * PAPER.dc(np.interp(rng.random(400), G["H"][sv[a]], G["zg"]))[:, None]
        q = q[B.inside(q)]
        if len(q):
            i.append(a)
            x.append(q[0])
    return np.array(i, int), np.array(x).reshape(-1, 3)


# ---------------------------------------------------------------- (i) linking and the volume of the group
_ref = {}


def group_sigma(Y, rho, rng, n=400):
    """How much smaller is the group's volume than that of as many random points at the mean density (the authors' CHMS significance)."""
    m = len(Y)
    if m not in _ref:
        L = (m / rho) ** (1 / 3)
        V = np.array([Hull(rng.random((m, 3)) * L).vol for _ in range(n)]) * rho
        _ref[m] = V.mean(), V.std()
    a, s = _ref[m]
    return (a - Hull(Y).vol * rho) / s


def linking(which, seed=1):
    G, rng = load(which), np.random.default_rng(int(seed))
    A, T = arcs()
    D = field(G, WIDE)
    old = field(load("old"), WIDE) if which != "old" else D
    nold = len(old["who"])
    vol = lambda: (WIDE[1] - WIDE[0]) * (WIDE[3] - WIDE[2]) * (PAPER.dc(ZHI) - PAPER.dc(ZLO))
    print(which, "field:", len(D["s"]), "sightlines,", len(D["who"]), "clouds; discovery", nold)

    def best(x):
        rho = len(x) / vol()
        L = 95 * (RHO0 / rho) ** (1 / 3)
        lab = fof(x, L)
        u, c = np.unique(lab, return_counts=True)
        out, top = (0, 0.0, 0.0), 0.0
        for g in u[c >= 10]:
            Y = x[lab == g]
            s = group_sigma(Y, rho, rng, 150)
            top = max(top, s)
            if A.inside(Y).mean() > 0.5 and s > out[1]:
                out = (len(Y), s, np.linalg.norm(Y[:, None] - Y[None], axis=2).max())
        return (*out, top)

    x = D["x"]
    say = lambda name, r: print(f"  {name}: group at the arc {np.median([a[0] for a in r]):.0f} clouds, {np.median([a[1] for a in r]):.1f} sigma, {np.median([a[2] for a in r]):.0f} Mpc; above 3 sigma in {100 * np.mean([a[1] > 3 for a in r]):.0f}%, above 4.5 in {100 * np.mean([a[1] >= 4.5 for a in r]):.0f}%; best group anywhere {np.median([a[3] for a in r]):.1f}")
    say("all clouds", [best(x)])
    f = min(1, nold / len(x))
    R = [best(x[rng.random(len(x)) < f]) for _ in range(60)] if f < 1 else []
    if R:
        say(f"thinned to {nold}", R)
    for g in (1.0, f) if f < 1 else (1.0,):
        S, C, V = [], [], []
        for t in range(40):
            _, y = random_clouds(G, D, rng, D["lam"] * g)
            S.append(best(y))
            C.append(best(np.r_[y, planted(G, D, A, T, 1.3 * g, rng)[1]]))
            V.append(best(np.r_[y, planted(G, D, A, T, 1.3 * g, rng, False)[1]]))
        name = "all clouds" if g == 1 else "thinned"
        say(f"{name}: chance", S)
        say(f"{name}: chance and an arc of 1.3 along the chain", C)
        say(f"{name}: chance and an arc of 1.3 over the volume", V)


# ---------------------------------------------------------------- (ii) Cuzick and Edwards: are a cloud's neighbours clouds?
QS = np.array([1, 2, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60, 64])


def ce_p(case, ctrl, rng, nsim=1999):
    P = np.r_[case, ctrl]
    n = len(case)
    N = cKDTree(P).query(P, 65)[1][:, 1:]
    lab = np.zeros((nsim + 1, len(P)), np.float32)
    lab[0, :n] = 1
    for s in range(nsim):
        lab[s + 1, rng.permutation(len(P))[:n]] = 1
    c = np.zeros((nsim + 1, len(QS)))
    for s in range(nsim + 1):
        i = np.flatnonzero(lab[s])
        c[s] = np.cumsum(lab[s][N[i]].sum(0))[QS - 1]
    p = (1 + (c[1:] >= c[0]).sum(0)) / (nsim + 1)
    m = (c - c[1:].mean(0)) / np.maximum(c[1:].std(0), 1e-9)
    best = m.max(1)  # strongest over all q, with its own chance level
    return p, (1 + (best[1:] >= best[0]).sum()) / (nsim + 1)


def nearest(which, seed=1):
    from scipy.stats import norm

    G, rng = load(which), np.random.default_rng(int(seed))
    A, T = arcs()
    D = field(G, CLOSE)
    e = D["lam"]

    def run(who, n=12, fair=True, keep=None):
        out = []
        for _ in range(n):
            w = np.unique(who if keep is None else who[rng.random(len(who)) < keep])
            rest = np.setdiff1d(np.arange(len(e)), w)
            m = min(5 * len(w), len(rest) // 2 if fair else len(rest))
            c = rng.choice(rest, m, replace=False, p=e[rest] / e[rest].sum() if fair else None)
            j = rng.normal(0, 1e-3, (len(w) + len(c), 2))
            p, b = ce_p(D["p"][w] + j[: len(w)], D["p"][c] + j[len(w) :], rng)
            out.append(np.r_[p.min(), p[QS == 40][0], b])
        return np.median(out, 0)

    old = field(load("old"), CLOSE)
    f = min(1, len(old["who"]) / len(D["who"]))
    say = lambda name, r: print(f"  {name}: smallest p over q {r[0]:.3f} ({norm.isf(r[0]):.1f} sigma), p at q = 40 {r[1]:.3f}, chance of so strong a signal at any q {r[2]:.3f} ({norm.isf(r[2]):.1f} sigma)", flush=True)
    print(which, "close field:", len(D["s"]), "sightlines,", len(D["who"]), "clouds; thinning", round(f, 2))
    say("as the authors did, controls at random", run(D["who"], 20, False))
    say("controls in proportion to their reach", run(D["who"], 20, True))
    if f < 1:
        say("thinned to the number of the discovery", run(D["who"], 40, True, f))
    for name, chain, st in (("chance", True, 0), ("an arc of 1.3 along the chain", True, 1.3), ("an arc of 1.3 over the volume", False, 1.3)):
        p = []
        for t in range(40):
            i, _ = random_clouds(G, D, rng)
            p.append(run(np.r_[i, planted(G, D, A, T, st, rng, chain)[0]] if st else i, 1)[2])
        p = np.array(p)
        print(f"  {name}: seen at 3 sigma (p < 0.00135) in {100 * np.mean(p < 0.00135):.0f}%, at 2 sigma in {100 * np.mean(p < 0.0228):.0f}%, median p {np.median(p):.4f}", flush=True)


# ---------------------------------------------------------------- (iii) Webster's power spectrum analysis
def psa(p, F, lc):
    Lx, Ly = F[1] - F[0], F[3] - F[2]
    a, b = np.meshgrid(np.arange(-30, 31), np.arange(0, 31), indexing="ij")
    k = ((b > 0) | (a > 0)) & (np.hypot(a / Lx, b / Ly) < 1 / np.min(lc))
    a, b = a[k], b[k]
    I = np.abs(np.exp(2j * np.pi * (np.outer(p[:, 0] - F[0], a / Lx) + np.outer(p[:, 1] - F[2], b / Ly))).sum(0)) ** 2 / len(p)
    inv = np.hypot(a / Lx, b / Ly)
    return np.array([(I[inv < 1 / l].mean() - 1) * np.sqrt((inv < 1 / l).sum()) for l in np.atleast_1d(lc)])


LC = np.array([270, 200, 350])


def universes(which, seed=1):
    """The power spectrum of clouds that gather as in simulated universes, on the same quasars at the arc's own place: the fair yardstick."""
    from universes import Sky

    G, rng, out = load(which), np.random.default_rng(int(seed)), []
    D = field(G, CLOSE)
    k = np.zeros(len(G["v"]), bool)
    k[D["s"]] = True
    near = np.flatnonzero((G["v"] @ C0 > np.cos(np.radians(26))))
    H = dict(G, v=G["v"][near], lam=G["lam"][near], sv=G["sv"][near])
    p, ok = plane(H["v"]), k[near]
    for m in range(25):
        S = Sky(str(m), ZLO, ZHI)
        S.light(H, 13)
        for t in range(12):
            C = S.draw(H, 0.55 * G.get("purity", 1.0), rng)
            i = C["ap"][ok[C["ap"]]]
            out.append((m, *psa(p[i], CLOSE, LC)))
    np.save(WORK / f"psa_universes_{which}.npy", np.array(out))
    print(which, "clouds per draw", len(i), "of", len(D["who"]), "; mean", np.mean(out, 0)[1:].round(2), "scatter", np.std(out, 0)[1:].round(2))


def power(which, seed=1):
    G, rng = load(which), np.random.default_rng(int(seed))
    A, T = arcs()
    D = field(G, CLOSE)
    print(which, "close field", np.round(CLOSE), len(D["who"]), "clouds")
    q = psa(D["p"][D["who"]], CLOSE, LC)
    draw = lambda: random_clouds(G, D, rng)[0]
    R = np.array([psa(D["p"][draw()], CLOSE, LC) for _ in range(1000)])
    U = WORK / f"psa_universes_{which}.npy"
    U = np.load(U)[:, 1:] if U.exists() else None
    P = {}
    for name, chain, st in (("1.3 along the chain", True, 1.3), ("1.3 over the volume", False, 1.3), ("1.0 over the volume", False, 1.0)):
        P[name] = np.array([psa(D["p"][np.r_[draw(), planted(G, D, A, T, st, rng, chain)[0]]], CLOSE, LC) for _ in range(200)])
    for j, l in enumerate(LC):
        print(f"  scale {l} Mpc: {q[j]:.1f} sigma as the authors reckon; chance on the same quasars {R[:, j].mean():.1f} +- {R[:, j].std():.1f}, as high in {100 * (R[:, j] >= q[j]).mean():.1f}%")
        if U is not None:
            print(f"      simulated universes on the same quasars {U[:, j].mean():.1f} +- {U[:, j].std():.1f}, as high in {100 * (U[:, j] >= q[j]).mean():.1f}%; their 99.87th percentile {np.quantile(U[:, j], 0.9987):.1f}")
        for name, x in P.items():
            cut = np.quantile(R[:, j], 0.9987)
            print(f"      an arc of {name}: {np.median(x[:, j]):.1f}, above the 99.87th percentile of chance in {100 * (x[:, j] > cut).mean():.0f}%; as low as the real sky in {100 * (x[:, j] <= q[j]).mean():.1f}%", flush=True)


# ---------------------------------------------------------------- (iv) one fit: strength, place and width free
def fit(which, seed=1, nplaces=60):
    G, rng = load(which), np.random.default_rng(int(seed))
    P = arc_parts()
    r0 = Shape(P, "tube").V[0].r
    shifts = np.arange(-100, 101, 50.0)
    out = []
    for kind in ("hull", "tube"):
        F = []
        for dr in shifts:
            for w in (0.7, 1.0, 1.4):
                Q = [X * (1 + dr / np.linalg.norm(X, axis=1))[:, None] for X in P]
                if kind == "tube":
                    A = Shape(Q, "tube", r0 * w)
                else:  # wider or narrower by moving the clouds towards or away from the chain's long axis
                    c = np.concatenate(Q).mean(0)
                    ax = np.linalg.svd(np.concatenate(Q) - c, full_matrices=False)[2][0]
                    A = Shape([c + np.outer((X - c) @ ax, ax) + w * ((X - c) - np.outer((X - c) @ ax, ax)) for X in Q])
                F.append((dr, w, Fast(A, G)))
        a = np.linspace(-0.6, 12, 2521)
        pu = G.get("purity", 1.0)  # strengths a are in real clouds
        L = lambda n, e: n * np.log(1 + pu * a) - pu * a * e

        def scan(base):
            best = (-9, 0, 0)
            for dr, w, f in F:
                for x in shifts:
                    for y in shifts:
                        axis = x / DM * E2 * -1 + y / DM * E1
                        t = np.linalg.norm(axis)
                        R = np.eye(3)
                        if t > 0:
                            k = axis / t
                            K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
                            R = np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
                        n, e = f.count(base @ R)
                        if e > 3 and n > e and n * np.log(n / e) - (n - e) > best[0]:
                            best = (n * np.log(n / e) - (n - e), n / e - 1, e)
            return best

        f0 = [f for dr, w, f in F if dr == 0 and w == 1.0][0]
        n, e = f0.count(np.eye(3))
        pl = random_gas_places(f0.A, G, 200, rng, 4000)
        x = pl[:, 0] / pl[:, 1] - 1
        phi = max(1.0, x.var() * e)  # clouds gather, so counts scatter more than by chance alone
        lp = L(n, e) / phi
        prior = np.exp(-0.5 * ((a - 1.3) / 0.3) ** 2)
        odds = (np.exp(lp) * prior).sum() / prior.sum()
        post = np.exp(lp - lp.max()) * (a >= 0)
        lim = a[np.searchsorted(np.cumsum(post) / post.sum(), 0.95)]
        here = scan(np.eye(3))
        there = []
        for t in range(int(nplaces)):
            u = G["v"][rng.integers(len(G["v"]))]
            R = random_rot(C0, u, rng)
            if f0.count(R)[1] > 0.7 * e:
                there.append(scan(R)[0])
        there = np.array(there)
        print(f"{which} {kind}: own place {n} found, {e:.1f} expected; spread {np.sqrt(phi):.2f} times chance; best strength {(n / e - 1) / pu:+.2f}, 95% limit {lim:+.2f}, odds for 1.3 +- 0.3 against none {odds:.2g}", flush=True)
        print(f"   free place and width: best {here[1] / pu:+.2f} ({here[2]:.0f} expected), gain {here[0]:.1f}; the same freedom at {len(there)} random places gives {np.median(there):.1f} (5% above {np.quantile(there, 0.95):.1f}); share as good {np.mean(there >= here[0]):.2f}", flush=True)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
