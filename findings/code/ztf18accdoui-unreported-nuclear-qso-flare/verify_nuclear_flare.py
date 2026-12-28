"""Verify the multi-year ZTF g/r optical flare light curve and 14-band SED of
ZTF18accdoui / Gaia DR4 842443236519461504 (WISEA J111329.70+531338.7, z=0.239).
"""
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent


def main() -> None:
    lc = pd.read_csv(HERE / "ztf_ZTF18accdoui_lc.csv")
    print(f"Loaded {len(lc)} ZTF detections spanning MJD {lc['mjd'].min():.1f} to {lc['mjd'].max():.1f}")
    for band in ["ZTF-g", "ZTF-r"]:
        s = lc[lc["band"] == band].dropna(subset=["magpsf_corr", "magpsf"])
        i_min = s["magpsf_corr"].idxmin()
        i_max = s["magpsf_corr"].idxmax()
        print(
            f"  {band} (N={len(s)}): total-flux peak {s.loc[i_min, 'magpsf_corr']:.3f} mag (MJD {s.loc[i_min, 'mjd']:.1f}) "
            f"-> fade {s.loc[i_max, 'magpsf_corr']:.3f} mag (MJD {s.loc[i_max, 'mjd']:.1f}); "
            f"diff-PSF range {s['magpsf'].min():.3f}..{s['magpsf'].max():.3f} (delta={s['magpsf'].max()-s['magpsf'].min():.3f} mag)"
        )
    sed = pd.read_csv(HERE / "sed_842443236519461504.csv")
    print(f"Panchromatic SED: {len(sed)} bands from {sed['lambda_um'].min():.3f} to {sed['lambda_um'].max():.2f} um")


if __name__ == "__main__":
    main()
