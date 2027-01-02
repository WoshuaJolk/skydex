"""Post-hoc test in the NASA-Sloan Atlas using two UV estimators."""

from pathlib import Path
import hashlib
import sys
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.coordinates import SkyCoord
from predict import run


def auxiliary(root):
    p = root / "nsa.fits"
    with p.open("rb") as f:
        assert (
            hashlib.file_digest(f, "sha256").hexdigest()
            == "0992d9824d06c4984ae492ef05236856f53679294dd1f4ec150109867a65b677"
        )
    d = fits.getdata(p, 1)
    assert len(d) == 641409
    m = pd.read_csv("sample.csv")
    x = SkyCoord(m.RA, m.DEC, unit="deg")
    s = SkyCoord(d["RA"], d["DEC"], unit="deg")
    j, r, _ = x.match_to_catalog_sky(s)
    uv = d["SERSIC_NMGY"][j, 1].astype(float)
    aper = d["ELPETRO_NMGY"][j, 1].astype(float)
    siv = d["SERSIC_NMGY_IVAR"][j, 1].astype(float)
    aiv = d["ELPETRO_NMGY_IVAR"][j, 1].astype(float)
    # Eq 9 inversion and forward reproduction at 2300 Angstroms.
    ir = 2.26 * 10 ** (m.logSFR22 - 0.48)
    m["uv"] = np.log10(10**m.logSFRNUVIR - ir)
    scale = (
        4
        * np.pi
        * (m.Dist * 3.08567758e24) ** 2
        * 3631e-32
        * 2.99792458e18
        / 2300
        / 10**43.17
    )
    err = np.log10(scale * uv) - m.uv
    print("Max absolute UV residual (dex)", abs(err).max())
    assert np.isfinite(err).all() and abs(err).max() < 0.001
    k = np.flatnonzero(m.AGCNr == 1242).item()
    out = pd.DataFrame(
        [
            dict(
                AGC=m.AGCNr[k],
                NSAID=d["NSAID"][j[k]],
                arcsec=r.arcsec[k],
                dist_mpc=m.Dist[k],
                uv_nmgy=uv[k],
                uv_ivar=siv[k],
                aper_nmgy=aper[k],
                aper_ivar=aiv[k],
                logSFR22=m.logSFR22[k],
                logSFRNUVIR=m.logSFRNUVIR[k],
                computed=np.log10(scale[k] * uv[k] + ir[k]),
                snr=uv[k] * np.sqrt(siv[k]),
                rank=1 + sum(d["SERSIC_NMGY"][:, 1] > uv[k]),
                entries=len(d),
            )
        ]
    )
    out.to_csv("outlier.csv", index=False, float_format="%.12g")
    print(out.to_string(index=False))
    keep = (
        (np.abs(d["Z"][j] * 299792.458 - m.Vhelio) < 300)
        & (r.arcsec < 5)
        & (uv * np.sqrt(siv.clip(min=0)) > 5)
        & (aper * np.sqrt(aiv.clip(min=0)) > 5)
    )
    sub = m[keep].copy()
    sub["ap_uv"] = np.log10(aper[keep] * scale[keep])
    sub["ap_combined"] = np.log10(aper[keep] * scale[keep] + ir[keep])
    return [
        run(sub, "nsa_" + key, key)
        for key in ["logSFRNUVIR", "ap_combined", "uv", "ap_uv", "logSFR22"]
    ]


if __name__ == "__main__":
    rows = auxiliary(Path(sys.argv[1]))
    out = pd.DataFrame(rows, columns=pd.read_csv("models.csv", nrows=0).columns)
    out.to_csv("aperture.csv", index=False, float_format="%.10g")
    print(out.round(4).to_string(index=False))
