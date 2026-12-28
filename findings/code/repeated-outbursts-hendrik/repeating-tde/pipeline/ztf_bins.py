#!/usr/bin/env python3
"""Rebuild the binned ZTF g/r light curve (ztf_bins.csv) from the public IRSA light-curve service. Needs numpy, pandas.
Flux above the quiet level in microJy; quiet level = median per ZTF object id outside the three flares; 30-day bins, at least 3 points."""
import io, os, urllib.request
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
U = "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20103.2409%2056.6949%200.0005&BANDNAME=g,r&FORMAT=CSV&BAD_CATFLAGS_MASK=32768"
d = pd.read_csv(io.BytesIO(urllib.request.urlopen(U, timeout=120).read())); f = 10 ** (-0.4 * (d.mag - 23.9)); m = d.mjd
q = (m < 58550) | ((m > 59000) & (m < 59650)) | ((m > 60100) & (m < 60550))
d["df"] = f - d.oid.map(f[q].groupby(d.oid[q]).median()); d = d.dropna(subset=["df"]); d["bin"] = (m / 30).round(); out = []
for (b, k), g in d.groupby(["filtercode", "bin"]):
    if len(g) < 3: continue
    e = max(1.25 * g.df.std() / len(g) ** 0.5, 1.0); out.append([b, round(g.mjd.mean(), 1), round(2000 + (g.mjd.mean() - 51544.5) / 365.25, 3), round(g.df.median(), 1), round(e, 1), len(g)])
d = pd.DataFrame(out, columns="band mjd year flux_uJy err n".split()); d.to_csv(os.path.join(HERE, "ztf_bins.csv"), index=False); print(len(d), "bins")
