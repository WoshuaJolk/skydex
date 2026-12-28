"""3.4 and 4.6 micron: the star and its neighbour are one spot to WISE, so this measures the pair. The unWISE coadds are cumulative;
pictures of single periods come from later = (n_b*I_b - n_a*I_a)/(n_b - n_a). The same circle on other stars of similar brightness gives the noise.

    uv run --with numpy,pandas,astropy python infrared_pair.py COADDS OUT
COADDS/<version>/ holds the cut-outs (img-m and n-m, 200 pixels) of versions allwise, neo4, neo5, neo6, neo7, neo11 from https://unwise.me/cutout_fits (ra=285.922037, dec=-6.515517). Writes OUT/unwise_periods.csv"""
import numpy as np, pandas as pd, glob, sys, os
from astropy.io import fits
from astropy.wcs import WCS
s = pd.read_csv(os.path.dirname(os.path.abspath(__file__)) + '/field_stars.csv'); T, N = 4205710316447046656, 4205710320763031424
V = ['allwise', 'neo4', 'neo5', 'neo6', 'neo7', 'neo11']; LAB = ['2014-17', '2018', '2019', '2020', '2021-24']; out = []; ctl = []; H = 11; R = 2.5


def circle(D, x, y):                                    # sum inside 2.5 pixels (6.9 arcsec), sky = median of the ring 6 to 11 pixels
    a, b = int(round(x)), int(round(y)); w = D[b-H:b+H+1, a-H:a+H+1]
    if w.shape != (2*H+1, 2*H+1): return np.nan
    k = (np.arange((2*H+1)*5) + .5)/5 - .5 - H; yy, xx = np.meshgrid(k, k, indexing='ij'); m = (np.hypot(xx - x + a, yy - y + b) < R).reshape(2*H+1, 5, 2*H+1, 5).mean((1, 3))
    i = np.arange(2*H+1) - H; yy, xx = np.meshgrid(i, i, indexing='ij'); q = np.hypot(xx - x + a, yy - y + b); return (w*m).sum() - np.nanmedian(w[(q > 6) & (q < 11)])*m.sum()


for b in (1, 2):
    I, n, t = {}, {}, {}
    for v in V:
        with fits.open(glob.glob(f'{sys.argv[1]}/{v}/*-w{b}-img-m.fits')[0]) as h: I[v] = h[0].data.astype(float); hd = h[0].header; t[v] = hd.get('MJDMAX')
        with fits.open(glob.glob(f'{sys.argv[1]}/{v}/*-w{b}-n-m.fits.gz')[0]) as h: n[v] = h[0].data.astype(float)
    E = {l: np.where(n[c] - n[a] > 3, (n[c]*I[c] - n[a]*I[a])/np.maximum(n[c] - n[a], 1), np.nan) for l, a, c in zip(LAB, V[:-1], V[1:])}
    G = s[s.G < 18.8].copy(); G['x'], G['y'] = WCS(hd).all_world2pix(np.c_[G.ra, G.dec], 0).T; G = G.set_index('source_id'); G = G[(G.x > 14) & (G.x < 185) & (G.y > 14) & (G.y < 185)]
    x, y = (G.x[T] + G.x[N])/2, (G.y[T] + G.y[N])/2; p0 = circle(E[LAB[0]], x, y); c0 = np.array([circle(E[LAB[0]], u, w) for u, w in zip(G.x, G.y)]); k = (c0 > .6*p0) & (c0 < 3*p0) & (np.hypot(G.x - x, G.y - y) > 6)
    for l, a, c in zip(LAB[1:], V[2-1:-1], V[2:]):
        q = np.array([circle(E[l], u, w) for u, w in zip(G.x[k], G.y[k])])/c0[k] - 1; q = q[np.isfinite(q)]; m = np.median(q); d = circle(E[l], x, y)/p0 - 1
        out.append((f'W{b}', l, int(n[c][100, 100] - n[a][100, 100]), round(100*(d - m), 1), round(148.26*np.median(abs(q - m)), 1), int((q <= d).sum()), len(q), round(t[c], 1)))
pd.DataFrame(out, columns='band period exposures pair_change_percent star_to_star_scatter_percent comparison_stars_that_fell_as_much comparison_stars last_exposure_mjd'.split()).to_csv(sys.argv[2] + '/unwise_periods.csv', index=False)
