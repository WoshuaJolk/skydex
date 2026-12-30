#!/usr/bin/env python3
"""
Pure Python standard-library verifier for TOI-5013 (TIC 287494667 / Gaia DR4 5221224688997865344).
Zero third-party dependencies. Verifies:
  1. TESS photometry embargo boundary (max_sector <= 98 across all 52 canonical epochs)
  2. Fixed Gaia DR4 NSS outer-orbit LTTE timing chi2 (Linear vs Star A vs Star B)
  3. 2,000-trial wrong-orbit null test (P in 400-3000 d, vs linear and vs quadratic)
  4. Monotonic 1.54x raw fixed 1.5-px depth growth (5,570 -> 8,590 ppm) and
     dilution-corrected fixed 1.5-px growth (7,540 -> 11,853 ppm)
"""

import csv
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
T0_GAIA_J2017_5 = 2451545.0 + 17.5 * 365.25
AU_LIGHT_SEC = 499.0047838361564


def solve_kepler(M: float, e: float) -> float:
    E = M + e * math.sin(M)
    for _ in range(12):
        E -= (E - e * math.sin(E) - M) / (1.0 - e * math.cos(E))
    return E


def z_unit(t_bjd: float, P: float, e: float, om_rad: float, tp_d: float) -> float:
    M = 2.0 * math.pi * ((t_bjd - T0_GAIA_J2017_5) - tp_d) / P
    E = solve_kepler(M, e)
    return (math.cos(E) - e) * math.sin(om_rad) + math.sqrt(1.0 - e * e) * math.sin(E) * math.cos(om_rad)


def wls_solve(cols, y, w):
    p = len(cols)
    n = len(y)
    A = [[0.0] * (p + 1) for _ in range(p)]
    for i in range(p):
        for j in range(p):
            A[i][j] = sum(w[k] * cols[i][k] * cols[j][k] for k in range(n))
        A[i][p] = sum(w[k] * cols[i][k] * y[k] for k in range(n))
    for i in range(p):
        piv = max(range(i, p), key=lambda r: abs(A[r][i]))
        A[i], A[piv] = A[piv], A[i]
        div = A[i][i]
        for j in range(i, p + 1):
            A[i][j] /= div
        for r in range(p):
            if r != i:
                fac = A[r][i]
                for j in range(i, p + 1):
                    A[r][j] -= fac * A[i][j]
    beta = [A[i][p] for i in range(p)]
    chi2 = sum(w[k] * (y[k] - sum(beta[j] * cols[j][k] for j in range(p))) ** 2 for k in range(n))
    return chi2, beta


def main():
    rows = list(csv.DictReader(open(HERE / "toi5013_timing_oc.csv")))
    assert len(rows) == 52, f"Expected 52 epochs, got {len(rows)}"
    max_sec = max(int(r["sector"]) for r in rows)
    assert max_sec <= 98, f"Sector > 98 found: {max_sec}"

    n = [float(r["epoch"]) for r in rows]
    t = [float(r["t_mid_bjd"]) for r in rows]
    s = [float(r["sigma_t_days"]) for r in rows]
    w = [1.0 / (si * si) for si in s]
    tref = round(sum(t) / len(t))
    y = [ti - tref for ti in t]
    ones = [1.0] * len(n)
    n2 = [(ni / 100.0) ** 2 for ni in n]

    chi2_lin, _ = wls_solve([ones, n], y, w)
    chi2_quad, _ = wls_solve([ones, n, n2], y, w)

    # Published Gaia DR4 NSS two-body orbit and masses
    P_out = 1382.786852679817
    e_out = 0.08392552938264
    om_rad = math.radians(304.8481170959523)
    tp_d = 20.35728442695813
    inc_rad = math.radians(95.38665805360164)
    m1, m2 = 1.1982068, 1.0480886
    a_rel = ((m1 + m2) * (P_out / 365.25) ** 2) ** (1.0 / 3.0)
    tau_A_d = (a_rel * m2 / (m1 + m2)) * math.sin(inc_rad) * AU_LIGHT_SEC / 86400.0
    tau_B_d = (a_rel * m1 / (m1 + m2)) * math.sin(inc_rad) * AU_LIGHT_SEC / 86400.0
    z_vec = [z_unit(ti, P_out, e_out, om_rad, tp_d) for ti in t]

    chi2_starB, _ = wls_solve([ones, n], [y[i] + tau_B_d * z_vec[i] for i in range(len(y))], w)
    chi2_starA, _ = wls_solve([ones, n], [y[i] - tau_A_d * z_vec[i] for i in range(len(y))], w)
    chi2_free_lin, beta_free = wls_solve([ones, n, z_vec], y, w)
    chi2_free_quad, _ = wls_solve([ones, n, n2, z_vec], y, w)
    amp_min = beta_free[2] * 1440.0

    assert abs(chi2_lin - 126.39) < 0.05
    assert abs(chi2_starB - 38.17) < 0.05
    assert chi2_starA > 420.0
    assert amp_min < -10.0

    rng = random.Random(42)
    N_WO = 2000
    d_lin = chi2_lin - chi2_free_lin
    d_quad = chi2_quad - chi2_free_quad
    exc_l, exc_q = 0, 0
    for _ in range(N_WO):
        Pr = math.exp(rng.uniform(math.log(400.0), math.log(3000.0)))
        er = rng.uniform(0.0, 0.5)
        omr = rng.uniform(0.0, 2.0 * math.pi)
        tpr = rng.uniform(0.0, Pr)
        zr = [z_unit(ti, Pr, er, omr, tpr) for ti in t]
        cl, _ = wls_solve([ones, n, zr], y, w)
        cq, _ = wls_solve([ones, n, n2, zr], y, w)
        if (chi2_lin - cl) >= d_lin:
            exc_l += 1
        if (chi2_quad - cq) >= d_quad:
            exc_q += 1
    p_l = (exc_l + 1) / (N_WO + 1)
    p_q = (exc_q + 1) / (N_WO + 1)
    assert p_l < 0.02 and p_q < 0.05

    dd = list(csv.DictReader(open(HERE / "toi5013_depth_duration.csv")))
    raw = {r["season"]: float(r["depth_ppm"]) for r in dd if r["dataset"] == "TPF1.5_raw"}
    dil = {r["season"]: float(r["depth_ppm"]) for r in dd if r["dataset"] == "TPF1.5"}
    ratio_raw = raw["Y8"] / raw["Y5"]
    ratio_dil = dil["Y8"] / dil["Y5"]
    assert 1.50 <= ratio_raw <= 1.60 and 1.50 <= ratio_dil <= 1.65

    print(f"PASS: max_sector={max_sec} <= 98 (n=52 epochs)")
    print(f"PASS: Fixed Gaia orbit timing chi2: Linear={chi2_lin:.2f}, Star A={chi2_starA:.2f}, Star B={chi2_starB:.2f} (A_free={amp_min:.2f} min)")
    print(f"PASS: Wrong-orbit null (N={N_WO}): p_lin={p_l:.4f}, p_quad={p_q:.4f}")
    print(f"PASS: Fixed 1.5-px depth growth: raw {raw['Y5']:.0f}->{raw['Y8']:.0f} ppm ({ratio_raw:.2f}x); dil-corr {dil['Y5']:.0f}->{dil['Y8']:.0f} ppm ({ratio_dil:.2f}x)")


if __name__ == "__main__":
    main()
