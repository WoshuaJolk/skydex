"""Build a sample of unambiguous catalogue links and mark near neighbors."""

import sys
from pathlib import Path
import hashlib
import numpy as np
import pandas as pd
from astropy.table import Table
from astropy.coordinates import SkyCoord, search_around_sky
import astropy.units as u

root = Path(sys.argv[1])
here = Path(__file__).resolve().parent
for r in pd.read_csv(here / "inputs.csv").itertuples():
    assert hashlib.sha256((root / r.file).read_bytes()).hexdigest() == r.sha256
a = pd.read_csv(root / "a100.csv", skipinitialspace=True)
d = pd.read_csv(root / "dr2.csv")
k = pd.read_csv(root / "cross.csv")
k = k[~k.FASHI_ID.duplicated(False) & ~k.AGCNr.duplicated(False)]
one, two = [Table.read(root / f"durbala{i}.fits.gz").to_pandas() for i in [1, 2]]
m = one.merge(two, on="AGC", validate="1:1")
assert len(a) == 31502 and len(d) == 156411 and len(m) == 31501
g = (
    k[["FASHI_ID", "AGCNr"]]
    .merge(a, on="AGCNr", validate="1:1")
    .merge(d, left_on="FASHI_ID", right_on="fashi_id", validate="1:1")
    .merge(m, left_on="AGCNr", right_on="AGC", validate="1:1", suffixes=("", "_d"))
)
print("Joined", len(g))
t = g[
    (g.sdssPhotFlag == 1)
    & (g.HIcode == 1)
    & (g.Vhelio > 1500)
    & (g.Vhelio < 15000)
    & (abs(g.Vhelio - g.v_opt) < 50)
    & g.expAB_r.between(0.15, 0.95)
    & (g.W20 > g.W50)
    & (g.W_20 > g.W_50)
    & (g.W_50 > 30)
    & (g.W50 > 30)
    & (g.snr >= 10)
    & (g.SNR >= 7)
    & g.logSFRNUVIR.notna()
    & g.logMstarTaylor.notna()
].copy()
print("Retained", len(t), "distinct photometry IDs", t.sdss_objid.nunique())
print("Number mismatched velocities", sum(t.Vhelio != t.Vhelio_d))
t["spring"] = t.RAdeg_HI.between(90, 270).astype(int)
print(
    "IDs in both regions",
    len(set(t.sdss_objid[t.spring == 1]) & set(t.sdss_objid[t.spring == 0])),
)


def neighbor(ra, dec, v):
    x = SkyCoord(ra, dec, unit="deg")
    i, j, r, _ = search_around_sky(x, x, 6 * u.arcmin)
    return np.unique(i[(i != j) & (abs(v.values[i] - v.values[j]) < 300)])


da = d.iloc[neighbor(d.ra, d.dec, d.v_opt)]
aa = a.iloc[neighbor(a.RAdeg_HI, a.DECdeg_HI, a.Vhelio)]
t["neighbor"] = (t.fashi_id.isin(da.fashi_id) | t.AGCNr.isin(aa.AGCNr)).astype(int)
t["sep"] = (
    SkyCoord(t.ra, t.dec, unit="deg")
    .separation(SkyCoord(t.RAdeg_HI, t.DECdeg_HI, unit="deg"))
    .arcsec
)
t["replicated_id"] = t.sdss_objid.duplicated(False).astype(int)
out = t[
    [
        "AGCNr",
        "fashi_id",
        "RAdeg_HI",
        "DECdeg_HI",
        "spring",
        "neighbor",
        "sep",
        "replicated_id",
        "logMstarTaylor",
        "logMH",
        "Dist",
        "expAB_r",
        "snr",
        "SNR",
        "W50",
        "W20",
        "W_50",
        "W_20",
        "logSFRNUVIR",
        "logSFRNUVIR_err",
        "gmi_corr",
        "v_opt",
        "logMstarMcGaugh",
        "logSFRGSWLC",
        "logSFR22",
        "z_opt",
        "RA",
        "DEC",
        "Vhelio",
    ]
].copy()
out.to_csv("sample.csv", index=False, float_format="%.12g")
