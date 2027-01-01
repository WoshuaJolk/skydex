"""Where does the SPHEREx light sit? offsets.csv holds the brightness fitted at 49 trial places around the dot,
for every exposure in the bright windows. Needs numpy. Errors: 300 random redraws of the exposures."""
import csv, pathlib
import numpy as np
rows = list(csv.reader(open(pathlib.Path(__file__).parent / "offsets.csv")))
place = np.array([[float(v[:-1]) for v in h.split("_")[2:]] for h in rows[0][2:]])
d = np.array(rows[1:], float); wave, err, flux = d[:, 0], d[:, 1], d[:, 2:]
near = np.hypot(*place.T) < 5.5; x, y = place[near].T
shape = np.c_[np.ones(len(x)), x, y, x * x, y * y, x * y]
def peak(r):
    f = np.clip(flux[r] / err[r, None], -8, 15) * err[r, None]; v = 1 / err[r, None] ** 2
    s = (f * v).sum(0) / np.sqrt(v.sum(0)); c = np.linalg.lstsq(shape, (s * abs(s))[near], rcond=None)[0]
    return np.linalg.solve([[2 * c[3], c[5]], [c[5], 2 * c[4]]], -c[1:3])
rng = np.random.default_rng(1)
for name, r in (("1.0-1.33, 1.5-1.72, 2.03-2.2 microns", np.where(wave < 3)[0]), ("3.8-4.5 microns", np.where(wave > 3)[0])):
    b = np.array([peak(rng.choice(r, len(r))) for _ in range(300)]); e = 1.48 * np.median(abs(b - np.median(b, 0)), 0); p = peak(r)
    print("%-38s %d exposures: %+.1f +/- %.1f arcsec east, %+.1f +/- %.1f north of the dot" % (name, len(r), p[0], e[0], p[1], e[1]))
