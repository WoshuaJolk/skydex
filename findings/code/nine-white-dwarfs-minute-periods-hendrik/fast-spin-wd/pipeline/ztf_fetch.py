#!/usr/bin/env python3
"""Download the public ZTF g/r light curve of WD J1701+3308 and write ztf_J1701.csv (HJD, percent flux change, error). Needs numpy, pandas."""
import io, os, urllib.request
import numpy as np, pandas as pd
U = "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20255.34927%2033.14819%200.0006&BANDNAME=g,r&FORMAT=CSV&BAD_CATFLAGS_MASK=32768"
d = pd.read_csv(io.BytesIO(urllib.request.urlopen(U, timeout=120).read()))
y = -(d.mag - d.groupby("oid").mag.transform("median")) * 92.1; k = abs(y) < 5 * 1.48 * np.median(abs(y))
pd.DataFrame(dict(hjd=d.hjd.round(6), flux_percent=y.round(2), err_percent=(d.magerr * 92.1).round(2), band=d.filtercode.str[1]))[k].to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ztf_J1701.csv"), index=False); print(int(k.sum()), "points")
