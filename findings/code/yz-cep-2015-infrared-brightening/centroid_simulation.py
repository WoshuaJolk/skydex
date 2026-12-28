"""How far does a single-star fit get pulled by the 9.2 arcsec neighbour, and how does that change at the jump?

Noise-free simulation with the empirical PSFs (epsf_w1.csv, epsf_w2.csv; needs numpy and scipy). YZ Cep at the origin, neighbour 9.19 arcsec away at position angle 159 deg,
flux ratios from Spitzer (0.32 at 3.6 um, 0.27 at 4.5 um). A single PSF with free position, flux and background is fitted
within a given radius, as a stand-in for the catalogue's one-component profile fit.
"""
import numpy as np
from pathlib import Path
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares
D = Path(__file__).resolve().parent; OS, H, PIX = 4, 6, 2.75
def P(g, dx, dy): return map_coordinates(g, [(dy + H) * OS, (dx + H) * OS], order=3, cval=0)
pa = np.radians(159.0); nx, ny = 9.19 * np.sin(pa) / PIX, 9.19 * np.cos(pa) / PIX        # east, north in pixels (orientation is arbitrary here)
yy, xx = np.mgrid[-8:9, -8:9].astype(float)
def pull(g, ratio, rad, sub=(0.0, 0.0)):
    im = P(g, xx - sub[0], yy - sub[1]) + ratio * P(g, xx - sub[0] - nx, yy - sub[1] - ny)
    m = np.hypot(xx - sub[0], yy - sub[1]) <= rad
    f = lambda p: (p[0] * P(g, xx - p[1], yy - p[2]) + p[3] - im)[m]
    o = least_squares(f, [1.0, sub[0], sub[1], 0.0])
    d = np.array([o.x[1] - sub[0], o.x[2] - sub[1]]) * PIX
    u = np.array([nx, ny]) / np.hypot(nx, ny)
    return d @ u, o.x[0]
rng = np.random.default_rng(0)
print("band  fit radius  pull before  pull after  change (arcsec)   fitted flux gain   [true gain]")
for band, r0, gain in (("1", 0.32, 1.205), ("2", 0.27, 1.593)):
    g = np.loadtxt(D / f"epsf_w{band}.csv", delimiter=",")
    for rad in (2.0, 2.7, 3.5, 5.0):
        b, a, fb, fa = [], [], [], []
        for _ in range(12):
            s = rng.uniform(-0.5, 0.5, 2)
            p0, f0 = pull(g, r0, rad, s); p1, f1 = pull(g, r0 / gain, rad, s)
            b.append(p0); a.append(p1); fb.append(f0); fa.append(f1 * gain)
        print(f" W{band}    {rad*PIX:4.1f} as     {np.mean(b):.3f}       {np.mean(a):.3f}      {np.mean(b)-np.mean(a):.3f}          x{np.mean(fa)/np.mean(fb):.3f}          [x{gain}]")
print("observed shift away from the neighbour at the jump: 0.109 arcsec (centroid.csv, see recompute_update.py)")
