"""Masses from the eclipse geometry, Gaia's bias-corrected distance and brightness, with both stars on one evolution track age.

Unknowns: two masses, age, dust. The eclipses fix radii in units of the orbit, and the orbit size follows from mass and period."""
import csv, json, os
import numpy as np
from multiprocessing import Pool
from scipy.interpolate import RegularGridInterpolator
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
P = 33.052788
row = next(csv.DictReader(open(os.path.join(HERE, "data", "target.csv"))))
PLX_RAW, PLX_E, BIAS = (float(row[k]) for k in ("parallax", "parallax_error", "tentative_parallax_bias"))
PLX = PLX_RAW - BIAS                                        # Lindegren et al. 2026: subtract the bias
PLX_SD = np.hypot(PLX_E, .007)                              # plus 0.007 mas for the recipe itself
MAG = np.array([13.4895, .8491, 12.393, 12.124, 12.137])    # G, BP-RP, 2MASS J, H, Ks (as in the earlier follow-up)
MAG_SD = np.array([.03, .03, .04, .04, .04])
DUST = np.array([.79, .415, .282, .18, .114])               # per magnitude of A_V
# normal-dwarf colours and fluxes at each temperature: Pecaut & Mamajek table, version 2022.04.16


def table():
    T = []
    for l in open(os.path.join(HERE, "dwarfs.csv")).read().split()[1:]:
        T.append([float(x) for x in l.split(",")])
    return np.array(sorted(T))                              # teff, radius, M_G, BP-RP, M_J, M_Ks, J-H


DWARF = table()
TRK = np.genfromtxt(os.path.join(HERE, "tracks.csv"), delimiter=",", names=True)
X = np.linspace(0, 1, 60)


def grid(z):
    """Tracks resampled in the fraction of main-sequence life."""
    t = TRK[TRK["z"] == z]
    ms = np.unique(t["mass"])
    life = np.array([t["age_gyr"][t["mass"] == m].max() for m in ms])
    Y = np.array([[np.interp(X * L, t["age_gyr"][t["mass"] == m], t[c][t["mass"] == m]) for c in ("radius", "teff")] for m, L in zip(ms, life)])
    f = RegularGridInterpolator((ms, X), np.moveaxis(Y, 1, 2), bounds_error=False, fill_value=None)
    return lambda m, age: f((m, min(age / np.exp(np.interp(np.log(m), np.log(ms), np.log(life))), 1.0)))


G = {z: grid(z) for z in (.008, .014, .020)}


def model(p, z):
    m1, m2, age, av = p
    (r1, t1), (r2, t2) = G[z](m1, age), G[z](m2, age)
    a = 4.2084 * P ** (2 / 3) * (m1 + m2) ** (1 / 3)
    out, f = [], []
    for r, t in ((r1, t1), (r2, t2)):
        I = lambda k: np.interp(t, DWARF[:, 0], DWARF[:, k])
        s = -5 * np.log10(r / I(1))
        out.append([I(2) + s, I(3), I(4) + s, I(4) + s - I(6), I(5) + s])
    o = np.array(out)
    g = 10 ** (-.4 * o[:, 0])
    mags = [-2.5 * np.log10(g.sum()), (g * o[:, 1]).sum() / g.sum()] + [-2.5 * np.log10((10 ** (-.4 * o[:, k])).sum()) for k in (2, 3, 4)]
    return np.array(mags) + DUST * av, a, r1, r2, t1, t2


def solve(obs, plx, rs, k, J, z, xp=None):
    def f(p):
        m, a, r1, r2, t1, t2 = model(p, z)
        dm = 5 * np.log10(100 / plx) * np.array([1, 0, 1, 1, 1])
        r = list((m + dm - obs) / MAG_SD) + [((r1 + r2) / a / rs - 1) / .005, (r2 / r1 / k - 1) / .01, ((t2 / t1) ** 3.3 / J - 1) / .01]
        return np.array(r + ([(np.mean([t1, t2]) - xp) / 100] if xp else []))
    best = min((least_squares(f, x0, x_scale=[.1, .1, .3, .1], bounds=([1, 1, .05, 0], [2.2, 2.2, 8, 3])) for x0 in ([1.4, 1.4, 1.5, .6], [1.6, 1.6, .8, 1.])), key=lambda s: s.cost)
    return best.x, 2 * best.cost


def one(a):
    seed, z, xp = a
    r = np.random.default_rng(seed)
    b = R[r.integers(len(R))]
    x, c = solve(MAG + r.normal(0, 1, 5) * MAG_SD, r.normal(PLX, PLX_SD), b[0], b[2] / b[1], b[3] * r.normal(1, .02), z, xp and r.normal(xp, 100))
    _, A, r1, r2, t1, t2 = model(x, z)
    k = 2 * np.pi * A * 695700 / (P * 86400 * np.sqrt(1 - b[4] ** 2))
    return [x[0] + x[1], (x[0] + x[1]) / 2, *x, r1, r2, t1, t2, A, k]


R = np.load(os.path.join(HERE, "redraws.npy"))              # rsum, r1, r2, J, e, w, incl, P
if __name__ == "__main__":
    b = np.median(R, 0)
    rho = 3 * np.pi / (6.6743e-11 * (P * 86400) ** 2) / (b[1] ** 3 + b[2] ** 3) / 1410
    names = ["total", "mean mass", "M1", "M2", "age Gyr", "A_V", "R1", "R2", "T1", "T2", "separation", "K1+K2"]
    out = dict(parallax=PLX, parallax_sd=float(PLX_SD), distance_pc=1000 / PLX, distance_raw_pc=1000 / PLX_RAW, density_solar=float(rho), solutions={})
    print("parallax %.4f - (%.4f) = %.4f +- %.4f mas, %.0f pc (uncorrected %.0f pc); mean density of the pair %.3f solar" % (PLX_RAW, BIAS, PLX, PLX_SD, 1000 / PLX, 1000 / PLX_RAW, rho))
    x, c = solve(MAG, PLX_RAW, b[0], b[2] / b[1], b[3], .014)
    print("for comparison, uncorrected parallax: masses %.2f %.2f, misfit %.1f" % (x[0], x[1], c))
    with Pool(4) as p:
        for z, xp in ((.008, None), (.014, None), (.020, None), (.014, 6400)):
            x, c = solve(MAG, PLX, b[0], b[2] / b[1], b[3], z, xp)
            S = np.array(p.map(one, [(s, z, xp) for s in range(400)], chunksize=20))
            q = np.percentile(S, [50, 2.5, 97.5], axis=0).T
            name = f"Z={z}" + (", Gaia colour temperature 6400 K included" if xp else "")
            out["solutions"][name] = dict(misfit=c, **{n: v.tolist() for n, v in zip(names, q)})
            print(name, "misfit %.1f |" % c, " | ".join("%s %.4g (%.4g to %.4g)" % (n, *v) for n, v in zip(names, q)))
    json.dump(out, open(os.path.join(HERE, "mass.json"), "w"), indent=1)
