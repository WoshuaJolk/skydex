"""SDSS J162109.60+394632.6: speed from the calcium triplet alone and from comparison with a red giant template."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
C = 299792.458
wave, flux, ivar = np.loadtxt(os.path.join(HERE, "spectrum.csv"), delimiter=",", skiprows=1).T
tw, tf = np.loadtxt(os.path.join(HERE, "template.csv"), delimiter=",", skiprows=1).T
speeds = np.arange(-3000, 4001, 10.0)

# calcium triplet: three lines at a common speed, free depths, smooth background
k = (wave > 8400) & (wave < 8900) & (ivar > 0)
x, w = (wave[k] - 8650) / 250, np.sqrt(ivar[k])
back = np.c_[np.ones_like(x), x, x**2, x**3]
flat = back * w[:, None]
none = ((flat @ np.linalg.lstsq(flat, flux[k] * w, rcond=None)[0] - flux[k] * w) ** 2).sum()
gain = []
for v in speeds:
    lines = [-np.exp(-0.5 * ((wave[k] - c * (1 + v / C)) / 2.6) ** 2) for c in (8500.36, 8544.44, 8664.52)]
    a = np.c_[back, np.array(lines).T] * w[:, None]
    q = np.linalg.lstsq(a, flux[k] * w, rcond=None)[0]
    gain.append(none - ((a @ q - flux[k] * w) ** 2).sum() if (q[4:] > 0).all() else 0)
gain = np.array(gain)
best = speeds[gain.argmax()]
print(f"calcium lines: {best:.0f} km/s, improvement {gain.max():.0f}, best elsewhere {gain[np.abs(speeds - best) > 300].max():.0f}, at rest {gain[np.abs(speeds) < 200].max():.0f}")


def flatten(lam, f, good, width=0.034):
    """Divide by a wide running mean in log wavelength."""
    n = int(width / np.median(np.diff(np.log10(lam)))) | 1
    g = np.where(good, f, 0)
    kernel = np.hanning(n)
    return f / (np.convolve(g, kernel, "same") / np.convolve(good * 1.0, kernel, "same")) - 1


sky = np.zeros(wave.size, bool)
for a, b in ((5565, 5590), (5885, 5905), (6295, 6308), (6358, 6370), (6860, 6960), (7160, 7340), (7590, 7720), (8120, 8350), (8940, 9900)):
    sky |= (wave > a) & (wave < b)
good = (ivar > 0) & ~sky
y, t = flatten(wave, flux, ivar > 0), flatten(tw, tf, np.ones(tw.size, bool))
for lo, hi in ((4900, 5900), (5900, 7160), (7340, 8900), (4900, 8900)):
    k = good & (wave > lo) & (wave < hi)
    r = np.array([np.corrcoef(y[k], np.interp(wave[k] / (1 + v / C), tw, t))[0, 1] for v in speeds])
    best = speeds[r.argmax()]
    print(f"template, {lo} to {hi} angstrom: {best:.0f} km/s, correlation {r.max():.2f}, at rest {r[np.abs(speeds) < 200].max():.2f}")
