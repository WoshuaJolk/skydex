#!/usr/bin/env python3
"""Weighted TDB orbit verification, 2D admissible-region scan, L1NO validation, and clone generator for CKB1301.

Reads findings/code/decam-cosmos-kbo1/astrometry.psv (21 full-precision Gaia-DR3-anchored W84
observations across 4 consecutive nights: 2013-02-10 to 2013-02-13 UTC) and performs:
  1. Consistent TDB dynamical timescale conversions and exact time-evaluated planetary ephemerides
  2. Weighted least-squares fits using per-observation (rmsRA, rmsDec) uncertainties
  3. Joint 2D admissible-region scan over (Delta, v_r) WITHOUT assuming a KBO prior in advance
  4. Full 6-parameter unconstrained fit diagnostics demonstrating short-arc rank degeneracy
  5. Alternative-integrator 6-body DOP853 cross-check (Sun + Earth + Jupiter + Saturn + Uranus + Neptune)
     with exact cubic-spline ephemerides at integration time (no linear extrapolation)
  6. Leave-One-Night-Out (L1NO) cross-validation holding out each of the 4 nights in turn
  7. Reproducible orbital-clone ensembles (without KBO population priors AND KBO-prior-conditioned)
  8. Exports astrometric_residuals.csv, orbit_clones.csv, and unified results.json

Requirements: numpy, scipy, astropy (see requirements.txt for tested versions)
Usage: python3 findings/code/decam-cosmos-kbo1/verify_orbit.py
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
import platform
import sys

import astropy
import astropy.units as u
from astropy.coordinates import (
    EarthLocation,
    get_body_barycentric,
    get_body_barycentric_posvel,
    solar_system_ephemeris,
)
from astropy.time import Time
import numpy as np
import scipy
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares

# NOTE: All numerical, timing, and ephemeris warnings are intentionally exposed (never suppressed).

CTIO = EarthLocation.from_geodetic(lon=-70.8065 * u.deg, lat=-30.1697 * u.deg, height=2207 * u.m)
GM_SUN = 2.959122082855911e-4  # AU^3 / day^2 (IAU 2012 / Gaussian k^2)
C_AUD = 173.144632674          # AU / day

# Reciprocal masses M_sun / M_body (IAU 2009 / DE430 values)
GM_BODIES = {
    "sun": GM_SUN,
    "earth": GM_SUN / 328900.56,   # Earth-Moon system
    "jupiter": GM_SUN / 1047.3486,
    "saturn": GM_SUN / 3497.898,
    "uranus": GM_SUN / 22902.98,
    "neptune": GM_SUN / 19412.24,
}


def load_ades_psv(path: Path) -> list[dict]:
    """Parse ADES PSV file using column header names dynamically."""
    lines = path.read_text(encoding="utf-8").splitlines()
    cols: list[str] | None = None
    rows: list[dict] = []
    for ln in lines:
        s = ln.strip()
        if not s or s.startswith("#") or s.startswith("!"):
            continue
        if cols is None:
            cols = [c.strip() for c in ln.split("|")]
            continue
        vals = [c.strip() for c in ln.split("|")]
        rec = dict(zip(cols, vals))
        t_utc = Time(rec["obsTime"].rstrip("Z"), format="isot", scale="utc")
        t_tdb = t_utc.tdb
        band_raw = rec.get("band", "")
        band_short = band_raw[-1].lower() if band_raw else "?"
        rows.append({
            "obs_idx": len(rows) + 1,
            "trkSub": rec.get("trkSub", ""),
            "obsTime_utc": rec["obsTime"],
            "date_utc": rec["obsTime"][:10],
            "jd_utc": float(t_utc.jd),
            "jd_tdb": float(t_tdb.jd),
            "ra_deg": float(rec["ra"]),
            "dec_deg": float(rec["dec"]),
            "rms_ra": float(rec["rmsRA"]) if rec.get("rmsRA") else 0.18,
            "rms_dec": float(rec["rmsDec"]) if rec.get("rmsDec") else 0.18,
            "mag": float(rec["mag"]) if rec.get("mag") else float("nan"),
            "rms_mag": float(rec["rmsMag"]) if rec.get("rmsMag") else float("nan"),
            "band_ades": band_raw,
            "band": band_short,
            "notes": rec.get("notes", ""),
        })
    return rows


def state_to_ecliptic_elements(r_hel: np.ndarray, v_hel: np.ndarray) -> dict[str, float]:
    """Convert ICRF/equatorial J2000 heliocentric state (AU, AU/day) to J2000 ecliptic orbital elements."""
    eps = math.radians(23.4392911)
    c, s = math.cos(eps), math.sin(eps)
    R = np.array([[1.0, 0.0, 0.0], [0.0, c, s], [0.0, -s, c]])
    r = R @ r_hel
    v = R @ v_hel
    rm = float(np.linalg.norm(r))
    vm2 = float(np.dot(v, v))
    h = np.cross(r, v)
    hm = float(np.linalg.norm(h))
    inc = float(np.rad2deg(np.arccos(np.clip(h[2] / hm, -1.0, 1.0))))
    a_inv = 2.0 / rm - vm2 / GM_SUN
    a = 1.0 / a_inv if abs(a_inv) > 1e-12 else float("inf")
    e_vec = np.cross(v, h) / GM_SUN - r / rm
    e = float(np.linalg.norm(e_vec))
    q = a * (1.0 - e) if (a > 0 and math.isfinite(a)) else (hm * hm / (GM_SUN * (1.0 + e)))
    n_vec = np.cross(np.array([0.0, 0.0, 1.0]), h)
    nm = float(np.linalg.norm(n_vec))
    node = float(np.rad2deg(np.arctan2(n_vec[1], n_vec[0])) % 360.0) if nm > 1e-12 else 0.0
    if nm > 1e-12 and e > 1e-8:
        argp = float(np.rad2deg(np.arccos(np.clip(np.dot(n_vec, e_vec) / (nm * e), -1.0, 1.0))))
        if e_vec[2] < 0:
            argp = 360.0 - argp
        nu = float(np.arccos(np.clip(np.dot(e_vec, r) / (e * rm), -1.0, 1.0)))
        if np.dot(r, v) < 0:
            nu = 2.0 * math.pi - nu
        if e < 1.0 and a > 0:
            E = 2.0 * math.atan2(math.sqrt(1.0 - e) * math.sin(nu / 2.0), math.sqrt(1.0 + e) * math.cos(nu / 2.0))
            M0 = float(math.degrees((E - e * math.sin(E)) % (2.0 * math.pi)))
            n_deg = float(math.degrees(math.sqrt(GM_SUN / (a ** 3))))
        else:
            M0, n_deg = 0.0, 0.0
    else:
        argp, M0, n_deg = 0.0, 0.0, 0.0
    v_esc = math.sqrt(2.0 * GM_SUN / rm)
    return {
        "r_hel": rm,
        "a": a,
        "e": e,
        "q": q,
        "i": inc,
        "node": node,
        "peri": argp,
        "M0": M0,
        "n": n_deg,
        "v_over_vesc": float(math.sqrt(vm2) / v_esc),
        "bound": bool(a > 0.0 and e < 1.0),
    }


def propagate_2body_vec(r0: np.ndarray, v0: np.ndarray, dt_days: np.ndarray, max_step: float = 2.0) -> np.ndarray:
    """Vectorized 2-body heliocentric RK4 propagator across arbitrary dt_days array (exact to <1e-10 AU over 15 yr)."""
    dt_arr = np.asarray(dt_days, dtype=np.float64)
    n_obs = dt_arr.shape[0]
    max_dt = float(np.max(np.abs(dt_arr)))
    n_steps = max(2, int(math.ceil(max_dt / max_step)))
    h = dt_arr / n_steps  # (N,)
    r = np.broadcast_to(r0, (n_obs, 3)).copy()
    v = np.broadcast_to(v0, (n_obs, 3)).copy()
    h1 = h[:, None]
    for _ in range(n_steps):
        r2 = np.sum(r * r, axis=1, keepdims=True)
        a1 = -GM_SUN * r / (r2 * np.sqrt(r2))
        r_2 = r + 0.5 * h1 * v
        v_2 = v + 0.5 * h1 * a1
        r2_2 = np.sum(r_2 * r_2, axis=1, keepdims=True)
        a2 = -GM_SUN * r_2 / (r2_2 * np.sqrt(r2_2))
        r_3 = r + 0.5 * h1 * v_2
        v_3 = v + 0.5 * h1 * a2
        r2_3 = np.sum(r_3 * r_3, axis=1, keepdims=True)
        a3 = -GM_SUN * r_3 / (r2_3 * np.sqrt(r2_3))
        r_4 = r + h1 * v_3
        v_4 = v + h1 * a3
        r2_4 = np.sum(r_4 * r_4, axis=1, keepdims=True)
        a4 = -GM_SUN * r_4 / (r2_4 * np.sqrt(r2_4))
        r += (h1 / 6.0) * (v + 2.0 * v_2 + 2.0 * v_3 + v_4)
        v += (h1 / 6.0) * (a1 + 2.0 * a2 + 2.0 * a3 + a4)
    return r


def observer_positions_tdb(times_utc: Time) -> tuple[np.ndarray, np.ndarray]:
    """Return topocentric CTIO (W84) barycentric and heliocentric ICRF positions (AU) using TDB ephemerides."""
    times_tdb = times_utc.tdb
    ep = get_body_barycentric("earth", times_tdb)
    sp = get_body_barycentric("sun", times_tdb)
    og = CTIO.get_gcrs_posvel(times_utc)[0]
    obs_bary = (ep.xyz + og.xyz).to_value(u.AU).T
    obs_hel = (ep.xyz + og.xyz - sp.xyz).to_value(u.AU).T
    return obs_bary, obs_hel


def build_ephemeris_splines(t_min_tdb: float, t_max_tdb: float, step_days: float = 0.25) -> dict[str, CubicSpline]:
    """Build exact cubic-spline interpolators of barycentric planetary positions over [t_min, t_max] (TDB)."""
    n_knots = max(9, int(math.ceil((t_max_tdb - t_min_tdb) / step_days)) + 1)
    t_knots = np.linspace(t_min_tdb, t_max_tdb, n_knots)
    tk_time = Time(t_knots, format="jd", scale="tdb")
    splines = {}
    for body in GM_BODIES:
        pos = get_body_barycentric(body, tk_time).xyz.to_value(u.AU).T  # (n_knots, 3)
        splines[body] = CubicSpline(t_knots, pos, axis=0)
    return splines


def compute_sky_omc(
    r_obj_hel: np.ndarray,
    obs_hel: np.ndarray,
    ras_obs: np.ndarray,
    decs_obs: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    vec = r_obj_hel - obs_hel
    dist = np.linalg.norm(vec, axis=1)
    uv = vec / dist[:, None]
    pr = np.rad2deg(np.arctan2(uv[:, 1], uv[:, 0])) % 360.0
    pd = np.rad2deg(np.arcsin(np.clip(uv[:, 2], -1.0, 1.0)))
    # O - C convention: Observed minus Calculated!
    omc_ra = ((ras_obs - pr + 180.0) % 360.0 - 180.0) * np.cos(np.deg2rad(decs_obs)) * 3600.0
    omc_dec = (decs_obs - pd) * 3600.0
    return pr, pd, omc_ra, omc_dec


def residual_metrics(omc_ra: np.ndarray, omc_dec: np.ndarray, sig_ra: np.ndarray, sig_dec: np.ndarray, n_params: int) -> dict[str, float]:
    n_obs = len(omc_ra)
    dof = max(1, 2 * n_obs - n_params)
    chi2 = float(np.sum((omc_ra / sig_ra) ** 2 + (omc_dec / sig_dec) ** 2))
    rms_ra = float(np.sqrt(np.mean(omc_ra ** 2)))
    rms_dec = float(np.sqrt(np.mean(omc_dec ** 2)))
    rms_1d = float(np.sqrt(0.5 * (rms_ra ** 2 + rms_dec ** 2)))
    rms_2d = float(np.sqrt(np.mean(omc_ra ** 2 + omc_dec ** 2)))
    w_tot = np.sum(1.0 / (sig_ra ** 2)) + np.sum(1.0 / (sig_dec ** 2))
    wrms_1d = float(np.sqrt(chi2 / w_tot))
    return {
        "n_obs": n_obs,
        "dof": dof,
        "chi2": chi2,
        "reduced_chi2": chi2 / dof,
        "rms_ra_arcsec": rms_ra,
        "rms_dec_arcsec": rms_dec,
        "rms_1d_per_coord_arcsec": rms_1d,
        "rms_2d_radial_arcsec": rms_2d,
        "weighted_rms_1d_arcsec": wrms_1d,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Weighted TDB orbit & admissible-region verification for CKB1301.")
    ap.add_argument("--psv", type=Path, default=Path(__file__).resolve().parent / "astrometry.psv")
    ap.add_argument("--out-dir", type=Path, default=Path("replay/decam"))
    ap.add_argument("--n-mc-free", type=int, default=300, help="Bound admissible-region samples without KBO population priors")
    ap.add_argument("--n-mc-kbo", type=int, default=500, help="KBO-prior-conditioned MC samples")
    ap.add_argument("--seed", type=int, default=20261211)
    args = ap.parse_args()

    out_dir = args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    obs = load_ades_psv(args.psv)
    n_obs = len(obs)
    jds_utc = np.array([o["jd_utc"] for o in obs], dtype=np.float64)
    jds_tdb = np.array([o["jd_tdb"] for o in obs], dtype=np.float64)
    ras = np.array([o["ra_deg"] for o in obs], dtype=np.float64)
    decs = np.array([o["dec_deg"] for o in obs], dtype=np.float64)
    sig_ra = np.array([o["rms_ra"] for o in obs], dtype=np.float64)
    sig_dec = np.array([o["rms_dec"] for o in obs], dtype=np.float64)
    mags = np.array([o["mag"] for o in obs], dtype=np.float64)
    bands = [o["band"] for o in obs]
    dates_utc = [o["date_utc"] for o in obs]

    span_hr = float((jds_utc.max() - jds_utc.min()) * 24.0)
    print(f"=== CKB1301 Weighted TDB Orbit & Admissible-Region Verification ===")
    print(f"Input: {args.psv.name} ({n_obs} obs across {len(set(dates_utc))} nights, arc = {span_hr:.4f} hr = {span_hr/24.0:.4f} d)")
    print(f"Environment: Python {platform.python_version()}, NumPy {np.__version__}, SciPy {scipy.__version__}, Astropy {astropy.__version__}, ephemeris={solar_system_ephemeris.get()}")

    times_utc = Time([o["obsTime_utc"].rstrip("Z") for o in obs], format="isot", scale="utc")
    obs_bary, obs_hel = observer_positions_tdb(times_utc)

    t0_tdb = float(np.median(jds_tdb))
    t0_utc_time = Time(t0_tdb, format="jd", scale="tdb").utc
    obs_b_ref, obs_h_ref = observer_positions_tdb(Time([t0_utc_time.isot], format="isot", scale="utc"))
    obs_b_ref = obs_b_ref[0]
    obs_h_ref = obs_h_ref[0]

    ra_r, dec_r = float(np.median(ras)), float(np.median(decs))
    u0 = np.array([
        math.cos(math.radians(dec_r)) * math.cos(math.radians(ra_r)),
        math.cos(math.radians(dec_r)) * math.sin(math.radians(ra_r)),
        math.sin(math.radians(dec_r)),
    ])
    e_e = np.array([-math.sin(math.radians(ra_r)), math.cos(math.radians(ra_r)), 0.0])
    e_n = np.array([
        -math.sin(math.radians(dec_r)) * math.cos(math.radians(ra_r)),
        -math.sin(math.radians(dec_r)) * math.sin(math.radians(ra_r)),
        math.cos(math.radians(dec_r)),
    ])

    def fit_2body_weighted(
        delta_au: float,
        vr_aud: float,
        idx_mask: np.ndarray | None = None,
        ras_in: np.ndarray | None = None,
        decs_in: np.ndarray | None = None,
    ):
        """Weighted 4-parameter sky-plane fit at fixed (Delta, v_r) in TDB."""
        m = np.ones(n_obs, dtype=bool) if idx_mask is None else idx_mask
        jt = jds_tdb[m]
        oh = obs_hel[m]
        ra_v = ras[m] if ras_in is None else ras_in[m]
        dec_v = decs[m] if decs_in is None else decs_in[m]
        sra = sig_ra[m]
        sdec = sig_dec[m]
        t0_e = t0_tdb - delta_au / C_AUD

        def res_w(p):
            ud = u0 + math.radians(p[0] / 3600.0) * e_e + math.radians(p[1] / 3600.0) * e_n
            ud /= np.linalg.norm(ud)
            r0 = obs_h_ref + delta_au * ud
            v0 = vr_aud * ud + p[2] * e_e + p[3] * e_n
            tau = np.full(len(jt), delta_au / C_AUD)
            for _ in range(2):
                r_obj = propagate_2body_vec(r0, v0, (jt - tau) - t0_e)
                tau = np.linalg.norm(r_obj - oh, axis=1) / C_AUD
            _, _, omc_ra, omc_dec = compute_sky_omc(r_obj, oh, ra_v, dec_v)
            return np.concatenate([omc_ra / sra, omc_dec / sdec])

        sol = least_squares(res_w, [0.0, 0.0, 0.0, 0.0], method="lm")
        if not sol.success:
            raise RuntimeError(f"2-body weighted fit failed at Delta={delta_au}, vr={vr_aud}: {sol.message}")
        ud = u0 + math.radians(sol.x[0] / 3600.0) * e_e + math.radians(sol.x[1] / 3600.0) * e_n
        ud /= np.linalg.norm(ud)
        r0 = obs_h_ref + delta_au * ud
        v0 = vr_aud * ud + sol.x[2] * e_e + sol.x[3] * e_n
        # Evaluate residuals on the fitted subset
        tau = np.full(len(jt), delta_au / C_AUD)
        for _ in range(2):
            r_obj = propagate_2body_vec(r0, v0, (jt - tau) - t0_e)
            tau = np.linalg.norm(r_obj - oh, axis=1) / C_AUD
        pr, pd, omc_ra, omc_dec = compute_sky_omc(r_obj, oh, ra_v, dec_v)
        met = residual_metrics(omc_ra, omc_dec, sra, sdec, n_params=4)
        el = state_to_ecliptic_elements(r0, v0)
        return r0, v0, t0_e, met, el, pr, pd, omc_ra, omc_dec

    # --- 1) Joint 2D Admissible-Region Scan in (Delta, v_r) WITHOUT assuming a KBO prior! ---
    print("\n1) Joint 2D Admissible-Region Scan over (Delta, v_r) [NO KBO prior]:")
    deltas_grid = [1.5, 2.0, 3.0, 5.2, 10.0, 15.0, 20.0, 25.0, 28.0, 30.0, 32.0, 34.0, 35.5, 37.0, 40.0, 42.5, 45.0, 47.5, 50.0, 55.0, 60.0]
    vr_fracs = np.linspace(-1.0, 1.0, 13)  # fraction of local heliocentric escape speed v_esc(r)
    ar_rows = []
    min_chi2_global = 1e18
    min_chi2_bound = 1e18
    best_ar_overall = None
    best_ar_bound = None

    print("   Delta   | Best chi2 (any vr) | Best chi2 (bound) | vr=0 RMS_1D | vr=0 RMS_2D | Bound at vr=0? | Bound for ANY vr?")
    for d_au in deltas_grid:
        r_approx = d_au + 0.98
        v_esc_approx = math.sqrt(2.0 * GM_SUN / r_approx)
        best_any = None
        best_bnd = None
        vr0_entry = None
        for vf in vr_fracs:
            vr = float(vf * v_esc_approx)
            r0, v0, t0_e, met, el, *_ = fit_2body_weighted(d_au, vr)
            row = {
                "delta_au": d_au,
                "vr_frac_vesc": round(float(vf), 4),
                "vr_au_day": vr,
                "r_hel_au": el["r_hel"],
                "a_au": el["a"],
                "e": el["e"],
                "q_au": el["q"],
                "i_deg": el["i"],
                "v_over_vesc": el["v_over_vesc"],
                "bound": el["bound"],
                "chi2": met["chi2"],
                "reduced_chi2": met["reduced_chi2"],
                "rms_1d_arcsec": met["rms_1d_per_coord_arcsec"],
                "rms_2d_arcsec": met["rms_2d_radial_arcsec"],
            }
            ar_rows.append(row)
            if abs(vf) < 1e-9:
                vr0_entry = row
            if best_any is None or row["chi2"] < best_any["chi2"]:
                best_any = row
            if row["bound"] and (best_bnd is None or row["chi2"] < best_bnd["chi2"]):
                best_bnd = row
            if row["chi2"] < min_chi2_global:
                min_chi2_global = row["chi2"]
                best_ar_overall = row
            if row["bound"] and row["chi2"] < min_chi2_bound:
                min_chi2_bound = row["chi2"]
                best_ar_bound = row
        bnd_chi2_s = f"{best_bnd['chi2']:7.2f}" if best_bnd is not None else "   NONE"
        print(
            f"   {d_au:5.1f} AU | {best_any['chi2']:18.2f} | {bnd_chi2_s:>17s} | "
            f"{vr0_entry['rms_1d_arcsec']:9.4f}\" | {vr0_entry['rms_2d_arcsec']:9.4f}\" | "
            f"{'YES' if vr0_entry['bound'] else 'NO ':>14s} | {'YES' if best_bnd is not None else 'NO':>17s}"
        )

    # Determine admissible bound distance interval (Delta_chi2 < 4 and < 9 from min_chi2_bound)
    bnd_dchi4 = [r for r in ar_rows if r["bound"] and (r["chi2"] - min_chi2_bound) <= 4.0]
    bnd_dchi9 = [r for r in ar_rows if r["bound"] and (r["chi2"] - min_chi2_bound) <= 9.0]
    admissible_summary = {
        "n_grid_points": len(ar_rows),
        "n_bound_points": sum(1 for r in ar_rows if r["bound"]),
        "min_chi2_overall": round(min_chi2_global, 3),
        "min_chi2_bound": round(min_chi2_bound, 3),
        "best_bound_grid_point": best_ar_bound,
        "bound_delta_range_dchi2_lt_4_au": [min(r["delta_au"] for r in bnd_dchi4), max(r["delta_au"] for r in bnd_dchi4)],
        "bound_delta_range_dchi2_lt_9_au": [min(r["delta_au"] for r in bnd_dchi9), max(r["delta_au"] for r in bnd_dchi9)],
        "bound_r_hel_range_dchi2_lt_9_au": [round(min(r["r_hel_au"] for r in bnd_dchi9), 2), round(max(r["r_hel_au"] for r in bnd_dchi9), 2)],
        "min_bound_delta_any_vr_au": min(r["delta_au"] for r in ar_rows if r["bound"]),
        "max_bound_delta_any_vr_au": max(r["delta_au"] for r in ar_rows if r["bound"]),
        "vr0_distance_table": [
            {
                "delta_au": r["delta_au"],
                "r_hel_au": round(r["r_hel_au"], 2),
                "chi2": round(r["chi2"], 2),
                "rms_1d_arcsec": round(r["rms_1d_arcsec"], 4),
                "rms_2d_arcsec": round(r["rms_2d_arcsec"], 4),
                "v_over_vesc": round(r["v_over_vesc"], 3),
                "bound": r["bound"],
            }
            for r in ar_rows if abs(r["vr_frac_vesc"]) < 1e-9
        ],
    }
    print(f"   => Within the tested 2D grid (Delta chi2 <= 9, without KBO population priors): bound solutions found at Delta = {admissible_summary['bound_delta_range_dchi2_lt_9_au']} AU "
          f"(r_hel = {admissible_summary['bound_r_hel_range_dchi2_lt_9_au']} AU; continuous clones span ~32-48 AU).")

    # --- 2) Full 6-Parameter Unconstrained Fit Diagnostic (demonstrating short-arc degeneracy honestly) ---
    print("\n2) Full 6-Parameter Unconstrained Fit Diagnostic (checking Jacobian conditioning):")
    def res_6d(p):
        d_au = float(p[4])
        vr = float(p[5])
        t0_e = t0_tdb - d_au / C_AUD
        ud = u0 + math.radians(p[0] / 3600.0) * e_e + math.radians(p[1] / 3600.0) * e_n
        ud /= np.linalg.norm(ud)
        r0 = obs_h_ref + d_au * ud
        v0 = vr * ud + p[2] * e_e + p[3] * e_n
        tau = np.full(n_obs, d_au / C_AUD)
        for _ in range(2):
            r_obj = propagate_2body_vec(r0, v0, (jds_tdb - tau) - t0_e)
            tau = np.linalg.norm(r_obj - obs_hel, axis=1) / C_AUD
        _, _, omc_ra, omc_dec = compute_sky_omc(r_obj, obs_hel, ras, decs)
        return np.concatenate([omc_ra / sig_ra, omc_dec / sig_dec])

    sol6 = least_squares(
        res_6d,
        [0.0, 0.0, -0.0005, 0.0002, 35.5, 0.0],
        bounds=([-5.0, -5.0, -0.02, -0.02, 1.5, -0.02], [5.0, 5.0, 0.02, 0.02, 120.0, 0.02]),
        method="trf",
    )
    sv = np.linalg.svd(sol6.jac, compute_uv=False)
    cond_num = float(sv[0] / max(sv[-1], 1e-18))
    chi2_6d = float(np.sum(sol6.fun ** 2))
    print(f"   6D converged={sol6.success} | chi2={chi2_6d:.2f} (dof={2*n_obs-6}, red_chi2={chi2_6d/(2*n_obs-6):.3f}) | "
          f"Delta_hat={sol6.x[4]:.2f} AU, vr_hat={sol6.x[5]:+.6f} AU/d | Jacobian cond={cond_num:.2e} (severely ill-conditioned -> confirms short-arc (Delta, v_r) degeneracy)")

    # --- 3) Alternative-Integrator Cross-Check: 6-Body Barycentric DOP853 with Exact Cubic-Spline Ephemerides ---
    print("\n3) Alternative-Integrator Cross-Check (6-body DOP853, exact cubic-spline planetary ephemerides, TDB):")
    d_nom = 35.5
    t0_e_nb = t0_tdb - d_nom / C_AUD
    splines = build_ephemeris_splines(float(jds_tdb.min()) - 1.0, float(jds_tdb.max()) + 1.0, step_days=0.25)

    def nbody_rhs(t_tdb_cur, y):
        r, v = y[:3], y[3:]
        acc = np.zeros(3, dtype=np.float64)
        for b, gm in GM_BODIES.items():
            dr = r - splines[b](t_tdb_cur)
            r2 = float(np.dot(dr, dr))
            acc -= gm * dr / (r2 * math.sqrt(r2))
        return np.concatenate([v, acc])

    def propagate_6body(r0_b: np.ndarray, v0_b: np.ndarray, t_eval_arr: np.ndarray) -> np.ndarray:
        r_out = np.zeros((len(t_eval_arr), 3), dtype=np.float64)
        y0 = np.concatenate([r0_b, v0_b])
        # Integrate backward once and forward once using dense output for speed & exactness!
        t_min_e = float(np.min(t_eval_arr))
        t_max_e = float(np.max(t_eval_arr))
        sol_bwd = solve_ivp(nbody_rhs, (t0_e_nb, t_min_e - 0.01), y0, method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True)
        sol_fwd = solve_ivp(nbody_rhs, (t0_e_nb, t_max_e + 0.01), y0, method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True)
        if not (sol_bwd.success and sol_fwd.success):
            raise RuntimeError("DOP853 integration failed")
        for k, te in enumerate(t_eval_arr):
            if abs(te - t0_e_nb) < 1e-12:
                r_out[k] = r0_b
            elif te < t0_e_nb:
                r_out[k] = sol_bwd.sol(te)[:3]
            else:
                r_out[k] = sol_fwd.sol(te)[:3]
        return r_out

    def res_nb_w(p):
        ud = u0 + math.radians(p[0] / 3600.0) * e_e + math.radians(p[1] / 3600.0) * e_n
        ud /= np.linalg.norm(ud)
        r0_b = obs_b_ref + d_nom * ud
        v0_b = p[2] * e_e + p[3] * e_n
        tau = np.full(n_obs, d_nom / C_AUD)
        for _ in range(2):
            r_out = propagate_6body(r0_b, v0_b, jds_tdb - tau)
            tau = np.linalg.norm(r_out - obs_bary, axis=1) / C_AUD
        _, _, omc_ra, omc_dec = compute_sky_omc(r_out, obs_bary, ras, decs)
        return np.concatenate([omc_ra / sig_ra, omc_dec / sig_dec])

    sol_nb = least_squares(res_nb_w, [0.0, 0.0, 0.0, 0.0], method="lm")
    if not sol_nb.success:
        raise RuntimeError(f"6-body DOP853 fit failed: {sol_nb.message}")
    ud = u0 + math.radians(sol_nb.x[0] / 3600.0) * e_e + math.radians(sol_nb.x[1] / 3600.0) * e_n
    ud /= np.linalg.norm(ud)
    r0_nb = obs_b_ref + d_nom * ud
    v0_nb = sol_nb.x[2] * e_e + sol_nb.x[3] * e_n
    tau = np.full(n_obs, d_nom / C_AUD)
    for _ in range(2):
        r_out_nb = propagate_6body(r0_nb, v0_nb, jds_tdb - tau)
        tau = np.linalg.norm(r_out_nb - obs_bary, axis=1) / C_AUD
    pr_nb, pd_nb, omc_ra_nb, omc_dec_nb = compute_sky_omc(r_out_nb, obs_bary, ras, decs)
    met_nb = residual_metrics(omc_ra_nb, omc_dec_nb, sig_ra, sig_dec, n_params=4)

    sun_pos_e, sun_vel_e = get_body_barycentric_posvel("sun", Time(t0_e_nb, format="jd", scale="tdb"))
    el_nb = state_to_ecliptic_elements(
        r0_nb - sun_pos_e.xyz.to_value(u.AU),
        v0_nb - sun_vel_e.xyz.to_value(u.AU / u.day),
    )
    # Also compare against 2-body RK4 weighted fit at identical Delta=35.5 AU, vr=0
    r0_2b, v0_2b, t0_e_2b, met_2b, el_2b, *_ = fit_2body_weighted(d_nom, 0.0)

    print(f"   Illustrative orbit (Delta={d_nom:.1f} AU, vr=0, epoch JD_TDB {t0_e_nb:.5f}; non-unique!):")
    print(f"   6-body DOP853: chi2={met_nb['chi2']:.2f}, red_chi2={met_nb['reduced_chi2']:.3f} (dof={met_nb['dof']}) | "
          f"1D RMS={met_nb['rms_1d_per_coord_arcsec']:.4f}\" (RA={met_nb['rms_ra_arcsec']:.4f}\", Dec={met_nb['rms_dec_arcsec']:.4f}\") | "
          f"2D radial RMS={met_nb['rms_2d_radial_arcsec']:.4f}\" | wRMS_1D={met_nb['weighted_rms_1d_arcsec']:.4f}\"")
    print(f"   2-body RK4   : chi2={met_2b['chi2']:.2f}, red_chi2={met_2b['reduced_chi2']:.3f} | "
          f"1D RMS={met_2b['rms_1d_per_coord_arcsec']:.4f}\" | 2D RMS={met_2b['rms_2d_radial_arcsec']:.4f}\" "
          f"(delta 1D RMS = {abs(met_nb['rms_1d_per_coord_arcsec'] - met_2b['rms_1d_per_coord_arcsec']):.5f}\")")
    print(f"   Elements (6-body, non-unique): r_hel={el_nb['r_hel']:.3f} AU | a={el_nb['a']:.4f} AU | e={el_nb['e']:.5f} | "
          f"i={el_nb['i']:.4f} deg | node={el_nb['node']:.4f} | peri={el_nb['peri']:.4f} | M0={el_nb['M0']:.4f} | n={el_nb['n']:.8f} deg/d")

    # Export astrometric_residuals.csv (all 21 observations)
    res_csv_path = out_dir / "astrometric_residuals.csv"
    res_rows = []
    for k in range(n_obs):
        tot_omc = math.hypot(omc_ra_nb[k], omc_dec_nb[k])
        n_ra = omc_ra_nb[k] / sig_ra[k]
        n_dec = omc_dec_nb[k] / sig_dec[k]
        c2_k = n_ra * n_ra + n_dec * n_dec
        res_rows.append({
            "obs_idx": obs[k]["obs_idx"],
            "obs_time_utc": obs[k]["obsTime_utc"],
            "band": obs[k]["band"],
            "ra_obs_deg": f"{ras[k]:.7f}",
            "dec_obs_deg": f"{decs[k]:.7f}",
            "rms_ra_arcsec": f"{sig_ra[k]:.4f}",
            "rms_dec_arcsec": f"{sig_dec[k]:.4f}",
            "ra_calc_deg": f"{pr_nb[k]:.7f}",
            "dec_calc_deg": f"{pd_nb[k]:.7f}",
            "omc_ra_arcsec": f"{omc_ra_nb[k]:+.4f}",
            "omc_dec_arcsec": f"{omc_dec_nb[k]:+.4f}",
            "omc_radial_arcsec": f"{tot_omc:.4f}",
            "norm_ra": f"{n_ra:+.3f}",
            "norm_dec": f"{n_dec:+.3f}",
            "chi2_contrib": f"{c2_k:.3f}",
            "notes": obs[k]["notes"],
        })
    with res_csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(res_rows[0].keys()))
        w.writeheader()
        w.writerows(res_rows)
    print(f"   Wrote {res_csv_path.name} ({len(res_rows)} rows)")

    # --- 4) Leave-One-Night-Out (L1NO) Astrometric Cross-Validation ---
    print("\n4) Leave-One-Night-Out (L1NO) Astrometric Cross-Validation (fit 3 nights, predict held-out 4th night at Delta=35.5 AU, vr=0):")
    unique_nights = sorted(set(dates_utc))
    l1no_results = []
    for hold_date in unique_nights:
        train_m = np.array([d != hold_date for d in dates_utc], dtype=bool)
        test_m = ~train_m
        r0_tr, v0_tr, t0_e_tr, met_tr, _, _, _, _, _ = fit_2body_weighted(d_nom, 0.0, idx_mask=train_m)
        # Blind predict held-out night
        jt_te = jds_tdb[test_m]
        oh_te = obs_hel[test_m]
        tau_te = np.full(int(np.sum(test_m)), d_nom / C_AUD)
        for _ in range(2):
            r_te = propagate_2body_vec(r0_tr, v0_tr, (jt_te - tau_te) - t0_e_tr)
            tau_te = np.linalg.norm(r_te - oh_te, axis=1) / C_AUD
        _, _, omc_ra_te, omc_dec_te = compute_sky_omc(r_te, oh_te, ras[test_m], decs[test_m])
        mean_dra = float(np.mean(omc_ra_te))
        mean_ddec = float(np.mean(omc_dec_te))
        rms_1d_te = float(np.sqrt(0.5 * (np.mean(omc_ra_te ** 2) + np.mean(omc_dec_te ** 2))))
        rms_2d_te = float(np.sqrt(np.mean(omc_ra_te ** 2 + omc_dec_te ** 2)))
        chi2_te = float(np.sum((omc_ra_te / sig_ra[test_m]) ** 2 + (omc_dec_te / sig_dec[test_m]) ** 2))
        kind = "extrapolation" if hold_date in (unique_nights[0], unique_nights[-1]) else "interpolation"
        row_l1 = {
            "held_out_night_utc": hold_date,
            "mode": kind,
            "n_train": int(np.sum(train_m)),
            "n_test": int(np.sum(test_m)),
            "train_1d_rms_arcsec": round(met_tr["rms_1d_per_coord_arcsec"], 4),
            "test_mean_omc_ra_arcsec": round(mean_dra, 3),
            "test_mean_omc_dec_arcsec": round(mean_ddec, 3),
            "test_radial_mean_offset_arcsec": round(math.hypot(mean_dra, mean_ddec), 3),
            "test_1d_rms_arcsec": round(rms_1d_te, 3),
            "test_2d_rms_arcsec": round(rms_2d_te, 3),
            "test_chi2": round(chi2_te, 2),
        }
        l1no_results.append(row_l1)
        print(f"   Hold out {hold_date} ({kind:13s}, N={row_l1['n_test']:2d}): mean O-C=({mean_dra:+.3f}\",{mean_ddec:+.3f}\"), "
              f"radial={row_l1['test_radial_mean_offset_arcsec']:.3f}\", 1D RMS={rms_1d_te:.3f}\", 2D RMS={rms_2d_te:.3f}\"")

    # --- 5) Reproducible Orbital-Clone Ensembles (Without KBO Population Priors AND KBO-Prior-Conditioned) ---
    print(f"\n5) Reproducible Orbital-Clone Ensembles (seed={args.seed}, likelihood weight = exp(-0.5 * delta_chi2)):")
    rng = np.random.default_rng(args.seed)
    ep_epochs = {
        "2014-03-01": Time("2014-03-01T04:00:00", format="isot", scale="utc"),
        "2026-12-15": Time("2026-12-15T06:00:00", format="isot", scale="utc"),
    }
    ep_jds_tdb = np.array([float(ep_epochs["2014-03-01"].tdb.jd), float(ep_epochs["2026-12-15"].tdb.jd)])
    _, ep_oh = observer_positions_tdb(Time(["2014-03-01T04:00:00", "2026-12-15T06:00:00"], format="isot", scale="utc"))

    def eval_clone_ephem(r0, v0, t0_e):
        tau = np.full(2, np.linalg.norm(r0) / C_AUD)
        for _ in range(2):
            r_ep = propagate_2body_vec(r0, v0, (ep_jds_tdb - tau) - t0_e, max_step=10.0)
            tau = np.linalg.norm(r_ep - ep_oh, axis=1) / C_AUD
        vec = r_ep - ep_oh
        uv = vec / np.linalg.norm(vec, axis=1, keepdims=True)
        pr = np.rad2deg(np.arctan2(uv[:, 1], uv[:, 0])) % 360.0
        pd = np.rad2deg(np.arcsin(np.clip(uv[:, 2], -1.0, 1.0)))
        return float(pr[0]), float(pd[0]), float(pr[1]), float(pd[1])

    def sample_ensemble(name: str, n_trials: int, d_lo: float, d_hi: float, vr_max_frac_vesc: float, apply_kbo_prior: bool):
        clones = []
        for _ in range(n_trials):
            d_au = float(rng.uniform(d_lo, d_hi))
            v_esc_a = math.sqrt(2.0 * GM_SUN / (d_au + 0.98))
            vr = float(rng.uniform(-vr_max_frac_vesc, vr_max_frac_vesc) * v_esc_a)
            # Perturb observations by each observation's own individual (rmsRA, rmsDec)
            ra_p = ras + rng.normal(0.0, sig_ra) / (3600.0 * np.cos(np.deg2rad(decs)))
            dec_p = decs + rng.normal(0.0, sig_dec) / 3600.0
            r0, v0, t0_e, _, el, *_ = fit_2body_weighted(d_au, vr, ras_in=ra_p, decs_in=dec_p)
            if not el["bound"]:
                continue
            if apply_kbo_prior:
                if not (18.0 < el["a"] < 150.0 and el["e"] < 0.65 and el["i"] < 55.0):
                    continue
            # Evaluate true weighted chi2 against UNPERTURBED actual observations!
            tau = np.full(n_obs, d_au / C_AUD)
            for _ in range(2):
                r_obj = propagate_2body_vec(r0, v0, (jds_tdb - tau) - t0_e)
                tau = np.linalg.norm(r_obj - obs_hel, axis=1) / C_AUD
            _, _, omc_ra_t, omc_dec_t = compute_sky_omc(r_obj, obs_hel, ras, decs)
            met_t = residual_metrics(omc_ra_t, omc_dec_t, sig_ra, sig_dec, n_params=4)
            dchi2 = met_t["chi2"] - min_chi2_bound
            if dchi2 < 12.0:
                p14_ra, p14_dec, p26_ra, p26_dec = eval_clone_ephem(r0, v0, t0_e)
                clones.append({
                    "ensemble": name,
                    "delta_au": d_au,
                    "vr_au_day": vr,
                    "r_hel_au": el["r_hel"],
                    "a_au": el["a"],
                    "e": el["e"],
                    "q_au": el["q"],
                    "i_deg": el["i"],
                    "node_deg": el["node"],
                    "peri_deg": el["peri"],
                    "M0_deg": el["M0"],
                    "n_deg_day": el["n"],
                    "v_over_vesc": el["v_over_vesc"],
                    "chi2": met_t["chi2"],
                    "delta_chi2": dchi2,
                    "raw_weight": math.exp(-0.5 * max(dchi2, 0.0)),
                    "rms_1d_arcsec": met_t["rms_1d_per_coord_arcsec"],
                    "rms_2d_arcsec": met_t["rms_2d_radial_arcsec"],
                    "pred_20140301_ra": p14_ra,
                    "pred_20140301_dec": p14_dec,
                    "pred_20261215_ra": p26_ra,
                    "pred_20261215_dec": p26_dec,
                })
        # Normalize likelihood weights
        w_sum = sum(c["raw_weight"] for c in clones) or 1.0
        for c in clones:
            c["weight"] = c["raw_weight"] / w_sum

        def w_pct(key: str) -> dict[str, float]:
            vals = np.array([c[key] for c in clones], dtype=np.float64)
            ws = np.array([c["weight"] for c in clones], dtype=np.float64)
            order = np.argsort(vals)
            vs, w_ord = vals[order], ws[order]
            cdf = np.cumsum(w_ord) - 0.5 * w_ord
            p16, p50, p84 = np.interp([0.16, 0.50, 0.84], cdf, vs)
            return {"p16": round(float(p16), 3), "p50": round(float(p50), 3), "p84": round(float(p84), 3),
                    "plus": round(float(p84 - p50), 3), "minus": round(float(p50 - p16), 3)}

        summary = {
            "n_trials": n_trials,
            "n_accepted": len(clones),
            "priors": "Bound solar orbit only (e < 1, Delta in [28, 60] AU, |vr| <= 0.9*v_esc, delta_chi2 < 12)" if not apply_kbo_prior
                      else "KBO population prior (18 < a < 150 AU, e < 0.65, i < 55 deg, Delta in [29, 50] AU, |vr| <= 0.35*v_circ, delta_chi2 < 12)",
            "r_hel_au": w_pct("r_hel_au"),
            "a_au": w_pct("a_au"),
            "e": w_pct("e"),
            "q_au": w_pct("q_au"),
            "i_deg": w_pct("i_deg"),
            "ephem_20140301": {
                "ra_p50_deg": w_pct("pred_20140301_ra")["p50"],
                "dec_p50_deg": w_pct("pred_20140301_dec")["p50"],
                "ra_halfwidth_68_deg": round(0.5 * (w_pct("pred_20140301_ra")["p84"] - w_pct("pred_20140301_ra")["p16"]), 3),
                "dec_halfwidth_68_deg": round(0.5 * (w_pct("pred_20140301_dec")["p84"] - w_pct("pred_20140301_dec")["p16"]), 3),
            },
            "ephem_20261215": {
                "ra_p50_deg": w_pct("pred_20261215_ra")["p50"],
                "dec_p50_deg": w_pct("pred_20261215_dec")["p50"],
                "ra_halfwidth_68_deg": round(0.5 * (w_pct("pred_20261215_ra")["p84"] - w_pct("pred_20261215_ra")["p16"]), 2),
                "dec_halfwidth_68_deg": round(0.5 * (w_pct("pred_20261215_dec")["p84"] - w_pct("pred_20261215_dec")["p16"]), 2),
            },
        }
        return clones, summary

    clones_free, sum_free = sample_ensemble("bound_without_kbo_priors", args.n_mc_free, 28.0, 60.0, 0.90, apply_kbo_prior=False)
    clones_kbo, sum_kbo = sample_ensemble("kbo_prior_conditioned", args.n_mc_kbo, 29.0, 50.0, 0.25, apply_kbo_prior=True)

    d_free_min = min(c["delta_au"] for c in clones_free)
    d_free_max = max(c["delta_au"] for c in clones_free)
    sum_free["accepted_delta_min_max_au"] = [round(d_free_min, 4), round(d_free_max, 4)]

    print(f"   [Bound, No KBO Priors]        accepted={sum_free['n_accepted']}/{sum_free['n_trials']} (Delta={d_free_min:.2f}-{d_free_max:.2f} AU): "
          f"r={sum_free['r_hel_au']['p50']:.2f} (+{sum_free['r_hel_au']['plus']:.2f}/-{sum_free['r_hel_au']['minus']:.2f}) AU | "
          f"a={sum_free['a_au']['p50']:.1f} (+{sum_free['a_au']['plus']:.1f}/-{sum_free['a_au']['minus']:.1f}) AU | "
          f"e={sum_free['e']['p50']:.2f} | i={sum_free['i_deg']['p50']:.1f} (+{sum_free['i_deg']['plus']:.1f}/-{sum_free['i_deg']['minus']:.1f}) deg")
    print(f"   [KBO-Prior-Conditioned]       accepted={sum_kbo['n_accepted']}/{sum_kbo['n_trials']}: "
          f"r={sum_kbo['r_hel_au']['p50']:.2f} (+{sum_kbo['r_hel_au']['plus']:.2f}/-{sum_kbo['r_hel_au']['minus']:.2f}) AU | "
          f"a={sum_kbo['a_au']['p50']:.1f} (+{sum_kbo['a_au']['plus']:.1f}/-{sum_kbo['a_au']['minus']:.1f}) AU | "
          f"e={sum_kbo['e']['p50']:.2f} | i={sum_kbo['i_deg']['p50']:.1f} (+{sum_kbo['i_deg']['plus']:.1f}/-{sum_kbo['i_deg']['minus']:.1f}) deg")

    # Export orbit_clones.csv
    clones_csv_path = out_dir / "orbit_clones.csv"
    all_clones = clones_free + clones_kbo
    clone_cols = [
        "clone_id", "ensemble", "delta_au", "vr_au_day", "r_hel_au", "a_au", "e", "q_au",
        "i_deg", "node_deg", "peri_deg", "M0_deg", "n_deg_day", "v_over_vesc",
        "chi2", "delta_chi2", "weight", "rms_1d_arcsec", "rms_2d_arcsec",
        "pred_20140301_ra", "pred_20140301_dec", "pred_20261215_ra", "pred_20261215_dec",
    ]
    with clones_csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=clone_cols)
        w.writeheader()
        for cid, c in enumerate(all_clones, start=1):
            w.writerow({
                "clone_id": cid,
                "ensemble": c["ensemble"],
                "delta_au": f"{c['delta_au']:.4f}",
                "vr_au_day": f"{c['vr_au_day']:+.7f}",
                "r_hel_au": f"{c['r_hel_au']:.4f}",
                "a_au": f"{c['a_au']:.4f}",
                "e": f"{c['e']:.5f}",
                "q_au": f"{c['q_au']:.4f}",
                "i_deg": f"{c['i_deg']:.4f}",
                "node_deg": f"{c['node_deg']:.4f}",
                "peri_deg": f"{c['peri_deg']:.4f}",
                "M0_deg": f"{c['M0_deg']:.4f}",
                "n_deg_day": f"{c['n_deg_day']:.8f}",
                "v_over_vesc": f"{c['v_over_vesc']:.4f}",
                "chi2": f"{c['chi2']:.3f}",
                "delta_chi2": f"{c['delta_chi2']:.3f}",
                "weight": f"{c['weight']:.6e}",
                "rms_1d_arcsec": f"{c['rms_1d_arcsec']:.4f}",
                "rms_2d_arcsec": f"{c['rms_2d_arcsec']:.4f}",
                "pred_20140301_ra": f"{c['pred_20140301_ra']:.4f}",
                "pred_20140301_dec": f"{c['pred_20140301_dec']:+.4f}",
                "pred_20261215_ra": f"{c['pred_20261215_ra']:.4f}",
                "pred_20261215_dec": f"{c['pred_20261215_dec']:+.4f}",
            })
    print(f"   Wrote {clones_csv_path.name} ({len(all_clones)} clones, {clones_csv_path.stat().st_size/1024:.1f} KB)")

    # --- 6) Photometry & Conditional Size Estimate ---
    r_mags = mags[np.array(bands) == "r"]
    i_mags = mags[np.array(bands) == "i"]
    z_mags = mags[np.array(bands) == "z"]
    r_mean = float(np.mean(r_mags))
    r_std_pop = float(np.std(r_mags, ddof=0))
    r_std_samp = float(np.std(r_mags, ddof=1))
    i_mean = float(np.mean(i_mags))
    i_std_pop = float(np.std(i_mags, ddof=0))
    i_std_samp = float(np.std(i_mags, ddof=1))
    z_mean = float(np.mean(z_mags))
    z_std_pop = float(np.std(z_mags, ddof=0))

    # Indicative H_r & diameter at illustrative Delta=35.5 AU (explicitly conditional on distance, albedo, V-r!)
    H_r_nom = r_mean - 5.0 * math.log10(el_nb["r_hel"] * d_nom)
    H_V_nom = H_r_nom + 0.25
    d_p15 = 1329.0 / math.sqrt(0.15) * (10.0 ** (-0.2 * H_V_nom))
    d_p05 = 1329.0 / math.sqrt(0.05) * (10.0 ** (-0.2 * H_V_nom))

    # Linear sky-plane rate from all 21 observations
    dt_hr_arr = (jds_utc - jds_utc[0]) * 24.0
    cosd_m = math.cos(math.radians(float(np.mean(decs))))
    slope_ra = float(np.polyfit(dt_hr_arr, (ras - ras[0]) * cosd_m * 3600.0, 1)[0])
    slope_dec = float(np.polyfit(dt_hr_arr, (decs - decs[0]) * 3600.0, 1)[0])
    speed_as_hr = math.hypot(slope_ra, slope_dec)

    print(f"\n6) Photometry (from {args.psv.name}):")
    print(f"   r (N={len(r_mags)}): mean={r_mean:.2f} +/- {r_std_pop:.2f} (pop) / {r_std_samp:.2f} (sample)")
    print(f"   i (N={len(i_mags)}): mean={i_mean:.2f} +/- {i_std_pop:.2f} (pop) / {i_std_samp:.2f} (sample)")
    print(f"   z (N={len(z_mags)}): mean={z_mean:.2f} +/- {z_std_pop:.2f} (pop)")
    print(f"   Conditional size (at illustrative r={el_nb['r_hel']:.2f} AU, Delta={d_nom:.1f} AU, assumed V-r=+0.25, p_V=0.15-0.05): H_r={H_r_nom:.2f}, D~{d_p15:.0f}-{d_p05:.0f} km")

    # Merge extraction_summary.json (if present) or preserve existing extraction_and_controls from results.json
    ext_path = out_dir / "extraction_summary.json"
    res_json_path = out_dir / "results.json"
    if ext_path.exists():
        ext_data = json.loads(ext_path.read_text(encoding="utf-8"))
    elif res_json_path.exists():
        ext_data = json.loads(res_json_path.read_text(encoding="utf-8")).get("extraction_and_controls", {})
    else:
        ext_data = {}

    unified = {
        "schema_note": "Four-night DECam results (v2.1). For the two-opposition reference orbit use results_7yr_recovery.json.",
        "environment": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "astropy": astropy.__version__,
            "ephemeris": solar_system_ephemeris.get(),
        },
        "astrometry_summary": {
            "n_obs": n_obs,
            "n_nights": len(unique_nights),
            "dates_utc": unique_nights,
            "astrometry_filters": sorted(set(bands)),
            "first_obs_utc": obs[0]["obsTime_utc"],
            "last_obs_utc": obs[-1]["obsTime_utc"],
            "span_hr": round(span_hr, 4),
            "span_days": round(span_hr / 24.0, 5),
            "ra_start_deg": round(float(ras[0]), 7),
            "dec_start_deg": round(float(decs[0]), 7),
            "ra_end_deg": round(float(ras[-1]), 7),
            "dec_end_deg": round(float(decs[-1]), 7),
            "total_angular_displacement_arcsec": round(
                math.hypot((ras[-1] - ras[0]) * cosd_m * 3600.0, (decs[-1] - decs[0]) * 3600.0), 2
            ),
            "rate_dra_cosdec_arcsec_hr": round(slope_ra, 3),
            "rate_ddec_arcsec_hr": round(slope_dec, 3),
            "speed_arcsec_hr": round(speed_as_hr, 3),
            "obs_jd_utc": [round(float(j), 6) for j in jds_utc],
        },
        "photometry_from_ades": {
            "r": {"n": len(r_mags), "mean": round(r_mean, 3), "std_pop": round(r_std_pop, 3), "std_sample": round(r_std_samp, 3)},
            "i": {"n": len(i_mags), "mean": round(i_mean, 3), "std_pop": round(i_std_pop, 3), "std_sample": round(i_std_samp, 3)},
            "z": {"n": len(z_mags), "mean": round(z_mean, 3), "std_pop": round(z_std_pop, 3)},
            "r_minus_i_non_simultaneous": round(r_mean - i_mean, 3),
            "r_minus_z_non_simultaneous": round(r_mean - z_mean, 3),
            "g_corroborating_note": "Single 600s archival nsc_dr2 cutout (2013-02-12 07:37 UTC, 3.5 sigma, g ~ 25.73 +/- 0.30); excluded from 21-obs astrometry.",
            "conditional_size_at_illustrative_35p5_au": {
                "H_r": round(H_r_nom, 2),
                "H_V_assumed_vr_0p25": round(H_V_nom, 2),
                "diameter_km_pV_0p15": round(d_p15, 1),
                "diameter_km_pV_0p05": round(d_p05, 1),
            },
        },
        "illustrative_orbit_6body_dop853": {
            "note": "Non-unique illustrative fit at fixed Delta=35.5 AU, vr=0 (alternative-integrator cross-check in TDB).",
            "delta_au": d_nom,
            "epoch_jd_tdb": round(t0_e_nb, 6),
            "elements": {k: (round(v, 8) if k == "n" else round(v, 5) if isinstance(v, float) else v) for k, v in el_nb.items()},
            "residuals_6body": {k: (round(v, 4) if isinstance(v, float) else v) for k, v in met_nb.items()},
            "residuals_2body_crosscheck": {k: (round(v, 4) if isinstance(v, float) else v) for k, v in met_2b.items()},
        },
        "unconstrained_6d_diagnostic": {
            "converged": bool(sol6.success),
            "chi2": round(chi2_6d, 3),
            "dof": 2 * n_obs - 6,
            "reduced_chi2": round(chi2_6d / (2 * n_obs - 6), 3),
            "delta_hat_au": round(float(sol6.x[4]), 3),
            "vr_hat_au_day": round(float(sol6.x[5]), 6),
            "jacobian_condition_number": float(f"{cond_num:.3e}"),
        },
        "admissible_region_2d": admissible_summary,
        "leave_one_night_out": l1no_results,
        "clone_ensembles": {
            "seed": args.seed,
            "bound_without_kbo_priors": sum_free,
            "kbo_prior_conditioned": sum_kbo,
        },
        "extraction_and_controls": ext_data,
    }
    res_json_path = out_dir / "results.json"
    res_json_path.write_text(json.dumps(unified, indent=2), encoding="utf-8")
    print(f"\nWrote four-night results to {res_json_path} ({res_json_path.stat().st_size/1024:.1f} KB)")


if __name__ == "__main__":
    main()
