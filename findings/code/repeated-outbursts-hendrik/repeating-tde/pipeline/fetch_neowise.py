#!/usr/bin/env python3
"""Rebuild the NEOWISE visit light curves (neowise_visits.csv) from the public IRSA single-exposure parquet files on AWS.
Needs numpy, pandas, pyarrow, astropy, astropy-healpix. Reads targets.csv (name,ra,dec) next to this script.
For each half-yearly visit: sigma-clipped mean flux of all good exposures within 4.5 arcsec of the nucleus.
Fluxes are in units of the quiet level (median of the fainter half of all visits)."""
import os, sys
import numpy as np, pandas as pd, pyarrow.fs as fs, pyarrow.parquet as pq, pyarrow.compute as pc
from concurrent.futures import ThreadPoolExecutor
from astropy_healpix import HEALPix
import astropy.units as u
HERE = os.path.dirname(os.path.abspath(__file__))
S3 = fs.S3FileSystem(anonymous=True, region="us-west-2", connect_timeout=15, request_timeout=60)
BASE = "nasa-irsa-wise/wise/neowiser/catalogs/p1bs_psd/healpix_k5/"
COLS = "ra dec mjd w1mpro w1sigmpro w2mpro w2sigmpro w2flux qual_frame cc_flags moon_masked".split()

def year(k, ra, dec, r=4.5):
    p = int(HEALPix(32, "nested").lonlat_to_healpix(ra * u.deg, dec * u.deg))
    d = f"{BASE}year{k}/neowiser-healpix_k5-year{k}.parquet/healpix_k0={p//1024}/healpix_k5={p}/"
    h = r / 3600; w = h / np.cos(np.radians(dec)); err = None
    for _ in range(4):
        try:
            out = []
            for f in S3.get_file_info(fs.FileSelector(d)):
                if f.size:
                    t = pq.read_table(f.path, filesystem=S3, columns=COLS, partitioning=None,
                                      filters=(pc.field("dec") > dec - h) & (pc.field("dec") < dec + h) & (pc.field("ra") > ra - w) & (pc.field("ra") < ra + w))
                    out.append(t.to_pandas())
            return pd.concat(out)
        except Exception as e: err = e
    raise err

def clipped(x, floor):
    m = np.median(x); s = max(1.4826 * np.median(abs(x - m)), floor * abs(m)); k = abs(x - m) < 3.5 * s
    return x[k].mean(), max(x[k].std(ddof=1) if k.sum() > 1 else s, 0.6 * s) / np.sqrt(k.sum())

def visits(d):
    good = list("0dpho"); f = d.cc_flags.astype(str)
    d = d[(d.qual_frame > 0) & (d.moon_masked.astype(str).str[:2] == "00") & f.str[0].isin(good) & f.str[1].isin(good) & (d.w1sigmpro < 0.4)].sort_values("mjd")
    v = np.cumsum(np.r_[0, np.diff(d.mjd) > 40]); rows = []
    for k in np.unique(v):
        q = d[v == k]
        if len(q) < 4: continue
        a = clipped(10 ** (-0.4 * (q.w1mpro.dropna().values.astype(float) - 15)), 0.01); b = clipped(q.w2flux.dropna().values.astype(float), 0.01)
        rows.append([q.mjd.mean(), *a, *b, len(q)])
    R = np.array(rows)
    for c in (1, 3):
        z = np.sort(R[:, c]); q = np.median(z[:len(z) // 2 + 1]); R[:, c] /= q; R[:, c + 1] /= q
    return R

if __name__ == "__main__":
    out = []
    for _, t in pd.read_csv(os.path.join(HERE, "targets.csv")).iterrows():
        with ThreadPoolExecutor(4) as e: d = pd.concat(list(e.map(lambda k: year(k, t.ra, t.dec), range(1, 12))), ignore_index=True)
        for r in visits(d):
            out.append([t["name"], round(2000 + (r[0] - 51544.5) / 365.25, 3), *[round(float(x), 4) for x in r[1:5]], int(r[5])])
        print(t["name"], len(d), "exposures", file=sys.stderr, flush=True)
        pd.DataFrame(out, columns="name year w1_rel w1_err w2_rel w2_err n_exposures".split()).to_csv(os.path.join(HERE, "neowise_visits.csv"), index=False)
