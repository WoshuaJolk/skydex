"""Download public RXTE event lists of MXB 1658-298 and measure the coherent pulse power on a fixed orbit."""
import gzip
import io
import re
import numpy as np
import requests
from astropy.coordinates import SkyCoord, get_body_barycentric
from astropy.io import fits
from astropy.time import Time

BASE = "https://heasarc.gsfc.nasa.gov/FTP/xte/data/archive/AO6/P60048/"
ORBIT, AXSINI = 25618.0036, 0.729  # s, light seconds
ECLIPSE = 52131.469097  # MJD (TDB), centre of the eclipse in the data of 10 August 2001
MJDREF, TIMEZERO = 49353.000696574074, 3.37843037
to_source = SkyCoord(255.5272, -29.9456, unit="deg").cartesian.xyz.value


def load(url):
    raw = requests.get(url, timeout=300).content
    return fits.open(io.BytesIO(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw))[1].data


def listing(url, pattern):
    return re.findall('href="(' + pattern + ')"', requests.get(url, timeout=60).text)


def power(t, f):
    return 2 / len(t) * abs(np.exp(-2j * np.pi * ((f * t) % 1)).sum()) ** 2


grid = np.arange(567.90, 567.97, 0.00005)
for obs in ("60048-04-01-00", "60048-04-02-00", "60048-02-01-00"):
    orbit = load(BASE + obs + "/orbit/" + listing(BASE + obs + "/orbit/", 'FP[^"]*')[0])
    d = load(BASE + obs + "/pca/" + listing(BASE + obs + "/pca/", 'GX[^"]*evt.gz')[0])
    t = d["TIME"][(d["PHA"] >= 4) & (d["PHA"] < 60)].astype(float)
    g = np.linspace(t[0], t[-1], 600)
    mjd = MJDREF + (g + TIMEZERO) / 86400
    earth = get_body_barycentric("earth", Time(mjd, format="mjd", scale="tt")).xyz.to_value("m").T
    craft = np.array([np.interp(g, orbit["Time"], orbit[k]) for k in "XYZ"]).T
    t = t + TIMEZERO + np.interp(t, g, (earth + craft) @ to_source / 299792458.0) - (ECLIPSE - MJDREF) * 86400
    phase = (t / ORBIT + 0.5) % 1 - 0.5
    start = t[0]
    t = t[abs(phase) > 0.0185]  # leave out the eclipse
    for name, shift in (("orbit from the eclipses", 0.0), ("same orbit, half a turn wrong", 0.5)):
        e = t - AXSINI * np.cos(2 * np.pi * (t / ORBIT - shift)) - start
        p = np.array([power(e, f) for f in grid])
        print(f"{obs}, {name}: {len(t)} photons, power {p.max():.1f} at {grid[p.argmax()]:.4f} Hz", flush=True)
