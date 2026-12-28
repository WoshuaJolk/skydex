"""Step 1. Apophis and the Sun, minute by minute, on axes that turn with the Earth.

Writes path.csv. Needs the internet (JPL Horizons)."""
import csv
import warnings

import astropy.units as u
from astropy.coordinates import GCRS, ITRS, CartesianRepresentation
from astropy.time import Time
from astropy.utils import iers

from horizons import positions

warnings.filterwarnings("ignore")
iers.conf.auto_download = False            # 2029 Earth rotation is not known yet: UT1 = UTC is close enough
iers.conf.iers_degraded_accuracy = "ignore"


def turn_with_earth(xyz, t):
    c = GCRS(CartesianRepresentation(xyz.T * u.km), obstime=t).transform_to(ITRS(obstime=t))
    return c.cartesian.xyz.to_value(u.km).T


span = ("2029-Apr-13 12:00", "2029-Apr-14 12:00", "1 m")
a, s = positions("DES=2099942;", *span), positions("10", *span)
t = Time(a[:, 0], format="jd", scale="tdb")
A, S = turn_with_earth(a[:, 1:], t), turn_with_earth(s[:, 1:], t)
with open("path.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow("jd_tdb utc x_km y_km z_km sun_x_km sun_y_km sun_z_km".split())
    for i in range(len(t)):
        w.writerow([f"{a[i, 0]:.8f}", t[i].utc.iso[:19]] + [f"{v:.1f}" for v in A[i]] + [f"{v:.0f}" for v in S[i]])
print(len(t), "minutes written to path.csv")
