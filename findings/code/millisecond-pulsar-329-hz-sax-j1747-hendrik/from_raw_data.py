"""Download the public RXTE event lists of 93064-01-01-00 and -01 and measure the coherent pulse power."""
import gzip
import io
import re
import numpy as np
import requests
from astropy.coordinates import SkyCoord, get_body_barycentric
from astropy.io import fits
from astropy.time import Time

BASE = "https://heasarc.gsfc.nasa.gov/FTP/xte/data/archive/AO12/P93064/"
SPIN, ORBIT, AXSINI, NODE = 329.063350, 9953.3, 0.20708, 54381.246387  # Hz, s, light seconds, MJD
MJDREF, TIMEZERO = 49353.000696574074, 3.37842941
to_source = SkyCoord(266.7608, -28.8831, unit="deg").cartesian.xyz.value


def load(url):
    raw = requests.get(url, timeout=300).content
    return fits.open(io.BytesIO(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw))[1].data


def listing(url, pattern):
    return re.findall('href="(' + pattern + ')"', requests.get(url, timeout=60).text)


times = []
for obs in ("93064-01-01-01", "93064-01-01-00"):
    orbit = load(BASE + obs + "/orbit/" + listing(BASE + obs + "/orbit/", "FP[^\"]*")[0])
    for name in listing(BASE + obs + "/pca/", "SE7[^\"]*evt.gz"):
        d = load(BASE + obs + "/pca/" + name)
        t = d["Time"][d["Event"][:, 0]].astype(float)
        g = np.linspace(t[0], t[-1], 400)
        earth = get_body_barycentric("earth", Time(MJDREF + g / 86400, format="mjd", scale="tt")).xyz.to_value("m").T
        craft = np.array([np.interp(g, orbit["Time"], orbit[k]) for k in "XYZ"]).T
        times.append(t + TIMEZERO + np.interp(t, g, (earth + craft) @ to_source / 299792458.0))
t = np.concatenate(times)
t = t - (NODE - MJDREF) * 86400
emitted = t - AXSINI * np.sin(2 * np.pi * t / ORBIT)


def power(frequency):
    return 2 / len(t) * abs(np.exp(-2j * np.pi * ((frequency * emitted) % 1)).sum()) ** 2


print(len(t), "photons, power at the pulse frequency", round(power(SPIN), 1))
shifts = np.random.default_rng(3).uniform(-20, 20, 40)
print("highest power at 40 random frequencies nearby", round(max(power(SPIN + s) for s in shifts), 1))
