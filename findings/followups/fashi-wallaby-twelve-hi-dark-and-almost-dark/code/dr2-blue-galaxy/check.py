"""Verify derived tables offline. Units and limitations are in README.md."""

from pathlib import Path
import numpy as np
import pandas as pd
from astropy.coordinates import SkyCoord

here = Path(__file__).resolve().parent


def read(table):
    return pd.read_csv(here / (table + ".csv"))


a = read("radio")
m = read("matches")
n = read("neighbors")
o = read("optical")
r = read("sdss_control")
blue = o.loc[o.ls_id == 9907738792299197].iloc[0]
assert len(a) == 4 and a.dr2.notna().sum() == 2 and len(m) == 400
for row in a.itertuples():
    ct = m[m.target == row.dr1]
    print(row.name, "recoveries", ct.recovered.sum(), len(ct))
    assert len(ct) == ct.dr1.nunique() == 100
    if np.isnan(row.dr2):
        print("nearest any velocity (arcmin)", row.nearest_any_as / 60)
        assert row.nearest_dv150_as > 600
        continue
    assert row.sep_as < 90 and abs(row.dv) < 50
    for k in ["width_ratio", "fit_ratio", "sum_ratio", "sep_as"]:
        x = ct[k].dropna()
        print(
            k,
            getattr(row, k),
            "strictly smaller",
            sum(x < getattr(row, k)),
            "of",
            len(x),
        )
    np.testing.assert_allclose(
        [row.W50_2 / row.W50, row.S_bf2 / row.S_bf, row.S_sum2 / row.S_sum],
        [row.width_ratio, row.fit_ratio, row.sum_ratio],
    )
    if row.dr1 == 20230036963:
        pos = SkyCoord(blue.ra, blue.dec, unit="deg")
        old = SkyCoord(row.ra, row.dec, unit="deg")
        new = SkyCoord(row.ra2, row.dec2, unit="deg")
        np.testing.assert_allclose(
            [
                old.separation(pos).arcsec,
                new.separation(pos).arcsec,
                old.separation(new).arcsec,
            ],
            [blue.old_as, blue.new_as, row.sep_as],
            rtol=1e-6,
        )
        print(
            "optical offsets",
            blue.old_as,
            blue.new_as,
            "spectroscopic controls",
            len(r),
            sum(r.offset_as >= blue.new_as),
        )
        print(
            "photo-z and scatter",
            blue.z_phot_mean,
            blue.z_phot_std,
            "HI redshift",
            row.cz2 / 299792.458,
        )
        print("widths in DR2", row.W50_2, row.W50_err2, row.W20_2)
        mg = blue.dered_mag_g - 5 * np.log10(row.distance2) - 25
        print(
            "if associated, absolute g and M_HI/L_g",
            mg,
            10 ** (row.logM2 + 0.4 * (mg - 5.12)),
        )
        print(
            "field incidence, at least as bright",
            read("incidence")
            .query("abs(r_limit-@blue.dered_mag_r)<0.0001")
            .to_string(index=False),
        )
print("neighbor separations, D_L and D_A (kpc)")
for v in n.itertuples():
    projected = 1000 * v.distance * np.radians(v.angle_arcmin / 60)
    print(v.name, v.dv, v.angle_arcmin, projected, projected / (1 + v.z) ** 2)
