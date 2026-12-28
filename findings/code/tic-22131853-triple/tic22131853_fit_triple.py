"""Joint 3-body fit of an eclipsing binary (stars A+B) and an outer third star; resumable, runs on its own.

Run as for the published results (about 1.8 hours on 8 cores; a second start continues from chain.h5):
  python3 tic22131853_fit_triple.py --steps 6000 --walkers 96 --thin 100 --years 5000 --workers 8
Needs Python 3.10+, numpy, scipy, pandas, numba, emcee 3.1.6, h5py 3.12.1 and rebound 4.4.7.
Input, from --inputs (default: the folder of this script): eclipses.csv, gaia_epoch_astrometry.csv and config.json, with a
prefix such as tic22131853_ or without one, also in a subfolder `inputs`. Results go to --outputs (default: ./fit_output), without a prefix.
The published run used the same code inside a private job runner; only its small helpers (folders, chain file, convergence
test) were copied in here. The input tables are given; the programs that made them from TESS images are not included.

Star A is eclipsed at the "primary" epochs, star B at the secondary ones. The inner orbit is circular.

Model
  times      linear ephemeris + light-travel delay + third-body (quadrupole) delay + orbital-plane precession, in closed
             form to first order in the perturbation; `nbody_check` compares it with a direct REBOUND integration
  astrometry Gaia DR4 along-scan positions, one per transit: position, proper motion, parallax and photocentre orbit
  depths     two limb-darkened spheres; the inclination changes with time as the third star's torque demands
  masses     2MASS Ks and the M dwarf mass-luminosity relation of Mann et al. (2019)
Ephemeris, position and proper motion are linear and integrated out analytically. The normal of the inner orbit has an
isotropic prior. The eclipses fit about equally well at a tilt near 0 and near 90 deg, prograde or retrograde, with
different third-star masses, and no sampler jumps between these islands. So the prior is cut into four branches, each has
its own chain, and their evidences give the weights.
Node twin: turning the whole system by 180 deg around the line of sight and replacing the third star's share of the light f
by 2 m3/m_total - f leaves times and astrometry exactly the same. Only the side with f < m3/m_total is sampled (the light's
centre moves with the binary), so the node is known modulo 180 deg; `light_fraction_3_g_of_node_twin` is what the twin needs.

Axes: x north, y east, z away from us. (A mirror image of a right-handed frame; gravity does not care.)
"""

from __future__ import annotations

import argparse
import json
import math
import multiprocessing
import os
import re
import time
from functools import partial
from pathlib import Path

for _name in ("OMP", "OPENBLAS", "MKL", "NUMEXPR", "NUMBA"):  # before numpy: every worker process uses one thread
    os.environ[f"{_name}_NUM_THREADS"] = "1"

import numpy as np
import pandas as pd
from numba import njit
from scipy.cluster.vq import kmeans2
from scipy.optimize import minimize
from scipy.special import logsumexp

GM_SUN = 2.9591220828559e-4  # AU^3 / day^2
AU_DAYS = 0.0057755183  # light-travel time of 1 AU
RSUN_AU = 215.032
DEG = math.pi / 180.0
GAIA_EPOCH = 936.875  # J2017.5 in BTJD
LD_U1, LD_U2 = 0.20, 0.42  # M dwarf in the TESS band
THIRD_LIGHT_TESS_PER_G = 1.2  # a redder third star is brighter in TESS than in G, relative to the binary
SECTOR_DEPTH_ERROR, PIPELINE_DEPTH_ERROR = 0.02, 0.05  # relative, common to a sector and to all of our own FFI photometry
RADIUS_SCATTER = 0.06  # around the mass-radius relation; also covers inflated radii of active stars
KS_MODEL_ERROR = 0.07  # mag, scatter of the mass-luminosity relation

NAMES = (
    "ln_p_out", "secosw", "sesinw", "t_peri", "cos_i_out", "node_out", "ln_m_ab", "ln_q_ab", "ln_m3", "g_fraction_3",
    "parallax", "ln_jit_gaia", "ln_jit_time", "cos_i_in", "dnode", "ln_r_a", "ln_r_b", "ln_sb_ratio", "ln_jit_depth",
)  # fmt: skip
NDIM = len(NAMES)
IDX = {n: i for i, n in enumerate(NAMES)}
BRANCHES = ("prograde_low", "prograde_high", "retrograde_low", "retrograde_high")  # high: node more than 45 deg from in-line
MIN_WEIGHT = 1e-3  # a branch with less than this share of the posterior need not converge

# M_Ks of a star against ln(mass), inverted from Mann et al. (2019), equation 2
_mk = np.linspace(4.0, 11.0, 701)
_lnm = math.log(10) * np.polyval([-2.13e-4, 1.42e-4, 7.87e-3, -8.43e-4, -0.208, -0.642], _mk - 7.5)
LNM_GRID, MK_GRID = _lnm[::-1].copy(), _mk[::-1].copy()
GL_X, GL_W = np.polynomial.legendre.leggauss(32)


# --- Files and convergence --------------------------------------------------------------------------------------

RHAT_MAX, MIN_AUTOCORR_TIMES = 1.05, 50


def input_file(folder: Path, name: str) -> Path:
    """`name` in the folder or in its subfolder `inputs`, or else the one file called tic<number>_`name`."""
    for path in (folder / name, folder / "inputs" / name):
        if path.exists():
            return path
    found = [p for p in folder.iterdir() if re.fullmatch(r"tic\d+_" + re.escape(name), p.name)]
    if len(found) != 1:
        raise FileNotFoundError(f"{len(found)} files called {name} or tic<number>_{name} in {folder}")
    return found[0]


def split_rhat(chain: np.ndarray) -> np.ndarray:
    """Split R-hat per parameter, with each half of each walker as one chain (Gelman et al. 2013)."""
    n = len(chain) // 2
    halves = np.concatenate([chain[:n], chain[-n:]], axis=1)
    within = halves.var(axis=0, ddof=1).mean(axis=0)
    between = halves.mean(axis=0).var(axis=0, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.sqrt((n - 1) / n + between / within)


def autocorr_time(chain: np.ndarray, c: float = 5.0) -> np.ndarray:
    """Integrated autocorrelation time per parameter in steps: walker-averaged, Sokal's window, as in emcee."""
    n, _, n_dim = chain.shape
    tau = np.empty(n_dim)
    for d in range(n_dim):
        x = chain[:, :, d] - chain[:, :, d].mean(axis=0)
        power = np.abs(np.fft.rfft(x, n=2 * n, axis=0)) ** 2
        acf = np.fft.irfft(power, n=2 * n, axis=0)[:n]
        with np.errstate(divide="ignore", invalid="ignore"):
            taus = 2.0 * np.cumsum((acf / acf[0]).mean(axis=1)) - 1.0
        inside = np.arange(n) < c * taus
        tau[d] = taus[n - 1 if inside.all() else np.argmin(inside)]
    return tau


def compute_chain_diagnostics(chain: np.ndarray, names, discard: int = 0) -> dict:
    """R-hat, autocorrelation time and effective sample size of an (n_steps, n_walkers, n_dim) chain."""
    kept = np.asarray(chain, float)[discard:]
    n_steps, n_walkers, n_dim = kept.shape
    if n_steps < 4:
        raise ValueError(f"Only {n_steps} steps are left after discarding {discard}; at least 4 are needed")
    rhat, tau = split_rhat(kept), autocorr_time(kept)

    def num(v):
        return float(v) if math.isfinite(v) else None  # NaN is not valid JSON

    return {
        "n_steps": n_steps, "n_walkers": n_walkers, "n_dim": n_dim, "discard": discard,
        "converged": bool(np.all(rhat < RHAT_MAX) and np.all(n_steps >= MIN_AUTOCORR_TIMES * tau)),  # False with NaN
        "limits": {"max_rhat": RHAT_MAX, "min_steps_per_tau": MIN_AUTOCORR_TIMES}, "max_rhat": num(rhat.max()), "max_tau_int": num(tau.max()),
        "params": {
            n: {"mean": num(kept[:, :, i].mean()), "std": num(kept[:, :, i].std()), "split_rhat": num(rhat[i]), "tau_int": num(tau[i]),
                "ess": num(n_steps * n_walkers / tau[i]) if tau[i] > 0 else None}
            for i, n in enumerate(names)
        },
    }  # fmt: skip


# --- Model ----------------------------------------------------------------------------------------------------


@njit
def true_anomaly(t, period, ecc, t_peri):
    """True anomaly that keeps counting over many orbits."""
    out = np.empty(len(t))
    for k in range(len(t)):
        turns = (t[k] - t_peri) / period
        whole = math.floor(turns + 0.5)
        m = 2 * math.pi * (turns - whole)
        e = m + 0.85 * ecc * (1.0 if m >= 0 else -1.0)
        for _ in range(50):
            step = (e - ecc * math.sin(e) - m) / (1 - ecc * math.cos(e))
            e -= step
            if abs(step) < 1e-12:
                break
        out[k] = 2 * math.atan2(math.sqrt(1 + ecc) * math.sin(e / 2), math.sqrt(1 - ecc) * math.cos(e / 2)) + 2 * math.pi * whole
    return out


@njit
def frame(node, cos_i, omega):
    """Unit vectors to periastron, 90 deg ahead of it, and along the orbit's normal."""
    sin_i = math.sqrt(1 - cos_i * cos_i)
    cn, sn, cw, sw = math.cos(node), math.sin(node), math.cos(omega), math.sin(omega)
    p = np.array([cn * cw - sn * sw * cos_i, sn * cw + cn * sw * cos_i, sw * sin_i])
    q = np.array([-cn * sw - sn * cw * cos_i, -sn * sw + cn * cw * cos_i, cw * sin_i])
    return p, q, np.array([sn * sin_i, -cn * sin_i, cos_i])


@njit
def unpack(x):
    """(P_out, e, omega of the binary's own outer orbit, M_AB, m_A, m_B, m_3)"""
    ecc = x[1] ** 2 + x[2] ** 2
    m_ab, q = math.exp(x[6]), math.exp(x[7])  # q = m_A / m_B
    return math.exp(x[0]), ecc, math.atan2(x[2], x[1]), m_ab, m_ab * q / (1 + q), m_ab / (1 + q), math.exp(x[8])


@njit
def torque_integrals(nu, ecc):
    """Integrals of (1 + e cos nu) times 1, cos^2, sin^2 and sin cos, i.e. of 1/r^3 over time."""
    s, c = math.sin(nu), math.cos(nu)
    return (
        nu + ecc * s,
        nu / 2 + s * c / 2 + ecc * (s - s**3 / 3),
        nu / 2 - s * c / 2 + ecc * s**3 / 3,
        s * s / 2 - ecc * c**3 / 3,
    )


@njit
def delays(t, x, p_in, t_ref):
    """Eclipse delay by light travel and by the third star's pull (days), and cos(i) of the inner orbit, at times t."""
    p_out, ecc, omega, m_ab, _, _, m3 = unpack(x)
    m_tot = m_ab + m3
    a_out = (GM_SUN * m_tot * (p_out / (2 * math.pi)) ** 2) ** (1 / 3)
    p, q, _ = frame(x[5], x[4], omega)
    cos_i1 = x[13]
    sin_i1, node1 = math.sqrt(1 - cos_i1**2), x[5] + x[14]
    n = np.array([math.sin(node1) * sin_i1, -math.cos(node1) * sin_i1, cos_i1])
    n_p, n_q = np.dot(n, p), np.dot(n, q)
    n1, n2 = 2 * math.pi / p_in, 2 * math.pi / p_out
    k = m3 / m_tot * n2 / n1 * (1 - ecc * ecc) ** -1.5
    p_x_n, q_x_n = np.cross(p, n), np.cross(q, n)
    ltt_amp = m3 / m_tot * a_out * AU_DAYS * (1 - ecc * ecc)
    nu = true_anomaly(t, p_out, ecc, x[3])
    r0 = torque_integrals(true_anomaly(np.array([t_ref]), p_out, ecc, x[3])[0], ecc)
    ltt, dyn, cos_i = np.empty(len(t)), np.empty(len(t)), np.empty(len(t))
    for j in range(len(t)):
        s, c = math.sin(nu[j]), math.cos(nu[j])
        ltt[j] = ltt_amp / (1 + ecc * c) * (c * p[2] + s * q[2])
        r = torque_integrals(nu[j], ecc)
        i0, cc, ss, sc = r[0] - r0[0], r[1] - r0[1], r[2] - r0[2], r[3] - r0[3]
        v_p, v_q = 1.5 * k * (n_p * cc + n_q * sc), 1.5 * k * (n_p * sc + n_q * ss)
        dn_x, dn_y = v_p * p_x_n[0] + v_q * q_x_n[0], v_p * p_x_n[1] + v_q * q_x_n[1]
        dnode = (dn_x * math.cos(node1) + dn_y * math.sin(node1)) / sin_i1
        dyn[j] = (k * (i0 - 3 * (n_p**2 * cc + n_q**2 * ss + 2 * n_p * n_q * sc)) + cos_i1 * dnode) / n1
        cos_i[j] = cos_i1 + v_p * p_x_n[2] + v_q * q_x_n[2]
    return ltt, dyn, cos_i


@njit
def blocked_fraction(d, r_star, r_front):
    """Fraction of a limb-darkened star's light that a sphere in front of it hides at centre distance d."""
    if d >= r_star + r_front:
        return 0.0
    d = max(d, 1e-9)
    low = max(0.0, d - r_front)
    total = 0.0
    for x, w in zip(GL_X, GL_W):
        r = low + (r_star - low) * (x + 1) / 2
        arc = math.acos(min(1.0, max(-1.0, (r * r + d * d - r_front * r_front) / (2 * r * d))))
        mu = math.sqrt(max(0.0, 1 - (r / r_star) ** 2))
        total += w * 2 * r * arc * (1 - LD_U1 * (1 - mu) - LD_U2 * (1 - mu) ** 2)
    return total * (r_star - low) / 2 / (math.pi * r_star**2 * (1 - LD_U1 / 3 - LD_U2 / 6))


@njit
def depth_model(cos_i, secondary, x, p_in):
    _, _, _, m_ab, _, _, _ = unpack(x)
    a_in = (GM_SUN * m_ab * (p_in / (2 * math.pi)) ** 2) ** (1 / 3) * RSUN_AU
    r_a, r_b = math.exp(x[15]), math.exp(x[16])
    light_a, light_b = r_a**2, math.exp(x[17]) * r_b**2
    keep = 1 - min(0.9, THIRD_LIGHT_TESS_PER_G * x[9])
    out = np.empty(len(cos_i))
    for j in range(len(cos_i)):
        d = a_in * abs(cos_i[j])
        if secondary[j]:
            out[j] = keep * light_b / (light_a + light_b) * blocked_fraction(d, r_b, r_a)
        else:
            out[j] = keep * light_a / (light_a + light_b) * blocked_fraction(d, r_a, r_b)
    return out


@njit
def photocentre(t, x):
    """North and east offset (mas) of the light's centre from the barycentre."""
    p_out, ecc, omega, m_ab, _, _, m3 = unpack(x)
    a_out = (GM_SUN * (m_ab + m3) * (p_out / (2 * math.pi)) ** 2) ** (1 / 3)
    size = x[10] * a_out * (m3 / (m_ab + m3) - x[9]) * (1 - ecc * ecc)
    p, q, _ = frame(x[5], x[4], omega)
    nu = true_anomaly(t, p_out, ecc, x[3])
    r = size / (1 + ecc * np.cos(nu))
    return r * (np.cos(nu) * p[0] + np.sin(nu) * q[0]), r * (np.cos(nu) * p[1] + np.sin(nu) * q[1])


@njit
def marginal(y, design, var):
    """Log likelihood of y with flat priors on the linear parameters; also chi2, best values and their covariance."""
    w = 1 / var
    a = design.T @ (design * w.reshape(-1, 1))
    cov = np.linalg.inv(a)
    best = cov @ (design.T @ (y * w))
    chi2 = np.sum(w * (y - design @ best) ** 2)
    return -0.5 * (chi2 + np.sum(np.log(var)) + math.log(np.linalg.det(a))), chi2, best, cov


@njit
def ln_prior(x, retrograde, high, ks_mag, ks_err):
    p_out, ecc, _, m_ab, m_a, m_b, m3 = unpack(x)
    dn = x[14]  # node_in - node_out; its range is centred on the branch, so that no chain sits at a wrap
    centre = math.pi if retrograde else 0.0
    if not (
        100 < p_out < 10000 and ecc < 0.95 and abs(x[4]) < 0.9999 and abs(x[13]) < 0.9999 and abs(dn - centre) < math.pi
        and 0.2 < m_ab < 2.0 and abs(x[7]) < 1.2 and 0.01 < m3 < m_ab and 0 <= x[9] < 0.5 and 1 < x[10] < 100
        and math.log(0.005) < x[11] < math.log(2.0) and math.log(1e-5) < x[12] < math.log(5e-3)
        and x[9] < m3 / (m_ab + m3)  # one side of the node twin
        and abs(x[17]) < 1.5 and math.log(0.002) < x[18] < math.log(0.1)
    ):  # fmt: skip
        return -np.inf
    cos_mutual = x[13] * x[4] + math.sqrt((1 - x[13] ** 2) * (1 - x[4] ** 2)) * math.cos(dn)
    if (cos_mutual < 0) != retrograde or (abs(dn - centre) > math.pi / 4) != high:
        return -np.inf
    # ln(m_A/m_B): the star with the higher surface brightness is the heavier one, roughly
    lp = -0.5 * ((x[7] + x[17] / 0.7) / 0.35) ** 2
    for x_r, m in ((x[15], m_a), (x[16], m_b)):  # Schweitzer et al. (2019)
        lp -= 0.5 * ((x_r - math.log((m + 0.024) / 1.055)) / RADIUS_SCATTER) ** 2
    light = 0.0
    for m in (m_a, m_b, m3):
        if math.log(m) > LNM_GRID[-1]:
            return -np.inf
        if math.log(m) > LNM_GRID[0]:  # lighter than any star: no light
            light += 10 ** (-0.4 * np.interp(math.log(m), LNM_GRID, MK_GRID))
    ks = -2.5 * math.log10(light) + 5 * math.log10(100 / x[10])
    return lp - 0.5 * (ks - ks_mag) ** 2 / (ks_err**2 + KS_MODEL_ERROR**2)


@njit
def ln_likelihood_parts(x, p_in, t_ref, t_ecl, e_ecl, d_ecl, t_ast, y_ast, e_ast, pf, sin_psi, cos_psi, d_ast, t_dep, sec_dep, dep, c_dep):
    ltt, dyn, _ = delays(t_ecl, x, p_in, t_ref)
    l_time, chi_time, _, _ = marginal(t_ecl - t_ref - ltt - dyn, d_ecl, e_ecl**2 + math.exp(2 * x[12]))
    north, east = photocentre(t_ast, x)
    y = y_ast - x[10] * pf - north * cos_psi - east * sin_psi
    l_ast, chi_ast, _, _ = marginal(y, d_ast, e_ast**2 + math.exp(2 * x[11]))
    _, _, cos_i = delays(t_dep, x, p_in, t_ref)
    if np.max(np.abs(cos_i)) >= 1:
        return -np.inf, 0.0, 0.0, 0.0, 0.0, 0.0
    r = dep - depth_model(cos_i, sec_dep, x, p_in)
    low = np.linalg.cholesky(c_dep + np.diag((dep * math.exp(x[18])) ** 2))
    z = np.linalg.solve(low, r)
    chi_dep = np.sum(z * z)
    l_dep = -0.5 * chi_dep - np.sum(np.log(np.diag(low)))
    return l_time, l_ast, l_dep, chi_time, chi_ast, chi_dep


# --- Data -----------------------------------------------------------------------------------------------------


class Data:
    def __init__(self, inputs: Path) -> None:
        self.cfg = json.loads(input_file(inputs, "config.json").read_text(encoding="utf-8"))
        self.p_in, self.t_ref = self.cfg["inner_period_d"], self.cfg["t_ref_btjd"]
        ecl = pd.read_csv(input_file(inputs, "eclipses.csv"))
        self.ecl = ecl
        self.t_ecl, self.e_ecl = ecl.t_mid_btjd.to_numpy(float), ecl.t_err_d.to_numpy(float)
        self.secondary = ecl.secondary.to_numpy(bool)
        # The cycle count is centred, so that the ephemeris is well conditioned
        self.cycle0 = round(ecl.cycle.mean())
        self.d_ecl = self.ephemeris_design(ecl.cycle.to_numpy(float), self.secondary)

        ast = pd.read_csv(input_file(inputs, "gaia_epoch_astrometry.csv"))
        ast["w"] = ast.centroid_al_err_mas**-2
        g = ast.groupby("transit_id")
        # One position per transit: the CCD errors within a transit are correlated
        mean = {c: (g.apply(lambda d, c=c: np.average(d[c], weights=d.w), include_groups=False)).to_numpy() for c in
                ("btjd_tdb", "centroid_al_mas", "scan_pos_angle_deg", "parallax_factor_al")}  # fmt: skip
        self.t_ast, self.y_ast, self.pf = mean["btjd_tdb"], mean["centroid_al_mas"], mean["parallax_factor_al"]
        self.e_ast = g.w.sum().to_numpy() ** -0.5
        self.sin_psi, self.cos_psi = np.sin(mean["scan_pos_angle_deg"] * DEG), np.cos(mean["scan_pos_angle_deg"] * DEG)
        yr = (self.t_ast - GAIA_EPOCH) / 365.25
        self.d_ast = np.column_stack([self.sin_psi, self.cos_psi, yr * self.sin_psi, yr * self.cos_psi])

        rows = []
        for (sector, sec, phot), d in ecl.groupby(["sector", "secondary", "photometry"]):
            w = d.depth_err**-2
            rows.append((sector, sec, phot, d.t_mid_btjd.mean(), np.average(d.depth, weights=w), w.sum() ** -0.5))
        self.depths = pd.DataFrame(rows, columns=["sector", "secondary", "photometry", "btjd", "depth", "depth_err"])
        self.t_dep, self.dep = self.depths.btjd.to_numpy(), self.depths.depth.to_numpy()
        self.sec_dep = self.depths.secondary.to_numpy(bool)
        same = self.depths.sector.to_numpy()[:, None] == self.depths.sector.to_numpy()[None]
        ffi = (self.depths.photometry == "ffi_aperture").to_numpy(float)
        rel = SECTOR_DEPTH_ERROR**2 * same + PIPELINE_DEPTH_ERROR**2 * np.outer(ffi, ffi)
        self.c_dep = np.diag(self.depths.depth_err.to_numpy() ** 2) + rel * np.outer(self.dep, self.dep)
        self.args = (
            self.p_in, self.t_ref, self.t_ecl, self.e_ecl, self.d_ecl, self.t_ast, self.y_ast, self.e_ast, self.pf,
            self.sin_psi, self.cos_psi, self.d_ast, self.t_dep, self.sec_dep, self.dep, self.c_dep,
        )  # fmt: skip

    def ephemeris_design(self, cycle: np.ndarray, secondary: np.ndarray) -> np.ndarray:
        """Columns: time of primary eclipse `cycle0`, period, and what the secondary is late against half a period."""
        sec = np.asarray(secondary, float)
        return np.column_stack([np.ones(len(sec)), cycle - self.cycle0 + 0.5 * sec, sec])


DATA: Data | None = None


def init_worker(inputs: str) -> None:
    global DATA
    if DATA is None:
        DATA = Data(Path(inputs))
    ln_posterior(start_point(DATA, 0), 0)  # compiles the model


def ln_posterior(x: np.ndarray, branch: int) -> float:
    """`branch` is an index of BRANCHES."""
    x = np.asarray(x, float)
    lp = ln_prior(x, branch >= 2, branch % 2 == 1, DATA.cfg["ks_mag"], DATA.cfg["ks_mag_error"])
    if not math.isfinite(lp):
        return -math.inf
    parts = ln_likelihood_parts(x, *DATA.args)
    total = lp + parts[0] + parts[1] + parts[2]
    return total if math.isfinite(total) else -math.inf


class PoolMap:
    """`pool.map` with one chunk per worker: a single evaluation is much shorter than sending it."""

    def __init__(self, pool, n: int) -> None:
        self.pool, self.n = pool, n

    def map(self, func, items):
        items = list(items)
        return self.pool.map(func, items, chunksize=max(1, math.ceil(len(items) / self.n)))


# --- Start and sampling ---------------------------------------------------------------------------------------


def start_point(data: Data, branch: int, flip_node: bool = False, side: int = 1, dnode_deg: float = 5.0) -> np.ndarray:
    """Gaia's orbit with guesses for the rest. Astrometry leaves a 180 deg choice of node, which the timing decides."""
    o = data.cfg["outer"]
    omega, node = o["omega_deg"] * DEG, o["node_deg"] * DEG
    if flip_node:
        omega, node = omega + math.pi, node + math.pi
    x = np.zeros(NDIM)
    x[0] = math.log(o["period_d"])
    x[1], x[2] = math.sqrt(o["ecc"]) * math.cos(omega), math.sqrt(o["ecc"]) * math.sin(omega)
    x[3], x[4], x[5] = o["t_peri_btjd"], math.cos(o["inc_deg"] * DEG), (node + math.pi) % (2 * math.pi) - math.pi
    x[6], x[8], x[9], x[10] = math.log(0.85), math.log(0.22), 0.08, o["parallax_mas"]
    x[11], x[12], x[18] = math.log(0.1), math.log(1e-4), math.log(0.015)
    x[13], x[14] = side * 0.12, dnode_deg * DEG + (math.pi if branch >= 2 else 0.0)
    d1, d2 = (data.dep[data.sec_dep == s].mean() for s in (False, True))
    x[17] = math.log(d2 / d1)
    x[7] = -x[17] / 0.7
    q = math.exp(x[7])
    x[15], x[16] = math.log((0.85 * q / (1 + q) + 0.024) / 1.055), math.log((0.85 / (1 + q) + 0.024) / 1.055)
    return x


def scales(data: Data) -> np.ndarray:
    o = data.cfg["outer"]
    return np.array([
        o["period_error_d"] / o["period_d"], o["ecc_error"] / 2, o["ecc_error"] / 2, o["t_peri_error_d"], o["inc_error_deg"] * DEG,
        o["node_error_deg"] * DEG, 0.03, 0.15, 0.04, 0.015, o["parallax_error_mas"], 0.1, 0.2, 0.01, 0.1, 0.04, 0.04, 0.04, 0.3,
    ])  # fmt: skip


def climb(job: tuple[int, bool, int, float, int]) -> tuple[float, np.ndarray]:
    """Local maximum near one starting guess."""
    branch, flip_node, side, dnode, max_iter = job
    x0, s = start_point(DATA, branch, flip_node, side, dnode), scales(DATA)

    def cost(u: np.ndarray) -> float:
        v = -ln_posterior(x0 + s * u, branch)
        return v if math.isfinite(v) else 1e12

    best = np.zeros(NDIM)
    for _ in range(3):  # a fresh simplex gets out of the corner in which the last one collapsed
        best = minimize(cost, best, method="Nelder-Mead", options={"maxfev": max_iter, "adaptive": True, "xatol": 1e-3, "fatol": 1e-3}).x
    return -cost(best), x0 + s * best


def starting_walkers(data: Data, pool, branch: int, n_walkers: int, max_iter: int, rng: np.random.Generator) -> tuple[np.ndarray, float]:
    """Walkers around the best local maxima, and how much worse (in ln posterior) the other choice of node is."""
    tilts = (-70.0, -55.0, 55.0, 70.0) if branch % 2 else (-30.0, -6.0, 6.0, 30.0)
    jobs = [(branch, f, s, d, max_iter) for f in (False, True) for s in (-1, 1) for d in tilts]
    found = sorted(zip(pool.map(climb, jobs, chunksize=1), jobs, strict=True), key=lambda r: -r[0][0])
    top, flip = found[0][0][0], found[0][1][1]
    gap = top - max(r[0][0] for r in found if r[1][1] != flip)
    good = [r[0] for r in found if r[0][0] > top - 10 and r[1][1] == flip]
    print(f"  best ln(posterior) {top:.1f}; {len(good)} starts within 10 of it; the opposite node is worse by {gap:.1f}", flush=True)
    walkers, s = [], scales(data)
    while len(walkers) < n_walkers:
        centre = good[len(walkers) % len(good)][1]
        for shrink in 0.3 * 0.7 ** np.arange(30):
            x = centre + shrink * s * rng.normal(size=NDIM)
            if math.isfinite(ln_posterior(x, branch)):
                break
        else:
            raise RuntimeError("No valid start near the best point")
        walkers.append(x)
    return np.array(walkers), gap


def _flip(x: np.ndarray, inclination: bool) -> tuple[np.ndarray, np.ndarray]:
    y = np.array(x)
    centre = np.where(np.abs(y[:, 14]) > math.pi / 2, math.pi, 0.0)
    y[:, 14] = 2 * centre - y[:, 14]
    if inclination:
        y[:, 13] *= -1
    return y, np.zeros(len(y))


def _mirror(x: np.ndarray, _rng) -> tuple[np.ndarray, np.ndarray]:
    """Tilt the inner orbit to the other side of the line of sight: nearly the same eclipses. Its own inverse."""
    return _flip(x, True)


def _reverse(x: np.ndarray, _rng) -> tuple[np.ndarray, np.ndarray]:
    """Let the inner orbit precess the other way. Its own inverse."""
    return _flip(x, False)


def moves():
    from emcee import moves as m

    return [
        (m.DEMove(), 0.60), (m.DESnookerMove(), 0.10), (m.StretchMove(), 0.14),
        (m.MHMove(_mirror), 0.08), (m.MHMove(_reverse), 0.08),
    ]  # fmt: skip


def discard_of(n: int) -> int:
    return n // 3


def sample_branch(data: Data, pool, workers: int, branch: str, args, outputs: Path) -> tuple[np.ndarray, np.ndarray, dict]:
    """Run or continue one branch until it has converged or has `args.steps` stored steps."""
    import emcee

    index = BRANCHES.index(branch)
    backend = emcee.backends.HDFBackend(str(outputs / "chain.h5"), name=branch)
    done = int(backend.iteration) if backend.initialized else 0
    print(f"[{branch}] {done} of at most {args.steps} stored steps (each {args.thin} steps) in chain.h5", flush=True)
    if done:
        state, n_walkers = backend.get_last_sample(), backend.shape[0]  # with the state of the random numbers
    else:
        n_walkers = args.walkers
        rng = np.random.default_rng([args.seed, index])
        state, gap = starting_walkers(data, pool, index, n_walkers, args.start_iter, rng)
        starts = outputs / "opposite_node.json"
        write_json(starts, {**(json.loads(starts.read_text()) if starts.exists() else {}), branch: round(gap, 1)})
        backend.reset(n_walkers, NDIM)
        np.random.seed(args.seed + index)  # emcee starts from numpy's global state
    sampler = emcee.EnsembleSampler(n_walkers, NDIM, partial(ln_posterior, branch=index), pool=PoolMap(pool, workers), backend=backend, moves=moves())

    def diagnose() -> dict:
        return compute_chain_diagnostics(backend.get_chain(), NAMES, discard=discard_of(int(backend.iteration)))

    result, t0, first = None, time.time(), done
    while True:
        if done and (done % args.check == 0 or done >= args.steps):
            result = diagnose()
            speed = (time.time() - t0) / max(1, done - first)
            print(
                f"[{branch}] step {done}/{args.steps}: max R-hat {result['max_rhat'] or math.nan:.3f}, "
                f"{result['n_steps'] / (result['max_tau_int'] or math.nan):.0f} autocorrelation times, "
                f"best ln(posterior) {backend.get_log_prob().max():.1f}, {speed:.2f} s per stored step", flush=True,
            )  # fmt: skip
        if done >= args.steps or (result and result["converged"] and done >= args.min_steps):
            break
        block = min(args.check - done % args.check, args.steps - done)
        for new_state in sampler.sample(state, iterations=block, thin_by=args.thin, skip_initial_state_check=done > 0):
            done += 1
        state = new_state
    cut = discard_of(done)
    result["acceptance_fraction"] = float(np.mean(backend.accepted) / (done * args.thin))
    return backend.get_chain(discard=cut, flat=True), backend.get_log_prob(discard=cut, flat=True), result


def ln_evidence(chain: np.ndarray, log_prob: np.ndarray, pool, workers: int, branch: str, n_eff: float, rng) -> tuple[float, float]:
    """ln(Z) by bridge sampling (Meng & Wong 1996) against Gaussian mixtures, and the scatter between the two chain halves."""
    n, results = len(chain), []
    for fit_part, use_part in ((slice(None, n // 2), slice(n // 2, None)), (slice(n // 2, None), slice(None, n // 2))):
        fit, use = chain[fit_part], np.arange(n)[use_part]
        fit = fit[rng.choice(len(fit), min(len(fit), 20000), replace=False)]
        use = use[rng.choice(len(use), min(len(use), 5000), replace=False)]
        mean, std = fit.mean(0), fit.std(0)
        z = (fit - mean) / std
        _, label = kmeans2(z[:, [IDX["cos_i_in"], IDX["dnode"]]], 6, seed=int(rng.integers(1 << 31)), minit="++")
        comps = []
        for k in np.unique(label):
            part = z[label == k]
            if len(part) > 5 * NDIM:
                cov = np.cov(part.T) * 1.1 + 1e-6 * np.eye(NDIM)
                comps.append((len(part), part.mean(0), np.linalg.cholesky(cov)))
        if not comps:
            comps = [(len(z), z.mean(0), np.linalg.cholesky(np.cov(z.T) + 1e-3 * np.eye(NDIM)))]
        weight = np.array([c[0] for c in comps], float) / sum(c[0] for c in comps)

        def ln_g(x: np.ndarray, comps=comps, weight=weight, mean=mean, std=std) -> np.ndarray:
            u, terms = (x - mean) / std, []
            for w, (_, m, low) in zip(weight, comps, strict=True):
                r = np.linalg.solve(low, (u - m).T)
                terms.append(math.log(w) - 0.5 * np.sum(r * r, axis=0) - np.sum(np.log(np.diag(low))) - 0.5 * NDIM * math.log(2 * math.pi))
            return logsumexp(terms, axis=0) - np.sum(np.log(std))

        pick = rng.choice(len(comps), size=len(use), p=weight)
        new = np.array([mean + std * (comps[k][1] + comps[k][2] @ rng.normal(size=NDIM)) for k in pick])
        lp_new = np.array(PoolMap(pool, workers).map(partial(ln_posterior, branch=BRANCHES.index(branch)), new))
        l1, l2 = log_prob[use] - ln_g(chain[use]), lp_new - ln_g(new)
        n1 = max(1.0, min(len(use), n_eff / 2))
        s1, s2 = n1 / (n1 + len(new)), len(new) / (n1 + len(new))
        ln_z = float(np.median(l1))
        for _ in range(500):
            top = logsumexp(l2 - np.logaddexp(math.log(s1) + l2, math.log(s2) + ln_z)) - math.log(len(l2))
            bottom = logsumexp(-np.logaddexp(math.log(s1) + l1, math.log(s2) + ln_z)) - math.log(len(l1))
            ln_z, old = float(top - bottom), ln_z
            if abs(ln_z - old) < 1e-8:
                break
        results.append(ln_z)
    return float(np.mean(results)), float(abs(results[0] - results[1]) / 2)


# --- Derived quantities ---------------------------------------------------------------------------------------


def derive(x: np.ndarray, data: Data) -> dict[str, float]:
    p_out, ecc, omega, m_ab, m_a, m_b, m3 = unpack(x)
    m_tot = m_ab + m3
    a_in = (GM_SUN * m_ab * (data.p_in / (2 * math.pi)) ** 2) ** (1 / 3)
    a_out = (GM_SUN * m_tot * (p_out / (2 * math.pi)) ** 2) ** (1 / 3)
    cos_mutual = x[13] * x[4] + math.sqrt((1 - x[13] ** 2) * (1 - x[4] ** 2)) * math.cos(x[14])
    sin_i2 = math.sqrt(1 - x[4] ** 2)
    ends = np.array([data.t_ecl.min(), data.t_ecl.max()])
    # A whole outer orbit gives the lasting rate; the rate between the first and last eclipse also has the orbital wiggle
    _, _, c = delays(np.array([data.t_ref, data.t_ref + p_out, *ends]), x, data.p_in, data.t_ref)
    inc = np.degrees(np.arccos(np.clip(c, -1, 1)))
    ltt, dyn, _ = delays(np.linspace(data.t_ref, data.t_ref + p_out, 400), x, data.p_in, data.t_ref)
    dyn = dyn - np.linspace(dyn[0], dyn[-1], len(dyn))
    vel = 2 * math.pi * a_in / data.p_in * 1731.4568 * math.sqrt(1 - x[13] ** 2)
    abs_g = data.cfg["g_mag"] - 5 * math.log10(100 / x[10])
    return {
        "period_out_d": p_out, "ecc_out": ecc, "omega_binary_deg": omega / DEG % 360, "t_peri_btjd": x[3],
        "inc_out_deg": math.degrees(math.acos(x[4])), "node_out_deg": x[5] / DEG % 360, "parallax_mas": x[10],
        "m_a_msun": m_a, "m_b_msun": m_b, "m_ab_msun": m_ab, "m3_msun": m3, "mass_function_msun": (m3 * sin_i2) ** 3 / m_tot**2,
        "a_in_au": a_in, "a_out_au": a_out, "r_a_rsun": math.exp(x[15]), "r_b_rsun": math.exp(x[16]),
        "surface_brightness_ratio_b_a": math.exp(x[17]), "light_fraction_3_g": x[9],
        "light_fraction_3_g_of_node_twin": 2 * m3 / m_tot - x[9],
        "abs_g_mag_3": abs_g - 2.5 * math.log10(max(x[9], 1e-6)), "a_photocentre_mas": x[10] * a_out * (m3 / m_tot - x[9]),
        "inc_in_deg": math.degrees(math.acos(x[13])), "dnode_deg": (x[14] / DEG + 180) % 360 - 180,
        "mutual_inclination_deg": math.degrees(math.acos(np.clip(cos_mutual, -1, 1))),
        "inc_in_rate_deg_per_yr": (inc[1] - inc[0]) / p_out * 365.25,
        "inc_in_change_over_data_deg": inc[3] - inc[2],
        "impact_rate_per_yr": (abs(c[1]) - abs(c[0])) * a_in * RSUN_AU / math.exp(x[15]) / p_out * 365.25,
        "ltt_amplitude_s": m3 / m_tot * a_out * sin_i2 * AU_DAYS * 86400, "ltt_peak_to_peak_s": np.ptp(ltt) * 86400,
        "third_body_delay_peak_to_peak_s": np.ptp(dyn) * 86400,
        "rv_semi_amplitude_outer_kms": 2 * math.pi * a_out * m3 / m_tot * sin_i2 / p_out / math.sqrt(1 - ecc**2) * 1731.4568,
        "k_a_kms": vel * m_b / m_ab, "k_b_kms": vel * m_a / m_ab,
        "jitter_gaia_mas": math.exp(x[11]), "jitter_time_s": math.exp(x[12]) * 86400, "jitter_depth_rel": math.exp(x[18]),
    }  # fmt: skip


def quantiles(v: np.ndarray, digits: int = 6) -> dict[str, float]:
    lo2, lo, mid, hi, hi2 = np.percentile(v, [2.5, 16, 50, 84, 97.5])
    return {k: float(f"{a:.{digits + 3}g}") for k, a in {"median": mid, "minus": mid - lo, "plus": hi - mid, "low95": lo2, "high95": hi2}.items()}


def folded_histogram(tilt: np.ndarray, step: int = 10) -> dict[str, float]:
    h = np.histogram(tilt, np.arange(0, 181, step))[0] / len(tilt)
    return {f"{i * step}-{(i + 1) * step}": round(float(v), 4) for i, v in enumerate(h) if v > 0}


def draw_ephemeris(x: np.ndarray, data: Data, rng) -> np.ndarray:
    """Time zero, period and offset of the secondary for one posterior draw."""
    ltt, dyn, _ = delays(data.t_ecl, x, data.p_in, data.t_ref)
    _, _, best, cov = marginal(data.t_ecl - data.t_ref - ltt - dyn, data.d_ecl, data.e_ecl**2 + math.exp(2 * x[12]))
    return rng.multivariate_normal(best, cov, method="cholesky")


# --- Forecasts ------------------------------------------------------------------------------------------------


def utc(btjd: float) -> str:
    """Barycentric time as a UTC label; the time seen on Earth differs by up to 8.3 min."""
    return str(np.datetime64("2000-01-01T12:00:00") + np.timedelta64(round((btjd + 2457000 - 2451545.0) * 86400 - 69.184), "s"))


def predict(x: np.ndarray, eph: np.ndarray, cycle: np.ndarray, sec: np.ndarray, data: Data) -> tuple[np.ndarray, np.ndarray]:
    """(mid-times, cos i of the inner orbit)"""
    base = data.t_ref + data.ephemeris_design(cycle, sec) @ eph
    t = base
    for _ in range(3):  # the delay is needed at the time that includes it
        ltt, dyn, cos_i = delays(t, x, data.p_in, data.t_ref)
        t = base + ltt + dyn
    return t, cos_i


def forecasts(draws: np.ndarray, ephs: np.ndarray, data: Data) -> dict:
    """Eclipse times around the next periastron passage, and depths of the next years."""
    now, (before, after) = data.cfg["forecast_after_btjd"], data.cfg["forecast_window_d"]
    # What someone without the third star would predict: a straight line through all TESS times
    _, _, line, line_cov = marginal(data.t_ecl - data.t_ref, data.d_ecl, data.e_ecl**2)
    p_out = np.exp(draws[:, 0])
    n_orb = np.ceil((now - np.median(draws[:, 3])) / np.median(p_out))
    peri = draws[:, 3] + n_orb * p_out
    t_peri = float(np.median(peri))
    c0 = data.cycle0 + (np.array([t_peri + before, t_peri + after]) - data.t_ref - line[0]) / line[1]
    cycles = np.arange(math.floor(c0[0]), math.ceil(c0[1]) + 1)
    cycle, sec = np.repeat(cycles, 2).astype(float), np.tile([False, True], len(cycles))
    t = np.array([predict(x, e, cycle, sec, data)[0] for x, e in zip(draws, ephs, strict=True)])
    linear = data.t_ref + data.ephemeris_design(cycle, sec) @ line
    oc = (t - linear) * 1440
    table = [
        {
            "cycle": int(c), "type": "secondary" if s else "primary", "bjd_tdb": round(2457000 + float(np.median(t[:, k])), 6),
            "error_s": round(float(t[:, k].std() * 86400), 1), "utc_barycentric": utc(float(np.median(t[:, k]))),
            "minus_linear_ephemeris_min": round(float(np.median(oc[:, k])), 3),
        }
        for k, (c, s) in enumerate(zip(cycle, sec, strict=True))
    ]  # fmt: skip
    # The blind test: how much the offset from the straight line changes within the window
    days = (linear - t_peri)[::2]
    swing, t_lo, t_hi = np.ptp(oc[:, ::2], axis=1), days[oc[:, ::2].argmin(axis=1)], days[oc[:, ::2].argmax(axis=1)]
    years = np.arange(math.ceil((now + 2457000 - 2451545) / 365.25 + 2000), 2036)
    t_year = (years + 0.5 - 2000) * 365.25 + 2451545 - 2457000
    # Relative depths, because the zero point depends on the instrument
    cos_i = np.array([delays(np.append(t_year, data.t_ecl.max()), x, data.p_in, data.t_ref)[2] for x in draws])
    out = {
        "periastron_btjd": quantiles(peri), "periastron_utc": utc(t_peri), "window_days_from_periastron": [before, after],
        "offset_swing_in_window_min": quantiles(swing), "smallest_offset_days_from_periastron": quantiles(t_lo),
        "largest_offset_days_from_periastron": quantiles(t_hi),
        "linear_ephemeris": {
            "note": "straight line through all TESS times, without the third star",
            "bjd_tdb_primary": 2457000 + data.t_ref + float(line[0]), "cycle_of_that_eclipse": data.cycle0,
            "period_d": float(line[1]), "period_error_d": float(line_cov[1, 1] ** 0.5), "secondary_offset_d": float(line[2]),
        },
        "note": "Times are barycentric (BJD_TDB); correct them to the observatory. The UTC label is barycentric too.",
        "eclipses": table,
        "yearly": {},
    }  # fmt: skip
    for s, label in ((False, "primary"), (True, "secondary")):
        depth = np.array([depth_model(c, np.full(len(c), s), x, data.p_in) for c, x in zip(cos_i, draws, strict=True)])
        ratio = depth[:, :-1] / np.maximum(depth[:, -1:], 1e-9)
        out["yearly"][f"{label}_depth_over_last_tess_depth"] = {str(y): quantiles(ratio[:, k], 1) for k, y in enumerate(years)}
    return out


# --- REBOUND --------------------------------------------------------------------------------------------------


def simulation(x: np.ndarray, data: Data):
    """The three stars (A, B, third) at `t_ref`, with a primary eclipse at that moment."""
    import rebound

    p_out, ecc, omega, m_ab, m_a, m_b, m3 = unpack(x)
    m_tot = m_ab + m3
    a_in = (GM_SUN * m_ab * (data.p_in / (2 * math.pi)) ** 2) ** (1 / 3)
    a_out = (GM_SUN * m_tot * (p_out / (2 * math.pi)) ** 2) ** (1 / 3)
    _, ahead, normal = frame(x[5] + x[14], x[13], 0.0)
    asc = np.cross(ahead, normal)
    r_ab, v_ab = a_in * ahead, -a_in * 2 * math.pi / data.p_in * asc  # A behind B
    p, q, _ = frame(x[5], x[4], omega)
    nu = true_anomaly(np.array([data.t_ref]), p_out, ecc, x[3])[0]
    r = a_out * (1 - ecc**2) / (1 + ecc * math.cos(nu))
    speed = 2 * math.pi / p_out * a_out / math.sqrt(1 - ecc**2)
    r_out, v_out = r * (math.cos(nu) * p + math.sin(nu) * q), speed * (-math.sin(nu) * p + (ecc + math.cos(nu)) * q)
    sim = rebound.Simulation()
    sim.G = GM_SUN
    for m, pos, vel in (
        (m_a, m3 / m_tot * r_out + m_b / m_ab * r_ab, m3 / m_tot * v_out + m_b / m_ab * v_ab),
        (m_b, m3 / m_tot * r_out - m_a / m_ab * r_ab, m3 / m_tot * v_out - m_a / m_ab * v_ab),
        (m3, -m_ab / m_tot * r_out, -m_ab / m_tot * v_out),
    ):
        sim.add(m=m, x=pos[0], y=pos[1], z=pos[2], vx=vel[0], vy=vel[1], vz=vel[2])
    sim.move_to_com()
    return sim


def state_of(sim) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    ps = sim.particles
    return (np.array([ps[i].m for i in range(3)]), np.array([ps[i].xyz for i in range(3)]), np.array([ps[i].vxyz for i in range(3)]))


def orbits_of(sim) -> dict[str, float]:
    m, r, v = state_of(sim)
    m_ab = m[0] + m[1]
    cm_r, cm_v = (m[0] * r[0] + m[1] * r[1]) / m_ab, (m[0] * v[0] + m[1] * v[1]) / m_ab
    out, normals = {}, []
    for tag, dr, dv, mass in (("in", r[0] - r[1], v[0] - v[1], m_ab), ("out", r[2] - cm_r, v[2] - cm_v, m.sum())):
        mu, h = GM_SUN * mass, np.cross(dr, dv)
        d = np.linalg.norm(dr)
        out[f"a_{tag}"] = float(1 / (2 / d - dv @ dv / mu))
        out[f"e_{tag}"] = float(np.linalg.norm(np.cross(dv, h) / mu - dr / d))
        normals.append(h / np.linalg.norm(h))
    out["mutual_deg"] = float(np.degrees(np.arccos(np.clip(normals[0] @ normals[1], -1, 1))))
    out["cos_i_in"] = float(normals[0][2])
    return out


def nbody_check(x: np.ndarray) -> dict[str, float]:
    """Eclipse times and inclinations of a direct integration minus those of the closed-form model."""
    data = DATA
    used = np.unique(np.concatenate([data.ecl.cycle.to_numpy()[::6], np.linspace(data.ecl.cycle.min(), data.ecl.cycle.max(), 120).astype(int)]))
    cyc = np.sort(used - data.cycle0).astype(float)
    k_ref = 0  # the simulation has a primary eclipse at t_ref
    times, cos_i = np.empty(len(cyc)), np.empty(len(cyc))
    for direction in (1, -1):
        sim = simulation(x, data)
        sim.integrator = "ias15"
        sim.dt = direction * data.p_in / 50
        period, last, last_c = data.p_in, 0.0, k_ref
        for j in [j for j in (range(len(cyc)) if direction > 0 else range(len(cyc) - 1, -1, -1)) if cyc[j] * direction >= (0 if direction > 0 else 1)]:
            guess = last + (cyc[j] - last_c) * period
            for _ in range(8):  # smallest distance on the sky
                sim.integrate(guess)
                _, r, v = state_of(sim)
                dr, dv = r[0, :2] - r[1, :2], v[0, :2] - v[1, :2]
                step = -(dr @ dv) / (dv @ dv)
                guess += step
                if abs(step) < 1e-8:
                    break
            if cyc[j] != last_c:
                period = (guess - last) / (cyc[j] - last_c)
            last, last_c = guess, cyc[j]
            m, r, _ = state_of(sim)
            z = (m[0] * r[0, 2] + m[1] * r[1, 2]) / (m[0] + m[1])
            times[j], cos_i[j] = guess + z * AU_DAYS, orbits_of(sim)["cos_i_in"]
    ltt, dyn, c_model = delays(data.t_ref + times, x, data.p_in, data.t_ref)
    design = np.column_stack([np.ones(len(cyc)), cyc])

    def leftover(y: np.ndarray) -> np.ndarray:
        return (y - design @ np.linalg.lstsq(design, y, rcond=None)[0]) * 86400

    return {
        "n_times": len(cyc), "max_time_difference_s": float(np.abs(leftover(times - ltt - dyn)).max()),
        "same_without_third_body_term_s": float(np.abs(leftover(times - ltt)).max()),
        "max_inclination_difference_deg": float(np.degrees(np.abs(np.arccos(cos_i) - np.arccos(c_model))).max()),
        "inclination_range_deg": float(np.degrees(np.ptp(np.arccos(cos_i)))),
    }  # fmt: skip


def stability(job: tuple[str, int, np.ndarray, float]) -> dict:
    """Follow one posterior draw for thousands of years as three point masses (no tides, no relativity)."""
    branch, number, x, years = job
    t0, sim = time.time(), simulation(x, DATA)
    sim.integrator = "whfast"
    sim.ri_whfast.safe_mode = 0
    sim.dt = DATA.p_in / 25.3
    e0, first = sim.energy(), orbits_of(sim)
    end, track, bound = years * 365.25, [first], True
    for t in np.linspace(0, end, 1001)[1:]:
        sim.integrate(t, exact_finish_time=0)
        sim.synchronize()
        track.append(orbits_of(sim))
        if not (track[-1]["a_in"] > 0 and track[-1]["a_out"] > 0 and track[-1]["e_out"] < 1):
            bound = False
            break
    tr = pd.DataFrame(track)
    _, _, _, m_ab, _, _, m3 = unpack(x)
    e2, tilt = first["e_out"], first["mutual_deg"]
    limit = 2.8 * ((1 + m3 / m_ab) * (1 + e2) / math.sqrt(1 - e2)) ** 0.4 * (1 - 0.3 * tilt / 180)
    drift = max(float((tr[c] / tr[c].iloc[0] - 1).abs().max()) for c in ("a_in", "a_out"))
    contact = float((tr.a_in * (1 - tr.e_in)).min() * RSUN_AU / (math.exp(x[15]) + math.exp(x[16])))
    return {
        "branch": branch, "draw": number, "years": sim.t / 365.25, "stable": bool(bound and drift < 0.1), "bound": bound,
        "max_relative_change_of_a": drift, "relative_energy_error": abs(sim.energy() / e0 - 1),
        "mutual_inclination_start_deg": tilt, "mutual_inclination_range_deg": [float(tr.mutual_deg.min()), float(tr.mutual_deg.max())],
        "max_ecc_in": float(tr.e_in.max()), "ecc_out_range": [float(tr.e_out.min()), float(tr.e_out.max())],
        "closest_approach_over_radius_sum": contact, "stars_touch_without_tides": contact < 1,
        "mardling_aarseth_ratio": first["a_out"] * (1 - e2) / first["a_in"] / limit, "seconds": round(time.time() - t0, 1),
    }  # fmt: skip


# --- Main -----------------------------------------------------------------------------------------------------


def write_json(path: Path, content) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(content, indent=2, allow_nan=False, default=float), encoding="utf-8")
    os.replace(tmp, path)


def run_stability(pool, chains: dict, args, outputs: Path, rng) -> dict:
    """The best point, the most central draw and random draws of each branch; finished draws are kept after a disconnect."""
    jobs = []
    for branch, (flat, log_prob) in chains.items():
        # Closest to the medians on the better side of the line of sight: the plain medians can lie between two solutions
        side = np.sign(flat[:, 13]) == np.sign(flat[log_prob.argmax(), 13])
        part = flat[side]
        central = part[np.argmin(np.sum(((part - np.median(part, axis=0)) / part.std(axis=0)) ** 2, axis=1))]
        picks = [flat[log_prob.argmax()], central, *flat[rng.choice(len(flat), max(0, args.stability_draws - 2))]]
        jobs += [(branch, i, x, args.years) for i, x in enumerate(picks[: args.stability_draws])]
    part_file = outputs / "stability_partial.json"
    key = [[b, i, y, [float(v) for v in x]] for b, i, x, y in jobs]
    saved = json.loads(part_file.read_text()) if part_file.exists() else {}
    rows = saved["rows"] if saved.get("key") == key else []
    have = {(r["branch"], r["draw"]) for r in rows}
    todo = [j for j in jobs if (j[0], j[1]) not in have]
    print(f"[stability] {len(todo)} of {len(jobs)} integrations of {args.years:g} years to do", flush=True)
    for r in pool.imap_unordered(stability, todo):
        rows.append(r)
        write_json(part_file, {"key": key, "rows": rows})
        print(
            f"[stability] {r['branch']} {r['draw']}: stable={r['stable']}, tilt {r['mutual_inclination_start_deg']:.1f} deg, "
            f"max e_in {r['max_ecc_in']:.3f}, energy error {r['relative_energy_error']:.1e}, {r['seconds']:.0f} s", flush=True,
        )  # fmt: skip
    rows.sort(key=lambda r: (r["branch"], r["draw"]))
    check = pool.map(nbody_check, [j[2] for j in jobs if j[1] < 2], chunksize=1)
    return {
        "note": "Three point masses with WHFast. Tides and relativity are left out; in a 1-2 d binary they suppress "
        "the growth of the inner eccentricity that point masses show at high mutual inclination.",
        "draw_0": "highest posterior", "draw_1": "closest to the medians", "years": args.years,
        "all_stable": all(r["stable"] for r in rows), "stable_means": "both orbits stay bound and keep their size within 10%",
        "n_stars_touch_without_tides": sum(r["stars_touch_without_tides"] for r in rows), "integrations": rows,
        "closed_form_model_against_nbody": [{"branch": j[0], "draw": j[1], **c} for j, c in zip([j for j in jobs if j[1] < 2], check, strict=True)],
    }  # fmt: skip


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", type=int, default=6000, help="most stored steps per branch; a converged branch ends earlier")
    ap.add_argument("--min-steps", type=int, default=2000)
    ap.add_argument("--walkers", type=int, default=96)
    ap.add_argument("--thin", type=int, default=20, help="sampler steps per stored step (100 in the published run)")
    ap.add_argument("--check", type=int, default=500, help="stored steps between convergence checks")
    ap.add_argument("--start-iter", type=int, default=6000, help="evaluations per restart of the search for a start")
    ap.add_argument("--stability-draws", type=int, default=12, help="per branch that counts")
    ap.add_argument("--years", type=float, default=5000)
    ap.add_argument("--draws", type=int, default=4000, help="rows of posterior_draws.csv")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--allow-unconverged", action="store_true", help="end without an error although a chain is too short (tests)")
    ap.add_argument("--inputs", type=Path, default=Path(__file__).resolve().parent, help="folder with the three input files")
    ap.add_argument("--outputs", type=Path, default=Path("fit_output"), help="folder for the chain and the results")
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 1, help="worker processes")
    args = ap.parse_args()
    inputs, outputs = args.inputs.resolve(), args.outputs.resolve()
    outputs.mkdir(parents=True, exist_ok=True)
    if args.walkers < 2 * NDIM + 2:
        print(f"{args.walkers} walkers are too few for {NDIM} parameters; using {2 * NDIM + 2}")
        args.walkers = 2 * NDIM + 2
    args.walkers += args.walkers % 2
    t0, workers = time.time(), max(1, args.workers)
    init_worker(str(inputs))  # compiled before the workers are forked
    data = DATA
    print(f"TIC {data.cfg['tic_id']}: {len(data.t_ecl)} eclipses, {len(data.t_ast)} Gaia transits, {len(data.dep)} sector depths; {workers} workers")
    chains, diag, evidence = {}, {}, {}
    with multiprocessing.Pool(workers, initializer=init_worker, initargs=(str(inputs),)) as pool:
        for branch in BRANCHES:
            flat, log_prob, result = sample_branch(data, pool, workers, branch, args, outputs)
            chains[branch], diag[branch] = (flat, log_prob), result
        rng = np.random.default_rng(args.seed + 100)
        for branch, (flat, log_prob) in chains.items():
            n_eff = len(flat) / max(1.0, diag[branch]["max_tau_int"] or len(flat))
            evidence[branch] = ln_evidence(flat, log_prob, pool, workers, branch, n_eff, rng)
        ln_z = np.array([evidence[b][0] for b in BRANCHES])
        weight = np.exp(ln_z - logsumexp(ln_z)) if np.isfinite(ln_z).all() else np.full(len(BRANCHES), 1 / len(BRANCHES))
        print(f"ln(evidence): {evidence}; weights {dict(zip(BRANCHES, weight.round(3), strict=True))}", flush=True)

        used = [b for b, w in zip(BRANCHES, weight, strict=True) if w >= MIN_WEIGHT]
        rhat = [diag[b]["max_rhat"] or math.inf for b in used]
        combined = {
            "converged": all(diag[b]["converged"] for b in used), "max_rhat": max(rhat) if all(map(math.isfinite, rhat)) else None,
            "min_steps_per_tau": min(diag[b]["n_steps"] / diag[b]["max_tau_int"] if diag[b]["max_tau_int"] else 0.0 for b in used),
            "limits": diag[BRANCHES[0]]["limits"], "branches_that_count": used, "min_branch_weight": MIN_WEIGHT,
            "thin": args.thin, "note": "steps and tau_int are in stored steps", "branches": diag,
        }  # fmt: skip
        write_json(outputs / "diagnostics.json", combined)

        # Equal-weight draws of the whole posterior, and as many of each branch for its own summary
        tables, linear = {}, {}
        for branch, (flat, log_prob) in chains.items():
            pick = rng.choice(len(flat), args.draws, replace=len(flat) < args.draws)
            tables[branch] = pd.DataFrame(flat[pick], columns=NAMES)
            linear[branch] = np.array([draw_ephemeris(x, data, rng) for x in flat[pick]])
            tables[branch] = pd.concat([tables[branch], pd.DataFrame([derive(x, data) for x in flat[pick]]).add_prefix("d_")], axis=1)
            tables[branch]["t0_bjd_tdb"] = 2457000 + data.t_ref + linear[branch][:, 0]
            tables[branch]["period_in_d"], tables[branch]["secondary_offset_d"] = linear[branch][:, 1], linear[branch][:, 2]
            tables[branch]["ln_posterior"] = log_prob[pick]
            tables[branch].insert(0, "branch", branch)

        def mix(use: slice) -> pd.DataFrame:
            counts = rng.multinomial(args.draws, weight[use] / weight[use].sum())
            return pd.concat([tables[b].iloc[:c] for b, c in zip(BRANCHES[use], counts, strict=True)], ignore_index=True)

        mixed = mix(slice(None))
        tmp = outputs / "posterior_draws.csv.tmp"
        mixed.to_csv(tmp, index=False, float_format="%.10g")
        os.replace(tmp, outputs / "posterior_draws.csv")

        summary = {
            "tic_id": data.cfg["tic_id"], "converged": combined["converged"],
            "data": {"eclipses": len(data.t_ecl), "gaia_transits": len(data.t_ast), "sector_depths": len(data.dep)},
            "branch_weights": dict(zip(BRANCHES, map(float, weight), strict=True)),
            "prograde_probability": float(weight[:2].sum()),
            "opposite_node_worse_by_ln_posterior": json.loads((outputs / "opposite_node.json").read_text()),
            "node_twin": "node_out_deg + 180 deg with the light fraction light_fraction_3_g_of_node_twin gives the same times and "
            "astrometry and is not sampled; tilt, masses and forecasts are nearly those of both, but a prior on the third star's G light "
            "would weigh the two differently. opposite_node_worse_by_ln_posterior is about another solution: node and omega + 180 deg.",
            "ln_evidence": {b: {"value": v, "half_difference": s} for b, (v, s) in evidence.items()},
            "not_fitted": "Gaia epoch RVs (gaia_epoch_rv.csv): single-template velocities of blended spectra at SNR ~4 "
            "per transit. Compare k_a_kms and k_b_kms with follow-up spectra.",
            "assumptions": "circular inner orbit; third star on the main sequence for the Ks light; spots can also change depths",
        }  # fmt: skip
        extra = ["t0_bjd_tdb", "period_in_d", "secondary_offset_d"]
        for label, table in (("combined", mixed), ("prograde", mix(slice(0, 2))), ("retrograde", mix(slice(2, 4))), *tables.items()):
            cols = [c for c in table if c.startswith("d_")] + extra
            summary[label] = {c.removeprefix("d_"): quantiles(table[c].to_numpy(), 9 if c in extra or "peri" in c else 3) for c in cols}
            summary[label]["mutual_inclination_histogram"] = folded_histogram(table.d_mutual_inclination_deg.to_numpy())
        summary["best_fit"] = {}
        for branch, (flat, log_prob) in chains.items():
            x = flat[log_prob.argmax()]
            parts = ln_likelihood_parts(x, *data.args)
            _, _, cos_i = delays(data.t_dep, x, data.p_in, data.t_ref)
            depth = depth_model(cos_i, data.sec_dep, x, data.p_in)
            summary["best_fit"][branch] = {
                "ln_posterior": float(log_prob.max()), "chi2_times": parts[3], "chi2_gaia": parts[4], "chi2_depths": parts[5],
                "parameters": dict(zip(NAMES, map(float, x), strict=True)), "derived": derive(x, data),
                "depths": [
                    {"sector": int(r.sector), "secondary": bool(r.secondary), "observed": r.depth, "model": float(m)}
                    for r, m in zip(data.depths.itertuples(), depth, strict=True)
                ],
            }  # fmt: skip
        write_json(outputs / "posterior_summary.json", summary)

        n = min(1000, len(mixed))
        rows = rng.choice(len(mixed), n, replace=False)
        ephs = np.column_stack([mixed.t0_bjd_tdb - 2457000 - data.t_ref, mixed.period_in_d, mixed.secondary_offset_d])[rows]
        write_json(outputs / "forecasts.json", forecasts(mixed[list(NAMES)].to_numpy()[rows], ephs, data))
        write_json(outputs / "stability.json", run_stability(pool, {b: chains[b] for b in used}, args, outputs, np.random.default_rng(args.seed + 200)))
    print(f"Finished in {(time.time() - t0) / 60:.1f} min; converged: {combined['converged']}")
    if not combined["converged"] and not args.allow_unconverged:
        raise SystemExit("NOT converged: raise --steps and start again; it continues from this chain")


if __name__ == "__main__":
    main()
