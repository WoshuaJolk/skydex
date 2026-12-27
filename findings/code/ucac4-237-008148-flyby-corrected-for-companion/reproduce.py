"""How close did UCAC4 237-008148 come to the Sun? Needs numpy. Run: python3 reproduce.py (about half a minute on 8 cores)

Star A is the bright star (Gaia DR4 5571232118090082816), star B its companion (5571232122388492800), 1.42 arcsec away.
Star B is itself moved about by a body nobody has seen, so its true motion has to be found together with that hidden orbit.
visits.csv holds Gaia's position of each star at each visit, reduced from the raw DR4 epoch astrometry by fetch.py.
"""
import csv
import os
from multiprocessing import Pool
import numpy as np
from galaxy import encounter

HERE = os.path.dirname(os.path.abspath(__file__))
RA, DEC, PLX = 92.731031, -42.767608, 10.17
RV = (82.21, 1.0)                 # Gaia DR4 speed of star A (+- 0.42), widened for its slow motion around star B
MASS_A, MASS_B = (.71, .06), (.40, .03)   # Suns, from brightness and colour; the hidden body is added to B
NOISE = .36                       # mas per visit for star B, the value Gaia's own orbit fit found (0.364)
TOO_CLOSE = 600                   # mas: visits where star A sits closer than this along the scan are not used

rows = list(csv.DictReader(open(os.path.join(HERE, "visits.csv"))))


def star(name):
    r = [q for q in rows if q["star"] == name]
    c = lambda k: np.array([float(q[k]) for q in r])
    a = np.radians(c("scan_angle_deg"))
    t = c("year") - 2017.5
    S, C = np.sin(a), np.cos(a)
    return dict(t=t, S=S, C=C, y=c("position_mas"), e=c("error_mas"), sep=c("star_separation_along_scan_mas"), M=np.stack([S, C, S * t, C * t, c("parallax_factor")], 1))


def straight(d, floor):
    w, keep = 1 / np.hypot(d["e"], floor), np.ones(len(d["y"]), bool)
    for _ in range(10):
        x = np.linalg.lstsq(d["M"][keep] * w[keep, None], d["y"][keep] * w[keep], rcond=None)[0]
        z = (d["y"] - d["M"] @ x) * w
        s = max(1, np.median(np.abs(z[keep])) / .6745)
        keep = np.abs(z) < 5 * s
    W = d["M"][keep] * w[keep, None]
    return x, np.sqrt(np.diag(np.linalg.inv(W.T @ W))) * s, z


A, B_ALL = star("A"), star("B")
XA, SA, _ = straight(A, .06)
USE = np.abs(B_ALL["sep"]) > TOO_CLOSE
B = {k: v[USE] for k, v in B_ALL.items()}
MU0 = np.array([0, 0, XA[2], XA[3], PLX, 0, 0, 0, 0])


def orbit(P, phase, ecc):
    """Shape of an orbit at every visit, for many orbits at once."""
    M = 2 * np.pi * (B["t"][None] / P[:, None] - phase[:, None])
    M = (M + np.pi) % (2 * np.pi) - np.pi
    e = ecc[:, None]
    E = M + .85 * e * np.sign(np.sin(M))
    for _ in range(40):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)


def prior(g, n):
    return np.exp(g.uniform(0, np.log(100), n)), g.uniform(0, 1, n), g.beta(1.2, 1.6, n) * .97   # period 1-100 years


def width(P):
    a = PLX * (.6 * P**2)**(1 / 3) * .3 * .7                       # typical size of the wobble, Kepler's third law
    return np.array([500, 500, 3.4, 3.4, .03] + [a] * 4)           # 3.4 mas/yr: B must stay bound to A


def design(X, Y):
    return np.column_stack([B["M"], B["S"] * X, B["C"] * X, B["S"] * Y, B["C"] * Y])


def sample(job):
    """Weigh n random hidden orbits against one or many sets of measurements (columns of Yv)."""
    seed, n, noise, Yv = job
    g = np.random.default_rng(seed)
    P, ph, ec = prior(g, n)
    X, Y = orbit(P, ph, ec)
    w = 1 / np.hypot(B["e"], noise)
    logw, mot, size, Q = np.empty((n, Yv.shape[1])), np.empty((n, 2, Yv.shape[1])), np.empty((n, Yv.shape[1])), g.standard_normal((n, 9))
    for i in range(n):
        sd = width(P[i])
        W = design(X[i], Y[i]) * w[:, None]
        H = W.T @ W + np.diag(sd**-2)
        L = np.linalg.cholesky(H)
        m = np.linalg.solve(H, W.T @ (Yv * w[:, None]) + (MU0 / sd**2)[:, None])
        logw[i] = -.5 * (((Yv * w[:, None] - W @ m)**2).sum(0) + (((m - MU0[:, None]) / sd[:, None])**2).sum(0)) - np.log(np.diag(L)).sum() - np.log(sd).sum()
        z = m + np.linalg.solve(L.T, Q[i])[:, None]
        mot[i] = z[2:4]
        u, v = (z[5:]**2).sum(0) / 2, z[6] * z[7] - z[5] * z[8]
        size[i] = np.sqrt(u + np.sqrt(np.maximum(u * u - v * v, 0)))
    return logw, mot, size, P


def gather(pool, noise, Yv, n):
    R = pool.map(sample, [(s, n, noise, Yv) for s in range(16)])
    return [np.concatenate([r[j] for r in R]) for j in range(4)]


def draw(R, j, g, n):
    w = np.exp(R[0][:, j] - R[0][:, j].max())
    i = g.choice(len(w), n, p=w / w.sum())
    return R[1][i, 0, j], R[1][i, 1, j], R[2][i, j], R[3][i], w.sum()**2 / (w**2).sum()


def share(size, P, g, mass_a=MASS_A):
    """Mass share of B plus its hidden body; the hidden mass follows from the size of the wobble."""
    q, m = size / PLX / P**(2 / 3), np.full(len(P), .1)
    for _ in range(100):
        m = q * (MASS_B[0] + m)**(2 / 3)
    b = g.normal(*MASS_B, len(P)) + m
    return b / (b + g.normal(*mass_a, len(P))), m


pc = lambda x: "{1:.2f} ({0:.2f} to {2:.2f})".format(*np.percentile(x, [2.5, 50, 97.5]))


def flyby(bx, by, f, g, model="A"):
    px, py = XA[2] + f * (bx - XA[2]), XA[3] + f * (by - XA[3])
    d, t, _ = encounter(RA, DEC, PLX, px, py, g.normal(*RV, len(f)), model)
    return px, py, d, t


def line(name, d, t):
    print(f"  {name:52s} {pc(d)} pc, {-np.median(t):.2f} Myr ago, under 0.25 pc: {np.mean(d < .25):.4f}, under 1 pc: {np.mean(d < 1):.3f}")


if __name__ == "__main__":
    g = np.random.default_rng(1)
    xb, sb, z = straight(B_ALL, .06)
    print("1. MOTIONS, mas/yr (east, north)")
    print(f"  star A                         {XA[2]:.3f} +- {SA[2]:.3f}, {XA[3]:.3f} +- {SA[3]:.3f}   ({len(A['y'])} visits)")
    print(f"  star B if it moved straight    {xb[2]:.2f}, {xb[3]:.2f}   ({len(z)} visits; it misses them by {np.std(B_ALL['y']-B_ALL['M']@xb):.1f} mas, so it does not move straight)")
    with Pool(min(8, os.cpu_count())) as pool:
        main = gather(pool, NOISE, B["y"][:, None], 24000)
        bx, by, size, P, eff = draw(main, 0, g, 8000)
        f, m = share(size, P, g)
        px, py, d, t = flyby(bx, by, f, g)
        print(f"  star B with a hidden orbit     {pc(bx)}, {pc(by)}   ({USE.sum()} of {len(USE)} visits; {eff:.0f} effective draws)")
        print(f"  the pair                       {pc(px)}, {pc(py)}")
        print(f"\n2. THE HIDDEN BODY: period {pc(P)} years, mass if dark {pc(m)} Suns; B plus hidden body hold {pc(f)} of the mass")
        np.savetxt(os.path.join(HERE, "draws.csv"), np.column_stack([bx, by, px, py, d, t, P, m, f])[:2000], "%.4f", ",", header="starB_pm_east,starB_pm_north,pair_pm_east,pair_pm_north,closest_pc,time_myr,hidden_period_yr,hidden_mass,mass_share_B", comments="")
        print("\n3. CLOSEST PASS, middle value (95% range)")
        d1, t1, _ = encounter(RA, DEC, PLX, np.full(4000, XA[2]) + g.normal(0, SA[2], 4000), XA[3] + g.normal(0, SA[3], 4000), g.normal(*RV, 4000))
        line("star A alone, as published", d1, t1)
        line("PAIR WITH THE HIDDEN ORBIT (main result)", d, t)
        _, _, d2, t2 = flyby(bx, by, f, g, "B")
        line("same, other model of the Galaxy", d2, t2)
        f3, _ = share(size, P, g, (.80, .06))
        line("same, star A of 0.80 Suns (StePPeD's mass)", *flyby(bx, by, f3, g)[2:])
        for noise in (.28, .45):
            R = gather(pool, noise, B["y"][:, None], 12000)
            bx4, by4, s4, P4, _ = draw(R, 0, g, 8000)
            line(f"same, noise {noise} mas per visit", *flyby(bx4, by4, share(s4, P4, g)[0], g)[2:])
        gx, gy = g.normal(1.488, 2.293, 8000), g.normal(1.727, .322, 8000)
        line("Gaia DR4's own orbit for star B (weak, 1.7 sigma)", *flyby(gx, gy, f, g)[2:])
        f5 = np.full(1, .43)
        print(f"  for comparison, star B taken as moving straight: {flyby(np.array([xb[2]]), np.array([xb[3]]), f5, g)[2][0]:.2f} pc")

        # planted test: made-up hidden orbits, seen at the same visits with the same noise; is the true motion inside the range?
        h, J = np.random.default_rng(7), 200
        Pt, pht, et = prior(h, J)
        X, Y = orbit(Pt, pht, et)
        Yv, truth = np.empty((USE.sum(), J)), np.empty((J, 2))
        for i in range(J):
            x = MU0 + width(Pt[i]) * h.standard_normal(9)
            Yv[:, i] = design(X[i], Y[i]) @ x + np.hypot(B["e"], NOISE) * h.standard_normal(USE.sum())
            truth[i] = x[2:4]
        R = gather(pool, NOISE, Yv, 12000)
    rank = []
    for j in range(J):
        x, y, _, _, n = draw(R, j, g, 4000)
        if n > 200:
            rank += [(x < truth[j, 0]).mean(), (y < truth[j, 1]).mean()]
    rank = np.array(rank)
    print(f"\n4. PLANTED TEST: {len(rank)//2} of {J} made-up systems had enough draws; true motion inside the 68% range in {np.mean((rank > .16) & (rank < .84)):.0%}, inside the 95% range in {np.mean((rank > .025) & (rank < .975)):.0%}")
