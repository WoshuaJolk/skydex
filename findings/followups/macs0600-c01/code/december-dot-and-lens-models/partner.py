"""partner.py: after cut.py and dot.py. The oldest lens model (RELICS lenstool v1) wants a partner of the explosion 3 to 6 arcseconds to the west, 0.8 to 0.9 times as bright and 6 to 46 days later. Is there a second new light in the pictures of 16 January 2026 against 29 November 2025?
Light in a circle of 0.10 arcseconds, January minus November, every 0.03 arcseconds in a box around the partner's places: 2.5 to 7.5 arcseconds west and 0 to 3 south of the explosion. This question came up at the end, with no mark set before."""
import numpy as np, dot as o
from scipy.ndimage import map_coordinates
from scipy.signal import fftconvolve
Z = np.load('dot.npz'); sn = Z['sn']; g = np.arange(-10, 10.01, .03); X, Y = np.meshgrid(g, g)
def circles(band, day):
    if (band, day) not in o.P: o.P[band, day] = o.load(band, day)
    a, w, s = o.P[band, day]; off = Z['off_f200w_'+day]; r = .10/s; n = int(r)+2; yy, xx = np.mgrid[-n:n+1, -n:n+1]
    c = fftconvolve(np.nan_to_num(a), np.clip(r-np.hypot(xx, yy)+.5, 0, 1), mode='same')
    u, v = o.pix(w, (o.SN[0]+sn[0]+off[0]+X).ravel(), (o.SN[1]+sn[1]+off[1]+Y).ravel()); ok = np.isfinite(a[np.round(v).astype(int), np.round(u).astype(int)])
    return map_coordinates(c, [v, u], order=1).reshape(X.shape), ok.reshape(X.shape)
box = (X > 2.5) & (X < 7.5) & (Y > -3) & (Y < 0)
for band in ('f200w', 'f150w', 'f277w'):
    (new, a), (old, b) = circles(band, '2026-01'), circles(band, '2025-11'); d = new-old; far = np.hypot(X, Y) > 1; d -= np.median(d[far])
    print('%s: new light at the explosion %.0f nJy; highest in the box %.0f nJy, covered %.2f; scatter %.1f' % (band.upper(), d[np.hypot(X, Y) < .1].max(), d[box].max(), (a & b)[box].mean(), 1.48*np.median(abs(d[far]))))
