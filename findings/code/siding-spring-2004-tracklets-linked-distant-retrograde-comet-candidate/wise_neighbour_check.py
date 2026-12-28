"""Skydex's checker (NED) lists WISEA J123043.13-285921.9, 4.7 arcsec from the LONEOS 2004-03-28 position. Could that fixed source be the detection?
Uses the stored stack (results/lstack2.npz: 2 arcsec pixels, centred on the predicted place, x runs west, y north) and the orbit without LONEOS (results/orbit2004.npz)."""
import json, numpy as np
from nbody import *
z = np.load('results/orbit2004.npz'); X, cov, t0 = z['X'], z['cov'], float(z['t0']); q = np.load('results/lstack2.npz'); L = json.load(open('data/loneos/list.json'))
ex = [o for o in L if int(o['mjd_start']) == 53092]; use = [o for o in ex if int(o['product_id'].split('_')[3]) in (162, 182, 202, 222)]; t = np.array([o['mjd_start'] for o in use]) + 22.5 / 86400; mid = np.mean([o['mjd_start'] for o in ex])
ra0, de0, S, rate, rho = where(X, cov, t0, mid, b'699'); print('frame centre (prediction at the mean time of the night) RA %.5f Dec %.5f; predicted motion %.1f east %.1f north arcsec/h = %.1f arcsec/h' % (ra0, de0, rate[0], rate[1], np.hypot(*rate)))
print('exposures used: %s; span %.2f h; the object moves %.1f arcsec between first and last' % ([o['product_id'].split('_')[3] for o in use], (t.max() - t.min()) * 24, np.hypot(*rate) * (t.max() - t.min()) * 24))
wr, wd = 15 * (12 + 30 / 60 + 43.13 / 3600), -(28 + 59 / 60 + 21.9 / 3600); c = np.cos(np.radians(de0)); pos = [where(X, cov, t0, m, b'699')[:2] for m in t]
print('WISE source minus the predicted place, arcsec (east, north), per exposure:', [(round((wr - a) * c * 3600, 1), round((wd - d) * 3600, 1)) for a, d in pos])
ox, oy = -(wr - ra0) * c * 3600, (wd - de0) * 3600; j, i = int(round(oy / 2)) + 121, int(round(ox / 2)) + 121; sky, SN = q['53092_sky'], q['53092_SN']; n = 1.4826 * np.nanmedian(np.abs(sky - np.nanmedian(sky)))
print('fixed-sky image at the WISE position: %.1f sigma (peak within 4 arcsec %.1f); for scale, brightest fixed source in the frame %.0f sigma' % ((sky[j, i] - np.nanmedian(sky)) / n, (np.nanmax(sky[j - 2:j + 3, i - 2:i + 3]) - np.nanmedian(sky)) / n, (np.nanmax(sky) - np.nanmedian(sky)) / n))
k = np.unravel_index(np.nanargmax(np.where(np.hypot(*np.mgrid[-121:122, -121:122]) * 2 <= 6, SN, -99)), SN.shape); print('moving stack: peak S/N %.1f at %.0f arcsec east, %.0f north of the prediction' % (SN[k], -(k[1] - 121) * 2, (k[0] - 121) * 2))
mov = q['53092_mov']; print('per-exposure signal at the stack peak (3x3 px mean / frame noise):', [round(float(np.nanmean(m[k[0] - 1:k[0] + 2, k[1] - 1:k[1] + 2]) / (1.4826 * np.nanmedian(np.abs(m - np.nanmedian(m))) / 3)), 1) for m in mov])
