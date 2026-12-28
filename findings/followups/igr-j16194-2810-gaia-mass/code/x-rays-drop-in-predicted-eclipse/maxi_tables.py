"""MAXI/GSC -> two compact tables.
usage: maxi_tables.py OUTDIR TRANSITS.npz FIT.npz
TRANSITS.npz: camera transits and events in scan coordinates (maxi_transits.py). FIT.npz: one source fit per 2 days (maxi_image_fit.py)."""
import sys, numpy as np
from eclipse import *
PB, PS, PE, TB = 1.1, 1.4, 2.5, 0.9      # box and side boxes along the scan, half width across (deg)
def box(f):
    z = np.load(f); T, E = z['tr'], z['ev']; n = len(T); t = 51544.00074 + T[:, 0] / 86400; q = PB / (PE - PS); S = {}
    good = (np.abs(T[:, 3]) < 37) & (T[:, 2] < 32) & (T[:, 6] < -2.6) & (T[:, 7] > 2.6) & (T[:, 8] < 1.5) & (t > 55130)     # whole transits only; the first files flag quality in another way
    c = T[:, 1].astype(int); good &= np.bincount(c[good], minlength=12)[c] >= 200                                             # cameras that hardly ever see the place are left out
    for b, lo, hi in (('4_10', 80, 200), ('2_4', 40, 80)):
        k = (E[:, 3] >= lo) & (E[:, 3] < hi) & (E[:, 4] >= 2) & (np.abs(E[:, 2]) < TB); i = E[k, 0].astype(int); a = np.abs(E[k, 1])
        on, off = np.bincount(i[a < PB], minlength=n), np.bincount(i[(a > PS) & (a < PE)], minlength=n); S[b] = ((on - q * off)[good], (on + q * q * off)[good])
    return t[good], (T[:, 2] * np.cos(np.radians(T[:, 3])))[good], S
def chunks(f, j=0):
    """cuts fixed before the window was looked at: fit quality, enough counts, 6-sigma clip; errors scaled by the scatter of the chunks"""
    z = np.load(f); r = z['r']; m = len(z['pos']); r = r[(r[:, 2] < 1.5 * np.median(r[:, 2])) & (r[:, 1] > 0.1 * np.median(r[:, 1]))]; N, a, e = r[:, 1], r[:, 3 + j], r[:, 3 + m + j]; q = (a - a.sum() / N.sum() * N) / e
    s = np.abs(q) < 6 * max(1., 1.4826 * np.median(np.abs(q - np.median(q)))); return r[s, 0], N[s], a[s], e[s] * max(1., q[s].std()), z['pos'][j]
if __name__ == '__main__':
    out, ftr, ffit = sys.argv[1:4]; t, ex, S = box(ftr); k, mid = binned(t); L = ['mjd,exposure,counts_4_10,var_4_10,counts_2_4,var_2_4']
    for u in np.unique(k): j = k == u; L.append('%.3f,%.2f,' % (mid[j][0], ex[j].sum()) + ','.join('%.1f' % q[j].sum() for b in S for q in S[b]))
    open(out + '/maxi_box_bins.csv', 'w').write('\n'.join(L) + '\n'); print('transits', len(t), 'bins', len(L) - 1)
    L = ['mjd,counts_in_field,source_counts,err'] + ['%.3f,%d,%.2f,%.2f' % q for q in zip(*chunks(ffit)[:4])]; open(out + '/maxi_fit_chunks.csv', 'w').write('\n'.join(L) + '\n'); print('chunks', len(L) - 1)
