"""Step 2. How close Apophis comes to the geostationary ring, and when. Reads path.csv."""
import csv
import warnings

import numpy as np
from astropy.time import Time
from scipy.interpolate import CubicSpline

warnings.filterwarnings("ignore")            # leap seconds for 2029 are not announced yet

RING = 42164.2                              # radius of the geostationary ring, km
rows = list(csv.DictReader(open("path.csv")))
minute = np.array([float(r["jd_tdb"]) for r in rows])
sec = np.arange(0, (minute[-1] - minute[0]) * 86400)       # one point per second, between the minutes
A, S = (CubicSpline((minute - minute[0]) * 86400, [[float(r[k]) for k in keys] for r in rows])(sec)
        for keys in (("x_km", "y_km", "z_km"), ("sun_x_km", "sun_y_km", "sun_z_km")))
rho, R = np.hypot(A[:, 0], A[:, 1]), np.linalg.norm(A, axis=1)
gap = np.hypot(rho - RING, A[:, 2])         # shortest distance to any point of the ring
near, low = int(gap.argmin()), int(R.argmin())


def utc(i):
    """UTC of point i, to the nearest minute."""
    return Time(np.round(Time(minute[0] + sec[i] / 86400, format="jd", scale="tdb").utc.unix / 60) * 60, format="unix").iso[:16]


def slot(lon):
    return RING * np.array([np.cos(np.radians(lon)), np.sin(np.radians(lon)), 0])


def brightness(lon, i, H=19.09, G=0.24):
    """Magnitude and apparent size (arcsec, 375 m across) seen from a slot at minute i."""
    d, s, au = A[i] - slot(lon), S[i] - A[i], 149597870.7
    D, r = np.linalg.norm(d), np.linalg.norm(s)
    tan = np.tan(np.arccos(-(d @ s) / D / r) / 2)
    phase = (1 - G) * np.exp(-3.33 * tan ** 0.63) + G * np.exp(-1.87 * tan ** 1.22)
    return H + 5 * np.log10(r * D / au ** 2) - 2.5 * np.log10(phase), 0.375 / D * 206265


if __name__ == "__main__":
    lon = np.degrees(np.arctan2(A[near, 1], A[near, 0]))
    print(f"closest to the ring:  {gap[near]:.0f} km at {utc(near)} UTC, above longitude {lon:.1f} E")
    print(f"closest to Earth:     {R[low]:.0f} km from the centre at {utc(low)} UTC")
    print(f"difference of radii:  {RING - R[low]:.0f} km (the figure that compares heights only)")
    inside = np.where(R < RING)[0]
    print(f"below satellite height from {utc(inside[0])} to {utc(inside[-1])} UTC, {len(inside) / 60:.0f} minutes")
    for i in np.where(np.diff(np.sign(rho - RING)))[0]:
        print(f"crosses the ring's radius at {utc(i)} UTC, {A[i, 2]:.0f} km above it")
    print("from the nearest slot: magnitude %.1f, %.0f arcsec across" % brightness(lon, near))
    best = min(range(near - 1800, near + 1800, 10), key=lambda i: brightness(lon, i)[0])
    print("brightest from there:  magnitude %.1f at %s UTC" % (brightness(lon, best)[0], utc(best)))
