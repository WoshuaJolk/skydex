"""Two-star model of the raw Gaia DR4 spectra of TIC 93546001 (B), with and without motion on Gaia's 235-day orbit.

  python3 fetch.py            download the spectra (public, a few MB)
  python3 analyze.py          all fits and controls (several minutes on 8 or more cores)
  python3 analyze.py quick    main fits only

The eclipse period and phase are fixed by TESS. The outer orbit's period, shape and phase are fixed by Gaia astrometry.
Speeds are in km/s, times in BTJD (BJD - 2457000)."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import glob, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
P, T0, C = 2.789071, 2983.077507, 299792.458
# Gaia DR4 nss_two_body_orbit for source 5321626211032534912
OUT = dict(P=235.33628637679365, e=0.0813098286043542, w=np.radians(23.477669245431866), tp=-77.7224753551126 + 936.875)
GRID = np.arange(8462, 8698, .12) / 10
STEP = .012 / 858 * C


def load():
    v = pd.read_csv(os.path.join(HERE, "gaia_velocities_B.csv")).set_index("transit_id")
    visits = []
    for f in sorted(glob.glob(os.path.join(HERE, "data/B/*.csv"))):
        for s, x in pd.read_csv(f).groupby("transit_id"):
            g = (x.flux.notna() & (x.flux_error > 0) & x.wavelength.between(847, 869)).values
            if s in v.index and g.sum() > 400 and np.isfinite(v.obs_time_rv[s]):
                t = v.obs_time_rv[s] + v.obs_time_bary_corr[s] / 8.64e13 - 1802.5
                visits.append((t, x.wavelength.values[g], x.flux.values[g], x.flux_error.values[g]))
    tpl = {}
    for f in glob.glob(os.path.join(HERE, "data/templates/*.csv")):
        x = pd.read_csv(f)
        g = x.flux.notna().values
        if g.sum() > 900:
            tpl[int(x.source_id.iloc[0])] = np.interp(GRID, x.wavelength.values[g], x.flux.values[g])
    return visits, tpl


V, TPL = load()
if not V or not TPL:
    raise SystemExit("run fetch.py first")
TT = np.array([v[0] for v in V])
INFO = pd.read_csv(os.path.join(HERE, "templates.csv")).set_index("source_id")
MAIN = int(INFO.index[abs(INFO.teff_gspspec_calib - 6005.02) < .02][0])


def outer(t, P_=OUT["P"], shift=0.):
    """Shape of the outer velocity curve, amplitude 1."""
    e, w = OUT["e"], OUT["w"]
    m = 2 * np.pi * ((t - OUT["tp"] - shift) / P_ % 1)
    x = m.copy()
    for _ in range(50):
        x -= (x - e * np.sin(x) - m) / (1 - e * np.cos(x))
    n = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(x / 2), np.sqrt(1 - e) * np.cos(x / 2))
    return np.cos(n + w) + e * np.cos(w)


def residuals(p, tpl, times, o, use, stars):
    """p = K1, K2, systemic, light share of star 2, contrast, broadening, outer speed, constant light of A."""
    k1, k2, g, l2, a, b, ke, la = p
    broad = gaussian_filter1d(tpl, max(abs(b), 1) / STEP)
    u = np.sin(2 * np.pi * (times - T0) / P)
    out = []
    for i in use:
        _, w, y, e = V[i]
        line = lambda v, q=broad: np.interp(w, GRID * (1 + v / C), q) - 1
        c = g + ke * o[i]
        m = line(c + k1 * u[i])
        if stars == 2:
            m = (1 - l2) * m + l2 * line(c - k2 * u[i])
        if la:
            m = (1 - la) * m + la * line(21.8, tpl)
        m = 1 + a * m
        z = (w - 858) / 12
        A = np.stack([m, m * z, m * z * z], 1) / e[:, None]
        q = y / e
        out.append(q - A @ np.linalg.lstsq(A, q, rcond=None)[0])
    return np.concatenate(out)


START = [90, 93, 17, .46, .77, 40, 10, 0.]
SCALE = np.array([5, 5, 3, .05, .05, 5, 5, .05])
DIFF = np.array([.02, .02, .05, .02, .02, .05, .1, .1])


def fit(job):
    """job: free parameter indices, start vector, and options."""
    free, start, k = job
    tpl = TPL[k.get("tpl", MAIN)]
    times = k.get("times", TT)
    o = outer(TT, k.get("P", OUT["P"]), k.get("shift", 0.))
    use = k.get("use", range(len(V)))
    free = list(free)
    base = np.array(start, float)

    def f(q):
        p = base.copy()
        p[free] = q
        return residuals(p, tpl, times, o, use, k.get("stars", 2))
    r = least_squares(f, base[free], x_scale=SCALE[free], diff_step=DIFF[free], max_nfev=k.get("n", 20))
    p = base.copy()
    p[free] = r.x
    err = np.zeros(8)
    err[free] = np.sqrt(np.diag(np.linalg.pinv(r.jac.T @ r.jac)))
    return 2 * r.cost, p, err


def start(**k):
    names = ["k1", "k2", "g", "l2", "a", "b", "ke", "la"]
    s = list(START)
    for n, x in k.items():
        s[names.index(n)] = x
    return s


def both_signs(ex, options):
    """Fit each outer orbit from a positive and a negative start and keep the better one."""
    jobs = [(range(7), start(ke=s), o) for o in options for s in (8, -8)]
    z = list(ex.map(fit, jobs, chunksize=4))
    return [min(z[i], z[i + 1], key=lambda x: x[0]) for i in range(0, len(z), 2)]


def mass(a, b):
    return 1.0361e-7 * (a + b) ** 2 * b * P


if __name__ == "__main__":
    quick = "quick" in sys.argv
    every = np.arange(len(V))
    rng = np.random.default_rng(11)
    with ProcessPoolExecutor() as ex:
        print("visits", len(V), "pixels", sum(len(v[1]) for v in V))
        z = list(ex.map(fit, [((2, 4, 5), start(b=b, k1=0, ke=0), dict(stars=1, n=30)) for b in (20, 50, 90)]))
        print("one still star        chi2 %.1f" % min(x[0] for x in z))
        z = list(ex.map(fit, [((0, 2, 4, 5, 6), start(b=b, k1=40, ke=5), dict(stars=1, n=30)) for b in (20, 50, 90)]))
        print("one moving star       chi2 %.1f" % min(x[0] for x in z))
        still = fit((range(6), start(ke=0), dict(n=25)))
        print("two stars             chi2 %.1f" % still[0])
        best = both_signs(ex, [dict(n=25)])[0]
        print("two stars, outer orbit chi2 %.1f" % best[0])
        for n, x, e in zip(["K1", "K2", "systemic", "light share 2", "contrast", "broadening", "outer speed"], best[1], best[2]):
            print("   %-14s %.2f +- %.2f" % (n, x, e))
        if quick:
            raise SystemExit
        z = list(ex.map(fit, [(range(6), start(ke=0, k1=k, k2=k), dict(times=q, n=15)) for q in [rng.permutation(TT) for _ in range(20)] for k in (60, 90)]))
        print("shuffled dates: best chi2 %.1f, real %.1f" % (min(x[0] for x in z), still[0]))
        z = list(ex.map(fit, [(range(7), best[1], dict(use=rng.integers(0, len(V), len(V)), n=8)) for _ in range(200)], chunksize=4))
        q = np.array([x[1] for x in z])
        show = lambda n, a: print("   %-12s %.2f (%.2f to %.2f)" % (n, *np.percentile(a, [50, 16, 84])))
        print("resampled visits:")
        show("K1", q[:, 0]); show("K2", q[:, 1]); show("mass 1", mass(q[:, 0], q[:, 1])); show("mass 2", mass(q[:, 1], q[:, 0])); show("outer speed", q[:, 6])
        print("   outer speed at or below zero:", int((q[:, 6] <= 0).sum()), "of 200")
        for s, x in zip(TPL, ex.map(fit, [(range(7), best[1], dict(tpl=s, n=12)) for s in TPL])):
            print("template %.0f K: chi2 %.1f, outer speed %.1f" % (INFO.teff_gspspec_calib[s], x[0], x[1][6]))
        x = fit((range(8), list(best[1][:7]) + [.03], dict(n=12)))
        print("light of A added: chi2 %.1f, share %.3f" % (x[0], x[1][7]))
        for n, u in (("earlier half", every[TT < np.median(TT)]), ("later half", every[TT >= np.median(TT)])):
            x = fit((range(7), best[1], dict(use=u, n=12)))
            print("%s: K1 %.1f, K2 %.1f, outer speed %.1f" % (n, *x[1][[0, 1, 6]]))
        n = 400
        z = both_signs(ex, [dict(shift=s, n=20) for s in rng.uniform(0, OUT["P"], n)])
        print("random phase at Gaia's period, as good:", sum(x[0] <= best[0] for x in z), "of", n)
        z = both_signs(ex, [dict(P=np.exp(rng.uniform(np.log(40), np.log(1500))), shift=rng.uniform(0, 1500), n=20) for _ in range(n)])
        print("random period and phase, as good:", sum(x[0] <= best[0] for x in z), "of", n)
