"""KIC 8583770: where on the detector do the pulsations come from, and do they carry the 1631 d delay?
Needs numpy, scipy, astropy. Put the Kepler files in two folders (long cadence, pixel files of quarters 1 to 17, light curves of quarters 0 to 17):
  tpf/  https://archive.stsci.edu/missions/kepler/target_pixel_files/0085/008583770/
  lc/   https://archive.stsci.edu/missions/kepler/lightcurves/0085/008583770/
Run: python measure.py <folder holding tpf and lc>. Writes offsets.csv, fake_signals.csv and delays.csv."""
import csv, glob, os, sys
import numpy as np
from astropy.io import fits
from scipy.ndimage import shift, uniform_filter1d

ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
SEP = -0.299                       # companion minus bright star along the column axis, pixels (Gaia, header WCS)
SHARE = 10 ** (-0.4 * (12.546731 - 10.2088995))
SHARE = SHARE / (1 + SHARE)        # companion's share of the light in Gaia's G band
BRIGHT, COMP = -SHARE * SEP, (1 - SHARE) * SEP
rng = np.random.default_rng(1)


def smooth(y, win=61):
    f = lambda a: uniform_filter1d(a, win, axis=0, mode="nearest")
    return f(f(y))


def pieces(t):
    return [s for s in np.split(np.arange(len(t)), np.where(np.diff(t) > 0.3)[0] + 1) if len(s) >= 122]


def waves(t, f):
    return np.column_stack([g(2 * np.pi * v * t) for v in np.atleast_1d(f) for g in (np.cos, np.sin)])


# light curve: refine six frequencies, one after the other
T, Y = [], []
for p in sorted(glob.glob(ROOT + "/lc/*_llc.fits")):
    d = fits.getdata(p, 1)
    t, f, q = np.array(d["TIME"], float), np.array(d["PDCSAP_FLUX"], float), d["SAP_QUALITY"]
    k = np.isfinite(t) & np.isfinite(f) & (q == 0)
    t, f = t[k], f[k] / np.median(f[k]) - 1
    for s in pieces(t):
        T.append(t[s][30:-30]); Y.append((f[s] - smooth(f[s]))[30:-30])
t, y = np.concatenate(T), np.concatenate(Y)
k = abs(y) < 5 * y.std()
t, y = t[k], y[k]
res, F = y.copy(), []
for f in (12.92323, 22.15222, 22.02953, 11.80407, 24.23385, 16.62028):
    g = np.arange(f - 0.0025, f + 0.0025, 0.00004)
    b = g[abs(np.exp(-2j * np.pi * np.outer(g, t)) @ res).argmax()]
    F.append(b)
    res = res - waves(t, b) @ np.linalg.lstsq(waves(t, b), res, rcond=None)[0]
F = np.array(F)
with open(HERE + "/delays.csv", "w", newline="") as h:
    w = csv.writer(h); w.writerow(["bkjd", "frequency_per_day", "phase_rad", "phase_err_rad"])
    for a in np.arange(t[0], t[-1] + 40, 40.0):
        k = (t >= a) & (t < a + 40)
        if k.sum() < 600:
            continue
        D = waves(t[k], F); N = np.linalg.inv(D.T @ D); c = N @ D.T @ y[k]
        z = c[0::2] - 1j * c[1::2]
        e = (y[k] - D @ c).std() * np.sqrt(np.diag(N)[::2]) / abs(z)
        for i, v in enumerate(F):
            w.writerow(["%.3f" % t[k].mean(), "%.5f" % v, "%.5f" % np.angle(z[i]), "%.5f" % e[i]])


def clean(t, c):
    out, m = np.zeros_like(c), np.zeros(len(t), bool)
    for s in pieces(t):
        out[s] = c[s] - smooth(c[s]); out[s] -= out[s].mean(0); m[s[30:-30]] = True
    r = out.sum(1); sd = 1.4826 * np.median(abs(r[m] - np.median(r[m])))
    return out, m & (abs(r) < 5 * sd)


def place(t, c, f, x0):
    a, b = np.linalg.lstsq(waves(t, f), c, rcond=None)[0]
    z = a - 1j * b; tot = z.sum(); w = (z * np.conj(tot)).real / abs(tot)   # signed: nothing is clipped
    return (w * np.arange(c.shape[1])).sum() / w.sum() - x0, abs(tot)


with open(HERE + "/offsets.csv", "w", newline="") as h1, open(HERE + "/fake_signals.csv", "w", newline="") as h2:
    w1, w2 = csv.writer(h1), csv.writer(h2)
    w1.writerow(["quarter", "frequency_per_day", "offset_pixel", "amplitude_ppm"])
    w2.writerow(["quarter", "placed_on", "frequency_per_day", "offset_pixel"])
    for p in sorted(glob.glob(ROOT + "/tpf/**/*lpd-targ.fits*", recursive=True)):
        with fits.open(p) as q:
            Q, d = q[0].header["QUARTER"], q[1].data
            tt, fl = np.array(d["TIME"], float), np.array(d["FLUX"], float)
            k = np.isfinite(tt) & (d["QUALITY"] == 0)
        tt, fl = tt[k], fl[k]
        c = np.nan_to_num(np.where(np.isfinite(fl).mean(0) > 0.99, fl, 0)).sum(1)  # whole columns: bleeding runs along them
        mean = c.mean(0); tot = mean.sum(); x0 = (mean * np.arange(len(mean))).sum() / tot
        yy, m = clean(tt, c)
        for f in np.append(F, 19.84726):           # the seventh is too weak to time
            o, a = place(tt[m], yy[m], f, x0); w1.writerow([Q, "%.5f" % f, "%.4f" % o, "%.1f" % (a / tot * 1e6)])
        for name, dx in (("bright star", BRIGHT), ("companion", COMP)):
            prof = np.clip(shift(mean, dx, order=1, mode="constant"), 0, None); prof /= prof.sum()
            for g in rng.uniform(9, 21, 6):
                if min(abs(g - np.append(F, 19.847))) < 0.1:
                    continue
                s = 146e-6 * tot * prof * np.cos(2 * np.pi * g * tt + rng.uniform(0, 6))[:, None]
                y2, _ = clean(tt, c + s)
                w2.writerow([Q, name, "%.4f" % g, "%.4f" % place(tt[m], y2[m], g, x0)[0]])
