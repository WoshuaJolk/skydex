"""Reproduce the 25-year astrometric orbit, true fixed-M2 profile likelihood, null models
(including physical microlens theta_E / mu_rel & joint orbit+scan-angle harmonic fit),
exact a0^3 sin^2(i) Thiele-Innes Jacobian posterior, all-51-visit jackknife, evolved-subgiant
vs main-sequence host brackets, and signal-matched synthetic injections for Gaia DR4 2191868389796910336
(isolated evolved G/K subgiant on an eccentric orbit around a ~6 Msun black-hole candidate).

Run from the repository root:
    python3 -I findings/code/gaia-dr4-2191868389796910336-dark-companion/reproduce.py
Pass --fetch to re-download all data live from public archives first via fetch_and_reduce.py.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import qmc

HERE = Path(__file__).resolve().parent
SOURCE_ID = 2191868389796910336
RA_DEG = 320.2153346563254
DEC_DEG = 60.05311070435987
G_MAG = 17.9082
K_MAG = 14.923
T0 = 2017.5
PLX_BIAS = -0.0518172   # Gaia DR4 tentative_parallax_bias (mas)
M1_DEFAULT = 1.00       # Slightly evolved G/K subgiant (M_G0 ~ 4.05, M_K0 ~ 2.6 -> ~0.95-1.15 Msun; 0.88 MS & 1.15 subgiant bracketed)
M1_SIG = 0.12
SEARCH_DPM_POOL = 3027  # Northern DR3->DR4 dPM > 14 sigma stars outside our Phase-1 slow-spurious_signal filter
SEARCH_DPM_SCREENED = 500

SHARED = {
    "twomass": {"offset": 8.0, "night": 0.0, "season": 0.0},
    "ps1":     {"offset": 3.5, "night": 4.0, "season": 2.5},
    "ztf":     {"offset": 3.5, "night": 4.0, "season": 2.5},
}


def kepler_E(M: np.ndarray, e: np.ndarray) -> np.ndarray:
    M = (M + np.pi) % (2.0 * np.pi) - np.pi
    E = M + np.sign(M) * 0.85 * e
    for _ in range(12):
        se, ce = np.sin(E), np.cos(E)
        f = E - e * se - M
        g = 1.0 - e * ce
        step = f / g
        step = f / (g - 0.5 * step * e * se)
        E = E - step
        if float(np.max(np.abs(step))) < 1e-10:
            break
    return E


def elements(b: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    A, B, F, G = b[:, 1], b[:, 2], b[:, 3], b[:, 4]
    u = 0.5 * np.hypot(A + G, B - F)
    v = 0.5 * np.hypot(A - G, B + F)
    a0 = u + v
    cos_i = np.clip((u * u - v * v) / np.maximum(a0 * a0, 1e-30), -1.0, 1.0)
    w_p_O = np.arctan2(B - F, A + G)
    w_m_O = np.arctan2(-B - F, A - G)
    return a0, np.arccos(cos_i), 0.5 * (w_p_O + w_m_O), 0.5 * (w_p_O - w_m_O)


def thiele_innes(a0: float, cos_i: float, w: float, O: float) -> np.ndarray:
    cw, sw, cO, sO = math.cos(w), math.sin(w), math.cos(O), math.sin(O)
    return np.array([
        a0 * (cw * cO - sw * sO * cos_i),
        a0 * (cw * sO + sw * cO * cos_i),
        a0 * (-sw * cO - cw * sO * cos_i),
        a0 * (-sw * sO + cw * cO * cos_i),
    ])


def dark_mass(fm: np.ndarray, m1: np.ndarray | float = M1_DEFAULT) -> np.ndarray:
    fm_a = np.asarray(fm, dtype=float)
    m1_a = np.asarray(m1, dtype=float)
    out = np.zeros_like(fm_a, dtype=float)
    pos = fm_a > 0.0
    if not np.any(pos):
        return out
    f = fm_a[pos]
    m1p = m1_a[pos] if m1_a.ndim > 0 else m1_a
    m = f + np.cbrt(f * (m1p**2)) + 0.5 * np.cbrt(f * f * m1p)
    for _ in range(25):
        num = m**3 - f * (m1p + m) ** 2
        den = 3.0 * m * m - 2.0 * f * (m1p + m)
        step = num / den
        m = np.maximum(m - step, 1e-15)
        if float(np.max(np.abs(step))) < 1e-13:
            break
    out[pos] = m
    return out


def group_visits(t_yr: np.ndarray, gap_days: float = 1.5) -> np.ndarray:
    vid = np.zeros(len(t_yr), dtype=int)
    vid[1:] = np.cumsum(np.diff(t_yr) * 365.25 > gap_days)
    return vid


def survey_covariance(df: pd.DataFrame, cfg: dict[str, float]) -> np.ndarray:
    n = len(df)
    U = []
    if cfg["offset"] > 0:
        U.append(np.full((n, 1), cfg["offset"]))
    for key, col in (("night", "night"), ("season", "season")):
        s = cfg[key]
        if s > 0:
            for _, idx in df.groupby(col).groups.items():
                if len(idx) > 1:
                    v = np.zeros((n, 1))
                    v[idx, 0] = s
                    U.append(v)
    C = np.diag(df["sig_mas"].to_numpy(float) ** 2)
    if U:
        Um = np.hstack(U)
        C = C + Um @ Um.T
    return C


def build_blocks(gaia: pd.DataFrame, ground: pd.DataFrame, use: tuple[str, ...], shared_cfg: dict | None = None, gaia_err_scale: float = 1.0, add_scan_nuisance: bool = False) -> list[dict]:
    scfg = shared_cfg or SHARED
    blocks = []
    if "gaia" in use and len(gaia):
        t = gaia["t_jyear"].to_numpy(float) - T0
        ang = np.radians(gaia["scan_angle_deg"].to_numpy(float))
        s, c = np.sin(ang), np.cos(ang)
        w = 1.0 / (gaia["sig_mas"].to_numpy(float) * gaia_err_scale)
        F_cols = [s, c, t * s, t * c]
        if add_scan_nuisance:
            F_cols.extend([np.cos(3 * ang), np.sin(3 * ang), np.cos(5 * ang), np.sin(5 * ang)])
        blocks.append(dict(
            name="gaia", t=t,
            y=gaia["w_mas"].to_numpy(float) * w,
            F=np.column_stack(F_cols) * w[:, None],
            plx=gaia["parallax_factor"].to_numpy(float) * w,
            E=np.diag(s * w), N=np.diag(c * w), ang=ang, w=w,
        ))
    for srv in ("twomass", "ps1", "ztf"):
        if srv not in use or len(ground) == 0:
            continue
        sub = ground[ground["survey"] == srv].reset_index(drop=True)
        if len(sub) == 0:
            continue
        t = sub["t_jyear"].to_numpy(float) - T0
        n = len(sub)
        L = np.linalg.cholesky(survey_covariance(sub, scfg[srv]))
        W = np.linalg.solve(L, np.eye(n))
        z = np.zeros((n, n))
        F_g = np.vstack([
            np.column_stack([W @ np.ones(n), np.zeros(n), W @ t, np.zeros(n)]),
            np.column_stack([np.zeros(n), W @ np.ones(n), np.zeros(n), W @ t]),
        ])
        if add_scan_nuisance:
            F_g = np.hstack([F_g, np.zeros((2 * n, 4))])
        blocks.append(dict(
            name=srv, t=t,
            y=np.r_[W @ sub["x_mas"].to_numpy(float), W @ sub["y_mas"].to_numpy(float)],
            F=F_g,
            plx=np.r_[W @ sub["pa"].to_numpy(float), W @ sub["pd"].to_numpy(float)],
            E=np.vstack([W, z]), N=np.vstack([z, W]),
        ))
    return blocks


class OrbitModel:
    def __init__(self, blocks: list[dict]):
        self.blocks = blocks
        self.t = np.concatenate([b["t"] for b in blocks])
        F = np.vstack([b["F"] for b in blocks])
        plx = np.concatenate([b["plx"] for b in blocks])
        y = np.concatenate([b["y"] for b in blocks])
        E = np.zeros((len(y), len(self.t)))
        N = np.zeros((len(y), len(self.t)))
        r0 = c0 = 0
        self.slices = {}
        for b in blocks:
            nr, nc = len(b["y"]), len(b["t"])
            E[r0 : r0 + nr, c0 : c0 + nc] = b["E"]
            N[r0 : r0 + nr, c0 : c0 + nc] = b["N"]
            self.slices[b["name"]] = (r0, r0 + nr, c0, c0 + nc)
            r0 += nr; c0 += nc
        self.n_meas = len(y)
        self.n_nuis = F.shape[1]
        self.raw = (F, plx, E, N, y)

        Q = np.linalg.qr(F)[0]
        def proj(v): return v - Q @ (Q.T @ v)
        self.Q = Q
        self.yw, self.pw = proj(y), proj(plx)
        Ep, Np = proj(E), proj(N)
        self.yy = float(self.yw @ self.yw)
        self.pp = float(self.pw @ self.pw)
        self.yp = float(self.yw @ self.pw)
        self.chi2_single = self.yy - (self.yp**2) / self.pp

        self.NN, self.EE, self.NE = Np.T @ Np, Ep.T @ Ep, Np.T @ Ep
        self.pN, self.pE = Np.T @ self.pw, Ep.T @ self.pw
        self.yN, self.yE = Np.T @ self.yw, Ep.T @ self.yw

    def normal(self, P: np.ndarray, e: np.ndarray, tp: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        M = 2.0 * np.pi * (self.t[None, :] - tp[:, None]) / P[:, None]
        E = kepler_E(M, e[:, None])
        X = np.cos(E) - e[:, None]
        Y = np.sqrt(1.0 - e[:, None] ** 2) * np.sin(E)
        J = len(P)
        H = np.empty((J, 5, 5))
        r = np.empty((J, 5))
        H[:, 0, 0] = self.pp; r[:, 0] = self.yp
        H[:, 0, 1] = H[:, 1, 0] = X @ self.pN
        H[:, 0, 2] = H[:, 2, 0] = X @ self.pE
        H[:, 0, 3] = H[:, 3, 0] = Y @ self.pN
        H[:, 0, 4] = H[:, 4, 0] = Y @ self.pE
        r[:, 1] = X @ self.yN; r[:, 2] = X @ self.yE
        r[:, 3] = Y @ self.yN; r[:, 4] = Y @ self.yE
        XN_N, XN_E, XE_E = X @ self.NN, X @ self.NE, X @ self.EE
        YN_N, YN_E, YE_E = Y @ self.NN, Y @ self.NE, Y @ self.EE
        H[:, 1, 1] = np.einsum("ij,ij->i", XN_N, X)
        H[:, 1, 2] = H[:, 2, 1] = np.einsum("ij,ij->i", XN_E, X)
        H[:, 1, 3] = H[:, 3, 1] = np.einsum("ij,ij->i", XN_N, Y)
        H[:, 1, 4] = H[:, 4, 1] = np.einsum("ij,ij->i", XN_E, Y)
        H[:, 2, 2] = np.einsum("ij,ij->i", XE_E, X)
        H[:, 2, 3] = H[:, 3, 2] = np.einsum("ij,ij->i", YN_E, X)
        H[:, 2, 4] = H[:, 4, 2] = np.einsum("ij,ij->i", XE_E, Y)
        H[:, 3, 3] = np.einsum("ij,ij->i", YN_N, Y)
        H[:, 3, 4] = H[:, 4, 3] = np.einsum("ij,ij->i", YN_E, Y)
        H[:, 4, 4] = np.einsum("ij,ij->i", YE_E, Y)
        H[:, 1:, 1:] += 1e-12 * np.eye(4)[None, :, :]
        return H, r

    def solve(self, P: np.ndarray, e: np.ndarray, tp: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        H, r = self.normal(P, e, tp)
        try:
            b = np.linalg.solve(H, r[..., None])[..., 0]
        except np.linalg.LinAlgError:
            b = np.einsum("ijk,ik->ij", np.linalg.pinv(H, rcond=1e-10), r)
        chi2 = self.yy - np.einsum("ij,ij->i", r, b)
        chi2[~np.isfinite(chi2) | (chi2 < -1e-6)] = 1e12
        return chi2, b, H

    def full_fit(self, P: float, e: float, tp: float) -> tuple[np.ndarray, np.ndarray]:
        F, plx, E, N, y = self.raw
        EE = kepler_E(np.array([2.0 * np.pi * (self.t - tp) / P]), np.array([[e]]))[0]
        X, Y = np.cos(EE) - e, math.sqrt(1.0 - e * e) * np.sin(EE)
        M = np.hstack([F, plx[:, None], (N @ X)[:, None], (E @ X)[:, None], (N @ Y)[:, None], (E @ Y)[:, None]])
        coef = np.linalg.lstsq(M, y, rcond=None)[0]
        return coef, y - M @ coef

    def chi2_by_block(self, P: float, e: float, tp: float) -> dict[str, float]:
        _, res = self.full_fit(P, e, tp)
        return {k: round(float(res[r0:r1] @ res[r0:r1]), 2) for k, (r0, r1, _, _) in self.slices.items()}

    def poly_chi2(self, degree: int) -> float:
        F, plx, E, N, y = self.raw
        cols = [F, plx[:, None]]
        for k in range(2, degree + 1):
            tk = (self.t ** k) / math.factorial(k)
            cols.extend([(E @ tk)[:, None], (N @ tk)[:, None]])
        M = np.hstack(cols)
        r = y - M @ np.linalg.lstsq(M, y, rcond=None)[0]
        return float(r @ r)

    def kink_chi2(self) -> tuple[float, float]:
        F, plx, E, N, y = self.raw
        best = (1e18, 0.0)
        for tk in np.linspace(-2.5, 2.5, 51):
            hinge = np.maximum(0.0, self.t - tk)
            M = np.hstack([F, plx[:, None], (E @ hinge)[:, None], (N @ hinge)[:, None]])
            r = y - M @ np.linalg.lstsq(M, y, rcond=None)[0]
            c2 = float(r @ r)
            if c2 < best[0]:
                best = (c2, float(tk + T0))
        return best

    def scan_angle_chi2(self) -> float:
        b = [x for x in self.blocks if x["name"] == "gaia"][0]
        ang, w = b["ang"], b["w"]
        M = np.hstack([b["F"][:, :4], b["plx"][:, None], (np.column_stack([np.cos(3 * ang), np.sin(3 * ang), np.cos(5 * ang), np.sin(5 * ang)]) * w[:, None])])
        r = b["y"] - M @ np.linalg.lstsq(M, b["y"], rcond=None)[0]
        return float(r @ r)

    def microlens_chi2(self, u0_min: float = 0.05, u0_max: float = 15.0, orbit_chi2: float | None = None) -> dict:
        """Whitened 10-param dark foreground point-lens model, reporting physical theta_E, mu_rel, AIC/BIC."""
        F, plx, E, N, y = self.raw
        def eval_lens(t0: float, log_tE: float, u0: float, ret_coef: bool = False):
            tE = math.exp(np.clip(log_tE, -4.0, 3.0))
            if not (0.02 < tE < 20.0) or not (u0_min <= u0 <= u0_max) or not (-4.5 < t0 < 3.5):
                return (1e9, 0.0) if ret_coef else 1e9
            tau = (self.t - t0) / tE
            denom = tau * tau + u0 * u0 + 2.0
            f1, f2 = tau / denom, u0 / denom
            best_c2, best_te = 1e18, 0.0
            for sgn in (1.0, -1.0):
                b1 = E @ f1 - sgn * (N @ f2)
                b2 = sgn * (E @ f2) + N @ f1
                M = np.hstack([F, plx[:, None], b1[:, None], b2[:, None]])
                coef = np.linalg.lstsq(M, y, rcond=None)[0]
                r = y - M @ coef
                c2 = float(r @ r)
                if c2 < best_c2:
                    best_c2 = c2
                    best_te = float(math.hypot(coef[-2], coef[-1]))
            return (best_c2, best_te) if ret_coef else best_c2

        best = (1e18, -2.0, 0.0, min(max(u0_min, 0.5), u0_max))
        u0_grid = sorted({u for u in (0.15, 0.3, 0.6, 1.2, 2.0, 3.0, 6.0, 12.0) if u0_min <= u <= u0_max} | {u0_min, u0_max})
        for t0 in np.linspace(-4.2, 1.5, 24):
            for ltE in np.linspace(math.log(0.06), math.log(4.0), 14):
                for u0 in u0_grid:
                    c2 = eval_lens(float(t0), float(ltE), float(u0))
                    if c2 < best[0]:
                        best = (c2, float(t0), float(ltE), float(u0))
        res = minimize(lambda x: eval_lens(x[0], x[1], x[2]), [best[1], best[2], best[3]], method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-4, maxiter=1200))
        c2_b, te_mas = eval_lens(float(res.x[0]), float(res.x[1]), float(res.x[2]), ret_coef=True)
        tE_b = float(math.exp(res.x[1]))
        u0_b = float(res.x[2])
        amp_peak = (u0_b * u0_b + 2.0) / (u0_b * math.sqrt(u0_b * u0_b + 4.0))
        out = dict(
            n_params=10, u0_min=u0_min, u0_max=u0_max, chi2=round(c2_b, 2),
            t0_yr=round(float(res.x[0] + T0), 3), tE_yr=round(tE_b, 3), u0=round(u0_b, 3),
            theta_E_mas=round(te_mas, 2), mu_rel_mas_yr=round(te_mas / max(tE_b, 1e-6), 1),
            peak_brightening_mag=round(2.5 * math.log10(amp_peak), 3),
        )
        if orbit_chi2 is not None:
            # delta = lens - orbit (positive means orbit preferred)
            out["delta_chi2_vs_orbit"] = round(c2_b - orbit_chi2, 2)
            out["delta_aic_vs_orbit"] = round((c2_b + 20.0) - (orbit_chi2 + 24.0), 2)
            out["delta_bic_vs_orbit"] = round((c2_b + 10.0 * math.log(self.n_meas)) - (orbit_chi2 + 12.0 * math.log(self.n_meas)), 2)
        return out


def best_orbit(model: OrbitModel, p_max: float = 120.0, seed: int = 11) -> dict:
    u = qmc.Sobol(3, scramble=True, seed=seed).random_base2(14)
    P = 2.0 * (p_max / 2.0) ** u[:, 0]
    e = 0.96 * u[:, 1]
    tp = P * (u[:, 2] - 0.5)
    c = np.concatenate([model.solve(P[i : i + 2048], e[i : i + 2048], tp[i : i + 2048])[0] for i in range(0, len(P), 2048)])
    best_val, best_q = 1e18, None
    bounds = [(math.log(2.0), math.log(p_max)), (0.0, 0.97), (-p_max, p_max)]
    for idx in np.argsort(c)[:6]:
        def fn(q):
            return float(model.solve(np.array([math.exp(q[0])]), np.array([q[1]]), np.array([q[2]]))[0][0])
        r1 = minimize(fn, [math.log(P[idx]), e[idx], tp[idx]], method="L-BFGS-B", bounds=bounds, options=dict(ftol=1e-9, maxiter=300))
        if r1.fun < best_val:
            best_val, best_q = float(r1.fun), r1.x
    P_b, e_b, tp_b = math.exp(best_q[0]), float(best_q[1]), float(best_q[2])
    tp_b = ((tp_b + 0.5 * P_b) % P_b) - 0.5 * P_b
    coef, _ = model.full_fit(P_b, e_b, tp_b)
    b5 = coef[model.n_nuis : model.n_nuis + 5]
    a0, inc, w, O = [float(x[0]) for x in elements(np.array([b5]))]
    plx = float(b5[0]) - PLX_BIAS
    fm = (a0 / plx) ** 3 / (P_b**2) if plx > 0 else np.nan
    m2 = float(dark_mass(np.array([fm]), M1_DEFAULT)[0]) if plx > 0 else np.nan
    return dict(
        chi2=round(best_val, 2), single_star_chi2=round(model.chi2_single, 2),
        n_measurements=model.n_meas, dof=model.n_meas - (model.n_nuis + 8),
        chi2_red=round(best_val / max(model.n_meas - (model.n_nuis + 8), 1), 3),
        period_yr=round(P_b, 3), eccentricity=round(e_b, 4),
        periastron_yr=round(T0 + tp_b, 4), parallax_mas=round(plx, 4),
        a0_mas=round(a0, 3), inclination_deg=round(math.degrees(inc), 2),
        omega_deg=round(math.degrees(w), 2), Omega_deg=round(math.degrees(O), 2),
        mass_function=round(fm, 3), companion_mass_at_mle=round(m2, 3),
        chi2_by_block=model.chi2_by_block(P_b, e_b, tp_b),
        ra_offset_mas=round(float(coef[0]), 3), dec_offset_mas=round(float(coef[1]), 3),
        pmra_mas_yr=round(float(coef[2]), 3), pmdec_mas_yr=round(float(coef[3]), 3),
    )


def sample_posterior(
    model: OrbitModel,
    n_pow: int = 16,
    n_draw: int = 4,
    seed: int = 42,
    p_min: float = 2.0,
    p_max: float = 120.0,
    m1_mean: float = M1_DEFAULT,
    m1_sig: float = M1_SIG,
    mass_prior_power: float = -1.0,
    ecc_prior: str = "flat",
    use_photo_prior: bool = False,
    a_g_dust: float = 1.7209,
    mg_prior_mean: float = 4.05,
    mg_prior_sig: float = 0.40,
) -> dict:
    """Uncapped Sobol variable-projection posterior with exact Thiele-Innes Jacobian
    |det d(A,B,F,G)/d(a0, cos i, w, O)| = a0^3 * sin^2(i), plus |da0/dM2|.
    Uses safe pre-Jacobian union mask (chi2 < cmin + 50) | (log_marg > lm_max - 50) so
    ill-conditioned long-period log|H| never truncates short-period / low-M2 support!
    """
    u = qmc.Sobol(3, scramble=True, seed=seed).random_base2(n_pow)
    P = p_min * (p_max / p_min) ** u[:, 0]
    e = 0.96 * u[:, 1]
    tp = P * (u[:, 2] - 0.5)
    c_l, b_l, H_l = [], [], []
    for i in range(0, len(P), 2048):
        ci, bi, Hi = model.solve(P[i : i + 2048], e[i : i + 2048], tp[i : i + 2048])
        c_l.append(ci); b_l.append(bi); H_l.append(Hi)
    chi2 = np.concatenate(c_l); b = np.concatenate(b_l); H = np.concatenate(H_l)
    cmin = float(np.min(chi2))

    sign, logdetH = np.linalg.slogdet(H)
    log_marg = -0.5 * (chi2 - cmin) - 0.5 * logdetH
    finite = (sign > 0) & np.isfinite(log_marg)
    lm_max = float(np.max(log_marg[finite]))
    # Safe union mask: keep EVERY point within chi2 < cmin + 50 (never deletes short-P before Jacobian!)
    ok = np.flatnonzero(finite & ((chi2 < cmin + 50.0) | (log_marg > lm_max - 50.0)))
    rng = np.random.default_rng(seed + 1)
    covs = np.linalg.pinv(H[ok], rcond=1e-10)
    evals, evecs = np.linalg.eigh(covs)
    evals = np.clip(evals, 0.0, None)
    z = rng.standard_normal((len(ok), n_draw, 5))
    bd = (b[ok][:, None, :] + np.einsum("nij,nkj->nki", evecs * np.sqrt(evals)[:, None, :], z)).reshape(-1, 5)
    Pd = np.repeat(P[ok], n_draw)
    ed = np.repeat(e[ok], n_draw)
    tpd = np.repeat(tp[ok], n_draw)
    lw = np.repeat(log_marg[ok] - lm_max, n_draw)

    plx = bd[:, 0] - PLX_BIAS
    a0, inc, w_arg, O_node = elements(bd)
    valid = (plx > 0.05) & (plx < 5.0) & np.isfinite(a0) & (a0 > 0.05)
    bd, Pd, ed, tpd, lw = bd[valid], Pd[valid], ed[valid], tpd[valid], lw[valid]
    plx, a0, inc, w_arg, O_node = plx[valid], a0[valid], inc[valid], w_arg[valid], O_node[valid]

    m1 = np.clip(rng.normal(m1_mean, m1_sig, len(Pd)), 0.4, 2.2)
    fm = (a0 / plx) ** 3 / (Pd**2)
    m2 = dark_mass(fm, m1)
    keep = (m2 > 0.1) & (m2 < 150.0)
    Pd, ed, tpd, lw = Pd[keep], ed[keep], tpd[keep], lw[keep]
    plx, a0, inc, w_arg, O_node, m1, m2 = plx[keep], a0[keep], inc[keep], w_arg[keep], O_node[keep], m1[keep], m2[keep]

    da_dm2 = (a0 / 3.0) * (3.0 / m2 - 2.0 / (m1 + m2))
    sin2_i = np.maximum(np.sin(inc) ** 2, 1e-6)
    jac = -3.0 * np.log(a0) - np.log(sin2_i) - np.log(np.maximum(da_dm2, 1e-12))
    prior_w = mass_prior_power * np.log(m2) + (np.log(np.maximum(ed, 1e-4)) if ecc_prior == "thermal" else 0.0)
    if use_photo_prior:
        mg_d = G_MAG - a_g_dust + 5.0 * np.log10(plx) - 10.0
        prior_w = prior_w - 0.5 * (((mg_d - mg_prior_mean) / mg_prior_sig) ** 2)
    lw = lw + jac + prior_w
    w = np.exp(lw - np.max(lw))
    w /= w.sum()
    neff = float(1.0 / np.sum(w * w))

    def wq(arr, qs=(0.025, 0.16, 0.50, 0.84, 0.975)):
        idx = np.argsort(arr)
        return [round(float(x), 4) for x in np.interp(qs, np.cumsum(w[idx]), arr[idx])]

    au_km = 1.495978707e8
    yr_s = 365.25 * 86400.0
    K1 = (2.0 * np.pi * (a0 / plx) * au_km * np.sin(inc)) / (Pd * yr_s * np.sqrt(1.0 - ed**2))
    def rv_at(t_yr):
        E_t = kepler_E(2.0 * np.pi * (t_yr - T0 - tpd) / Pd, ed)
        nu = 2.0 * np.arctan2(np.sqrt(1.0 + ed) * np.sin(0.5 * E_t), np.sqrt(1.0 - ed) * np.cos(0.5 * E_t))
        return K1 * (np.cos(nu + w_arg) + ed * np.cos(w_arg))
    drv_1yr = np.abs(rv_at(2028.0) - rv_at(2027.0))
    drv_2yr = np.abs(rv_at(2029.0) - rv_at(2027.0))
    last_peri = T0 + tpd + Pd * np.floor((2020.0 - (T0 + tpd)) / Pd)
    return dict(
        neff=round(neff, 1),
        n_draws_kept=int(len(w)),
        period_yr=wq(Pd),
        eccentricity=wq(ed),
        inclination_deg=wq(np.degrees(inc)),
        parallax_mas=wq(plx),
        distance_kpc=wq(1.0 / plx),
        a0_mas=wq(a0),
        companion_mass=wq(m2),
        last_periastron_yr=wq(last_peri),
        rv_half_range_kms=wq(K1),
        rv_change_2027_2028_kms=wq(drv_1yr),
        rv_change_2027_2029_kms=wq(drv_2yr),
        prob_drv_gt2_2yr=round(float(np.sum(w[drv_2yr > 2.0])), 4),
        prob_mass_above={
            "1.4": round(float(np.sum(w[m2 > 1.4])), 5),
            "2.0": round(float(np.sum(w[m2 > 2.0])), 5),
            "2.5": round(float(np.sum(w[m2 > 2.5])), 5),
            "3.0": round(float(np.sum(w[m2 > 3.0])), 5),
            "4.4": round(float(np.sum(w[m2 > 4.4])), 5),
            "5.0": round(float(np.sum(w[m2 > 5.0])), 5),
        },
    )


def profile_mass_ladder(model: OrbitModel, masses=(1.4, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 15.0, 25.0), m1: float = M1_DEFAULT, use_photo_prior: bool = False, a_g_dust: float = 1.7209, mg_mean: float = 4.05, mg_sig: float = 0.40) -> dict[str, float]:
    """True global fixed-M2 profile likelihood via Sobol-seeded box-bounded L-BFGS-B + Nelder-Mead."""
    u = qmc.Sobol(3, scramble=True, seed=77).random_base2(13)
    Ps = 2.0 * (120.0 / 2.0) ** u[:, 0]
    es = 0.96 * u[:, 1]
    tps = Ps * (u[:, 2] - 0.5)
    c_l, b_l = [], []
    for i in range(0, len(Ps), 2048):
        ci, bi, _ = model.solve(Ps[i : i + 2048], es[i : i + 2048], tps[i : i + 2048])
        c_l.append(ci); b_l.append(bi)
    cs = np.concatenate(c_l); bs = np.concatenate(b_l)
    a0s, incs, ws, Os = elements(bs)
    plxs = bs[:, 0] - PLX_BIAS
    good = (plxs > 0.05) & (plxs < 4.0) & (cs < np.min(cs) + 80.0)
    g_idx = np.flatnonzero(good)
    fms = (a0s[good] / plxs[good]) ** 3 / (Ps[good] ** 2)
    m2s = dark_mass(fms, m1)

    bounds = [(math.log(2.0), math.log(150.0)), (0.0, 0.97), (-75.0, 75.0), (-0.999, 0.999), (-2 * np.pi, 2 * np.pi), (-2 * np.pi, 2 * np.pi), (math.log(0.05), math.log(3.0))]

    def obj(q, M2):
        P, e, ci, plx_c = math.exp(q[0]), q[1], q[3], math.exp(q[6])
        if not (1.9 <= P <= 155.0 and 0.0 <= e <= 0.97 and -1.0 <= ci <= 1.0 and 0.04 <= plx_c <= 3.5):
            return 1e9
        a = plx_c * ((M2**3) / ((m1 + M2) ** 2) * (P**2)) ** (1.0 / 3.0)
        ti = thiele_innes(a, ci, q[4], q[5])
        b_vec = np.r_[plx_c + PLX_BIAS, ti]
        H, r = model.normal(np.array([P]), np.array([e]), np.array([q[2]]))
        c2 = float(model.yy - 2.0 * (r[0] @ b_vec) + b_vec @ H[0] @ b_vec)
        if use_photo_prior:
            mg = G_MAG - a_g_dust + 5.0 * math.log10(plx_c) - 10.0
            c2 += ((mg - mg_mean) / mg_sig) ** 2
        return c2

    raw, q_sol = {}, {}
    for M2 in sorted(masses):
        score = cs[g_idx] + 8.0 * (np.log(np.maximum(m2s, 0.1) / M2) ** 2)
        starts = []
        for idx in g_idx[np.argsort(score)[:5]]:
            tp_w = ((tps[idx] + 0.5 * Ps[idx]) % Ps[idx]) - 0.5 * Ps[idx]
            starts.append(np.array([math.log(np.clip(Ps[idx], 2.1, 140.0)), float(np.clip(es[idx], 0.01, 0.95)), float(tp_w), float(np.clip(math.cos(incs[idx]), -0.99, 0.99)), float(ws[idx]), float(Os[idx]), math.log(float(np.clip(plxs[idx], 0.06, 2.5)))]))
        if q_sol:
            starts.append(q_sol[max(q_sol.keys())].copy())
        best_val, best_q = 1e18, starts[0]
        for st in starts:
            r1 = minimize(obj, st, args=(M2,), method="L-BFGS-B", bounds=bounds, options=dict(ftol=1e-9, maxiter=400))
            r2 = minimize(obj, r1.x, args=(M2,), method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-6, maxiter=2000))
            val, qx = (float(r2.fun), r2.x) if r2.fun < r1.fun else (float(r1.fun), r1.x)
            if val < best_val:
                best_val, best_q = val, qx
        raw[M2], q_sol[M2] = best_val, best_q

    for M2 in sorted(masses, reverse=True):
        nxt = [m for m in masses if m > M2]
        if nxt:
            r1 = minimize(obj, q_sol[min(nxt)], args=(M2,), method="L-BFGS-B", bounds=bounds, options=dict(ftol=1e-9, maxiter=400))
            r2 = minimize(obj, r1.x, args=(M2,), method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-6, maxiter=2000))
            val, qx = (float(r2.fun), r2.x) if r2.fun < r1.fun else (float(r1.fun), r1.x)
            if val < raw[M2]:
                raw[M2], q_sol[M2] = val, qx

    c_floor = min(raw.values())
    return {str(m): round(raw[m] - c_floor, 2) for m in sorted(raw)}


def profile_period_ladder(model: OrbitModel, periods=(5.0, 7.0, 10.0, 15.0, 25.0, 50.0, 100.0)) -> dict[str, float]:
    u = qmc.Sobol(2, scramble=True, seed=31).random_base2(10)
    raw = {}
    for P0 in periods:
        es = 0.96 * u[:, 0]
        tps = P0 * (u[:, 1] - 0.5)
        cs = model.solve(np.full(len(es), P0), es, tps)[0]
        best = float(np.min(cs))
        for idx in np.argsort(cs)[:4]:
            r = minimize(lambda q: float(model.solve(np.array([P0]), np.array([q[0]]), np.array([q[1]]))[0][0]),
                         [es[idx], tps[idx]], method="L-BFGS-B", bounds=[(0.0, 0.97), (-P0, P0)], options=dict(ftol=1e-9, maxiter=250))
            if r.fun < best:
                best = float(r.fun)
        raw[P0] = best
    cmin = min(raw.values())
    return {str(p): round(raw[p] - cmin, 2) for p in periods}


def luminous_companion_bounds() -> dict:
    """Exact photocenter apparent-mass ceilings for single MS star or close MS pair fainter than host,
    covering both a G8/K0 MS host (M1=0.88) and an evolved 4.5x-brighter subgiant (M1=1.15)."""
    alpha = 4.0
    def calc(m1, lum_boost):
        q_max = lum_boost ** (1.0 / alpha)
        qs = np.linspace(0.01, q_max, 2000)
        l1 = (qs**alpha) / lum_boost
        f1 = np.maximum(qs / (1.0 + qs) - l1 / (1.0 + l1), 0.0)
        m2_s = float(np.max(dark_mass((m1 * (1.0 + qs)) * (f1**3), m1)))

        mc_max = m1 * ((lum_boost * 0.5) ** (1.0 / alpha))
        mcs = np.linspace(0.01, mc_max, 2000)
        q2 = (2.0 * mcs) / m1
        l2 = (2.0 * ((mcs / m1) ** alpha)) / lum_boost
        f2 = np.maximum(q2 / (1.0 + q2) - l2 / (1.0 + l2), 0.0)
        m2_p = float(np.max(dark_mass((m1 * (1.0 + q2)) * (f2**3), m1)))
        return dict(single_ms_max_m2_app=round(m2_s, 3), pair_ms_max_m2_app=round(m2_p, 3))

    return dict(
        ms_host_0p88=calc(0.88, 1.0),
        default_subgiant_1p00_3p5L=calc(1.00, 3.5),
        evolved_subgiant_1p15_4p5L=calc(1.15, 4.5),
    )


def short_period_check(model: OrbitModel, long_chi2: float) -> dict:
    u = qmc.Sobol(3, scramble=True, seed=99).random_base2(14)
    P = 0.05 * (4.0 / 0.05) ** u[:, 0]
    e = 0.92 * u[:, 1]
    tp = P * (u[:, 2] - 0.5)
    c = np.concatenate([model.solve(P[i : i + 2048], e[i : i + 2048], tp[i : i + 2048])[0] for i in range(0, len(P), 2048)])
    best_val, best_P = 1e18, 1.0
    for idx in np.argsort(c)[:5]:
        r = minimize(lambda q: float(model.solve(np.array([math.exp(q[0])]), np.array([q[1]]), np.array([q[2]]))[0][0]),
                     [math.log(P[idx]), e[idx], tp[idx]], method="L-BFGS-B",
                     bounds=[(math.log(0.05), math.log(4.0)), (0.0, 0.96), (-4.0, 4.0)], options=dict(ftol=1e-8, maxiter=250))
        if r.fun < best_val:
            best_val, best_P = float(r.fun), math.exp(r.x[0])
    return dict(p_min_yr=0.05, p_max_yr=4.0, best_chi2=round(best_val, 2), best_p_yr=round(best_P, 3), delta_chi2_vs_long_orbit=round(best_val - long_chi2, 2))


def run_injections(m_all: OrbitModel, target_low95: float, target_med: float, n_trials: int = 80) -> dict:
    """Signal-strength-matched synthetic orbit injections (requiring Gaia-like dchi2 >= 200 to match
    the target's strong astrometric detection, with the fixed uncapped pre-Jacobian mask!)."""
    rng = np.random.default_rng(2026)
    _, plx_v, E, N, _ = m_all.raw
    out = {}
    for m_true in (1.4, 2.0, 2.5, 3.0):
        n_low_ge, n_med_ge = 0, 0
        meds, lows, dchi2s = [], [], []
        attempts = 0
        while len(meds) < n_trials and attempts < n_trials * 40:
            attempts += 1
            P_t = float(np.exp(rng.uniform(math.log(6.0), math.log(22.0))))
            e_t = float(rng.uniform(0.55, 0.88))
            tp_t = float(rng.uniform(-2.1, -1.0))  # periastron inside Gaia window
            ci_t = float(rng.uniform(-0.95, 0.95))
            w_t, O_t = float(rng.uniform(-np.pi, np.pi)), float(rng.uniform(-np.pi, np.pi))
            # Allow slightly closer plx for lower true masses so signal matches target's dchi2 >= 200
            plx_t = float(np.clip(rng.normal(0.52 if m_true <= 2.0 else 0.42, 0.12), 0.25, 0.95))
            a0_t = plx_t * ((m_true**3) / ((M1_DEFAULT + m_true) ** 2) * (P_t**2)) ** (1.0 / 3.0)
            ti_t = thiele_innes(a0_t, ci_t, w_t, O_t)
            EE = kepler_E(np.array([2.0 * np.pi * (m_all.t - tp_t) / P_t]), np.array([[e_t]]))[0]
            X, Y = np.cos(EE) - e_t, math.sqrt(1.0 - e_t * e_t) * np.sin(EE)
            y_syn = plx_v * (plx_t + PLX_BIAS) + ti_t[0] * (N @ X) + ti_t[1] * (E @ X) + ti_t[2] * (N @ Y) + ti_t[3] * (E @ Y) + rng.standard_normal(m_all.n_meas)
            syn_blocks = []
            r0 = 0
            for b in m_all.blocks:
                nr = len(b["y"])
                nb = dict(b)
                nb["y"] = y_syn[r0 : r0 + nr]
                syn_blocks.append(nb)
                r0 += nr
            ms = OrbitModel(syn_blocks)
            # Match target's strong astrometric detection (dchi2 >= 200)
            c_true = float(ms.solve(np.array([P_t]), np.array([e_t]), np.array([tp_t]))[0][0])
            dc2 = ms.chi2_single - c_true
            if dc2 < 200.0:
                continue
            ps = sample_posterior(ms, n_pow=14, n_draw=4, seed=500 + int(m_true * 100) + len(meds))
            lo, med = ps["companion_mass"][0], ps["companion_mass"][2]
            lows.append(lo); meds.append(med); dchi2s.append(dc2)
            if lo >= target_low95: n_low_ge += 1
            if med >= target_med: n_med_ge += 1
        out[str(m_true)] = dict(
            n_trials=len(meds),
            median_injected_dchi2=round(float(np.median(dchi2s)), 1) if dchi2s else 0.0,
            n_low95_ge_target=n_low_ge,
            n_med_ge_target=n_med_ge,
            median_recovered_m2=round(float(np.median(meds)), 3) if meds else 0.0,
            median_recovered_low95=round(float(np.median(lows)), 3) if lows else 0.0,
        )
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true", help="Re-download all data live from public archives before fitting")
    args = ap.parse_args()
    if args.fetch:
        if str(HERE) not in sys.path:
            sys.path.insert(0, str(HERE))
        import fetch_and_reduce
        fetch_and_reduce.main()

    t_start = time.time()
    gaia = pd.read_csv(HERE / "gaia_transits.csv")
    ground = pd.read_csv(HERE / "ground_positions.csv")
    comp = pd.read_csv(HERE / "comparison_stars.csv")
    phot = json.loads((HERE / "photometry_summary.json").read_text())
    ebv_val = float(phot["sandf_2011_ebv"]["mean"])
    a_g_dust = float(phot["sandf_2011_ebv"]["a_g_est"])

    avail_ground = [s for s in ("twomass", "ps1", "ztf") if len(ground) and (ground["survey"] == s).any()]
    use_all = tuple(["gaia"] + avail_ground)
    m_gaia = OrbitModel(build_blocks(gaia, ground, use=("gaia",)))
    m_all = OrbitModel(build_blocks(gaia, ground, use=use_all))
    m_no2m = OrbitModel(build_blocks(gaia, ground, use=tuple(["gaia"] + [s for s in avail_ground if s != "twomass"])))
    m_ground_only = OrbitModel(build_blocks(gaia, ground, use=tuple(avail_ground)))
    wide_shared = {k: dict(v, offset=15.0) for k, v in SHARED.items()}
    m_wide_off = OrbitModel(build_blocks(gaia, ground, use=use_all, shared_cfg=wide_shared))
    # Joint orbit + 3psi/5psi scan-angle harmonics model (directly tests astro_scanangle_sig35 = 8.0!)
    m_scan_joint = OrbitModel(build_blocks(gaia, ground, use=use_all, add_scan_nuisance=True))

    print(f"1/6 Fitting best orbits and exact-Jacobian posteriors ({use_all}, n_pow=17 primary)...", flush=True)
    go, gp = best_orbit(m_gaia), sample_posterior(m_gaia, n_pow=17, n_draw=4, a_g_dust=a_g_dust)
    ao, ap_post = best_orbit(m_all), sample_posterior(m_all, n_pow=17, n_draw=4, a_g_dust=a_g_dust)
    gaia_red_scale = math.sqrt(max(1.0, go["chi2_red"]))
    m_rescaled = OrbitModel(build_blocks(gaia, ground, use=use_all, gaia_err_scale=gaia_red_scale))

    seed_check = []
    for sd in (42, 101, 202, 303, 404):
        ps = sample_posterior(m_all, n_pow=17, n_draw=4, seed=sd, a_g_dust=a_g_dust)
        seed_check.append(dict(seed=sd, m2_025=ps["companion_mass"][0], m2_50=ps["companion_mass"][2], p_gt2=ps["prob_mass_above"]["2.0"], p_gt3=ps["prob_mass_above"]["3.0"]))

    print("2/6 Computing true global box-bounded fixed-M2 and fixed-P profile ladders...", flush=True)
    lad_all = profile_mass_ladder(m_all, m1=M1_DEFAULT)
    lad_subgiant = profile_mass_ladder(m_all, m1=1.15, use_photo_prior=True, a_g_dust=a_g_dust, mg_mean=4.05, mg_sig=0.40)
    lad_ms_k0v = profile_mass_ladder(m_all, m1=0.88, use_photo_prior=True, a_g_dust=a_g_dust, mg_mean=5.50, mg_sig=0.40)
    lad_gaia = profile_mass_ladder(m_gaia, m1=M1_DEFAULT)
    per_all = profile_period_ladder(m_all)
    per_gaia = profile_period_ladder(m_gaia)

    print("3/6 Computing null models (poly2-6, scan-angle, kink, physical dark lens, short periods)...", flush=True)
    alt_g = dict(
        orbit=go["chi2"], single=round(m_gaia.chi2_single, 2),
        scan_angle_35=round(m_gaia.scan_angle_chi2(), 2),
        kink=round(m_gaia.kink_chi2()[0], 2),
        dark_lens=m_gaia.microlens_chi2(u0_min=0.05, u0_max=15.0, orbit_chi2=go["chi2"]),
        dark_lens_u0_le3=m_gaia.microlens_chi2(u0_min=0.05, u0_max=3.0, orbit_chi2=go["chi2"]),
        **{f"poly{k}": round(m_gaia.poly_chi2(k), 2) for k in range(2, 7)},
    )
    alt_a = dict(
        orbit=ao["chi2"], single=round(m_all.chi2_single, 2),
        ground_only_single=round(m_ground_only.chi2_single, 2),
        ground_chi2_in_joint_orbit=round(sum(ao["chi2_by_block"].get(s, 0.0) for s in avail_ground), 2),
        kink=round(m_all.kink_chi2()[0], 2),
        dark_lens=m_all.microlens_chi2(u0_min=0.05, u0_max=15.0, orbit_chi2=ao["chi2"]),
        dark_lens_u0_le3=m_all.microlens_chi2(u0_min=0.05, u0_max=3.0, orbit_chi2=ao["chi2"]),
        **{f"poly{k}": round(m_all.poly_chi2(k), 2) for k in range(2, 7)},
    )
    sp = short_period_check(m_gaia, go["chi2"])

    print("4/6 Running ALL-51-visit LOVO jackknife + stress variants (incl. joint scan-angle, drop ccd>14, MS vs subgiant)...", flush=True)
    vids = group_visits(gaia["t_jyear"].to_numpy(float), gap_days=1.5)
    uv = np.unique(vids)
    lovo_list = []
    for v in uv:
        sub_g = gaia[vids != v].reset_index(drop=True)
        mv = OrbitModel(build_blocks(sub_g, ground, use=use_all))
        pv = sample_posterior(mv, n_pow=16, n_draw=4, seed=42, a_g_dust=a_g_dust)
        vt = gaia[vids == v]
        lovo_list.append(dict(
            visit_idx=int(v), t_yr=round(float(vt["t_jyear"].mean()), 4), n_transits=int(len(vt)),
            max_ccd_chi2=round(float(vt["ccd_chi2"].max()), 2), neff=pv["neff"],
            m2_025=pv["companion_mass"][0], m2_16=pv["companion_mass"][1],
            m2_50=pv["companion_mass"][2], m2_84=pv["companion_mass"][3],
            p_gt2=pv["prob_mass_above"]["2.0"], p_gt3=pv["prob_mass_above"]["3.0"],
        ))
    lovo_sorted = sorted(lovo_list, key=lambda x: x["m2_025"])

    F0, plx0, _, _, y0 = m_gaia.raw
    M5 = np.hstack([F0, plx0[:, None]])
    res5 = y0 - M5 @ np.linalg.lstsq(M5, y0, rcond=None)[0]
    v_c2 = np.array([float(np.sum(res5[vids == v] ** 2)) for v in uv])
    worst2 = set(uv[np.argsort(-v_c2)[:2]])
    p_drop2 = sample_posterior(OrbitModel(build_blocks(gaia[~np.isin(vids, list(worst2))].reset_index(drop=True), ground, use=use_all)), n_pow=16, n_draw=4, a_g_dust=a_g_dust)
    p_clean_ccd = sample_posterior(OrbitModel(build_blocks(gaia[gaia["ccd_chi2"] <= 14.0].reset_index(drop=True), ground, use=use_all)), n_pow=16, n_draw=4, a_g_dust=a_g_dust)
    p_odd = sample_posterior(OrbitModel(build_blocks(gaia.iloc[1::2].reset_index(drop=True), ground, use=use_all)), n_pow=16, n_draw=4, a_g_dust=a_g_dust)
    p_even = sample_posterior(OrbitModel(build_blocks(gaia.iloc[::2].reset_index(drop=True), ground, use=use_all)), n_pow=16, n_draw=4, a_g_dust=a_g_dust)
    p_after16p2 = sample_posterior(OrbitModel(build_blocks(gaia[gaia["t_jyear"] >= 2016.2].reset_index(drop=True), ground, use=use_all)), n_pow=16, n_draw=4, a_g_dust=a_g_dust)
    p_scan_joint = sample_posterior(m_scan_joint, n_pow=16, n_draw=4, a_g_dust=a_g_dust)
    p_rescaled = sample_posterior(m_rescaled, n_pow=16, n_draw=4, a_g_dust=a_g_dust)
    p_no2m = sample_posterior(m_no2m, n_pow=16, n_draw=4, a_g_dust=a_g_dust)
    p_wide = sample_posterior(m_wide_off, n_pow=16, n_draw=4, a_g_dust=a_g_dust)
    p_salp = sample_posterior(m_all, n_pow=16, n_draw=4, mass_prior_power=-2.3, a_g_dust=a_g_dust)
    p_subgiant = sample_posterior(m_all, n_pow=16, n_draw=4, m1_mean=1.15, m1_sig=0.12, use_photo_prior=True, a_g_dust=a_g_dust, mg_prior_mean=4.05, mg_prior_sig=0.40)
    p_ms_k0v = sample_posterior(m_all, n_pow=16, n_draw=4, m1_mean=0.88, m1_sig=0.08, use_photo_prior=True, a_g_dust=a_g_dust, mg_prior_mean=5.50, mg_prior_sig=0.40)

    def summarize(p):
        return dict(m2_025=p["companion_mass"][0], m2_16=p["companion_mass"][1], m2_50=p["companion_mass"][2], m2_84=p["companion_mass"][3],
                    p_gt2=p["prob_mass_above"]["2.0"], p_gt3=p["prob_mass_above"]["3.0"], prob_lt4p4=round(1.0 - p["prob_mass_above"]["4.4"], 5), P_50=p["period_yr"][2])

    variants = dict(
        all_data_default=summarize(ap_post),
        gaia_only=summarize(gp),
        joint_orbit_plus_scan_angle=summarize(p_scan_joint),
        gaia_errors_rescaled_by_redchi2=summarize(p_rescaled),
        drop_ccd_chi2_gt14=summarize(p_clean_ccd),
        gaia_ps1_ztf_no_2mass=summarize(p_no2m),
        wide_survey_offset_15mas=summarize(p_wide),
        drop_worst_1_visit=dict(
            m2_025=lovo_sorted[0]["m2_025"], m2_16=lovo_sorted[0]["m2_16"],
            m2_50=lovo_sorted[0]["m2_50"], m2_84=lovo_sorted[0]["m2_84"],
            p_gt2=lovo_sorted[0]["p_gt2"], p_gt3=lovo_sorted[0]["p_gt3"],
            neff=lovo_sorted[0]["neff"], dropped_t_yr=lovo_sorted[0]["t_yr"], dropped_max_ccd=lovo_sorted[0]["max_ccd_chi2"],
        ),
        drop_worst_2_visits=summarize(p_drop2),
        odd_gaia_transits=summarize(p_odd),
        even_gaia_transits=summarize(p_even),
        gaia_after_2016p2=summarize(p_after16p2),
        prior_salpeter_M_m2p3=summarize(p_salp),
        evolved_subgiant_1p15_MG4p05=summarize(p_subgiant),
        main_sequence_k0v_0p88_MG5p5=summarize(p_ms_k0v),
    )

    # Compute exact derived host properties in results.json (ZERO hand-copied values!)
    plx_50 = ap_post["parallax_mas"][2]
    d_kpc = 1.0 / plx_50
    pm_cat = float(phot["gaia_catalog"]["pm_mas_yr"])
    pm_orb = math.hypot(ao["pmra_mas_yr"], ao["pmdec_mas_yr"])
    derived_host = dict(
        distance_kpc=round(d_kpc, 3),
        distance_ly=int(round(d_kpc * 3261.56, -2)),
        bp_rp_0=round(float(phot["gaia_catalog"]["bp_rp"]) - 1.3 * ebv_val, 3),
        mg0=round(G_MAG - a_g_dust + 5.0 * math.log10(plx_50) - 10.0, 2),
        mk0=round(K_MAG - 0.35 * ebv_val + 5.0 * math.log10(plx_50) - 10.0, 2),
        v_tan_cat_kms=round(4.74047 * pm_cat / plx_50, 1),
        v_tan_mle_kms=round(4.74047 * pm_orb / plx_50, 1),
        w1_minus_w2=round(float(phot["catwise"]["W1mproPM"]) - float(phot["catwise"]["W2mproPM"]), 3),
        n_transits_ccd_chi2_gt14=int((gaia["ccd_chi2"] > 14.0).sum()),
        gaia_err_rescale_factor=round(gaia_red_scale, 3),
    )

    print("5/6 Running 320 signal-matched synthetic injections (dchi2 >= 200; n_pow=14, n_draw=4)...", flush=True)
    inj = run_injections(m_all, target_low95=ap_post["companion_mass"][0], target_med=ap_post["companion_mass"][2], n_trials=80)

    print("6/6 Writing results.json...", flush=True)
    out = dict(
        source_id=SOURCE_ID,
        ra_deg=RA_DEG, dec_deg=DEC_DEG, g_mag=G_MAG, k_mag=K_MAG,
        parallax_bias_mas=PLX_BIAS, m1_default_msun=M1_DEFAULT, m1_sig_msun=M1_SIG,
        surveys_used=list(use_all),
        search_trials=dict(dpm_blindspot_pool=SEARCH_DPM_POOL, dpm_screened=SEARCH_DPM_SCREENED),
        n_gaia_transits=int(len(gaia)),
        n_gaia_visits=int(len(uv)),
        max_gaia_ccd_chi2=round(float(gaia["ccd_chi2"].max()), 2),
        gaia_span_yr=[round(float(gaia["t_jyear"].min()), 4), round(float(gaia["t_jyear"].max()), 4)],
        n_ground_epochs=int(len(ground)),
        ground_counts={k: int(v) for k, v in ground["survey"].value_counts().items()},
        ground_span_yr=[round(float(ground["t_jyear"].min()), 4), round(float(ground["t_jyear"].max()), 4)],
        derived_host=derived_host,
        gaia_only_orbit=go,
        gaia_only_posterior=gp,
        all_orbit=ao,
        all_posterior=ap_post,
        seed_stability=seed_check,
        all_mass_ladder_positions=lad_all,
        all_mass_ladder_subgiant=lad_subgiant,
        all_mass_ladder_ms_k0v=lad_ms_k0v,
        gaia_only_mass_ladder_positions=lad_gaia,
        period_profile_all=per_all,
        period_profile_gaia_only=per_gaia,
        alternatives=dict(gaia_only=alt_g, all=alt_a),
        short_period_check=sp,
        lovo_jackknife_worst5=lovo_sorted[:5],
        variants=variants,
        luminous_companion=luminous_companion_bounds(),
        injections=inj,
        comparison_stars=dict(
            count=int(len(comp)),
            median_chi2_gain=round(float(comp["chi2_gain"].median()), 2),
            max_chi2_gain=round(float(comp["chi2_gain"].max()), 2),
        ),
        photometry_and_catalog=phot,
        runtime_sec=round(time.time() - t_start, 1),
    )
    (HERE / "results.json").write_text(json.dumps(out, indent=2) + "\n")
    print(f"Done in {out['runtime_sec']}s -> {HERE / 'results.json'}")
    print(f"  All ({use_all}): chi2 {ao['single_star_chi2']} -> {ao['chi2']} (red={ao['chi2_red']}), P={ap_post['period_yr'][2]} ({ap_post['period_yr'][1]}-{ap_post['period_yr'][3]}) yr")
    print(f"  M2 = {ap_post['companion_mass'][2]} ({ap_post['companion_mass'][1]}-{ap_post['companion_mass'][3]}) Msun, floor={ap_post['companion_mass'][0]} (5-seed: {min(x['m2_025'] for x in seed_check)}-{max(x['m2_025'] for x in seed_check)}), P(>2)={ap_post['prob_mass_above']['2.0']}, P(>3)={ap_post['prob_mass_above']['3.0']}")
    print(f"  Joint+ScanAngle: {variants['joint_orbit_plus_scan_angle']}")
    print(f"  Drop ccd>14: {variants['drop_ccd_chi2_gt14']} | After 2016.2: {variants['gaia_after_2016p2']}")
    print(f"  Subgiant vs K0V MS: {variants['evolved_subgiant_1p15_MG4p05']} vs {variants['main_sequence_k0v_0p88_MG5p5']}")
    print(f"  Profile ladder: {lad_all} | Dark lens: {alt_a['dark_lens']}")
    print(f"  Signal-matched injections: {inj}")


if __name__ == "__main__":
    main()
