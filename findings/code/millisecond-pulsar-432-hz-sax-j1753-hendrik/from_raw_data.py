"""Download the public RXTE event lists of March 2010 and measure the pulse power, summed over 256 s segments."""
import gzip
import io
import re
import numpy as np
import requests
from astropy.coordinates import SkyCoord, get_body_barycentric
from astropy.io import fits
from astropy.time import Time

BASE = "https://heasarc.gsfc.nasa.gov/FTP/xte/data/archive/AO14/P95085/"
SPIN, ORBIT, AXSINI, NODE = 431.700972, 5655.345, 0.0741, 55278.912543  # Hz, s, light seconds, MJD
MJDREF, TIMEZERO = 49353.000696574074, 3.37842941
to_source = SkyCoord(268.38279, -23.82079, unit="deg").cartesian.xyz.value


def load(url):
    raw = requests.get(url, timeout=300).content
    return fits.open(io.BytesIO(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw))[1].data


def listing(url, pattern):
    return re.findall('href="(' + pattern + ')"', requests.get(url, timeout=60).text)


times = []
for obs in ("95085-03-01-00", "95085-03-01-02", "95085-03-01-01", "95085-03-02-00", "95085-03-02-01"):
    orbit = load(BASE + obs + "/orbit/" + listing(BASE + obs + "/orbit/", "FP[^\"]*")[0])
    for name in listing(BASE + obs + "/pca/", "SE7[^\"]*evt.gz"):
        d = load(BASE + obs + "/pca/" + name)
        t = d["Time"][d["Event"][:, 0]].astype(float)
        g = np.linspace(t[0], t[-1], 400)
        earth = get_body_barycentric("earth", Time(MJDREF + g / 86400, format="mjd", scale="tt")).xyz.to_value("m").T
        craft = np.array([np.interp(g, orbit["Time"], orbit[k]) for k in "XYZ"]).T
        times.append(t + TIMEZERO + np.interp(t, g, (earth + craft) @ to_source / 299792458.0))
segments = []
for t in times:
    t = np.sort(t)
    t = t - (NODE - MJDREF) * 86400
    number = ((t - t[0]) // 256).astype(int)
    segments += [t[number == k] for k in np.unique(number) if (number == k).sum() > 8000]


def power(frequency, axsini=AXSINI, orbit=ORBIT):
    """Power at the frequency and at twice the frequency, summed over all segments."""
    total = np.zeros(2)
    for t in segments:
        emitted = t - axsini * np.sin(2 * np.pi * t / orbit)
        phase = frequency * (emitted - emitted[0])
        total += [2 / len(t) * abs(np.exp(-2j * np.pi * ((k * phase) % 1)).sum()) ** 2 for k in (1, 2)]
    return total


print(sum(map(len, segments)), "photons in", len(segments), "segments, expected from noise", 2 * len(segments), "each")
print("power at the pulse frequency and its double", np.round(power(SPIN), 1))
print("the same without orbit", np.round(power(SPIN, axsini=0), 1))
print("the same with the period of the satellite, 5642.3 s", np.round(power(SPIN, orbit=5642.3), 1))
shifts = np.random.default_rng(3).uniform(-30, 30, 60)
print("highest sum of both at 60 random frequencies nearby", round(max(power(SPIN + s).sum() for s in shifts), 1))
