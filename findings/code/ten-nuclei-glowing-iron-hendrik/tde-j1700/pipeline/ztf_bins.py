#!/usr/bin/env python3
"""Rebuild the binned ZTF g light curve (ztf_bins.csv) from the public IRSA light-curve service. Needs numpy, pandas.
Clean detections (catflags = 0); every ZTF object id is referred to its own median before 2021; bins of 1/8 year, at least 3 points."""
import io, os, urllib.request
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20255.233564%2034.054138%200.00033&BANDNAME=g&FORMAT=CSV&BAD_CATFLAGS_MASK=32768"
d = pd.read_csv(io.BytesIO(urllib.request.urlopen(URL, timeout=120).read()))
d = d[(d.catflags == 0) & d.filtercode.isin(["zg", "zr"])].copy()
d["year"] = 2000 + (d.mjd - 51544.5) / 365.25
d["dm"] = d.mag - d.oid.map(d[d.year < 2021].groupby("oid").mag.median())
d = d.dropna(subset=["dm"]); d["bin"] = (d.year * 8).round() / 8
out = []
for (b, t), g in d.groupby(["filtercode", "bin"]):
    if len(g) < 3: continue
    out.append([b, round(g.year.mean(), 3), round(g.dm.median(), 3), round(1.253 * g.dm.std() / np.sqrt(len(g)), 3), len(g)])
pd.DataFrame(out, columns="band year dmag err n".split()).to_csv(os.path.join(HERE, "ztf_bins.csv"), index=False)
