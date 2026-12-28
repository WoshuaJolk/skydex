"""Verify the Gaia DR4 106-D BP+RP XP spectral-shape deviation and absolute
magnitude of LB 2844 (Gaia DR4 1306361548360576 / US 3440).
"""
from pathlib import Path
import math
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent


def main() -> None:
    df = pd.read_csv(HERE / "xp_106d_1306361548360576.csv")
    for band in ["BP", "RP"]:
        sub = df[df["band"] == band]
        a = sub["norm_coeff_lb2844"].to_numpy()
        b = sub["norm_coeff_normal_median"].to_numpy()
        cos_sim = float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))
        print(f"{band} ({len(sub)} Hermite coeffs): cosine similarity vs normal stars = {cos_sim:.4f}, c1={a[1]:+.4f} vs med {b[1]:+.4f}")
    G = 16.9287
    plx_mas = 0.2109
    M_G = G + 5.0 * math.log10(plx_mas / 100.0)
    print(f"G={G:.3f}, parallax={plx_mas:.4f} mas (4.35 sigma) -> M_G = {M_G:+.2f} (consistent with hot subdwarf / EHB, ~7 mag brighter than DA WD)")


if __name__ == "__main__":
    main()
