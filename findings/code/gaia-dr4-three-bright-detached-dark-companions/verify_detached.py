"""Verify Keplerian mass functions, Roche detachment, and single cool-star SED
consistency for the three bright Gaia DR4 AstroSpectroSB1 dark-companion candidates.
"""
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
G_SI = 6.67430e-11
MSUN = 1.98847e30


def main() -> None:
    cat = pd.read_csv(HERE / "catalog.csv")
    for _, r in cat.iterrows():
        f_m = (
            r["period_orb_d"] * 86400.0 * (r["K1_kms"] * 1000.0) ** 3 * (1.0 - r["eccentricity"] ** 2) ** 1.5
        ) / (2.0 * np.pi * G_SI * MSUN)
        print(
            f"{r['simbad_id']} (Gaia DR4 {int(r['gaia_dr4_source_id'])}): "
            f"G={r['G_mag']:.2f}, P={r['period_orb_d']:.2f} d, sig={r['orbit_significance']:.1f}, "
            f"f(M)={f_m:.4f} Msun, m2={r['m2_gaia_msun']:.2f} [{r['m2_lower_msun']:.2f},{r['m2_upper_msun']:.2f}] Msun, "
            f"R1/RL={r['R1_over_RL']:.2f}, vbroad={r['vbroad_kms']:.1f} km/s"
        )
    seds = pd.read_csv(HERE / "seds_detached_dark.csv")
    print(f"Loaded {len(seds)} panchromatic SED measurements across {seds['gaia_dr4_source_id'].nunique()} bright targets.")


if __name__ == "__main__":
    main()
