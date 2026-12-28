"""Astrometric orbit and dark-companion analysis of Gaia DR4 495715027840552192.

Fits single-star, scan-angle, smooth-polynomial (orders 2-6), sudden-kink, dark foreground
gravitational lens, and Keplerian orbit models to Gaia DR4 along-scan epoch astrometry
(2014.9-2020.0) combined with frame-tied Pan-STARRS1 DR2 (2012-2014) and ZTF (2018-2026)
positions. Computes:
  - Full Bayesian posteriors (uncapped Sobol quasi-Monte Carlo + conditional linear Gaussian
    draws) for all data, Gaia only, Gaia+PS1, and Gaia+ZTF
  - True fixed-M2 profile-likelihood chi-squared ladder (profiling over P, e, tp, i, w, O, plx)
  - Short-period uniqueness scan (P = 0.05-4.0 yr) and leave-worst-2-visits-out test
  - Data-subset stress tests (odd/even transits, drop first/last 0.9 yr, Gaia after 2016.0 and
    2016.2, inflated errors, steep M^-2.3 and linear priors, faint metal-poor 0.75 Msun host)
  - Null-model comparison (scan-angle harmonics, polynomials order 2-6, sudden kink, dark lens)
  - Exact luminous-companion photocenter bounds (unevolved MS and turnoff host; single star & pair)
  - Conditioned synthetic orbit injection-recovery calibration (80 trials each at 1.4, 2.0, 2.5, 3.0 Msun)
  - Radial-velocity forecast for spectroscopic follow-up in 2027-2030
  - Comparison-star Gaia orbit-gain summary and photometry/SED summary

Requires numpy, scipy, and pandas. Runs offline from the bundled reduced CSVs in ~2 minutes:
    python3 -I findings/code/gaia-dr4-495715027840552192-dark-companion/reproduce.py
Pass --fetch to re-download and re-reduce all data live from public ESA, MAST, IRSA, and VizieR archives.
"""
from __future__ import annotations

import json
import math
import os
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import qmc

HERE = Path(__file__).resolve().parent
T0 = 2017.5
G_MAG = 17.6645
PLX_BIAS = -0.05508  # Gaia DR4 tentative_parallax_bias for source 495715027840552192
M1_DEFAULT = 1.05    # F9/G0 main-sequence / turnoff host mass (Msun)
M1_SIGMA = 0.10      # Gaussian host-mass uncertainty (Msun)

# Calibrated shared survey covariance floors (mas) from held-out field control stars
SHARED = {
    "ps1": {"offset": 3.5, "night": 4.0, "season": 2.5},
    "ztf": {"offset": 3.5, "night": 8.0, "season": 2.5, "season_band": 2.0},
}


def kepler_E(M: np.ndarray, e: np.ndarray) -> np.ndarray:
    M = (M + np.pi) % (2.0 * np.pi) - np.pi
    E = M + np.sign(M) * 0.85 * e
    for _ in range(30):
        se, ce = np.sin(E), np.cos(E)
        f = E - e * se - M
        g = 1.0 - e * ce
        step = f / g
        step = f / (g - 0.5 * step * e * se)
        E = E - step
        if float(np.max(np.abs(step))) < 1e-11:
            break
    return E


def elements(b: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """From [plx, A, B, F, G] (A,F=North, B,G=East) return (a0_mas, inc_rad, omega_rad, Omega_rad)."""
    A, B, F, G = b[..., 1], b[..., 2], b[..., 3], b[..., 4]
    u = 0.5 * np.hypot(A + G, B - F)
    v = 0.5 * np.hypot(A - G, B + F)
    a0 = u + v
    cos_i = np.clip((u * u - v * v) / np.maximum(a0 * a0, 1e-30), -1.0, 1.0)
    inc = np.arccos(cos_i)
    w_plus_O = np.arctan2(B - F, A + G)
    # Standard Thiele-Innes inversion:
    # A+G = a(1+cos i) cos(w+O), B-F = a(1+cos i) sin(w+O)
    # A-G = a(1-cos i) cos(w-O), B+F = -a(1-cos i) sin(w-O)
    w_m_O = np.arctan2(-(B + F), A - G)
    omega = 0.5 * (w_plus_O + w_m_O)
    Omega = 0.5 * (w_plus_O - w_m_O)
    return a0, inc, omega, Omega


def thiele_innes(a0: float, cos_i: float, w: float, O: float) -> np.ndarray:
    cw, sw, cO, sO = math.cos(w), math.sin(w), math.cos(O), math.sin(O)
    A = a0 * (cw * cO - sw * sO * cos_i)
    B = a0 * (cw * sO + sw * cO * cos_i)
    F = a0 * (-sw * cO - cw * sO * cos_i)
    G = a0 * (-sw * sO + cw * cO * cos_i)
    return np.array([A, B, F, G], dtype=float)


def dark_mass(fm: np.ndarray, m1: np.ndarray | float) -> np.ndarray:
    fm = np.maximum(np.asarray(fm, float), 1e-12)
    m = (fm + m1) ** 2 / fm
    for _ in range(40):
        m = m - (m**3 - fm * (m1 + m) ** 2) / (3.0 * m * m - 2.0 * fm * (m1 + m))
    return m


def build_blocks(
    gaia_df: pd.DataFrame,
    ground_df: pd.DataFrame,
    use: tuple[str, ...] = ("gaia", "ps1", "ztf"),
    gaia_scale: float = 1.0,
    ground_scale: float = 1.0,
) -> list[dict]:
    blocks = []
    if "gaia" in use:
        ang = np.radians(gaia_df["scan_angle_deg"].to_numpy(float))
        s, c = np.sin(ang), np.cos(ang)
        tg = gaia_df["t_jyear"].to_numpy(float) - T0
        blocks.append(
            dict(
                name="gaia",
                t=tg,
                y=gaia_df["w_mas"].to_numpy(float),
                F=np.column_stack([s, c, tg * s, tg * c]),
                plx=gaia_df["parallax_factor"].to_numpy(float),
                east=s,
                north=c,
                sig=gaia_scale * gaia_df["sig_mas"].to_numpy(float),
                U=np.zeros((len(gaia_df), 1)),
            )
        )
    if len(ground_df) > 0:
        for srv in use:
            if srv == "gaia":
                continue
            q = ground_df[ground_df["survey"] == srv].reset_index(drop=True)
            if len(q) == 0:
                continue
            n = len(q)
            t = q["t_jyear"].to_numpy(float) - T0
            o, z = np.ones(n), np.zeros(n)
            sh = SHARED[srv]
            U_cols = [np.r_[o * sh["offset"], z], np.r_[z, o * sh["offset"]]]
            if "night" in sh and "night" in q.columns:
                for k in sorted(set(q["night"])):
                    m = (q["night"] == k).to_numpy(float) * sh["night"]
                    if m.any():
                        U_cols += [np.r_[m, z], np.r_[z, m]]
            for sea in sorted(set(q["season"])):
                m = (q["season"] == sea).to_numpy(float) * sh["season"]
                if m.any():
                    U_cols += [np.r_[m, z], np.r_[z, m]]
            if "season_band" in sh and "band" in q.columns:
                for sea in sorted(set(q["season"])):
                    for bd in sorted(set(q["band"])):
                        m = ((q["season"] == sea) & (q["band"] == bd)).to_numpy(float) * sh["season_band"]
                        if m.any():
                            U_cols += [np.r_[m, z], np.r_[z, m]]
            blocks.append(
                dict(
                    name=srv,
                    t=np.r_[t, t],
                    y=np.r_[q["x_mas"].to_numpy(float), q["y_mas"].to_numpy(float)],
                    F=np.column_stack([np.r_[o, z], np.r_[z, o], np.r_[t, z], np.r_[z, t]]),
                    plx=np.r_[q["pa"].to_numpy(float), q["pd"].to_numpy(float)],
                    east=np.r_[o, z],
                    north=np.r_[z, o],
                    sig=ground_scale * np.tile(q["sig_mas"].to_numpy(float), 2),
                    U=np.column_stack(U_cols),
                )
            )
    return blocks


class OrbitModel:
    """Cholesky-whitened QR-projected variable-projection astrometric model."""

    def __init__(self, blocks: list[dict]):
        parts = []
        self.blocks = blocks
        for b in blocks:
            C = np.diag(b["sig"] ** 2) + b["U"] @ b["U"].T
            L = np.linalg.cholesky(C)
            tu, inv = np.unique(b["t"], return_inverse=True)
            S = np.zeros((len(inv), len(tu)))
            S[np.arange(len(inv)), inv] = 1.0
            M = np.column_stack([b["F"], b["plx"], S * b["east"][:, None], S * b["north"][:, None], b["y"]])
            parts.append((tu, np.linalg.solve(L, M)))

        self.names = [b["name"] for b in blocks]
        self.edges = np.cumsum([0] + [len(R) for _, R in parts])
        self.n_obs = int(self.edges[-1])
        self.t = np.concatenate([tu for tu, _ in parts])
        E = np.zeros((self.n_obs, len(self.t)))
        N = np.zeros((self.n_obs, len(self.t)))
        j = 0
        for (tu, R), i0 in zip(parts, self.edges):
            nt = len(tu)
            E[i0 : i0 + len(R), j : j + nt] = R[:, 5 : 5 + nt]
            N[i0 : i0 + len(R), j : j + nt] = R[:, 5 + nt : 5 + 2 * nt]
            j += nt

        F = np.concatenate([R[:, :4] for _, R in parts])
        plx = np.concatenate([R[:, 4] for _, R in parts])
        y = np.concatenate([R[:, -1] for _, R in parts])
        self.raw = (F, plx, E, N, y)

        Q = np.linalg.qr(F)[0]
        plx_p = plx - Q @ (Q.T @ plx)
        E_p = E - Q @ (Q.T @ E)
        N_p = N - Q @ (Q.T @ N)
        y_p = y - Q @ (Q.T @ y)

        self.yy = float(y_p @ y_p)
        self.pp = float(plx_p @ plx_p)
        self.yp = float(y_p @ plx_p)
        self.chi2_single = self.yy - (self.yp**2) / self.pp
        self.NN, self.EE, self.NE = N_p.T @ N_p, E_p.T @ E_p, N_p.T @ E_p
        self.pN, self.pE = N_p.T @ plx_p, E_p.T @ plx_p
        self.yN, self.yE = N_p.T @ y_p, E_p.T @ y_p

    def xy(self, P: np.ndarray, e: np.ndarray, tp: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        P_c = np.atleast_1d(np.asarray(P, float))[:, None]
        e_c = np.atleast_1d(np.asarray(e, float))[:, None]
        tp_c = np.atleast_1d(np.asarray(tp, float))[:, None]
        E = kepler_E(2.0 * np.pi * (self.t[None, :] - tp_c) / P_c, e_c)
        return np.cos(E) - e_c, np.sqrt(1.0 - e_c * e_c) * np.sin(E)

    def normal(self, P: np.ndarray, e: np.ndarray, tp: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        X, Y = self.xy(P, e, tp)
        J = len(X)
        H = np.empty((J, 5, 5))
        r = np.empty((J, 5))
        H[:, 0, 0] = self.pp
        r[:, 0] = self.yp
        XN_N, XN_E, XE_E = X @ self.NN, X @ self.NE, X @ self.EE
        YN_N, YN_E, YE_E = Y @ self.NN, Y @ self.NE, Y @ self.EE
        H[:, 0, 1] = H[:, 1, 0] = X @ self.pN
        H[:, 0, 2] = H[:, 2, 0] = X @ self.pE
        H[:, 0, 3] = H[:, 3, 0] = Y @ self.pN
        H[:, 0, 4] = H[:, 4, 0] = Y @ self.pE
        r[:, 1], r[:, 2], r[:, 3], r[:, 4] = X @ self.yN, X @ self.yE, Y @ self.yN, Y @ self.yE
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

    def solve(self, P: np.ndarray, e: np.ndarray, tp: np.ndarray):
        H, r = self.normal(P, e, tp)
        b = np.linalg.solve(H, r[..., None])[..., 0]
        chi2 = self.yy - np.einsum("ij,ij->i", r, b)
        chi2[~np.isfinite(chi2) | (chi2 < -1e-6)] = 1e12
        return chi2, b, H

    def chi2_by_block(self, P: float, e: float, tp: float) -> dict[str, float]:
        F, plx, E, N, y = self.raw
        X, Y = self.xy(np.array([P]), np.array([e]), np.array([tp]))
        _, b, _ = self.solve(np.array([P]), np.array([e]), np.array([tp]))
        b0 = b[0]
        z = y - plx * b0[0] - E @ (b0[2] * X[0] + b0[4] * Y[0]) - N @ (b0[1] * X[0] + b0[3] * Y[0])
        z = z - F @ np.linalg.lstsq(F, z, rcond=None)[0]
        return {n: round(float(z[i:j] @ z[i:j]), 2) for n, i, j in zip(self.names, self.edges, self.edges[1:])}

    def poly_chi2(self, order: int) -> float:
        """Whitened smooth 2D polynomial of degree `order` (plus parallax) across all blocks in the model."""
        F, plx, E, N, y = self.raw
        cols = [F, plx[:, None]]
        for k in range(2, order + 1):
            tk = (self.t / 4.0) ** k
            cols.append((E @ tk)[:, None])
            cols.append((N @ tk)[:, None])
        M = np.hstack(cols)
        b = np.linalg.lstsq(M, y, rcond=None)[0]
        r = y - M @ b
        return float(r @ r)

    def kink_chi2(self) -> tuple[float, float]:
        """Whitened sudden proper-motion change (8 parameters) across all blocks."""
        F, plx, E, N, y = self.raw
        best_c, best_t = 1e18, 0.0
        for tk in np.linspace(-2.5, 2.3, 49):
            dp = np.maximum(0.0, self.t - tk)
            M = np.hstack([F, plx[:, None], (E @ dp)[:, None], (N @ dp)[:, None]])
            b = np.linalg.lstsq(M, y, rcond=None)[0]
            r = y - M @ b
            c2 = float(r @ r)
            if c2 < best_c:
                best_c, best_t = c2, float(tk + T0)
        return best_c, best_t

    def microlens_chi2(self) -> dict:
        """Whitened dark foreground point-lens astrometric microlensing model (9 parameters):
        Delta_theta(t) = theta_E * u(t) / (u(t)^2 + 2), where u(t) = (tau * cos(pa) - u0 * sin(pa),
        tau * sin(pa) + u0 * cos(pa)) with tau = (t - t0) / tE. Linear in (pos, pm, plx, theta_E_x, theta_E_y)
        at fixed (t0, tE, u0) using two orthogonal basis components u_par/(u^2+2) and u_perp/(u^2+2)."""
        F, plx, E, N, y = self.raw

        def eval_lens(t0: float, log_tE: float, u0: float) -> float:
            tE = math.exp(np.clip(log_tE, -4.0, 3.0))
            if not (0.03 < tE < 15.0) or not (0.05 < u0 < 15.0) or not (-4.0 < t0 < 3.5):
                return 1e9
            tau = (self.t - t0) / tE
            denom = tau * tau + u0 * u0 + 2.0
            f1 = tau / denom
            f2 = u0 / denom
            # Exact point-lens deflection along arbitrary trajectory angle phi is a linear combination of:
            # East:  theta_E * (cos(phi)*f1 - sin(phi)*f2)
            # North: theta_E * (sin(phi)*f1 + cos(phi)*f2)
            # -> linear in (c_E = theta_E cos phi, c_N = theta_E sin phi) with shared amplitude!
            # Basis 1 (c_E): E@f1 + N@(-f2) ; Basis 2 (c_N): E@f2 + N@f1  (also check opposite handedness!)
            best = 1e18
            for sgn in (1.0, -1.0):
                b1 = E @ f1 - sgn * (N @ f2)
                b2 = sgn * (E @ f2) + N @ f1
                M = np.hstack([F, plx[:, None], b1[:, None], b2[:, None]])
                coef = np.linalg.lstsq(M, y, rcond=None)[0]
                r = y - M @ coef
                c2 = float(r @ r)
                if c2 < best:
                    best = c2
            return best

        # Coarse grid + Nelder-Mead polish
        best = (1e18, 0.0, 0.0, 1.0)
        for t0 in np.linspace(-2.5, 1.0, 15):
            for ltE in np.linspace(math.log(0.15), math.log(4.0), 10):
                for u0 in (0.3, 0.8, 1.8, 3.5):
                    c2 = eval_lens(float(t0), float(ltE), float(u0))
                    if c2 < best[0]:
                        best = (c2, float(t0), float(ltE), float(u0))
        res = minimize(lambda x: eval_lens(x[0], x[1], x[2]), [best[1], best[2], best[3]], method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-4, maxiter=800))
        return dict(chi2=round(float(res.fun), 2), t0_yr=round(float(res.x[0] + T0), 3), tE_yr=round(float(math.exp(res.x[1])), 3), u0=round(float(res.x[2]), 3))


def best_orbit(model: OrbitModel) -> dict:
    """Multi-start Nelder-Mead best fit from a coarse Sobol scan."""
    u = qmc.Sobol(3, scramble=True, seed=7).random_base2(13)
    P = 2.0 * (80.0 / 2.0) ** u[:, 0]
    e = 0.95 * u[:, 1]
    tp = P * (u[:, 2] - 0.5)
    c_all = np.concatenate([model.solve(P[i : i + 2048], e[i : i + 2048], tp[i : i + 2048])[0] for i in range(0, len(P), 2048)])
    starts = np.argsort(c_all)[:6]
    best = None
    for idx in starts:
        q = np.array([math.log(P[idx]), e[idx], tp[idx]])
        for _ in range(2):
            m = minimize(
                lambda x: float(model.solve(np.array([math.exp(x[0])]), np.array([x[1]]), np.array([x[2]]))[0][0])
                if (1.5 < math.exp(x[0]) < 200.0 and 0.0 <= x[1] < 0.98)
                else 1e9,
                q,
                method="Nelder-Mead",
                options=dict(xatol=1e-6, fatol=1e-6, maxiter=1500),
            )
            q = m.x
        cand = (float(m.fun), float(math.exp(q[0])), float(q[1]), float(q[2]))
        if best is None or cand[0] < best[0]:
            best = cand
    chi2, P_b, e_b, tp_b = best
    _, b, H = model.solve(np.array([P_b]), np.array([e_b]), np.array([tp_b]))
    a0, inc, om, Om = elements(b)
    plx_raw = float(b[0, 0])
    plx_corr = plx_raw - PLX_BIAS
    plx_err = float(np.linalg.inv(H[0])[0, 0] ** 0.5)
    fm = float((a0[0] / plx_corr) ** 3 / (P_b**2)) if plx_corr > 0 else float("nan")
    m2 = float(dark_mass(fm, M1_DEFAULT)) if np.isfinite(fm) else float("nan")
    return dict(
        single_star_chi2=round(model.chi2_single, 2),
        chi2=round(chi2, 2),
        n_obs=model.n_obs,
        dof=model.n_obs - 12,
        chi2_red=round(chi2 / max(model.n_obs - 12, 1), 3),
        period_yr=round(P_b, 3),
        eccentricity=round(e_b, 4),
        periastron_yr=round(T0 + ((tp_b + 0.5 * P_b) % P_b - 0.5 * P_b), 3),
        a0_mas=round(float(a0[0]), 3),
        inclination_deg=round(float(np.degrees(inc[0])), 2),
        omega_deg=round(float(np.degrees(om[0])), 2),
        Omega_deg=round(float(np.degrees(Om[0])), 2),
        parallax_mas=round(plx_corr, 4),
        parallax_err=round(plx_err, 4),
        mass_function=round(fm, 3),
        companion_mass_m1_105=round(m2, 3),
        chi2_by_block=model.chi2_by_block(P_b, e_b, tp_b),
        _raw_q=(P_b, e_b, tp_b, b[0].tolist()),
    )


def sample_posterior(
    model: OrbitModel,
    m1_mean: float = M1_DEFAULT,
    m1_sig: float = M1_SIGMA,
    prior_mode: str = "log_m2",
    k_pow: int = 16,
    each: int = 8,
    seed: int = 42,
    use_photo_prior: bool = False,
    photo_mg_mean: float = 4.2,
    photo_mg_sig: float = 0.5,
) -> dict:
    """Importance-weighted posterior over P in [2, 120] yr, e in [0, 0.96], phase, and linear params."""
    u = qmc.Sobol(3, scramble=True, seed=seed).random_base2(k_pow)
    rng = np.random.default_rng(seed + 1)
    P = 2.0 * (120.0 / 2.0) ** u[:, 0]
    e = 0.96 * u[:, 1]
    phi = 2.0 * np.pi * u[:, 2]
    tp = P * (phi / (2.0 * np.pi) - 0.5)

    c_l, b_l, H_l = [], [], []
    for i in range(0, len(P), 2048):
        c, b, H = model.solve(P[i : i + 2048], e[i : i + 2048], tp[i : i + 2048])
        c_l.append(c); b_l.append(b); H_l.append(H)
    chi2 = np.concatenate(c_l)
    b = np.concatenate(b_l)
    H = np.concatenate(H_l)

    cmin = float(np.min(chi2))
    # Keep ALL eligible grid points within delta-chi2 < 28 (no cap/truncation)
    ok = np.flatnonzero(chi2 < cmin + 28.0)

    covs = np.linalg.pinv(H[ok], rcond=1e-10)
    evals, evecs = np.linalg.eigh(covs)
    evals = np.clip(evals, 0.0, None)
    z = rng.standard_normal((len(ok), each, 5))
    bd = (b[ok][:, None, :] + np.einsum("nij,nkj->nki", evecs * np.sqrt(evals)[:, None, :], z)).reshape(-1, 5)
    Pd = np.repeat(P[ok], each)
    ed = np.repeat(e[ok], each)
    tpd = np.repeat(tp[ok], each)

    # Exact marginalization over linear parameters uses -0.5*(chi2 + log|H|),
    # transformed from flat (A,B,F,G) to isotropic orientation & chosen M2 prior via exact Jacobian
    sign, logdet = np.linalg.slogdet(H[ok])
    lw = np.repeat(-0.5 * (chi2[ok] + logdet), each)

    plx = bd[:, 0] - PLX_BIAS
    a0, inc, om, Om = elements(bd)
    m1_draw = np.clip(rng.normal(m1_mean, m1_sig, len(plx)), 0.65, 1.50) if m1_sig > 0 else np.full(len(plx), m1_mean)
    valid = (plx > 0.03) & np.isfinite(a0) & (a0 > 0) & (np.sin(inc) > 1e-4)

    a0_v, inc_v, om_v, plx_v, P_v, e_v, tp_v, m1_v = (
        a0[valid], inc[valid], om[valid], plx[valid], Pd[valid], ed[valid], tpd[valid], m1_draw[valid]
    )
    fm_v = (a0_v / plx_v) ** 3 / (P_v**2)
    m2_v = dark_mass(fm_v, m1_v)
    si_v = np.sin(inc_v)

    # Exact Jacobian from (A, B, F, G) -> (ln M2, cos i, omega, Omega) at fixed P, plx:
    # d(A,B,F,G)/d(a0, cos i, w, O) = a0^3 * sin^2(i), and da0/d(ln M2) = a0 * (M2 + 3 M1) / (3 (M1 + M2))
    # Therefore Jacobian factor in density is (M1 + M2) / ((M2 + 3 M1) * a0^4 * sin^2(i))
    with np.errstate(all="ignore"):
        jac = np.log((m1_v + m2_v) / ((m2_v + 3.0 * m1_v) * (a0_v**4) * (si_v**2)))
        lw_v = lw[valid] + jac
        if prior_mode == "log_m2":
            pass  # flat in ln M2
        elif prior_mode == "salpeter_m2p3":
            lw_v = lw_v - 1.3 * np.log(m2_v)  # dN/dM ~ M^-2.3 => dN/d(ln M) ~ M^-1.3
        elif prior_mode == "linear_m2":
            lw_v = lw_v + np.log(m2_v)
        elif prior_mode == "inv_P":
            # El-Badry/OpenOrbit profiled style: flat in 1/P, no TI Jacobian
            lw_v = np.repeat(-0.5 * (chi2[ok] - cmin), each)[valid] - np.log(P_v)

        if use_photo_prior:
            # Independent S&F 2011 dust + assumed M_G prior (A_G = 0.96)
            mg_v = G_MAG - 0.96 + 5.0 * np.log10(plx_v) - 10.0
            lw_v = lw_v - 0.5 * ((mg_v - photo_mg_mean) / photo_mg_sig) ** 2

    lw_v[(m2_v < 0.05) | (m2_v > 200.0) | ~np.isfinite(lw_v)] = -np.inf
    w = np.exp(lw_v - np.max(lw_v))
    w /= np.sum(w)

    def wq(arr: np.ndarray, qs=(0.025, 0.16, 0.50, 0.84, 0.975)) -> list[float]:
        idx = np.argsort(arr)
        return [round(float(x), 4) for x in np.interp(qs, np.cumsum(w[idx]), arr[idx])]

    # Compute predicted RV semi-amplitude K1 and 2027-2030 RV changes
    def rv_at(year: float) -> np.ndarray:
        E = kepler_E(2.0 * np.pi * (year - T0 - tp_v) / P_v, e_v)
        return (
            2.0 * np.pi * 4.740470463 * (a0_v / plx_v) * si_v / P_v
            * (-np.sin(E) * np.sin(om_v) + np.sqrt(1.0 - e_v * e_v) * np.cos(E) * np.cos(om_v))
            / (1.0 - e_v * np.cos(E))
        )

    K1 = 2.0 * np.pi * 4.740470463 * (a0_v / plx_v) * si_v / (P_v * np.sqrt(1.0 - e_v * e_v))
    rv27 = rv_at(2027.0)
    drv1 = np.abs(rv_at(2028.0) - rv27)
    drv2 = np.abs(rv_at(2029.0) - rv27)
    drv3 = np.abs(rv_at(2030.0) - rv27)

    # Next periastron after 2020.0
    tp_abs = T0 + tp_v
    nxt = tp_abs + np.ceil((2020.0 - tp_abs) / P_v) * P_v
    last_p = nxt - P_v

    # Highest-weight MAP draw inside [2, 120] yr for clean mass-ladder initialization & representative orbit plotting
    imap = int(np.argmax(w))
    map_q = (float(P_v[imap]), float(e_v[imap]), float(tp_v[imap]), bd[valid][imap].tolist())

    return dict(
        percentiles=[2.5, 16, 50, 84, 97.5],
        effective_draws=round(float(1.0 / (w @ w)), 1),
        _map_q=map_q,
        map_orbit=dict(
            period_yr=round(float(P_v[imap]), 3),
            eccentricity=round(float(e_v[imap]), 4),
            periastron_yr=round(float(last_p[imap]), 3),
            a0_mas=round(float(a0_v[imap]), 3),
            parallax_mas=round(float(plx_v[imap]), 4),
            companion_mass=round(float(m2_v[imap]), 3),
        ),
        period_yr=wq(P_v),
        eccentricity=wq(e_v),
        last_periastron_yr=wq(last_p),
        next_periastron_yr=wq(nxt),
        a0_mas=wq(a0_v),
        inclination_deg=wq(np.degrees(inc_v)),
        parallax_mas=wq(plx_v),
        distance_kpc=wq(1.0 / plx_v),
        mass_function=wq(fm_v),
        companion_mass=wq(m2_v),
        semi_major_axis_au=wq(((m1_v + m2_v) * P_v**2) ** (1.0 / 3.0)),
        periastron_au=wq(((m1_v + m2_v) * P_v**2) ** (1.0 / 3.0) * (1.0 - e_v)),
        prob_mass_above={
            "2.0": round(float(w[m2_v > 2.0].sum()), 5),
            "2.5": round(float(w[m2_v > 2.5].sum()), 5),
            "3.0": round(float(w[m2_v > 3.0].sum()), 5),
            "4.4": round(float(w[m2_v > 4.4].sum()), 5),
            "5.0": round(float(w[m2_v > 5.0].sum()), 5),
            "8.0": round(float(w[m2_v > 8.0].sum()), 5),
        },
        rv_half_range_kms=wq(K1),
        rv_change_2027_2028_kms=wq(drv1),
        rv_change_2027_2029_kms=wq(drv2),
        rv_change_2027_2030_kms=wq(drv3),
        prob_drv_gt2_1yr=round(float(w[drv1 > 2.0].sum()), 4),
        prob_drv_gt2_2yr=round(float(w[drv2 > 2.0].sum()), 4),
        prob_drv_gt5_2yr=round(float(w[drv2 > 5.0].sum()), 4),
    )


def profile_mass_ladder(model: OrbitModel, post_info: dict, masses=(1.4, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0, 12.0, 16.0, 25.0), m1: float = M1_DEFAULT, use_photo_prior: bool = False) -> dict[str, float]:
    """True fixed-M2 profile likelihood: hold M2 fixed and minimize chi2 over (P, e, tp, cos i, w, O, plx)."""
    # Start cleanly from the posterior MAP sample (inside [2, 120] yr, never on a boundary)
    P0, e0, tp0, b0 = post_info["_map_q"]
    a0, inc0, w0, O0 = elements(np.array([b0]))
    plx0 = max(b0[0] - PLX_BIAS, 0.1)
    q_init = np.array([
        math.log(np.clip(P0, 3.0, 80.0)),
        -math.log(0.97 / np.clip(e0, 0.05, 0.92) - 1.0),
        tp0,
        math.atanh(np.clip(math.cos(inc0[0]), -0.95, 0.95)),
        float(w0[0]),
        float(O0[0]),
        math.log(plx0),
    ])

    def obj(q, M2):
        P = math.exp(np.clip(q[0], -2.0, 6.0))
        if not (1.5 < P < 250.0):
            return 1e9
        e = 0.97 / (1.0 + math.exp(-np.clip(q[1], -15.0, 15.0)))
        plx_corr = math.exp(np.clip(q[6], -4.0, 2.0))
        if not (0.04 < plx_corr < 5.0):
            return 1e9
        a = plx_corr * ((M2**3) / ((m1 + M2) ** 2) * (P**2)) ** (1.0 / 3.0)
        ti = thiele_innes(a, math.tanh(np.clip(q[3], -5.0, 5.0)), q[4], q[5])
        b_vec = np.r_[plx_corr + PLX_BIAS, ti]
        H, r = model.normal(np.array([P]), np.array([e]), np.array([q[2]]))
        c2 = float(model.yy - 2.0 * (r[0] @ b_vec) + b_vec @ H[0] @ b_vec)
        if use_photo_prior:
            mg = G_MAG - 0.96 + 5.0 * math.log10(plx_corr) - 10.0
            c2 += ((mg - 4.2) / 0.5) ** 2
        return c2

    raw = {}
    dn = [m for m in sorted(masses, reverse=True) if m <= 10.0]
    up = [m for m in sorted(masses) if m > 10.0]
    q_10 = q_init.copy()
    for seq_i, seq in enumerate((dn, up)):
        q_cur = q_init.copy() if seq_i == 0 else q_10.copy()
        for M2 in seq:
            best_m = (1e18, q_cur)
            for trial in range(3):
                v = q_cur if trial == 0 else q_cur + np.random.default_rng(int(M2 * 100) + trial).normal(0, [0.15, 0.25, 0.2, 0.2, 0.2, 0.2, 0.08])
                for _ in range(2):
                    r = minimize(obj, v, args=(M2,), method="Powell", options=dict(xtol=1e-4, ftol=1e-6, maxiter=3000))
                    v = r.x
                if r.fun < best_m[0]:
                    best_m = (float(r.fun), v)
            raw[M2] = best_m[0]
            q_cur = best_m[1]
            if M2 == 10.0:
                q_10 = q_cur.copy()
    c_floor = min(raw.values())
    assert c_floor < 1e6, f"Mass ladder failed to converge: {raw}"
    return {str(m): round(raw[m] - c_floor, 2) for m in sorted(raw)}


def luminous_companion_bounds(m1: float = M1_DEFAULT) -> dict:
    """Exact maximum apparent astrometric mass M2_app achievable by a luminous MS companion (single or equal-mass pair)
    fainter than the visible primary (L_comp <= L_1), assuming L ~ M^4 on the main sequence."""
    # For photocenter semi-major axis a0 = a_rel * |q/(1+q) - l/(1+l)|, where q = M2/M1 and l = L2/L1:
    # Effective apparent mass function f_m_app = (M1 + M2) * |q/(1+q) - l/(1+l)|^3
    qs = np.linspace(0.05, 1.0, 1000)
    # 1. Single MS companion with q <= 1, l = q^4
    f_single = (m1 * (1.0 + qs)) * np.abs(qs / (1.0 + qs) - (qs**4) / (1.0 + qs**4)) ** 3
    i_s = int(np.argmax(f_single))
    m2_app_single = float(dark_mass(f_single[i_s], m1))

    # 2. Close equal-mass inner MS pair: two stars of mass m_sub each (total q = 2*m_sub/m1, l = 2*(m_sub/m1)^4 <= 1)
    q_sub = np.linspace(0.05, 0.84, 1000)  # 2*(0.84)^4 = 1.00
    q_pair = 2.0 * q_sub
    l_pair = 2.0 * (q_sub**4)
    f_pair = (m1 * (1.0 + q_pair)) * np.abs(q_pair / (1.0 + q_pair) - l_pair / (1.0 + l_pair)) ** 3
    i_p = int(np.argmax(f_pair))
    m2_app_pair = float(dark_mass(f_pair[i_p], m1))

    # 3. Turnoff host case (L1 = 2.5 * L_MS -> l_pair_to = l_pair / 2.5, q_sub <= 1.0)
    q_sub_to = np.linspace(0.05, 1.0, 1000)
    q_pair_to = 2.0 * q_sub_to
    l_pair_to = 2.0 * (q_sub_to**4) / 2.5
    f_pair_to = (m1 * (1.0 + q_pair_to)) * np.abs(q_pair_to / (1.0 + q_pair_to) - l_pair_to / (1.0 + l_pair_to)) ** 3
    m2_app_pair_to = float(dark_mass(float(np.max(f_pair_to)), m1))

    return dict(
        m1_assumed=m1,
        single_ms_max_fm=round(float(f_single[i_s]), 4),
        single_ms_max_m2_app=round(m2_app_single, 3),
        single_ms_worst_q=round(float(qs[i_s]), 3),
        pair_ms_max_fm=round(float(f_pair[i_p]), 4),
        pair_ms_max_m2_app=round(m2_app_pair, 3),
        pair_ms_worst_total_mass=round(float(q_pair[i_p] * m1), 3),
        turnoff_2p5L_pair_ms_max_m2_app=round(m2_app_pair_to, 3),
    )


def run_injections(gaia_df: pd.DataFrame, ground_df: pd.DataFrame, target_low95: float = 3.80, target_med: float = 10.3, n_per_mass: int = 80, seed: int = 2026) -> dict:
    """Inject synthetic dark companions of true mass 1.4, 2.0, 2.5, 3.0 Msun onto the exact target
    Gaia + PS1 + ZTF cadence, scan angles, and noise covariance, conditioned on periastron falling
    within the Gaia span (2014.9-2020.0) and matching the real fit's M1 uncertainty (0.10 Msun)."""
    rng = np.random.default_rng(seed)
    blocks_base = build_blocks(gaia_df, ground_df, use=("gaia", "ps1", "ztf"))
    chol_blocks = [np.linalg.cholesky(np.diag(b["sig"] ** 2) + b["U"] @ b["U"].T) for b in blocks_base]

    plx_true = 0.301
    plx_obs_true = plx_true + PLX_BIAS
    summary = {}
    for M2_true in (1.4, 2.0, 2.5, 3.0):
        meds, lows = [], []
        for k in range(n_per_mass):
            P_t = float(10.0 ** rng.uniform(math.log10(8.0), math.log10(35.0)))
            e_t = float(rng.uniform(0.45, 0.85))
            # Condition on periastron during Gaia DR4 span (matching target geometry!)
            tp_t = float(rng.uniform(2015.0 - T0, 2019.8 - T0))
            ci_t = float(rng.uniform(-1.0, 1.0))
            w_t = float(rng.uniform(0, 2 * np.pi))
            O_t = float(rng.uniform(0, 2 * np.pi))
            a_t = plx_true * ((M2_true**3) / ((M1_DEFAULT + M2_true) ** 2) * (P_t**2)) ** (1.0 / 3.0)
            A, B, F, G = thiele_innes(a_t, ci_t, w_t, O_t)

            syn_blocks = []
            for b, L in zip(blocks_base, chol_blocks):
                E = kepler_E(2.0 * np.pi * (b["t"] - tp_t) / P_t, np.full_like(b["t"], e_t))
                X = np.cos(E) - e_t
                Y = math.sqrt(1.0 - e_t * e_t) * np.sin(E)
                y_syn = plx_obs_true * b["plx"] + b["east"] * (B * X + G * Y) + b["north"] * (A * X + F * Y) + L @ rng.standard_normal(len(b["y"]))
                sb = dict(b); sb["y"] = y_syn
                syn_blocks.append(sb)
            smod = OrbitModel(syn_blocks)
            spost = sample_posterior(smod, k_pow=14, each=6, seed=seed + int(M2_true * 1000) + k, m1_sig=M1_SIGMA)
            lows.append(spost["companion_mass"][0])
            meds.append(spost["companion_mass"][2])
        lows_a, meds_a = np.array(lows), np.array(meds)
        summary[str(M2_true)] = dict(
            n_trials=n_per_mass,
            median_recovered_m2=round(float(np.median(meds_a)), 2),
            max_recovered_low95=round(float(np.max(lows_a)), 2),
            frac_low95_ge_3p0=round(float(np.mean(lows_a >= 3.0)), 4),
            n_low95_ge_target=int(np.sum(lows_a >= target_low95)),
            n_med_ge_target=int(np.sum(meds_a >= target_med)),
        )
    return summary


def main():
    gaia_df = pd.read_csv(HERE / "gaia_transits.csv")
    ground_df = pd.read_csv(HERE / "ground_positions.csv")
    comp_df = pd.read_csv(HERE / "comparison_stars.csv")

    results = {
        "source_id": 495715027840552192,
        "ra_deg": 68.235602443,
        "dec_deg": 67.703273704,
        "g_mag": G_MAG,
        "parallax_bias_mas": PLX_BIAS,
        "n_gaia_transits": int(len(gaia_df)),
        "gaia_span_yr": [round(float(gaia_df["t_jyear"].min()), 3), round(float(gaia_df["t_jyear"].max()), 3)],
        "n_ground_epochs": int(len(ground_df)),
        "ground_counts": {k: int(v) for k, v in ground_df["survey"].value_counts().items()},
        "ground_span_yr": [round(float(ground_df["t_jyear"].min()), 3), round(float(ground_df["t_jyear"].max()), 3)] if len(ground_df) else [],
        "comparison_stars": {
            "count": int(len(comp_df)),
            "median_chi2_gain": round(float(comp_df["chi2_gain"].median()), 1),
            "max_chi2_gain": round(float(comp_df["chi2_gain"].max()), 1),
        },
    }

    # 1. Core models: all, gaia_only, gaia_ps1, gaia_ztf
    models = {}
    for name, use in [("all", ("gaia", "ps1", "ztf")), ("gaia_only", ("gaia",)), ("gaia_ps1", ("gaia", "ps1")), ("gaia_ztf", ("gaia", "ztf"))]:
        m = OrbitModel(build_blocks(gaia_df, ground_df, use=use))
        models[name] = m
        bo = best_orbit(m)
        post = sample_posterior(m, k_pow=16 if name != "all" else 17, each=8, seed=42)
        results[f"{name}_orbit"] = {k: v for k, v in bo.items() if k != "_raw_q"}
        results[f"{name}_posterior"] = {k: v for k, v in post.items() if k != "_map_q"}
        if name in ("all", "gaia_only"):
            results[f"{name}_mass_ladder_positions"] = profile_mass_ladder(m, post, use_photo_prior=False)
            results[f"{name}_mass_ladder_with_photo"] = profile_mass_ladder(m, post, use_photo_prior=True)

    # 2. Null models (scan-angle, polynomials, sudden kink)
    ang = np.radians(gaia_df["scan_angle_deg"].to_numpy(float))
    tg = gaia_df["t_jyear"].to_numpy(float) - T0
    s, c = np.sin(ang), np.cos(ang)
    w = 1.0 / gaia_df["sig_mas"].to_numpy(float)
    Mscan = np.column_stack([s, c, tg * s, tg * c, gaia_df["parallax_factor"].to_numpy(float), np.cos(3 * ang), np.sin(3 * ang), np.cos(5 * ang), np.sin(5 * ang)]) * w[:, None]
    y_g = gaia_df["w_mas"].to_numpy(float) * w
    r_sc = y_g - Mscan @ np.linalg.lstsq(Mscan, y_g, rcond=None)[0]
    kink_g, kt_g = models["gaia_only"].kink_chi2()
    kink_a, kt_a = models["all"].kink_chi2()
    lens_g = models["gaia_only"].microlens_chi2()
    lens_a = models["all"].microlens_chi2()

    results["alternatives"] = {
        "gaia_only": {
            "single_star": round(models["gaia_only"].chi2_single, 2),
            "scan_angle_35": round(float(r_sc @ r_sc), 2),
            "poly2": round(models["gaia_only"].poly_chi2(2), 2),
            "poly3": round(models["gaia_only"].poly_chi2(3), 2),
            "poly4": round(models["gaia_only"].poly_chi2(4), 2),
            "poly5": round(models["gaia_only"].poly_chi2(5), 2),
            "poly6": round(models["gaia_only"].poly_chi2(6), 2),
            "kink": round(kink_g, 2),
            "kink_yr": round(kt_g, 2),
            "dark_lens": lens_g,
            "orbit": results["gaia_only_orbit"]["chi2"],
        },
        "all": {
            "single_star": round(models["all"].chi2_single, 2),
            "poly2": round(models["all"].poly_chi2(2), 2),
            "poly3": round(models["all"].poly_chi2(3), 2),
            "poly4": round(models["all"].poly_chi2(4), 2),
            "poly5": round(models["all"].poly_chi2(5), 2),
            "poly6": round(models["all"].poly_chi2(6), 2),
            "kink": round(kink_a, 2),
            "kink_yr": round(kt_a, 2),
            "dark_lens": lens_a,
            "orbit": results["all_orbit"]["chi2"],
        },
    }

    # 3. Stress tests & data variants
    variants = {}
    def add_var(vname, gdf, grdf, **kw):
        vm = OrbitModel(build_blocks(gdf, grdf, use=("gaia", "ps1", "ztf"), gaia_scale=kw.pop("gaia_scale", 1.0), ground_scale=kw.pop("ground_scale", 1.0)))
        vp = sample_posterior(vm, k_pow=15, each=6, seed=99, **kw)
        variants[vname] = dict(
            m2_025=vp["companion_mass"][0],
            m2_16=vp["companion_mass"][1],
            m2_50=vp["companion_mass"][2],
            m2_84=vp["companion_mass"][3],
            P_50=vp["period_yr"][2],
            prob_gt3=vp["prob_mass_above"]["3.0"],
            prob_lt4p4=round(1.0 - vp["prob_mass_above"]["4.4"], 5),
        )

    add_var("with_photo_distance_prior", gaia_df, ground_df, use_photo_prior=True)
    add_var("faint_metal_poor_host_0p75_MG5", gaia_df, ground_df, m1_mean=0.75, m1_sig=0.05, use_photo_prior=True, photo_mg_mean=5.0, photo_mg_sig=0.35)
    add_var("ground_errors_2x", gaia_df, ground_df, ground_scale=2.0)
    add_var("gaia_errors_1p5x", gaia_df, ground_df, gaia_scale=1.5)
    add_var("odd_gaia_transits", gaia_df.iloc[::2].reset_index(drop=True), ground_df)
    add_var("even_gaia_transits", gaia_df.iloc[1::2].reset_index(drop=True), ground_df)
    add_var("drop_first_year_gaia", gaia_df[gaia_df["t_jyear"] > gaia_df["t_jyear"].min() + 0.9].reset_index(drop=True), ground_df)
    add_var("gaia_after_2016p0", gaia_df[gaia_df["t_jyear"] >= 2016.0].reset_index(drop=True), ground_df)
    add_var("gaia_after_2016p2", gaia_df[gaia_df["t_jyear"] >= 2016.2].reset_index(drop=True), ground_df)
    add_var("drop_last_year_gaia", gaia_df[gaia_df["t_jyear"] < gaia_df["t_jyear"].max() - 0.9].reset_index(drop=True), ground_df)
    add_var("prior_salpeter_M_m2p3", gaia_df, ground_df, prior_mode="salpeter_m2p3")
    add_var("prior_flat_linear_M", gaia_df, ground_df, prior_mode="linear_m2")
    add_var("host_mass_0p85_Msun", gaia_df, ground_df, m1_mean=0.85, m1_sig=0.05)
    add_var("host_mass_1p25_Msun", gaia_df, ground_df, m1_mean=1.25, m1_sig=0.05)
    results["variants"] = variants

    # 4. Short-period uniqueness check (P = 0.05 - 4.0 yr, incl. P ~ 1 yr) & leave-worst-2-visits-out
    u_sp = qmc.Sobol(3, scramble=True, seed=314).random_base2(13)
    P_sp = 0.05 * (4.0 / 0.05) ** u_sp[:, 0]
    e_sp = 0.90 * u_sp[:, 1]
    tp_sp = P_sp * (u_sp[:, 2] - 0.5)
    c_sp = np.concatenate([models["gaia_only"].solve(P_sp[i : i + 2048], e_sp[i : i + 2048], tp_sp[i : i + 2048])[0] for i in range(0, len(P_sp), 2048)])
    results["short_period_check"] = dict(
        p_min_yr=0.05,
        p_max_yr=4.0,
        best_chi2=round(float(np.min(c_sp)), 2),
        best_period_yr=round(float(P_sp[int(np.argmin(c_sp))]), 3),
        delta_chi2_vs_long_orbit=round(float(np.min(c_sp)) - results["gaia_only_orbit"]["chi2"], 2),
    )

    # Leave-worst-2-visits-out (group transits separated by >1.5 d into visits)
    t_arr = gaia_df["t_jyear"].to_numpy(float)
    vids = np.zeros(len(t_arr), dtype=int)
    vids[1:] = np.cumsum(np.diff(t_arr) * 365.25 > 1.5)
    ang_g = np.radians(gaia_df["scan_angle_deg"].to_numpy(float))
    M5 = np.column_stack([np.sin(ang_g), np.cos(ang_g), (t_arr - T0) * np.sin(ang_g), (t_arr - T0) * np.cos(ang_g), gaia_df["parallax_factor"].to_numpy(float)])
    w5 = 1.0 / gaia_df["sig_mas"].to_numpy(float)
    res5 = (gaia_df["w_mas"].to_numpy(float) - M5 @ np.linalg.lstsq(M5 * w5[:, None], gaia_df["w_mas"].to_numpy(float) * w5, rcond=None)[0]) * w5
    uniq_v = np.unique(vids)
    v_chi2 = np.array([float(np.sum(res5[vids == vv] ** 2)) for vv in uniq_v])
    drop2 = set(uniq_v[np.argsort(-v_chi2)[:2]])
    add_var("drop_worst_2_visits", gaia_df[~np.isin(vids, list(drop2))].reset_index(drop=True), ground_df)
    results["n_gaia_visits"] = int(len(uniq_v))
    results["variants"] = variants

    # 5. Luminous-companion exact bounds
    results["luminous_companion"] = luminous_companion_bounds(M1_DEFAULT)

    # 6. Synthetic orbit injections (conditioned on periastron during Gaia, 80 each at 1.4, 2.0, 2.5, 3.0 Msun)
    t_lo95 = results["all_posterior"]["companion_mass"][0]
    t_med = results["all_posterior"]["companion_mass"][2]
    results["injections"] = run_injections(gaia_df, ground_df, target_low95=t_lo95, target_med=t_med, n_per_mass=80, seed=2026)

    # 7. Merge verified photometry/SED/catalog summary so every .md number traces directly to results.json
    phot_f = HERE / "photometry_summary.json"
    if phot_f.exists():
        results["photometry_and_catalog"] = json.loads(phot_f.read_text())

    (HERE / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    import sys
    if "--fetch" in sys.argv:
        import fetch_and_reduce
        fetch_and_reduce.main()
    main()
