#!/usr/bin/env python3
"""
Standalone pure-stdlib offline verifier for:
  gaia-dr4-toi3686d-toi1605c-hj-outer-giants

Recomputes directly from frozen Gaia DR4 1D-AL transit normal points:
  1. SHA-256 integrity of frozen CSV tables
  2. Exact 5-parameter vs 7-parameter weighted least squares (WLS) via Gaussian elimination
  3. Acceleration magnitude |g|, position angle PA, dchi2, dBIC, and scaled SNR
  4. Independent FoV1 vs FoV2 directional acceleration cosine
  5. Leave-one-transit-out (LOTO) jackknife minimum dchi2
  6. Nested 2018-12-03 refocus-step test (dchi2(accel|step) vs dchi2(step|accel))
  7. Dual raw vs tentative_parallax_bias-corrected minimum companion masses M_min(3/5 AU)
  8. Exact N=60 matched quiet planet-host Clopper-Pearson 95% upper bound check
"""
import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
AU_KM = 149597870.7
YR_SEC = 365.25 * 86400.0
G_MSUN_AU3_YR2 = 4.0 * math.pi * math.pi
MJ_PER_MSUN = 1047.56


def solve_linear(A, b):
    """Pure-stdlib Gaussian elimination with partial pivoting."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[piv] = M[piv], M[col]
        if abs(M[col][col]) < 1e-18:
            raise RuntimeError("Singular normal matrix")
        inv_p = 1.0 / M[col][col]
        for j in range(col, n + 1):
            M[col][j] *= inv_p
        for r in range(n):
            if r != col:
                f = M[r][col]
                if f != 0.0:
                    for j in range(col, n + 1):
                        M[r][j] -= f * M[col][j]
    return [M[i][n] for i in range(n)]


def invert_matrix(A):
    n = len(A)
    cols = []
    for k in range(n):
        e = [1.0 if i == k else 0.0 for i in range(n)]
        cols.append(solve_linear(A, e))
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def fit_wls(X, y, err):
    n = len(y)
    p = len(X[0])
    XtWX = [[0.0] * p for _ in range(p)]
    XtWy = [0.0] * p
    for i in range(n):
        w = 1.0 / (err[i] * err[i])
        xi = X[i]
        yi = y[i]
        for a in range(p):
            wa = w * xi[a]
            XtWy[a] += wa * yi
            for b in range(a, p):
                XtWX[a][b] += wa * xi[b]
    for a in range(p):
        for b in range(a):
            XtWX[a][b] = XtWX[b][a]
    coef = solve_linear(XtWX, XtWy)
    chi2 = 0.0
    for i in range(n):
        pred = sum(X[i][j] * coef[j] for j in range(p))
        r = (y[i] - pred) / err[i]
        chi2 += r * r
    cov = invert_matrix(XtWX)
    return chi2, coef, cov


def build_rows(recs, mode="5p"):
    X, y, e = [], [], []
    for r in recs:
        t = r["t"]
        s = math.sin(r["psi"])
        c = math.cos(r["psi"])
        row = [s, c, t * s, t * c, r["pf"]]
        if mode in ("7p", "7p_step"):
            row.extend([0.5 * t * t * s, 0.5 * t * t * c])
        if mode in ("step", "7p_step"):
            h = 1.0 if t >= 1.423 else 0.0
            row.extend([h * s, h * c])
        X.append(row)
        y.append(r["w"])
        e.append(r["e"])
    return X, y, e


def m_min_mj(g_mas_yr2, plx_mas, r_au):
    # g (mas/yr^2) / plx (mas) = a_perp in AU/yr^2
    a_au_yr2 = g_mas_yr2 / plx_mas
    return (a_au_yr2 * r_au * r_au / G_MSUN_AU3_YR2) * MJ_PER_MSUN


def main():
    summary = json.loads((HERE / "summary_tables.json").read_text(encoding="utf-8"))
    for fname, expected in summary["sha256"].items():
        actual = hashlib.sha256((HERE / fname).read_bytes()).hexdigest()
        assert actual == expected, f"SHA-256 mismatch for {fname}"
    print("[OK] Frozen CSV SHA-256 integrity verified.")

    by_host = {}
    with (HERE / "transits_flagship.csv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            by_host.setdefault(row["host"], []).append({
                "t": float(row["t_yr_rel2017p5"]),
                "w": float(row["w_mas"]),
                "e": float(row["err_mas"]),
                "psi": float(row["psi_rad"]),
                "pf": float(row["plx_factor_al"]),
                "fov": int(row["fov"]),
            })

    with (HERE / "catalog.csv").open("r", encoding="utf-8") as f:
        cat_rows = list(csv.DictReader(f))

    print("\n=== Gaia DR4 1D-AL Independent Offline Re-Verification ===")
    for cr in cat_rows:
        host = cr["host"]
        recs = by_host[host]
        n = len(recs)
        assert n == int(cr["N_tr"]), f"N_tr mismatch for {host}"
        X5, y5, e5 = build_rows(recs, "5p")
        X7, y7, e7 = build_rows(recs, "7p")
        Xs, ys, es = build_rows(recs, "step")
        X7s, y7s, e7s = build_rows(recs, "7p_step")

        c5, _, _ = fit_wls(X5, y5, e5)
        c7, b7, cov7 = fit_wls(X7, y7, e7)
        cs, _, _ = fit_wls(Xs, ys, es)
        c7s, _, _ = fit_wls(X7s, y7s, e7s)

        dchi2_75 = c5 - c7
        dbic_75 = dchi2_75 - 2.0 * math.log(n)
        a_ra, a_dec = b7[5], b7[6]
        g = math.hypot(a_ra, a_dec)
        # Formal & reduced-chi2-scaled error on |g|
        chi2_red_7 = c7 / (n - 7)
        scale = math.sqrt(max(chi2_red_7, 1.0))
        ga, gd = a_ra / g, a_dec / g
        var_g = ga * ga * cov7[5][5] + gd * gd * cov7[6][6] + 2.0 * ga * gd * cov7[5][6]
        g_err_scaled = math.sqrt(max(var_g, 0.0)) * scale
        snr_scaled = g / g_err_scaled
        pa_deg = math.degrees(math.atan2(a_ra, a_dec)) % 360.0

        # Independent FoV1 vs FoV2 acceleration directional cosine
        r0 = [r for r in recs if r["fov"] == 0]
        r1 = [r for r in recs if r["fov"] == 1]
        _, b0, _ = fit_wls(*build_rows(r0, "7p"))
        _, b1, _ = fit_wls(*build_rows(r1, "7p"))
        g0 = math.hypot(b0[5], b0[6])
        g1 = math.hypot(b1[5], b1[6])
        cos_fov = (b0[5] * b1[5] + b0[6] * b1[6]) / (g0 * g1)

        # Leave-one-transit-out (LOTO) minimum dchi2
        loto_min = min(
            fit_wls(*build_rows(recs[:k] + recs[k + 1:], "5p"))[0]
            - fit_wls(*build_rows(recs[:k] + recs[k + 1:], "7p"))[0]
            for k in range(n)
        )

        dchi2_acc_step = cs - c7s
        dchi2_step_acc = c7 - c7s

        plx_raw = float(cr["plx_raw_mas"])
        plx_corr = float(cr["plx_corr_mas"])
        m3_corr = m_min_mj(g, plx_corr, 3.0)
        m5_corr = m_min_mj(g, plx_corr, 5.0)
        m5_raw = m_min_mj(g, plx_raw, 5.0)

        assert abs(dbic_75 - float(cr["dbic_75"])) < 0.15, f"{host} dbic mismatch"
        assert abs(cos_fov - float(cr["cos_fov_7p"])) < 0.005, f"{host} cos_fov mismatch"
        assert abs(m5_corr - float(cr["mmin_5au_corr_MJ"])) < 0.08, f"{host} m5_corr mismatch"
        assert abs(m5_raw - float(cr["mmin_5au_raw_MJ"])) < 0.08, f"{host} m5_raw mismatch"

        print(
            f"  {host:10s} (N={n:2d}) | dBIC={dbic_75:+6.2f} | g={g*1e3:5.2f}+/-{g_err_scaled*1e3:4.2f} uas/yr2 ({snr_scaled:4.2f}s) "
            f"| PA={pa_deg:5.1f} deg | cos_FoV={cos_fov:+.4f} | LOTO_min={loto_min:5.2f} "
            f"| acc|step={dchi2_acc_step:+5.2f} vs step|acc={dchi2_step_acc:+4.2f} "
            f"| M_min(3/5 AU)={m3_corr:.2f}/{m5_corr:.2f} MJ (raw 5AU={m5_raw:.2f})"
        )

    # Verify N=60 quiet planet-host null calibration (exact Clopper-Pearson 95% two-sided upper bound for k=0/60)
    nc = summary["null_calibration_n60"]
    ctrls = nc["controls"]
    assert len(ctrls) == 60
    n_fp = sum(1 for c in ctrls if c["dbic_75"] >= 20.0 and c["cos_fov_acc"] >= 0.85)
    assert n_fp == 0
    cp95_hi = 1.0 - (0.025) ** (1.0 / len(ctrls))
    assert abs(cp95_hi - nc["clopper_pearson_95_ci"][1]) < 0.001
    print(f"\n[OK] Matched quiet planet-host controls: {n_fp}/60 pass vetting (max dBIC={max(c['dbic_75'] for c in ctrls):+.2f}, CP 95% CI=[0.00%, {cp95_hi*100:.2f}%]).")
    print("[PASS] All offline verification assertions succeeded.")


if __name__ == "__main__":
    main()
