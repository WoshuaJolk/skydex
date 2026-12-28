"""Swift/BAT 157-month snapshot light curves -> compact tables and control ratios.
usage: bat_tables.py OUTDIR FILE.lc.gz [FILE.lc.gz ...]   (first file = IGR J16194-2810 = SWIFT J1619.4-2808)"""
import sys, os, re, numpy as np
from astropy.io import fits
from eclipse import ratio, shifted, binned
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
BANDS = {'14-50': [0, 1, 2, 3], '14-195': list(range(8)), '14-24': [0, 1], '24-50': [2, 3]}
rows = []
for n, f in enumerate(sys.argv[2:]):
    name = re.search(r'SWIFT_(J[\d.+-]+)\.lc', f).group(1)
    with fits.open(f, memmap=False) as h:
        d = h[1].data
        t = 51910 + (np.asarray(d['TIME'], float) + np.asarray(d['TIME_STOP'], float)) / 2 / 86400
        r = np.asarray(d['RATE'], float); e = np.asarray(d['RATE_ERR'], float)
        g = np.asarray(d['EXPOSURE'], float) * np.asarray(d['PCODEFR'], float); del d
    o = np.argsort(t); t, r, e, g = t[o], r[o], e[o], g[o]
    g = np.where(np.isfinite(g) & (g > 0), g, np.nanmedian(g))
    q = np.empty(len(g), int); q[np.argsort(g)] = np.arange(len(g)) * 50 // len(g)      # 50 classes of equal exposure
    tab = {}
    for b, c in BANDS.items():
        y, s = r[:, c].sum(1), np.sqrt((e[:, c] ** 2).sum(1))
        med = np.array([np.median(s[q == i]) for i in range(50)])[q]
        ok = np.isfinite(y + s) & (s > 0.5 * med)                                          # wrong (far too small) errors out
        w = 1 / s[ok] ** 2; a = ratio(t[ok], w * y[ok], w, w)
        R, k = shifted(t[ok], w * y[ok], w, 100000 if n else 1000000)
        rows.append((name, b, ok.sum(), (~ok).sum(), a['cycles'], a['in'] * 1e5, a['ein'] * 1e5, a['out'] * 1e5, a['eout'] * 1e5, a['R'], a['eR'], a['boot'], k, len(R), R.min(), R.std()))
        print('%-13s %-7s n %d (left out %d) cycles %d  in %.2f+-%.2f out %.2f+-%.2f  ratio %.3f +- %.3f (cycle scatter %.3f)  as low %d of %d, min %.3f, sd %.3f' % rows[-1], flush=True)
        tab[b] = (ok, w, y)
    if n == 0:
        k, mid = binned(t); L = ['mjd,rate_14_50,err_14_50,rate_14_195,err_14_195,rate_14_24,err_14_24,rate_24_50,err_24_50']
        for i in np.unique(k):
            c = []
            for b in BANDS:
                ok, w, y = tab[b]; z = np.where(ok)[0]; z = z[k[z] == i]
                if len(z) == 0: c += ['', '']; continue
                j = np.searchsorted(np.where(ok)[0], z); W = w[j].sum(); c += ['%.2f' % ((w[j] * y[z]).sum() / W * 1e5), '%.2f' % (W ** -.5 * 1e5)]
            L.append('%.3f,' % mid[k == i][0] + ','.join(c))
        open(out + '/bat_bins.csv', 'w').write('\n'.join(L) + '\n'); print('bins', len(L) - 1, os.path.getsize(out + '/bat_bins.csv'))
open(out + '/bat_controls.csv', 'w').write('source,band_keV,snapshots,left_out,cycles,in_1e5,err_in,out_1e5,err_out,ratio,err,err_cycle_scatter,sets_as_low,sets,lowest,sd_sets\n' + '\n'.join(','.join(('%.4g' % v if isinstance(v, float) else str(v)) for v in x) for x in rows) + '\n')
