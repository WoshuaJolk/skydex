"""Look for faint stars near each pass in the Legacy Survey DR10 catalogue. From passes.csv. Needs: numpy pandas requests astropy."""
import io
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
import pandas as pd
import requests
from astropy.io import fits

t = pd.read_csv(Path(__file__).resolve().parent / "passes.csv")
BOX = 20 / 3600


def nearest(row):
    c = np.cos(np.radians(row.dec))
    box = dict(ralo=row.ra - BOX / c, rahi=row.ra + BOX / c, declo=row.dec - BOX, dechi=row.dec + BOX)
    for _ in range(3):
        r = requests.get("https://www.legacysurvey.org/viewer/ls-dr10/cat.fits", params=box, timeout=60)
        if r.ok and r.content[:6] == b"SIMPLE":
            h = fits.open(io.BytesIO(r.content))[1].data
            sep = np.hypot((h["ra"] - row.ra) * c, h["dec"] - row.dec) * 3600
            k = sep.argmin()
            return sep[k], 22.5 - 2.5 * np.log10(max(h["flux_r"][k], 1e-3))
    return np.nan, np.nan


with ThreadPoolExecutor(5) as pool:
    t["sep"], t["r"] = zip(*pool.map(nearest, [x for _, x in t.iterrows()]))
print(f"{t.sep.notna().sum()} of {len(t)} positions answered")
big = t.shift_mas.abs() > 10
for lim in (1, 1.5, 2):
    print(f"source within {lim} arcsec: large shifts {(t.sep[big] < lim).sum()}/{big.sum()}, others {(t.sep[~big] < lim).sum()}/{(~big).sum()}")
print(t[t.sep < 1.5][["jd_utc", "shift_mas", "sep", "r"]].round(2).to_string(index=False))
