#!/usr/bin/env python3
"""Exact 8-Planet + Sun JPL DE440s TDB Orbit Fitter, Held-Out Predictor & Covariance Engine for CKB1301.

Integrates Sun + Mercury + Venus + Earth-Moon + Mars + Jupiter + Saturn + Uranus + Neptune using
official JPL DE440s ephemerides (via astropy + jplephem) and SciPy DOP853 (rtol=1e-12, atol=1e-14)
in Solar System Barycentric ICRF (TDB), with exact topocentric light-time iteration.
Pure CPU (0% GPU). Zero external credentials or hardcoded user paths.
"""

from __future__ import annotations

import math
from pathlib import Path

import astropy.units as u
from astropy.coordinates import EarthLocation, get_body_barycentric, solar_system_ephemeris
from astropy.time import Time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

# IAU/DE440 exact GM constants in AU^3 / day^2 (au = 149597870.7 km, day = 86400 s)
GM_DE440 = {
    "sun": 2.959122082855911e-4,
    "mercury": 4.912547451450812e-11,
    "venus": 7.243452486162703e-10,
    "earth-moon-barycenter": 8.997011390199871e-10,
    "mars": 9.549535105779258e-11,
    "jupiter": 2.825345842083778e-7,
    "saturn": 8.459706073245032e-8,
    "uranus": 1.292024825782969e-8,
    "neptune": 1.524357347885112e-8,
}
# Standard JPL DE440 heliocentric + barycentric total GM
GM_SUN = GM_DE440["sun"]
GM_SSB = sum(GM_DE440.values())
C_AUD = 173.1446326846693  # Speed of light in AU / day
EPS_J2000 = math.radians(23.43929111111111)  # IAU J2000 mean obliquity

# Official MPC observatory geodetic coordinates
OBS_LOCS = {
    "W84": EarthLocation.from_geodetic(-70.80652 * u.deg, -30.16966 * u.deg, 2207.0 * u.m),   # CTIO DECam
    "309": EarthLocation.from_geodetic(-70.40417 * u.deg, -24.62722 * u.deg, 2635.0 * u.m),   # ESO Paranal VISTA
    "T09": EarthLocation.from_geodetic(-155.47602 * u.deg, 19.82555 * u.deg, 4139.0 * u.m),   # Subaru HSC (Maunakea)
    "568": EarthLocation.from_geodetic(-155.46888 * u.deg, 19.82525 * u.deg, 4204.0 * u.m),   # CFHT (Maunakea)
    "F51": EarthLocation.from_geodetic(-156.25750 * u.deg, 20.70750 * u.deg, 3055.0 * u.m),   # Pan-STARRS 1
    "X05": EarthLocation.from_geodetic(-70.74942 * u.deg, -30.24463 * u.deg, 2647.0 * u.m),   # Vera C. Rubin Obs.
    # ESO Paranal VST (published MPC parallax constants: lon=289.59604 deg, rho*cos(phi')=0.909953, rho*sin(phi')=-0.414324)
    "X11": EarthLocation.from_geocentric(
        6378137.0 * 0.909953 * math.cos(math.radians(289.59604)) * u.m,
        6378137.0 * 0.909953 * math.sin(math.radians(289.59604)) * u.m,
        -6378137.0 * 0.414324 * u.m,
    ),
}


class DE440EphemerisTable:
    """High-accuracy cubic Lagrange table of Sun + 8 planets from official JPL DE440s."""

    def __init__(self, jd_min: float = 2456200.0, jd_max: float = 2461600.0, step_d: float = 2.0):
        self.t_grid = np.arange(jd_min, jd_max + step_d, step_d, dtype=np.float64)
        self.step = float(step_d)
        self.t0 = float(jd_min)
        self.n_pts = len(self.t_grid)
        times = Time(self.t_grid, format="jd", scale="tdb")
        self.names = list(GM_DE440.keys())
        self.gms = np.array([GM_DE440[n] for n in self.names], dtype=np.float64)
        # Stack into (N_grid, 9, 3) contiguous float64 array for ultra-fast vectorized RHS!
        arr = np.empty((self.n_pts, len(self.names), 3), dtype=np.float64)
        with solar_system_ephemeris.set("de440s"):
            for k, name in enumerate(self.names):
                arr[:, k, :] = get_body_barycentric(name, times).xyz.to_value(u.au).T
        self.pos_arr = arr

    def get_bodies(self, t_jd: float) -> np.ndarray:
        """Return (9, 3) barycentric positions [AU] via 4-point cubic Lagrange interpolation."""
        u_f = (t_jd - self.t0) / self.step
        i = int(math.floor(u_f))
        if i < 1:
            i = 1
        elif i > self.n_pts - 3:
            i = self.n_pts - 3
        f = u_f - i
        c0 = -f * (f - 1.0) * (f - 2.0) / 6.0
        c1 = (f + 1.0) * (f - 1.0) * (f - 2.0) / 2.0
        c2 = -(f + 1.0) * f * (f - 2.0) / 2.0
        c3 = (f + 1.0) * f * (f - 1.0) / 6.0
        return (
            c0 * self.pos_arr[i - 1]
            + c1 * self.pos_arr[i]
            + c2 * self.pos_arr[i + 1]
            + c3 * self.pos_arr[i + 2]
        )


def obs_bary_pos_de440(jd_utc: float, obs_code: str) -> np.ndarray:
    """Exact topocentric Solar System Barycentric position [AU] using JPL DE440s."""
    t_u = Time([jd_utc], format="jd", scale="utc")
    loc = OBS_LOCS[obs_code]
    with solar_system_ephemeris.set("de440s"):
        r_earth = get_body_barycentric("earth", t_u.tdb).xyz.to_value(u.au)[:, 0]
    gcrs = loc.get_gcrs_posvel(t_u)[0].xyz.to_value(u.au)[:, 0]
    return r_earth + gcrs


def integrate_8planet(rb0: np.ndarray, vb0: np.ndarray, t_em0: float, t_targets: np.ndarray, ephem: DE440EphemerisTable):
    """Exact 8-planet + Sun DOP853 integration in SSB ICRF (TDB)."""
    t_min = min(t_em0, float(np.min(t_targets)) - 1.0)
    t_max = max(t_em0, float(np.max(t_targets)) + 1.0)
    gms = ephem.gms

    def rhs(t, y):
        r = y[:3]
        dr = r[None, :] - ephem.get_bodies(t)  # (9, 3)
        d2 = np.sum(dr * dr, axis=1)
        inv_d3 = gms / (d2 * np.sqrt(d2))
        acc = -np.sum(dr * inv_d3[:, None], axis=0)
        return np.array([y[3], y[4], y[5], acc[0], acc[1], acc[2]], dtype=np.float64)

    y0 = np.concatenate([rb0, vb0])
    sols = {}
    if t_max > t_em0:
        sols["fwd"] = solve_ivp(rhs, (t_em0, t_max), y0, method="DOP853", dense_output=True, rtol=1e-12, atol=1e-14, max_step=30.0)
    if t_min < t_em0:
        sols["bwd"] = solve_ivp(rhs, (t_em0, t_min), y0, method="DOP853", dense_output=True, rtol=1e-12, atol=1e-14, max_step=30.0)

    def eval_state(t_jd: float) -> np.ndarray:
        if t_jd >= t_em0 and "fwd" in sols:
            return sols["fwd"].sol(t_jd)
        if t_jd < t_em0 and "bwd" in sols:
            return sols["bwd"].sol(t_jd)
        return y0.copy()

    return eval_state


def predict_obs_8planet(rb0: np.ndarray, vb0: np.ndarray, t_em0: float, obs_tdb: np.ndarray, obs_bary: np.ndarray, ephem: DE440EphemerisTable):
    """Predict topocentric ICRF (RA, Dec, Delta_AU) with iterative light-time correction."""
    eval_st = integrate_8planet(rb0, vb0, t_em0, obs_tdb, ephem)
    ras = np.empty(len(obs_tdb), dtype=np.float64)
    decs = np.empty(len(obs_tdb), dtype=np.float64)
    dists = np.empty(len(obs_tdb), dtype=np.float64)
    for k in range(len(obs_tdb)):
        lt = 0.2
        for _ in range(4):
            rp = eval_st(float(obs_tdb[k]) - lt)[:3]
            rho = rp - obs_bary[k]
            d = float(np.linalg.norm(rho))
            lt = d / C_AUD
        ras[k] = math.degrees(math.atan2(rho[1], rho[0])) % 360.0
        decs[k] = math.degrees(math.asin(rho[2] / d))
        dists[k] = d
    return ras, decs, dists


def state_to_kepler(rb: np.ndarray, vb: np.ndarray, t_jd_tdb: float) -> dict:
    """Return both Barycentric and Heliocentric J2000 Ecliptic osculating elements using DE440s Sun."""
    with solar_system_ephemeris.set("de440s"):
        r_sun = get_body_barycentric("sun", Time(t_jd_tdb, format="jd", scale="tdb")).xyz.to_value(u.au)
        v_sun = (
            get_body_barycentric("sun", Time(t_jd_tdb + 0.1, format="jd", scale="tdb")).xyz.to_value(u.au)
            - get_body_barycentric("sun", Time(t_jd_tdb - 0.1, format="jd", scale="tdb")).xyz.to_value(u.au)
        ) / 0.2
    ce, se = math.cos(EPS_J2000), math.sin(EPS_J2000)
    R_eq2ec = np.array([[1.0, 0.0, 0.0], [0.0, ce, se], [0.0, -se, ce]])
    out = {}
    for tag, r_v, v_v, mu in [
        ("barycentric", rb, vb, GM_SSB),
        ("heliocentric", rb - r_sun, vb - v_sun, GM_SUN),
    ]:
        re, ve = R_eq2ec @ r_v, R_eq2ec @ v_v
        rm = float(np.linalg.norm(re))
        vm2 = float(np.dot(ve, ve))
        energy = 0.5 * vm2 - mu / rm
        a = -mu / (2.0 * energy)
        h = np.cross(re, ve)
        hm = float(np.linalg.norm(h))
        n = np.cross([0.0, 0.0, 1.0], h)
        ev = np.cross(ve, h) / mu - re / rm
        e = float(np.linalg.norm(ev))
        inc = math.degrees(math.acos(max(-1.0, min(1.0, h[2] / hm))))
        Om = math.degrees(math.atan2(n[1], n[0])) % 360.0
        om = math.degrees(math.atan2(np.dot(np.cross(n, ev), h) / hm, np.dot(n, ev))) % 360.0
        nu = math.degrees(math.atan2(np.dot(np.cross(ev, re), h) / hm, np.dot(ev, re))) % 360.0
        E = 2.0 * math.atan2(math.sqrt(max(0.0, 1.0 - e)) * math.sin(math.radians(nu) / 2.0), math.sqrt(1.0 + e) * math.cos(math.radians(nu) / 2.0))
        M = math.degrees(E - e * math.sin(E)) % 360.0
        out[tag] = {
            "a": a, "e": e, "q": a * (1.0 - e), "Q": a * (1.0 + e),
            "i": inc, "Om": Om, "om": om, "M": M, "nu": nu,
            "r_au": rm, "P_yr": a ** 1.5 if a > 0 else float("nan"), "bound": bool(energy < 0 and a > 0),
        }
    return out


def fit_8planet_de440(obs_list: list[dict], ephem: DE440EphemerisTable, d_init: float = 34.38, vr_init_aud: float = -0.00012):
    """Weighted 6-parameter 8-planet JPL DE440s TDB fit + exact 6x6 formal Jacobian covariance."""
    jds_tdb = np.array([o["jd_tdb"] for o in obs_list], dtype=np.float64)
    ras = np.array([o["ra_deg"] for o in obs_list], dtype=np.float64)
    decs = np.array([o["dec_deg"] for o in obs_list], dtype=np.float64)
    sra = np.array([o["rms_ra"] for o in obs_list], dtype=np.float64)
    sdec = np.array([o["rms_dec"] for o in obs_list], dtype=np.float64)
    ob = np.array([obs_bary_pos_de440(o["jd_utc"], o["obs_code"]) for o in obs_list], dtype=np.float64)

    # Fixed reference epoch = 2013-02-12 discovery median
    t0_tdb = float(np.median(jds_tdb[:21]))
    t0_utc = float(Time(t0_tdb, format="jd", scale="tdb").utc.jd)
    ob_ref = obs_bary_pos_de440(t0_utc, "W84")
    ra_r, dec_r = float(np.median(ras[:21])), float(np.median(decs[:21]))
    u0 = np.array([math.cos(math.radians(dec_r)) * math.cos(math.radians(ra_r)),
                   math.cos(math.radians(dec_r)) * math.sin(math.radians(ra_r)),
                   math.sin(math.radians(dec_r))])
    e_e = np.array([-math.sin(math.radians(ra_r)), math.cos(math.radians(ra_r)), 0.0])
    e_n = np.array([-math.sin(math.radians(dec_r)) * math.cos(math.radians(ra_r)),
                    -math.sin(math.radians(dec_r)) * math.sin(math.radians(ra_r)),
                    math.cos(math.radians(dec_r))])

    dt_0 = jds_tdb[20] - jds_tdb[0]
    dra_d = (ras[20] - ras[0]) * math.cos(math.radians(dec_r)) / dt_0
    ddec_d = (decs[20] - decs[0]) / dt_0
    with solar_system_ephemeris.set("de440s"):
        v_earth0 = (
            get_body_barycentric("earth", Time(t0_tdb + 0.1, format="jd", scale="tdb")).xyz.to_value(u.au)
            - get_body_barycentric("earth", Time(t0_tdb - 0.1, format="jd", scale="tdb")).xyz.to_value(u.au)
        ) / 0.2
        v_sun0 = (
            get_body_barycentric("sun", Time(t0_tdb + 0.1, format="jd", scale="tdb")).xyz.to_value(u.au)
            - get_body_barycentric("sun", Time(t0_tdb - 0.1, format="jd", scale="tdb")).xyz.to_value(u.au)
        ) / 0.2
    ve0 = float(np.dot(v_earth0 - v_sun0, e_e)) + d_init * math.radians(dra_d)
    vn0 = float(np.dot(v_earth0 - v_sun0, e_n)) + d_init * math.radians(ddec_d)

    t_em_fixed = t0_tdb - d_init / C_AUD  # Fix state epoch cleanly for exact Cartesian covariance!

    def unpack(p):
        dra_as, ddec_as, ve_h, vn_h, d_au, vr_h = p
        u_vec = u0 + math.radians(dra_as / 3600.0) * e_e + math.radians(ddec_as / 3600.0) * e_n
        u_vec /= np.linalg.norm(u_vec)
        rb0 = ob_ref + d_au * u_vec
        vb0 = v_sun0 + ve_h * e_e + vn_h * e_n + vr_h * u_vec
        return rb0, vb0

    def resid(p):
        rb0, vb0 = unpack(p)
        rp, dp, _ = predict_obs_8planet(rb0, vb0, t_em_fixed, jds_tdb, ob, ephem)
        r_ra = ((ras - rp + 180.0) % 360.0 - 180.0) * np.cos(np.radians(decs)) * 3600.0
        r_dec = (decs - dp) * 3600.0
        return np.concatenate([r_ra / sra, r_dec / sdec])

    p0 = np.array([0.0, 0.0, ve0, vn0, d_init, vr_init_aud], dtype=np.float64)
    res = least_squares(resid, p0, method="trf", x_scale="jac", xtol=1e-12, ftol=1e-12, max_nfev=100)
    if not res.success:
        raise RuntimeError(f"DE440 8-planet fit did not converge: {res.message}")
    rb0, vb0 = unpack(res.x)
    chi2 = float(np.sum(res.fun ** 2))
    dof = 2 * len(obs_list) - 6
    s2 = chi2 / dof

    # Exact central-difference Jacobian in 6D Cartesian Barycentric ICRF coordinates at t_em_fixed!
    def eval_cart(y6):
        rp, dp, _ = predict_obs_8planet(y6[:3], y6[3:], t_em_fixed, jds_tdb, ob, ephem)
        r_ra = ((ras - rp + 180.0) % 360.0 - 180.0) * np.cos(np.radians(decs)) * 3600.0
        r_dec = (decs - dp) * 3600.0
        return np.concatenate([r_ra / sra, r_dec / sdec])

    y_nom = np.concatenate([rb0, vb0])
    steps = np.array([1e-5, 1e-5, 1e-5, 1e-8, 1e-8, 1e-8])
    J = np.zeros((2 * len(obs_list), 6), dtype=np.float64)
    for k in range(6):
        dp = np.zeros(6); dp[k] = steps[k]
        J[:, k] = (eval_cart(y_nom + dp) - eval_cart(y_nom - dp)) / (2.0 * steps[k])
    cov_unscaled = np.linalg.inv(J.T @ J)
    cov_scaled = cov_unscaled * s2

    # Compute O-C in arcsec
    n_obs = len(obs_list)
    omc_ra = res.fun[:n_obs] * sra
    omc_dec = res.fun[n_obs:] * sdec

    return {
        "rb0": rb0, "vb0": vb0, "epoch_jd_tdb": t_em_fixed,
        "chi2": chi2, "dof": dof, "red_chi2": s2,
        "cov_cartesian_unscaled": cov_unscaled,
        "cov_cartesian_scaled": cov_scaled,
        "elements": state_to_kepler(rb0, vb0, t_em_fixed),
        "omc_ra_as": omc_ra, "omc_dec_as": omc_dec, "fun_sigma": res.fun,
        "nfev": int(res.nfev), "status": int(res.status),
    }
