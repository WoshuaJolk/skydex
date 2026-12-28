#!/usr/bin/env python3
"""ZTF check of J1910+0120 from the public IRSA light-curve service (writes ztf.csv). Needs numpy, pandas.
Clean detections, zero point per ZTF object id is its median after 2022, bins of 1/4 year with at least 5 points."""
import io, os, urllib.request
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
U = "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20287.63886%201.33975%200.0005&BANDNAME=g,r&FORMAT=CSV&BAD_CATFLAGS_MASK=32768"
d = pd.read_csv(io.BytesIO(urllib.request.urlopen(U, timeout=120).read())); d["year"] = 2000 + (d.mjd - 51544.5) / 365.25
d["dm"] = d.mag - d.oid.map(d[d.year > 2022].groupby("oid").mag.median()); d = d.dropna(subset=["dm"]); d["bin"] = (d.year * 4).round() / 4
out = [[f, round(g.year.mean(), 3), round(g.dm.median(), 4), round(1.25 * g.dm.std() / len(g) ** .5, 4), len(g)] for (f, b), g in d.groupby(["filtercode", "bin"]) if len(g) > 4]
d = pd.DataFrame(out, columns="band year dmag err n".split()); d.to_csv(os.path.join(HERE, "ztf.csv"), index=False); print(d.to_string(index=False))
