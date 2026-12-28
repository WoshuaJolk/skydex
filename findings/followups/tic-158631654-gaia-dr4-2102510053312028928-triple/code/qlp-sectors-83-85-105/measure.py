"""From the FITS files to files.csv (error range of every file) and samples.csv (six exposures of each orbit).
usage: measure.py <folder with qlp/sNNNN, tess-spoc/sNNNN, spoc/sNNNN> [more folders with sNNNN of QLP files]. Needs numpy, astropy.
Error = QLP TIME - (time at the spacecraft + light travel of the star to the Earth's place). Time at the spacecraft for each frame number: TIME - TIMECORR of TESS-SPOC files (83, 85) or of 2-minute SPOC files (105), a straight line within 1.6 s."""
import csv, glob, sys, warnings; warnings.filterwarnings('ignore')
import numpy as np
from astropy.io import fits
from qlp_clock import earth, unit, error
def read(f, c):
    with fits.open(f, memmap=False) as h: return h[0].header, [np.array(h[1].data[x], float) for x in c]
W = csv.writer(open('files.csv', 'w')); W.writerow('sector camera ccd tic ra dec n1 lo1 hi1 n2 lo2 hi2 left_lo left_hi same_star'.split()); Z = csv.writer(open('samples.csv', 'w')); Z.writerow('sector tic orbit frame qlp_time spacecraft_time'.split())
for s in (83, 85, 105):
    K, S, own = [], [], {}
    for f in sorted(glob.glob(f"{sys.argv[1]}/{'spoc' if s == 105 else 'tess-spoc'}/s{s:04d}/*.fits")):
        H, (t, c, k) = read(f, ('TIME', 'TIMECORR', 'CADENCENO')); ok = np.isfinite(t) & np.isfinite(c); K.append((k[ok] - 10 / 3) / (5 / 3) if s == 105 else k[ok]); S.append((t - c)[ok]); own[int(H['TICID'])] = (K[-1], t[ok])
    n = len(K); K, S = np.concatenate(K), np.concatenate(S); k0 = K.min(); p = np.polyfit(K - k0, S, 1); u = np.unique(K); m = np.where((u[:-1] > u[0] + .35 * np.ptp(u)) & (u[:-1] < u[0] + .65 * np.ptp(u)))[0]; i = m[np.argmax(np.diff(u)[m])]; gap = (u[i] + u[i + 1]) / 2
    print(s, 'reference files', n, 'spread around a straight line %.2f s' % (np.ptp(S - np.polyval(p, K - k0)) * 86400), 'gap at BTJD %.2f' % np.polyval(p, gap - k0)); seen = set()
    for d in [sys.argv[1] + '/qlp'] + sys.argv[2:]:
        for f in sorted(glob.glob(f'{d}/s{s:04d}/*.fits')):
            try: H, (t, k) = read(f, ('TIME', 'CADENCENO'))
            except Exception: print('unreadable', f.split('/')[-1]); continue
            tic = int(H['TICID']); ok = np.isfinite(t); t, k = t[ok], k[ok]
            if tic in seen: continue
            seen.add(tic); sc = np.polyval(p, k - k0); e = (t - sc) * 86400 - earth(sc) @ unit(H['RA_OBJ'], H['DEC_OBJ']); r = e - error(s, H['CAMERA'], H['CCD'], H['RA_OBJ'], H['DEC_OBJ'], t); second = k > gap; q = lambda m: [int(m.sum())] + (['%.2f' % e[m].min(), '%.2f' % e[m].max()] if m.any() else ['', '']); same = ''
            if tic in own and s != 105: _, i, j = np.intersect1d(k, own[tic][0], return_indices=True); same = '%.2f' % abs((t[i] - own[tic][1][j]) * 86400 - e[i]).max()
            if tic in own and s == 105: a, b = own[tic]; i = (k >= a[0]) & (k <= a[-1]) & (np.abs(a[np.clip(np.searchsorted(a, k), 1, len(a) - 1)] - k) < 1); same = '%.2f' % abs((t[i] - np.interp(k[i], a, b)) * 86400 - e[i]).max()   # 2-minute times read off at the middle of the 200-second exposure
            W.writerow([s, H['CAMERA'], H['CCD'], tic, H['RA_OBJ'], H['DEC_OBJ'], *q(~second), *q(second), '%.2f' % r.min(), '%.2f' % r.max(), same])
            for o, m in ((1, ~second), (2, second)):
                if m.any(): [Z.writerow([s, tic, o, int(k[m][a]), '%.8f' % t[m][a], '%.8f' % sc[m][a]]) for a in np.unique(np.linspace(0, m.sum() - 1, 6).astype(int))]
