"""Reproduce mass functions, stripped-star bounds, and ZTF 8.1-yr ellipsoidal
harmonic / phase-shuffle / half-split stability checks for the 5 Gaia DR4
ellipsoidal dark-companion candidates.
"""
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
G_SI = 6.67430e-11
MSUN = 1.98847e30


def solve_m2(f_m: float, m1: float) -> float:
    roots = np.roots([1.0, -f_m, -2.0 * f_m * m1, -f_m * m1**2])
    pos = [float(r.real) for r in roots if abs(r.imag) < 1e-7 and r.real > 0]
    return min(pos)


def main() -> None:
    cat = pd.read_csv(HERE / "catalog.csv")
    print("=== 5 Missed Gaia DR4 Ellipsoidal / X-Ray Dark Companions ===")
    for _, r in cat.iterrows():
        f_m = (
            r["period_orb_d"] * 86400.0 * (r["K1_kms"] * 1000.0) ** 3 * (1.0 - r["eccentricity"] ** 2) ** 1.5
        ) / (2.0 * np.pi * G_SI * MSUN)
        m2_04 = solve_m2(f_m, 0.4)
        print(
            f"Gaia DR4 {int(r['gaia_dr4_source_id'])} (TIC {int(r['tic_id'])}): "
            f"P={r['period_orb_d']:.4f} d, f(M)={f_m:.4f} Msun, "
            f"m2(M1=0.4)={m2_04:.2f} Msun, m2_min={r['m2_min_gaia_msun']:.2f} Msun, "
            f"R1/RL={r['R1_over_RL']:.2f}, P_phot/P_orb={r['P_phot_over_Porb']:.4f}"
        )

    lc = pd.read_csv(HERE / "ztf_164926263130116736_lc.csv")
    p_orb = float(cat.loc[cat["gaia_dr4_source_id"] == 164926263130116736, "period_orb_d"].iloc[0])
    t_mid = 0.5 * (lc["mjd"].min() + lc["mjd"].max())
    print("\n=== Lead Target 164926263130116736 ZTF 8.1-Year Harmonic & Null Checks ===")
    for band in ["ZTF-g", "ZTF-r"]:
        sub = lc[lc["band"] == band]
        t = sub["mjd"].to_numpy()
        y = sub["magpsf_corr"].to_numpy()
        ph = ((t - 58000.0) / p_orb) % 1.0
        X = np.column_stack([
            np.ones_like(ph),
            np.cos(2 * np.pi * ph), np.sin(2 * np.pi * ph),
            np.cos(4 * np.pi * ph), np.sin(4 * np.pi * ph),
            np.cos(6 * np.pi * ph), np.sin(6 * np.pi * ph),
        ])
        b, *_ = np.linalg.lstsq(X, y, rcond=None)
        a1, a2, a3 = np.hypot(b[1], b[2]), np.hypot(b[3], b[4]), np.hypot(b[5], b[6])
        rng = np.random.default_rng(42)
        null_a2 = [float(np.hypot(*np.linalg.lstsq(X, rng.permutation(y), rcond=None)[0][3:5])) for _ in range(1000)]
        p_val = float(np.mean(np.array(null_a2) >= a2))
        # Half-split phase check at ZTF refined 2*P_phot = 53.8282 d (within 1.8 sigma of Gaia P_orb)
        phis = []
        for mask in (t < t_mid, t >= t_mid):
            ph2 = ((t[mask] - 58000.0) / 53.8282) % 1.0
            X2 = np.column_stack([np.ones_like(ph2), np.cos(2 * np.pi * ph2), np.sin(2 * np.pi * ph2), np.cos(4 * np.pi * ph2), np.sin(4 * np.pi * ph2)])
            b2, *_ = np.linalg.lstsq(X2, y[mask], rcond=None)
            phis.append(float(np.degrees(np.arctan2(b2[4], b2[3])) % 360.0))
        dphi = ((phis[1] - phis[0] + 180.0) % 360.0) - 180.0
        print(
            f"  {band} (N={len(sub)}): A1={a1:.4f}, A2={a2:.4f}, A3={a3:.4f} mag "
            f"(A2/A1={a2/a1:.2f}, shuffle p={p_val:.4f}, 8.1-yr half-split dphi2={dphi:+.1f} deg)"
        )


if __name__ == "__main__":
    main()
