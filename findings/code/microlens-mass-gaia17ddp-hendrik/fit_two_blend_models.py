#!/usr/bin/env python3
"""Gaia17ddp (Gaia DR4 2025457412370447232): lens mass from Gaia photometry + astrometry, two blend models.

Needs numpy, scipy and (for the figure only) matplotlib. Run:  python3 fit_gaia17ddp.py
Input (same directory): photometry.csv, astrometry.csv. Times are days after J2010.0 (JD 2455197.5, barycentric TCB).
sun_n/sun_e: position of the Sun as seen from Gaia, projected on the sky (north, east), in au.

Lens minus source, in Einstein radii:  U(t) = U0 + w (t-T)/100 d + piE * sun(t)
Model A "unlensed": the extra light is constant, with a free offset and motion relative to the source.
Model B "lensed"  : the extra light is a second star (free offset and motion) that is lensed by the same lens.
M = thetaE / (8.144 piE).  Priors: log-normal in lens-source proper motion (5.5 mas/yr, 0.35 dex) and in relative
parallax (0.1 mas, 0.5 dex), flat in ln M. Sampler: parallel tempering with differential-evolution moves.
Not tested here: a binary lens."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"): os.environ.setdefault(v, "1")
import json, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__)); T = 2905.0; KAPPA = 8.144
P = np.genfromtxt(HERE + "/photometry.csv", delimiter=",", names=True)
Q = np.genfromtxt(HERE + "/astrometry.csv", delimiter=",", names=True)
FLUX = 10 ** (-0.4 * (P["g_mag"] - 18)); EF = P["g_mag_err"] * FLUX / 1.0857
PSI = np.radians(Q["scan_angle_deg"]); CP, SP = np.cos(PSI), np.sin(PSI); DT = (Q["t_day"] - T) / 365.25
BASE = np.c_[CP, SP, DT * CP, DT * SP, Q["parallax_factor_al"]]      # position, proper motion, parallax
SIG = np.array([200., 200., 12., 12., .5]); SIGB = np.array([30., 30., 4., 4.])   # widths of the linear priors


def path(X, t, sn, se):
    d = (t - T) / 100; pe = np.exp(X[:, 4:5])
    return X[:, 0:1] + X[:, 2:3] * d + pe * sn, X[:, 1:2] + X[:, 3:4] * d + pe * se


def mag(u2): return (u2 + 2) / np.sqrt(u2 * (u2 + 4))


def second(X, t, a, b):
    """lens position relative to the second star (model B)"""
    y = (t - T) / 365.25; th = np.exp(X[:, 5:6]); on, oe = X[:, 7:8] + X[:, 9:10] * y, X[:, 8:9] + X[:, 10:11] * y
    return a - on / th, b - oe / th, on, oe


def light(X, lensed):
    """robust chi2 of the light curve and flux fraction of the source"""
    a, b = path(X, P["t_day"], P["sun_n_au"], P["sun_e_au"]); A = mag(a * a + b * b + 1e-8)
    if lensed: a2, b2, _, _ = second(X, P["t_day"], a, b); B = mag(a2 * a2 + b2 * b2 + 1e-8)
    else: B = np.ones_like(A)
    w = 1 / EF ** 2; aa, ab, bb = (w * A * A).sum(1), (w * A * B).sum(1), (w * B * B).sum(1); af, bf = (w * A * FLUX).sum(1), (w * B * FLUX).sum(1)
    D = aa * bb - ab ** 2 + 1e-12 * aa * bb; F, G = (af * bb - bf * ab) / D, (bf * aa - af * ab) / D
    n = F < 0; F = np.where(n, 0, F); G = np.where(n, bf / bb, G); n = G < 0; G = np.where(n, 0, G); F = np.where(n, af / aa, F)
    r = ((FLUX - F[:, None] * A - G[:, None] * B) / EF) ** 2
    return np.where(r < 16, r, 16 + 4 * np.log(np.maximum(r, 1) / 16)).sum(1), F / (F + G + 1e-30)


def astro(X, fs, lensed, y, full=False):
    """-2 ln L of the along-scan positions, linear parameters integrated out"""
    a, b = path(X, Q["t_day"], Q["sun_n_au"], Q["sun_e_au"]); u = a * a + b * b + 1e-8; th = np.exp(X[:, 5:6]); f = fs[:, None]; F1 = f * mag(u)
    n = len(X); K = 5 if lensed else 9; V = np.zeros((n, len(y), K)); V[:, :, :5] = BASE
    if lensed:
        a2, b2, on, oe = second(X, Q["t_day"], a, b); v = a2 * a2 + b2 * b2 + 1e-8; F2 = (1 - f) * mag(v)
        mn = (-F1 * th * a / (u + 2) + F2 * (-th * a2 / (v + 2) + on)) / (F1 + F2); me = (-F1 * th * b / (u + 2) + F2 * (-th * b2 / (v + 2) + oe)) / (F1 + F2); s = SIG
    else:
        F2 = 1 - f; mn = -F1 * th * a / (u + 2) / (F1 + F2); me = -F1 * th * b / (u + 2) / (F1 + F2)
        V[:, :, 5:] = (F2 / (F1 + F2))[:, :, None] * BASE[:, :4]; s = np.r_[SIG, SIGB]
    r = y - mn * CP - me * SP; w = 1 / (Q["al_err_mas"] ** 2 + np.exp(2 * X[:, 6:7]))
    Vw = V * w[:, :, None]; N = np.matmul(Vw.transpose(0, 2, 1), V); N[:, range(K), range(K)] += 1 / s ** 2; g = (Vw * r[:, :, None]).sum(1)
    c = np.linalg.solve(N, g[:, :, None])[:, :, 0]
    val = (w * r * r).sum(1) - np.log(w).sum(1) - (c * g).sum(1) + np.linalg.slogdet(N)[1] + 2 * np.log(s).sum()
    return (val, c, N) if full else val


def prior(X, lensed):
    w = np.hypot(X[:, 2], X[:, 3]); tE = 100 / w; th = np.exp(np.clip(X[:, 5], -50, 50)); pe = np.exp(np.clip(X[:, 4], -50, 50)); t0 = -(X[:, 0] * X[:, 2] + X[:, 1] * X[:, 3]) / w ** 2 * 100
    ok = (tE > 3) & (tE < 3000) & (pe > 1e-3) & (pe < 8) & (th > .01) & (th < 60) & (np.hypot(X[:, 0], X[:, 1]) < 60) & (abs(X[:, 6] + 1.5) < 4.5) & (abs(t0) < 1200)
    v = -3 * np.log(w) - .5 * ((np.log10(th / tE * 365.25) - np.log10(5.5)) / .35) ** 2 - .5 * ((np.log10(th * pe) + 1) / .5) ** 2 - .5 * (X[:, 6] + 1.5) ** 2
    if lensed: v = v - .5 * (X[:, 7] ** 2 + X[:, 8] ** 2) / 900 - .5 * (X[:, 9] ** 2 + X[:, 10] ** 2) / 1.5 ** 2
    return np.where(ok, v, -np.inf)


def post(X, lensed, y):
    v = prior(X, lensed); l = np.full(len(X), -1e300); fs = np.zeros(len(X)); k = np.isfinite(v)
    if k.any(): c, f = light(X[k], lensed); l[k] = -.5 * c - .5 * astro(X[k], f, lensed, y); fs[k] = f
    return v, l, fs


def start(rng, n, lensed, y):
    m = 6000; ang = rng.uniform(0, 2 * np.pi, m); w = 100 / (86 * np.exp(rng.normal(0, .25, m))); pe = np.exp(rng.uniform(np.log(.02), np.log(.6), m)); u = .3 * np.exp(rng.normal(0, .4, m)) * rng.choice([-1, 1], m)
    s = np.array([[np.interp(T + h, Q["t_day"], Q[c]) for c in ("sun_n_au", "sun_e_au")] for h in (0, 25, -25)]); vs = (s[1] - s[2]) / 50 * 100
    d = np.c_[np.cos(ang), np.sin(ang)]; W = w[:, None] * d - pe[:, None] * vs; U = u[:, None] * np.c_[-d[:, 1], d[:, 0]] - pe[:, None] * s[0]
    X = np.c_[U, W, np.log(pe), rng.normal(0.3, .7, m), rng.normal(-1.5, .5, m)]
    if lensed: X = np.c_[X, rng.normal(0, 4, (m, 2)), rng.normal(0, .3, (m, 2))]
    v, l, _ = post(X, lensed, y); return X[np.argsort(-(v + l))[:n]]


def run(lensed, seed, steps, y=None, nt=8, nw=40):
    rng = np.random.default_rng(seed); y = Q["al_mas"] if y is None else y; beta = np.geomspace(1, .01, nt)
    X = start(rng, nt * nw, lensed, y)[rng.permutation(nt * nw)]; D = X.shape[1]; be = np.repeat(beta, nw); v, l, fs = post(X, lensed, y); out = []; idx = np.arange(nt * nw).reshape(nt, nw)
    for n in range(steps):
        for half in (0, 1):                                    # update one half of the walkers from the other half
            me = idx[:, half::2].ravel(); ot = idx[:, 1 - half::2]; m = ot.shape[1]; i = rng.integers(0, m, len(me)); j = (i + rng.integers(1, m, len(me))) % m; lev = np.repeat(np.arange(nt), nw // 2)
            g = rng.choice([1., .5, .15], len(me), p=[.15, .6, .25]) * rng.uniform(.3, 1.5, len(me)); Y = X[me] + g[:, None] * (X[ot[lev, i]] - X[ot[lev, j]]) + 1e-4 * rng.normal(size=(len(me), D))
            f = rng.random(len(me)) < .05                      # mirror the impact parameter (u0 -> -u0)
            wv = np.hypot(Y[:, 2], Y[:, 3]); nx, ny = -Y[:, 3] / wv, Y[:, 2] / wv; z = Y[:, 0] * nx + Y[:, 1] * ny; Y[f, 0] -= (2 * z * nx)[f]; Y[f, 1] -= (2 * z * ny)[f]
            vn, ln, fn = post(Y, lensed, y); ok = np.log(rng.random(len(me)) + 1e-300) < vn - v[me] + be[me] * (ln - l[me]); k = me[ok]; X[k], v[k], l[k], fs[k] = Y[ok], vn[ok], ln[ok], fn[ok]
        k = rng.integers(0, nt - 1); a, b = idx[k], rng.permutation(idx[k + 1]); ok = np.log(rng.random(nw) + 1e-300) < (beta[k] - beta[k + 1]) * (l[b] - l[a]); a, b = a[ok], b[ok]
        for q in (X, v, l, fs): q[a], q[b] = q[b].copy(), q[a].copy()
        if n >= steps // 3 and n % 10 == 0: out.append(np.c_[X[:nw], v[:nw] + l[:nw], fs[:nw]].copy())
    return np.concatenate(out)


def gain(x, fs, lensed, y):
    """improvement in -2 ln L of the positions over the same model with zero deflection"""
    def best(th):
        def f(j): z = x.copy(); z[5] = th; z[6] = j; return astro(z[None], np.array([fs]), lensed, y)[0]
        return min(minimize_scalar(f, bounds=b, method="bounded").fun for b in ((-5, -1.5), (-1.5, 2)))
    return best(-20.) - best(x[5])


def null(seed):
    """same light curve, positional residuals of the 5-parameter solution in random order"""
    rng = np.random.default_rng(100 + seed); w = 1 / np.hypot(Q["al_err_mas"], .1); c = np.linalg.lstsq(BASE * w[:, None], Q["al_mas"] * w, rcond=None)[0]; m = BASE @ c
    y = m + rng.permutation(Q["al_mas"] - m); o = run(False, seed, 700, y, 4, 40); b = o[np.argmax(o[:, 7])]; return float(gain(b[:7], b[8], False, y))


def job(a): return run(*a)


def main():
    steps = int(sys.argv[1]) if len(sys.argv) > 1 else 9000; R = {}; M = {}
    with ProcessPoolExecutor() as ex:
        ch = list(ex.map(job, [(b, s, steps) for b in (False, True) for s in (1, 2)])); nul = list(ex.map(null, range(16)))
    for name, lensed, o2 in (("A_blend_unlensed", False, ch[:2]), ("B_blend_lensed", True, ch[2:])):
        D = 11 if lensed else 7; mass = [np.exp(o[:, 5] - o[:, 4]) / KAPPA for o in o2]; o = np.concatenate(o2); m = np.concatenate(mass); M[name] = m; b = o[np.argmax(o[:, D])]; X = o[::7]
        if lensed: off = X[:, 7:9]
        else:
            _, c, N = astro(X[:, :7], X[:, D + 1], False, Q["al_mas"], True); L = np.linalg.cholesky(np.linalg.inv(N)); off = (c + np.einsum("nij,nj->ni", L, np.random.default_rng(0).normal(size=c.shape)))[:, 5:7]
        x = b[None, :D]; q = lambda v: [round(float(k), 3) for k in np.quantile(v, [.025, .5, .975])]
        R[name] = {"mass_msun_2.5_50_97.5": q(m), "mass_median_per_chain": [round(float(np.median(k)), 2) for k in mass], "P(M>3)": round(float((m > 3).mean()), 4), "best_log_posterior": round(float(b[D]), 2),
                   "chi2_light": round(float(light(x, lensed)[0][0]), 1), "n_light": len(P), "n_positions": len(Q), "thetaE_mas": q(np.exp(o[:, 5])), "piE": q(np.exp(o[:, 4])), "tE_day": q(100 / np.hypot(o[:, 2], o[:, 3])), "source_light_fraction": q(o[:, D + 1]),
                   "blend_offset_mas": q(np.hypot(*off.T)), "blend_offset_mean_sd": [round(float(np.hypot(*off.T).mean()), 2), round(float(np.hypot(*off.T).std()), 2)], "blend_offset_north_east_mas": [round(float(k), 2) for k in off.mean(0)], "delta_chi2_deflection": round(float(gain(b[:D], b[D + 1], lensed, Q["al_mas"])), 1)}
    R["null_delta_chi2_model_A"] = sorted(round(k, 1) for k in nul); print(json.dumps(R, indent=1)); json.dump(R, open(HERE + "/result_gaia17ddp.json", "w"), indent=1)
    try: import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    except ImportError: return
    BG, INK, DIM = "#1a1a19", "#e8e6e1", "#8f8d87"; f, a = plt.subplots(figsize=(7.2, 4.3), dpi=150, facecolor=BG); a.set_facecolor(BG); h = np.geomspace(.3, 15, 60)
    for n, c, l in (("B_blend_lensed", "#d95926", "second star is lensed too"), ("A_blend_unlensed", "#3987e5", "second star is not lensed")):
        k = np.histogram(M[n], h)[0] / len(M[n]) * 100; r = np.quantile(M[n], [.025, .5, .975]); a.stairs(k, h, color=c, alpha=.18, fill=True); a.stairs(k, h, color=c, lw=2, label=f"{l}:\n{r[1]:.1f} ({r[0]:.1f} to {r[2]:.1f})")
    a.set_xscale("log"); a.set_xticks([.5, 1, 2, 4, 8], ["0.5", "1", "2", "4", "8"]); a.minorticks_off(); a.set_ylim(0, a.get_ylim()[1] * 1.12); a.tick_params(colors=DIM); [a.spines[s].set_visible(False) for s in ("top", "right")]; [a.spines[s].set_color("#45443f") for s in ("left", "bottom")]
    a.set_xlabel("Lens mass (solar masses)", color=INK); a.set_ylabel("Share per bin (%)", color=INK); a.set_title("Gaia17ddp: lens mass under two assumptions", loc="left", color=INK, fontsize=12); a.legend(frameon=False, labelcolor=INK, title="median (95% range)", title_fontproperties={"size": 9}, fontsize=9.5).get_title().set_color(DIM)
    f.tight_layout(); f.savefig(HERE + "/gaia17ddp_mass.png", facecolor=BG)


if __name__ == "__main__": main()
