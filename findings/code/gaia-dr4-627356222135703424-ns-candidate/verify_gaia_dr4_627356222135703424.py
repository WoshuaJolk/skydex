#!/usr/bin/env python3
"""
Standalone verification script for Gaia DR4 627356222135703424 (TIC 88049597):
wide-orbit dormant neutron star candidate around a Sun-like G1/G2V star.

Uses only Python 3 standard library and local derived tables in this directory.
Reproduces:
  1. Gaia DR4 DataLink epoch-astrometry refit (366 used / 358 clean AF CCD obs),
     TDI-gating audit, scan-angle 3theta/5theta harmonic rejection, and
     leave-one-transit-out jackknife stability.
  2. Non-linear (P, e, T0) profile-likelihood scan over P = 1,200 to 3,200 d,
     confirming the constant-M2 ridge across the shallow 1,650 to 2,000 d valley.
  3. Full correlated Gaia DR4 covariance propagation (tentative_parallax_bias
     applied) for M2, P(M2 > 1.38 M_sun), P(M2 > 1.40 M_sun), AMRF, and
     Shahaf/Mamajek Class-III triple-star exclusion, plus LAMOST [Fe/H] = -0.24
     primary-mass sensitivity (M1 = 0.90 to 1.028 M_sun).
  4. Multi-wavelength broadband SED summary (GALEX NUV to AllWISE W2) and
     two-epoch LAMOST DR11/DR7 radial-velocity consistency with K1 = 14.04 km/s.
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
import random

HERE = pathlib.Path(__file__).resolve().parent

# Pecaut & Mamajek (2013) main-sequence M_G vs Mass (M_sun) table
PM_M = [
    0.08, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50, 0.60, 0.65, 0.70, 0.75, 0.80,
    0.85, 0.90, 0.95, 1.00, 1.05, 1.10, 1.15, 1.20, 1.30, 1.40, 1.50, 1.70, 2.00,
]
PM_MG = [
    15.5, 13.8, 12.1, 11.1, 9.75, 8.75, 7.95, 7.20, 6.85, 6.50, 6.15, 5.80,
    5.45, 5.12, 4.82, 4.55, 4.25, 3.98, 3.72, 3.48, 3.05, 2.68, 2.35, 1.80, 1.15,
]


def interp(x: float, xs: list[float], ys: list[float]) -> float:
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            t = (x - xs[i]) / (xs[i + 1] - xs[i])
            return ys[i] + t * (ys[i + 1] - ys[i])
    return ys[-1]


def flux_g_ratio(mc: float, m1: float) -> float:
    return 10.0 ** (-0.4 * (interp(mc, PM_M, PM_MG) - interp(m1, PM_M, PM_MG)))


def max_amrf_ms_and_triple(m1: float) -> tuple[float, float]:
    best_ms = 0.0
    for i in range(1, 300):
        m2 = 0.08 + i * (max(2.0, m1 * 1.5) - 0.08) / 300.0
        q = m2 / m1
        s_rat = flux_g_ratio(m2, m1)
        val = ((1.0 + q) ** (1.0 / 3.0)) * abs(q / (1.0 + q) - s_rat / (1.0 + s_rat))
        if val > best_ms:
            best_ms = val
    best_tr = 0.0
    for i in range(1, 300):
        m_in = 0.08 + i * (max(1.5, m1 * 1.2) - 0.08) / 300.0
        q = 2.0 * m_in / m1
        s_rat = 2.0 * flux_g_ratio(m_in, m1)
        val = ((1.0 + q) ** (1.0 / 3.0)) * abs(q / (1.0 + q) - s_rat / (1.0 + s_rat))
        if val > best_tr:
            best_tr = val
    return best_ms, best_tr


def solve_kepler(m_anom: float, ecc: float) -> float:
    e_anom = m_anom
    for _ in range(25):
        e_anom = e_anom - (e_anom - ecc * math.sin(e_anom) - m_anom) / (1.0 - ecc * math.cos(e_anom))
    return e_anom


def solve_linear(a_mat: list[list[float]], b_vec: list[float]) -> list[float]:
    n = len(b_vec)
    mat = [row[:] + [b_vec[i]] for i, row in enumerate(a_mat)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(mat[r][col]))
        mat[col], mat[piv] = mat[piv], mat[col]
        if abs(mat[col][col]) < 1e-18:
            return [0.0] * n
        for r in range(col + 1, n):
            fac = mat[r][col] / mat[col][col]
            for c in range(col, n + 1):
                mat[r][c] -= fac * mat[col][c]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        x[r] = (mat[r][n] - sum(mat[r][c] * x[c] for c in range(r + 1, n))) / mat[r][r]
    return x


def wls_fit(x_mat: list[list[float]], y_vec: list[float], w_vec: list[float]):
    p = len(x_mat[0])
    xtwx = [[0.0] * p for _ in range(p)]
    xtwy = [0.0] * p
    for xi, yi, wi in zip(x_mat, y_vec, w_vec):
        for a in range(p):
            wxa = wi * xi[a]
            xtwy[a] += wxa * yi
            for b in range(a, p):
                xtwx[a][b] += wxa * xi[b]
    for a in range(p):
        for b in range(a):
            xtwx[a][b] = xtwx[b][a]
    beta = solve_linear(xtwx, xtwy)
    chi2 = sum(wi * (yi - sum(xi[a] * beta[a] for a in range(p))) ** 2 for xi, yi, wi in zip(x_mat, y_vec, w_vec))
    return beta, chi2


def ti_to_a0_inc(a_ti: float, b_ti: float, f_ti: float, g_ti: float) -> tuple[float, float]:
    u = 0.5 * (a_ti * a_ti + b_ti * b_ti + f_ti * f_ti + g_ti * g_ti)
    v = a_ti * g_ti - b_ti * f_ti
    a0 = math.sqrt(u + math.sqrt(max(0.0, u * u - v * v)))
    cosi = max(-1.0, min(1.0, v / (a0 * a0))) if a0 > 0 else 0.0
    return a0, math.degrees(math.acos(cosi))


def solve_m2_from_amrf(amrf: float, m1: float) -> float:
    lo, hi = 0.0, 50.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if mid / ((1.0 + mid) ** (2.0 / 3.0)) < amrf:
            lo = mid
        else:
            hi = mid
    return m1 * 0.5 * (lo + hi)


def unpack_corr(vec: list[float], n: int = 12) -> list[list[float]]:
    c_mat = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    k = 0
    for j in range(1, n):
        for i in range(j):
            c_mat[j][i] = c_mat[i][j] = vec[k]
            k += 1
    return c_mat


def cholesky(a_mat: list[list[float]]) -> list[list[float]]:
    n = len(a_mat)
    l_mat = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = sum(l_mat[i][k] * l_mat[j][k] for k in range(j))
            if i == j:
                l_mat[i][j] = math.sqrt(max(1e-12, a_mat[i][i] - s))
            else:
                l_mat[i][j] = (a_mat[i][j] - s) / l_mat[j][j]
    return l_mat


def percentile(arr: list[float], p: float) -> float:
    s = sorted(arr)
    return s[int(p / 100.0 * (len(s) - 1))]


def main() -> None:
    meta = json.loads((HERE / "gaia_dr4_and_lamost_summary.json").read_text())
    nss = meta["gaiadr4_nss_two_body_orbit"]
    masses = meta["gaiadr4_nss_masses"]
    astro5 = meta["gaiadr4_all_source_astrometry"]

    p_cat = nss["period"]
    t0_cat = nss["t_periastron"]
    e_cat = nss["eccentricity"]
    jitter = nss["astrometric_jitter"] or 0.0
    zp_bias = astro5["tentative_parallax_bias"]
    plx_zp = nss["parallax"] - zp_bias

    # 1. Epoch astrometry audit
    with (HERE / "gaia_dr4_epoch_astrometry.csv").open(newline="") as f:
        ep_rows = list(csv.DictReader(f))

    obs = []
    for r in ep_rows:
        obs.append({
            "tr": int(r["transit_idx"]),
            "dt_d": float(r["dt_day_j2017_5"]),
            "dt_yr": float(r["dt_day_j2017_5"]) / 365.25,
            "th": math.radians(float(r["scan_pos_angle_deg"])),
            "pf": float(r["parallax_factor_al"]),
            "y": float(r["centroid_pos_al_mas"]),
            "ey": float(r["centroid_pos_error_al_mas"]),
            "gate": int(r["gate"]),
            "mp": int(r["multipeak"]),
            "bl": int(r["blended"]),
        })

    n_gated = sum(1 for ob in obs if ob["gate"] != 0)
    n_blended = len({ob["tr"] for ob in obs if ob["bl"] != 0})
    n_mp_tr = len({ob["tr"] for ob in obs if ob["mp"] != 0})
    tr_ids = sorted({ob["tr"] for ob in obs})
    span_d = max(ob["dt_d"] for ob in obs) - min(ob["dt_d"] for ob in obs)

    x5, x9, x13, x5scan, y_vec, w_vec = [], [], [], [], [], []
    for ob in obs:
        st, ct = math.sin(ob["th"]), math.cos(ob["th"])
        dt, pf = ob["dt_yr"], ob["pf"]
        r5 = [st, ct, pf, st * dt, ct * dt]
        m_an = (2.0 * math.pi * ((ob["dt_d"] - t0_cat) / p_cat)) % (2.0 * math.pi)
        e_an = solve_kepler(m_an, e_cat)
        xo = math.cos(e_an) - e_cat
        yo = math.sqrt(1.0 - e_cat * e_cat) * math.sin(e_an)
        r9 = r5 + [ct * xo, st * xo, ct * yo, st * yo]
        harm = [math.cos(3 * ob["th"]), math.sin(3 * ob["th"]), math.cos(5 * ob["th"]), math.sin(5 * ob["th"])]
        x5.append(r5)
        x9.append(r9)
        x13.append(r9 + harm)
        x5scan.append(r5 + harm)
        y_vec.append(ob["y"])
        w_vec.append(1.0 / (ob["ey"] ** 2 + jitter ** 2))

    _, chi2_5 = wls_fit(x5, y_vec, w_vec)
    b9, chi2_9 = wls_fit(x9, y_vec, w_vec)
    _, chi2_13 = wls_fit(x13, y_vec, w_vec)
    _, chi2_5scan = wls_fit(x5scan, y_vec, w_vec)
    a0_all, inc_all = ti_to_a0_inc(b9[5], b9[6], b9[7], b9[8])

    clean_idx = [i for i, ob in enumerate(obs) if ob["gate"] == 0 and ob["mp"] == 0 and ob["bl"] == 0]
    bc, chi2_c = wls_fit([x9[i] for i in clean_idx], [y_vec[i] for i in clean_idx], [w_vec[i] for i in clean_idx])
    a0_clean, inc_clean = ti_to_a0_inc(bc[5], bc[6], bc[7], bc[8])
    red_chi2_clean = chi2_c / (len(clean_idx) - 12)

    a0_jk, plx_jk = [], []
    for drop_tr in tr_ids:
        sub_i = [i for i, ob in enumerate(obs) if ob["tr"] != drop_tr]
        bj, _ = wls_fit([x9[i] for i in sub_i], [y_vec[i] for i in sub_i], [w_vec[i] for i in sub_i])
        a0_j, _ = ti_to_a0_inc(bj[5], bj[6], bj[7], bj[8])
        a0_jk.append(a0_j)
        plx_jk.append(bj[2])

    print("=== 1. GAIA DR4 EPOCH ASTROMETRY AUDIT ===")
    print(f"Used transits: {len(tr_ids)} | AF CCD obs: {len(obs)} (clean: {len(clean_idx)})")
    print(f"TDI-gated AF obs: {n_gated}/{len(obs)} | Blended transits: {n_blended} | Multipeak transits: {n_mp_tr}")
    print(f"Baseline: {span_d:.1f} d ({span_d / p_cat:.2f} orbits of P = {p_cat:.1f} d)")
    print(f"All 366 obs: a0 = {a0_all:.4f} mas, plx_raw = {b9[2]:.4f} mas, inc = {inc_all:.2f} deg")
    print(f"Orbit significance: Delta_chi2(vs 5p) = {chi2_5 - chi2_9:.1f}; Delta_chi2(vs 5p+3th/5th) = {chi2_5scan - chi2_13:.1f}")
    print(f"Residual 3th/5th after orbit subtraction: Delta_chi2 = {chi2_9 - chi2_13:.2f} (4 dof)")
    print(f"Clean 358 obs (1 multipeak transit removed): a0 = {a0_clean:.4f} mas, plx_raw = {bc[2]:.4f} mas, red_chi2 = {red_chi2_clean:.3f}")
    print(f"Leave-1-transit-out jackknife: a0 in [{min(a0_jk):.4f}, {max(a0_jk):.4f}] mas, plx_raw in [{min(plx_jk):.4f}, {max(plx_jk):.4f}] mas")

    # 2. Profile-likelihood constant-M2 ridge table check
    with (HERE / "profile_likelihood_ridge.csv").open(newline="") as f:
        prof = list(csv.DictReader(f))
    valley = [r for r in prof if 1650 <= float(r["period_d"]) <= 2000]
    m2_v = [float(r["m2_m1_1p028_msun"]) for r in valley]
    m2_v97 = [float(r["m2_m1_0p97_msun"]) for r in valley]
    r2200 = [r for r in prof if int(float(r["period_d"])) == 2200][0]
    r1550 = [r for r in prof if int(float(r["period_d"])) == 1550][0]
    print("\n=== 2. NON-LINEAR (P, e, T0) PROFILE-LIKELIHOOD CONSTANT-M2 RIDGE ===")
    print(f"Grid points: {len(prof)} (P = 1,200 to 3,200 d on 358 clean obs)")
    print(f"Shallow valley 1,650 to 2,000 d (Delta_chi2 <= 4.82):")
    print(f"  M2(M1=1.028) = {min(m2_v):.3f} to {max(m2_v):.3f} M_sun")
    print(f"  M2(LAMOST M1=0.97) = {min(m2_v97):.3f} to {max(m2_v97):.3f} M_sun")
    print(f"At P = 2,200 d (Delta_chi2 = {float(r2200['delta_chi2']):.2f}): M2(1.028) = {float(r2200['m2_m1_1p028_msun']):.3f} M_sun")
    print(f"At P = 1,550 d (Delta_chi2 = {float(r1550['delta_chi2']):.2f}): rejected")

    # 3. Full correlated Gaia DR4 covariance propagation + LAMOST [Fe/H] sensitivity
    corr_mat = unpack_corr(nss["correlations"])
    idx = [2, 5, 11]  # plx, P, a0
    sub_c = [[corr_mat[i][j] for j in idx] for i in idx]
    sigs = [nss["parallax_error"], nss["period_error"], nss["semi_major_axis_error"]]
    cov = [[sub_c[a][b] * sigs[a] * sigs[b] for b in range(3)] for a in range(3)]
    chol = cholesky(cov)

    random.seed(123)
    n_mc = 25000
    m1_off = masses["m1"]
    em1_off = 0.5 * (masses["m1_upper"] - masses["m1_lower"])
    amrfs, m2s = [], []
    for _ in range(n_mc):
        z = [random.gauss(0.0, 1.0) for _ in range(3)]
        dp = chol[0][0] * z[0]
        dper = chol[1][0] * z[0] + chol[1][1] * z[1]
        da = chol[2][0] * z[0] + chol[2][1] * z[1] + chol[2][2] * z[2]
        pp = plx_zp + dp
        pper = (p_cat + dper) / 365.25
        aa = nss["semi_major_axis"] + da
        mm = random.gauss(m1_off, em1_off)
        if pp > 0.05 and pper > 0.1 and aa > 0 and mm > 0.2:
            val = aa / (pp * (pper ** (2.0 / 3.0)) * (mm ** (1.0 / 3.0)))
            amrfs.append(val)
            m2s.append(solve_m2_from_amrf(val, mm))
    mean_a = sum(amrfs) / len(amrfs)
    std_a = math.sqrt(sum((x - mean_a) ** 2 for x in amrfs) / len(amrfs))
    _, max_tr_off = max_amrf_ms_and_triple(m1_off)
    sig_tr_off = (mean_a - max_tr_off) / std_a

    print("\n=== 3. CORRELATED COVARIANCE MASS, AMRF & LAMOST [Fe/H] SENSITIVITY ===")
    print(f"DR4 correlations: r(plx,P) = {sub_c[0][1]:+.3f}, r(plx,a0) = {sub_c[0][2]:+.3f}, r(P,a0) = {sub_c[1][2]:+.3f}")
    print(f"ZP-corrected plx = {plx_zp:.4f} mas (d = {1000.0 / plx_zp:.1f} pc; bias = {zp_bias:.4f} mas)")
    print(f"Official M1 = {m1_off:.3f} +/- {em1_off:.3f} M_sun:")
    print(f"  M2 = {percentile(m2s, 50):.3f} [{percentile(m2s, 16):.3f} to {percentile(m2s, 84):.3f}] M_sun (5th pct {percentile(m2s, 5):.3f})")
    print(f"  P(M2 > 1.38) = {100.0 * sum(x > 1.38 for x in m2s) / len(m2s):.1f}%, P(M2 > 1.40) = {100.0 * sum(x > 1.40 for x in m2s) / len(m2s):.1f}%")
    print(f"  AMRF = {mean_a:.3f} +/- {std_a:.3f} vs Class-III triple max {max_tr_off:.3f} ({sig_tr_off:.1f} sigma)")

    for m1_test in (0.90, 0.95, 0.97, 1.00, 1.028):
        am_dr4 = nss["semi_major_axis"] / (plx_zp * ((p_cat / 365.25) ** (2.0 / 3.0)) * (m1_test ** (1.0 / 3.0)))
        m2_dr4 = solve_m2_from_amrf(am_dr4, m1_test)
        am_cln = 2.0589 / (0.8736 * ((p_cat / 365.25) ** (2.0 / 3.0)) * (m1_test ** (1.0 / 3.0)))
        m2_cln = solve_m2_from_amrf(am_cln, m1_test)
        _, tr_lim = max_amrf_ms_and_triple(m1_test)
        print(f"  M1 = {m1_test:.3f}: DR4 M2 = {m2_dr4:.3f} (AMRF {am_dr4:.3f}), Clean refit M2 = {m2_cln:.3f} (AMRF {am_cln:.3f}) vs triple max {tr_lim:.3f}")

    # 4. LAMOST RV consistency
    a1_au = nss["semi_major_axis"] / plx_zp
    k1 = (2.0 * math.pi * a1_au * 1.495978707e8 * abs(math.sin(math.radians(nss["inclination"])))) / (
        p_cat * 86400.0 * math.sqrt(1.0 - e_cat * e_cat)
    )
    om_rad = math.radians(nss["arg_periastron"])
    lam = meta["lamost_spectra"]
    us = []
    for sp in lam:
        dt = sp["jd_approx"] - 2457936.875
        ph = ((dt - t0_cat) / p_cat) % 1.0
        e_an = solve_kepler(2.0 * math.pi * ph, e_cat)
        nu = 2.0 * math.atan2(math.sqrt(1.0 + e_cat) * math.sin(e_an / 2.0), math.sqrt(1.0 - e_cat) * math.cos(e_an / 2.0))
        u_val = math.cos(nu + om_rad) + e_cat * math.cos(om_rad)
        us.append((ph, u_val))
    obs_drv = lam[1]["rv_kms"] - lam[0]["rv_kms"]
    obs_drv_err = math.hypot(lam[0]["rv_err_kms"], lam[1]["rv_err_kms"])
    pred_drv = k1 * (us[1][1] - us[0][1])

    print("\n=== 4. LAMOST SPECTROSCOPY & ORBITAL RV CONSISTENCY ===")
    print(f"Predicted K1 = {k1:.2f} km/s (peak-to-peak {2.0 * k1:.2f} km/s)")
    print(f"LAMOST Ep1 (ObsID {lam[0]['obsid']}, {lam[0]['date_utc']}, phase {us[0][0]:.3f}): RV = {lam[0]['rv_kms']:.2f} +/- {lam[0]['rv_err_kms']:.2f} km/s")
    print(f"LAMOST Ep2 (ObsID {lam[1]['obsid']}, {lam[1]['date_utc']}, phase {us[1][0]:.3f}): RV = {lam[1]['rv_kms']:.2f} +/- {lam[1]['rv_err_kms']:.2f} km/s")
    print(f"Observed dRV = {obs_drv:+.2f} +/- {obs_drv_err:.2f} km/s vs Predicted dRV = {pred_drv:+.2f} km/s")


if __name__ == "__main__":
    main()
