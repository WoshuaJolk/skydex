"""NSV 4926: height and length of the seven TESS outbursts, and the 20-minute pulse of the quiet star."""
import glob
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
n, t, f = np.loadtxt(os.path.join(HERE, "outbursts.csv"), delimiter=",", skiprows=1).T
for k in np.unique(n):
    a, b = t[n == k], f[n == k]
    b = np.convolve(b, np.ones(9) / 9, "same")
    step = np.median(np.diff(a))
    print(f"outburst {k:.0f}: peak {b.max():.0f} e/s, above half of the peak for {24 * step * (b > b.max() / 2).sum():.1f} h,"
          f" above a tenth for {24 * step * (b > b.max() / 10).sum():.1f} h")
freq = np.arange(30, 200, 0.01)  # cycles per day
for path in sorted(glob.glob(os.path.join(HERE, "quiet_*.csv"))):
    t, f = np.loadtxt(path, delimiter=",", skiprows=1).T
    f = f - f.mean()
    amp = np.array([2 * abs((f * np.exp(-2j * np.pi * q * (t - t[0]))).mean()) for q in freq])
    k = amp.argmax()
    print(f"{os.path.basename(path)[:-4]}: strongest period {86400 / freq[k]:.1f} s, {amp[k] / np.median(amp):.0f} times the median amplitude")
g = np.loadtxt(os.path.join(HERE, "gaia_g.csv"), delimiter=",", skiprows=1)
print(f"Gaia: median G {np.median(g[:, 1]):.2f}, brightest {g[:, 1].min():.2f}")
