#!/usr/bin/env python3
"""Joint fit of the triple star TIC 24185359; resumable, runs on its own.

Run as for the published results (about 24 minutes on 8 cores; a second start continues from chain.h5):
  python3 tic24185359_fit_triple.py --steps 40000 --walkers 96 --thin 10 --workers 8
Needs Python 3.10+, numpy, scipy, pandas, emcee 3.1.6 and h5py 3.12.1.
Input, from --inputs (default: the folder of this script): tess_times.json, gaia_transits.csv, fold.csv and dwarf_sequence.csv,
with the prefix tic24185359_ or without one, also in a subfolder `inputs`. Results go to --outputs (default: ./fit_output).
The published run used the same model, sampler and start values inside a private job runner; only its small helpers (folders,
chain file, convergence test) were copied in here. The input tables are given; the programs that measured them are not included.

Star 1 is the single star. Stars a and b are the eclipsing pair: a is hidden at even eclipse numbers, b at odd ones.

Model
  times       straight-line ephemeris + light-travel delay + direct pull of star 1 on the pair (quadrupole order)
  astrometry  Gaia DR4 along-scan positions, one per transit: position, proper motion, parallax, orbit of the light centre
  eclipses    two limb-darkened spheres on a circular orbit, fitted to four folded profiles (two exposure times, a and b)
  light       three normal dwarfs: Mann et al. (2019) for mass and Ks, Pecaut & Mamajek (2013, table of 2022) for colours,
              compared with the Ks, G, RP and W1 magnitudes; the same light sets how far the light centre moves
Ephemeris, position and proper motion are linear and solved analytically.
Axes: north, east, away from us. fold.csv was corrected for the light-travel orbit before it was folded.
"""

import argparse
import json
import math
import multiprocessing
import os
import re
import time
from pathlib import Path
from types import SimpleNamespace

for _name in ("OMP", "OPENBLAS", "MKL"):  # before numpy: every worker process uses one thread
    os.environ[f"{_name}_NUM_THREADS"] = "1"

import numpy as np
import pandas as pd
from scipy.optimize import minimize

GM = 2.959122082855911e-4  # AU^3 / day^2 for one solar mass
AU_DAYS = 499.004784 / 86400  # light-travel time of 1 AU
RSUN_AU = 0.00465047
GAIA_EPOCH = 936.875  # J2017.5, BJD - 2457000
KMS = 29.7847  # speed of a circular orbit of 1 AU and 1 yr
PERIOD_IN = 1.8858026  # d, fixed in the shape and pull terms; the ephemeris itself is free
NAMES = "P_out sqrte_cosw sqrte_sinw T_peri cos_i node plx m1 m_ab q_ba ln_fRa ln_fRb cos_i_in dnode ln_jit dk1 dkab dc".split()
BANDS = "Ks G RP W1 T r g".split()
MAG_OBS = np.array([11.170, 14.505558, 13.423908, 11.024])  # 2MASS Ks, Gaia DR4 G and RP, AllWISE W1
MAG_ERR = np.array([0.04, 0.10, 0.08, 0.05])  # mostly for the colour relations, not for the photometry
LD1, LD2 = 0.28, 0.30  # quadratic limb darkening in the TESS band
TIME_FLOOR = 0.15  # min, added to the errors of the eclipse times
ECLIPSE_ERROR_FACTOR, ECLIPSE_FLOOR, ECLIPSE_SCALE = 1.2, 3e-4, 0.05  # errors of the folded profiles; free depth scale per profile
RADIUS_SCATTER, BRIGHTNESS_SCATTER, COLOUR_SCATTER = 0.05, 0.08, 0.20  # ln R; mag in all bands; extra mag in the optical
RHAT_MAX, MIN_AUTOCORR_TIMES = 1.05, 50
GX, GW = np.polynomial.legendre.leggauss(24)
_M = np.linspace(4.0, 10.0, 400)
_MANN = 10 ** sum(b * (_M - 7.5) ** i for i, b in enumerate([-0.642, -0.208, -8.43e-4, 7.87e-3, 1.42e-4, -2.13e-4]))
D = None  # the data, set by use()


# ---------------------------------------------------------------- data
def find(folder, name):
    """name.csv or tic24185359_name.csv, in the folder or in its subfolder `inputs`"""
    folder = Path(folder)
    for d in (folder, folder / "inputs"):
        hits = [p for p in (d / name, d / f"tic24185359_{name}") if p.is_file()]
        if hits:
            return hits[0]
    raise FileNotFoundError(f"{name} (or tic24185359_{name}) is neither in {folder} nor in its subfolder inputs")


def load(folder):
    tess = json.loads(find(folder, "tess_times.json").read_text(encoding="utf-8"))
    r = pd.DataFrame(tess["rows"])
    g = pd.read_csv(find(folder, "gaia_transits.csv"))
    f = pd.read_csv(find(folder, "fold.csv"))
    s, c = np.sin(np.radians(g.psi_deg.to_numpy())), np.cos(np.radians(g.psi_deg.to_numpy()))
    yr = (g.btjd.to_numpy() - GAIA_EPOCH) / 365.25
    d = SimpleNamespace(
        ref_t0=tess["T0"], ref_p=tess["P"], rows=r, t=r.btjd.to_numpy(), y=r.oc_min.to_numpy(), e=np.hypot(r.err_min, TIME_FLOOR).to_numpy(),
        k=(r.cycle.to_numpy() - 1000) / 1000, tg=g.btjd.to_numpy(), yg=g.y.to_numpy(), eg=g.err.to_numpy(), pf=g.pf.to_numpy(), s=s, c=c,
        lin=np.column_stack([s, c, yr * s, yr * c]), folds=[(cad, par, f[(f.cad == cad) & (f.parity == par)]) for cad in ("600s", "200s") for par in (0, 1)],
        seq=pd.read_csv(find(folder, "dwarf_sequence.csv"), comment="#")[["M_Ks", "M_G", "BP_RP", "G_RP", "Ks_W1"]].to_numpy())  # fmt: skip
    d.design = np.column_stack([np.ones(len(d.y)), d.k]) / d.e[:, None]
    d.eph_cov = np.linalg.inv(d.design.T @ d.design)
    return d


def use(folder):
    global D
    D = load(folder)
    return D


# ---------------------------------------------------------------- stars
def mags(m, dk, dc):
    """Absolute Ks, G, RP, W1, T, r, g of a normal dwarf. dk: brightness offset; dc: extra faintness in the optical"""
    k = np.interp(-m, -_MANN, _M)
    g, bprp, grp, kw = (np.interp(k, D.seq[:, 0], D.seq[:, j]) for j in (1, 2, 3, 4))
    t = g - 0.00522555 * bprp**3 + 0.0891337 * bprp**2 - 0.633923 * bprp + 0.0324473
    x = min(bprp, 3.0)
    r = g + 0.09837 - 0.08592 * x - 0.1907 * x * x + 0.1701 * x**3 - 0.02263 * x**4
    gg = g - 0.2199 + 0.6365 * x + 0.1548 * x * x - 0.0064 * x**3
    return np.array([k, g + dc, g - grp + dc * 0.8, k - kw, t + dc * 0.8, r + dc, gg + dc]) + dk


def blocked(d, rs, rf):
    """Share of the light of a limb-darkened star of radius rs hidden by a body of radius rf at distance d"""
    d = np.maximum(np.abs(d), 1e-9)
    low = np.maximum(0, d - rf)
    r = low[:, None] + np.maximum(rs - low, 0)[:, None] * (GX + 1) / 2
    arc = np.arccos(np.clip((r * r + d[:, None] ** 2 - rf * rf) / (2 * r * d[:, None]), -1, 1))
    mu = np.sqrt(np.maximum(0, 1 - (r / rs) ** 2))
    light = 1 - LD1 * (1 - mu) - LD2 * (1 - mu) ** 2
    return (GW * 2 * r * arc * light).sum(1) * np.maximum(rs - low, 0) / 2 / (np.pi * rs**2 * (1 - LD1 / 3 - LD2 / 6)) * (d < rs + rf)


# ---------------------------------------------------------------- orbit
def true_anomaly(t, p, e, tp):
    q = (t - tp) / p
    n = np.round(q)
    m = 2 * np.pi * (q - n)
    ea = m + 0.85 * e * np.sign(m)
    for _ in range(12):
        ea = ea - (ea - e * np.sin(ea) - m) / (1 - e * np.cos(ea))
    return 2 * np.arctan2(np.sqrt(1 + e) * np.sin(ea / 2), np.sqrt(1 - e) * np.cos(ea / 2)) + 2 * np.pi * n


def frame(node, ci, w):
    """Unit vectors towards periastron and 90 degrees further on"""
    si = math.sqrt(1 - ci * ci)
    cn, sn, cw, sw = math.cos(node), math.sin(node), math.cos(w), math.sin(w)
    return np.array([cn * cw - sn * sw * ci, sn * cw + cn * sw * ci, sw * si]), np.array([-cn * sw - sn * cw * ci, -sn * sw + cn * cw * ci, cw * si])


def model(x, full=False):
    """(ln posterior, chi2 of the times, chi2 of the astrometry), or with full=True a dictionary of derived values"""
    p, h, k, tp, ci, node, plx, m1, mab, q, fa, fb, cin, dn, lj, dk1, dkb, dc = x
    e = h * h + k * k
    if not (900 < p < 2000 and e < 0.95 and abs(ci) < 1 and 3 < plx < 8 and 0.15 < m1 < 0.72 and 0.16 < mab < 1.2
            and 0.4 < q <= 1.15 and 0 <= cin < 0.3 and -7 < lj < 0 and abs(dn) <= math.pi):  # fmt: skip
        return None
    ma, mb = mab / (1 + q), mab * q / (1 + q)
    if min(ma, mb) < 0.078 or max(ma, mb) > 0.72:
        return None
    w, mt = math.atan2(k, h), m1 + mab
    a = (GM * mt * (p / 2 / np.pi) ** 2) ** (1 / 3)
    up, uq = frame(node, ci, w)
    f1, la, lb = (10 ** (-0.4 * v) for v in (mags(m1, dk1, dc), mags(ma, dkb, dc), mags(mb, dkb, dc)))
    tot = f1 + la + lb
    app = -2.5 * np.log10(tot) + 5 * math.log10(100 / plx)

    # Times
    si1 = math.sqrt(1 - cin**2)
    n = np.array([math.sin(node + dn) * si1, -math.cos(node + dn) * si1, cin])
    n_p, n_q = n @ up, n @ uq
    strength, rate = m1 / mt * PERIOD_IN / p * (1 - e * e) ** -1.5, 2 * np.pi / PERIOD_IN

    def delays(t):
        nu = true_anomaly(t, p, e, tp)
        ltt = m1 / mt * a * AU_DAYS * (1 - e * e) / (1 + e * np.cos(nu)) * (np.cos(nu) * up[2] + np.sin(nu) * uq[2]) * 1440
        s, c = np.sin(nu), np.cos(nu)
        cc, ss, sc = nu / 2 + s * c / 2 + e * (s - s**3 / 3), nu / 2 - s * c / 2 + e * s**3 / 3, s * s / 2 - e * c**3 / 3
        return ltt, strength / rate * (nu + e * s - 3 * (n_p**2 * cc + n_q**2 * ss + 2 * n_p * n_q * sc)) * 1440

    ltt, pull = delays(D.t)
    y = D.y - ltt - pull
    eph = D.eph_cov @ (D.design.T @ (y / D.e))
    chi_t = ((y / D.e - D.design @ eph) ** 2).sum()

    # Astrometry
    nu = true_anomaly(D.tg, p, e, tp)
    size = plx * a * (m1 / mt - f1[1] / tot[1]) * (1 - e * e) / (1 + e * np.cos(nu))
    north, east = (size * (np.cos(nu) * up[i] + np.sin(nu) * uq[i]) for i in (0, 1))
    var = D.eg**2 + math.exp(2 * lj)
    ya = D.yg - north * D.c - east * D.s - plx * D.pf
    wm = D.lin / var[:, None]
    ai = D.lin.T @ wm
    pos = np.linalg.solve(ai, wm.T @ ya)
    chi_a = ((ya - D.lin @ pos) ** 2 / var).sum()
    ln_a = -0.5 * (chi_a + np.log(var).sum() + np.linalg.slogdet(ai)[1])

    # Eclipses
    ain = (GM * mab * (PERIOD_IN / 2 / np.pi) ** 2) ** (1 / 3) / RSUN_AU
    ra, rb = ((m + 0.024) / 1.055 * math.exp(v) for m, v in ((ma, fa), (mb, fb)))
    share = [la[4] / tot[4], lb[4] / tot[4]]
    chi_e, profiles = 0, []
    for cad, par, g in D.folds:
        xx = g.x_d.to_numpy()
        ex = (600 if cad == "600s" else 200) / 86400
        th = 2 * np.pi * np.concatenate([xx + o * np.hypot(ex, 0.004) for o in (-0.4, -0.2, 0, 0.2, 0.4)]) / PERIOD_IN
        d = ain * np.sqrt(np.sin(th) ** 2 + (cin * np.cos(th)) ** 2)
        mo = (share[par] * (blocked(d, ra, rb) if par == 0 else blocked(d, rb, ra))).reshape(5, -1).mean(0)
        er = ECLIPSE_ERROR_FACTOR * np.hypot(g.err.to_numpy(), ECLIPSE_FLOOR)
        r, v = (g.dip.to_numpy() - mo) / er, ECLIPSE_SCALE * mo / er
        chi_e += r @ r - (r @ v) ** 2 / (1 + v @ v) + math.log(1 + v @ v)
        profiles.append((cad, par, xx, mo))
    chi_m = (((MAG_OBS - app[:4]) / MAG_ERR) ** 2).sum()
    prior = -0.5 * ((fa / RADIUS_SCATTER) ** 2 + (fb / RADIUS_SCATTER) ** 2 + (dk1 / BRIGHTNESS_SCATTER) ** 2 + (dkb / BRIGHTNESS_SCATTER) ** 2 + (dc / COLOUR_SCATTER) ** 2)
    if not full:
        return -0.5 * (chi_t + chi_e + chi_m) + ln_a + prior, chi_t, chi_a

    pair = lambda j: (la + lb)[j] / tot[j]
    mid = np.array([ain * abs(cin)])
    depth = lambda j: (la[j] * blocked(mid, ra, rb)[0] / tot[j], lb[j] * blocked(mid, rb, ra)[0] / tot[j])
    zz = np.linspace(0, 2 * np.pi, 400)
    lz = m1 / mt * a * AU_DAYS * 1440 * (1 - e * e) / (1 + e * np.cos(zz)) * (np.cos(zz) * up[2] + np.sin(zz) * uq[2])
    si = math.sqrt(1 - ci * ci)
    return dict(
        P_out_d=p, ecc_out=e, omega_binary_deg=math.degrees(w) % 360, T_peri_btjd=tp, i_out_deg=math.degrees(math.acos(ci)), node_deg=math.degrees(node) % 360,
        parallax_mas=plx, m1_msun=m1, m_pair_msun=mab, m_a_msun=ma, m_b_msun=mb, m_total_msun=mt, a_out_au=a, a_phot_mas=abs(plx * a * (m1 / mt - f1[1] / tot[1])),
        R_a_rsun=ra, R_b_rsun=rb, a_in_rsun=ain, i_in_deg=math.degrees(math.acos(abs(cin))), impact_over_Rsum=ain * abs(cin) / (ra + rb),
        mutual_inc_deg=math.degrees(math.acos(np.clip(cin * ci + math.sqrt((1 - cin**2) * (1 - ci**2)) * math.cos(dn), -1, 1))),
        ltt_K_min=m1 / mt * a * si * AU_DAYS * 1440, ltt_semi_range_min=(lz.max() - lz.min()) / 2,
        dyn_semi_range_min=np.ptp(pull - np.polyval(np.polyfit(D.t, pull, 1), D.t)) / 2,
        light_pair_G=pair(1), light_pair_T=pair(4), light_pair_Ks=pair(0), light_pair_W1=pair(3),
        depth_g=np.mean(depth(6)), depth_r=np.mean(depth(5)), depth_G=np.mean(depth(1)), depth_T_even=depth(4)[0], depth_T_odd=depth(4)[1], depth_W1=np.mean(depth(3)),
        K1_out_kms=KMS * mab / mt * a * si / (p / 365.25) / math.sqrt(1 - e * e), K_in_kms=KMS * ain * RSUN_AU / (PERIOD_IN / 365.25) / 2,
        P_in_d=PERIOD_IN, P_in_fit_offset_min=eph[1], chi2_times=chi_t, chi2_astrometry=chi_a, chi2_eclipses=chi_e, chi2_mags=chi_m,
        app_Ks=app[0], app_G=app[1], app_RP=app[2], app_W1=app[3],
        _eph=eph, _delays=delays, _ltt=ltt, _pull=pull, _profiles=profiles, _pos=pos, _sky=(north, east), _frame=(up, uq))  # fmt: skip


def ln_posterior(x):
    try:
        r = model(x)
    except (np.linalg.LinAlgError, ValueError):
        return -np.inf
    return -np.inf if r is None or not np.isfinite(r[0]) else r[0]


# ---------------------------------------------------------------- start values, taken from Gaia's published orbit
SCALE = np.array([2.5, 0.01, 0.01, 3, 0.008, 0.01, 0.018, 0.02, 0.03, 0.03, 0.03, 0.03, 0.005, 0.5, 0.2, 0.04, 0.04, 0.1])


def start():
    e, w = 0.5591, math.radians(297.17)
    return np.array([1317.2, math.sqrt(e) * math.cos(w), math.sqrt(e) * math.sin(w), 667.9, math.cos(math.radians(125.11)), math.radians(5.2),
                     5.446, 0.57, 0.58, 0.93, 0, 0, 0.06, 0.5, -3.0, 0, 0, 0])  # fmt: skip


def climb(a):
    seed, dn = a
    x0 = start() + SCALE * np.random.default_rng(seed).normal(size=18) * 0.7
    x0[13], x0[9] = dn, min(x0[9], 1.0)

    def f(u):
        v = ln_posterior(x0 + SCALE * u)
        return -v if np.isfinite(v) else 1e9

    u = np.zeros(18)
    for _ in range(3):
        u = minimize(f, u, method="Powell", options=dict(maxiter=12, xtol=1e-2, ftol=1e-5)).x
    return ln_posterior(x0 + SCALE * u), x0 + SCALE * u


# ---------------------------------------------------------------- convergence
def split_rhat(chain):
    """Each half of each walker counts as one chain (Gelman et al. 2013). chain: (steps, walkers, parameters)"""
    n = len(chain) // 2
    halves = np.concatenate([chain[:n], chain[-n:]], axis=1)
    return np.sqrt((n - 1) / n + halves.mean(axis=0).var(axis=0, ddof=1) / halves.var(axis=0, ddof=1).mean(axis=0))


def autocorrelation(chain):
    """Walker-averaged autocorrelation function of every parameter"""
    n, out = len(chain), []
    for d in range(chain.shape[2]):
        x = chain[:, :, d] - chain[:, :, d].mean(axis=0)
        acf = np.fft.irfft(np.abs(np.fft.rfft(x, n=2 * n, axis=0)) ** 2, n=2 * n, axis=0)[:n]
        out.append((acf / acf[0]).mean(axis=1))
    return np.array(out)


def autocorr_time(acf, c=5.0):
    """Sokal's window, as in emcee"""
    taus = 2.0 * np.cumsum(acf) - 1.0
    inside = np.arange(len(acf)) < c * taus
    return taus[len(acf) - 1 if inside.all() else np.argmin(inside)]


def diagnose(chain, discard):
    kept = chain[discard:]
    n, w, _ = kept.shape
    rhat, tau = split_rhat(kept), np.array([autocorr_time(a) for a in autocorrelation(kept)])
    return dict(n_steps=n, n_walkers=w, n_dim=len(NAMES), discard=discard, converged=bool((rhat < RHAT_MAX).all() and (n >= MIN_AUTOCORR_TIMES * tau).all()),
                limits=dict(max_rhat=RHAT_MAX, min_steps_per_tau=MIN_AUTOCORR_TIMES), max_rhat=float(rhat.max()), max_tau_int=float(tau.max()),
                params={k: dict(mean=float(kept[:, :, i].mean()), std=float(kept[:, :, i].std()), split_rhat=float(rhat[i]), tau_int=float(tau[i]), ess=float(n * w / tau[i]))
                        for i, k in enumerate(NAMES)})  # fmt: skip


# ---------------------------------------------------------------- results
def summarise(draws):
    """Median, 68% and 95% ranges of every derived value"""
    full = [model(x, True) for x in draws]
    out = {}
    for k in full[0]:
        if k[0] != "_":
            q = np.percentile([d[k] for d in full], [2.3, 15.9, 50, 84.1, 97.7])
            out[k] = dict(median=q[2], minus=q[2] - q[1], plus=q[3] - q[2], lo95=q[0], hi95=q[4])
    return out, full


def forecast(full, cycles, seed=0):
    """Offsets in minutes from T0 + cycle * P of tess_times.json, one row per draw.
    With a seed, each draw also gets its own ephemeris, scattered by the errors of the eclipse times. The published run left
    this scatter out (seed=None), so its own forecast table has error bars that are too small."""
    t = D.ref_t0 + cycles * D.ref_p
    a = np.column_stack([np.ones(len(cycles)), (cycles - 1000) / 1000])
    z = np.zeros((len(full), 2)) if seed is None else np.random.default_rng(seed).multivariate_normal([0, 0], D.eph_cov, len(full))
    return np.array([a @ (d["_eph"] + s) + sum(d["_delays"](t)) for d, s in zip(full, z)])


def main():
    p = argparse.ArgumentParser(description="Joint fit of TIC 24185359: eclipse times, Gaia DR4 epoch astrometry, eclipse profiles and magnitudes")
    p.add_argument("--steps", type=int, default=40000, help="sampler steps per walker (published run: 40000)")
    p.add_argument("--walkers", type=int, default=96, help="published run: 96")
    p.add_argument("--thin", type=int, default=10, help="store every n-th step (published run: 10)")
    p.add_argument("--workers", type=int, default=os.cpu_count() or 1, help="processes (published run: 8)")
    p.add_argument("--inputs", type=Path, default=Path(__file__).resolve().parent, help="folder with the four input tables")
    p.add_argument("--outputs", type=Path, default=Path("fit_output"), help="folder for chain.h5, diagnostics.json, posterior.json, forecast.csv")
    a = p.parse_args()
    import emcee

    use(a.inputs)
    a.outputs.mkdir(parents=True, exist_ok=True)
    chain_file = a.outputs / "chain.h5"
    done_before = chain_file.exists()
    backend, n, t0 = emcee.backends.HDFBackend(str(chain_file)), a.steps // a.thin, time.time()
    with multiprocessing.Pool(a.workers, initializer=use, initargs=(a.inputs,)) as pool:
        done = backend.iteration if done_before and backend.initialized else 0
        moves = [(emcee.moves.DEMove(), 0.7), (emcee.moves.DESnookerMove(), 0.1), (emcee.moves.StretchMove(), 0.2)]
        sampler = emcee.EnsembleSampler(a.walkers, 18, ln_posterior, pool=pool, backend=backend, moves=moves)
        if done == 0:
            tops = sorted(pool.map(climb, list(enumerate((-2.6, -1.8, -1.0, -0.3, 0.5, 1.2, 2.0, 2.8)))), key=lambda v: -v[0])
            print("start points", [(round(float(v), 1), round(float(x[13]), 2)) for v, x in tops], f"{time.time() - t0:.0f} s", flush=True)
            rng, good, x0 = np.random.default_rng(5), [x for v, x in tops if v > tops[0][0] - 12], []
            while len(x0) < a.walkers:
                x = good[len(x0) % len(good)] + SCALE * 0.2 * rng.normal(size=18)
                if np.isfinite(ln_posterior(x)):
                    x0.append(x)
            x0 = np.array(x0)
        else:
            x0 = backend.get_last_sample()
            print("resuming after", done * a.thin, "steps", flush=True)
        if done < n:
            for i, _ in enumerate(sampler.sample(x0, iterations=n - done, thin_by=a.thin)):
                if i % 200 == 0:
                    print("step", (done + i + 1) * a.thin, f"{time.time() - t0:.0f} s, accepted {sampler.acceptance_fraction.mean():.2f}", flush=True)
    chain, lp = backend.get_chain(), backend.get_log_prob()
    cut = len(chain) // 3
    r = diagnose(chain, cut)
    (a.outputs / "diagnostics.json").write_text(json.dumps(r, indent=2), encoding="utf-8")
    print("converged", r["converged"], "max R-hat", r["max_rhat"], "max tau (stored steps)", r["max_tau_int"])
    flat, lp = chain[cut:].reshape(-1, 18), lp[cut:].reshape(-1)
    post, full = summarise(flat[np.random.default_rng(0).integers(0, len(flat), 4000)])
    for k, v in post.items():
        print(f"{k:22s} {v['median']:.4f} -{v['minus']:.4f} +{v['plus']:.4f}")
    (a.outputs / "posterior.json").write_text(json.dumps(dict(posterior=post, best=flat[lp.argmax()].tolist(), best_ln_posterior=float(lp.max()), names=NAMES), indent=1), encoding="utf-8")
    cycles = np.arange(2000, 4200, 50)
    q = np.percentile(forecast(full, cycles), [15.9, 50, 84.1], axis=0)
    ref = D.ref_t0 + cycles * D.ref_p
    pd.DataFrame(dict(cycle=cycles, btjd_tdb=ref + q[1] / 1440, oc_min=q[1], minus=q[1] - q[0], plus=q[2] - q[1])).to_csv(a.outputs / "forecast.csv", index=False)


if __name__ == "__main__":
    main()
