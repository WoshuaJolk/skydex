"""Three checks: Gaia G against OGLE I; the light between dips, year by year, in OGLE I and VISTA Ks; and, with the word 'stars', eleven other stars of the same OGLE detector (downloads 11 small files). Needs numpy."""
import csv, os, sys, time, urllib.request, numpy as np
from dip_lengths import ogle, phase, year, URL, P
t, F = ogle()
G = np.array([[float(v) for v in r.values()] for r in csv.DictReader(open('gaia_g.csv'))]); near = np.array([abs(t - x).min() for x in G[:, 0]]); k = near < 2.5
I = np.interp(G[k, 0], t, F); g = G[k, 1]; b, a = np.polyfit(I, g, 1); r = g - a - b * I
print('Gaia G against OGLE I: %d of %d visits within 2.5 days of an OGLE night, on %d separate dates; correlation %.3f; scatter about a straight line %.1f%% of the bright light; Gaia light from %.2f to %.2f of its highest'
      % (k.sum(), len(G), len(np.unique(np.floor(G[k, 0] / 1.5))), np.corrcoef(I, g)[0, 1], 100 * r.std() / (a + b), g.min() / g.max(), 1))
def level(t, m):                                    # magnitude outside the dip, one per year, plus a wave with two maxima per cycle
    p, y = phase(t), np.floor(year(t)); o = abs(p - .02) > .27; m, p, y = m[o], p[o], y[o]; Y = np.unique(y)
    A = np.hstack([np.stack([(y == u) * 1. for u in Y], 1), np.cos(4*np.pi*p)[:, None], np.sin(4*np.pi*p)[:, None]]); k = np.ones(len(m), bool)
    for _ in range(6): c = np.linalg.lstsq(A[k], m[k], rcond=None)[0]; r = m - A @ c; k = abs(r) < 3.5 * 1.4826 * np.median(abs(r[k]))
    return {int(u): (v, int((y == u).sum())) for u, v in zip(Y, c)}
V = [r for r in csv.DictReader(open('vista_ks.csv')) if float(r['seeing_arcsec']) < 1.1]; K = {n: level(*np.array([(float(r['jd']), float(r['ks_mag'])) for r in V if r['object'] == n]).T) for n in ('star', 'neighbour')}
L = level(t, -2.5 * np.log10(F + .16)); z = (L[2010][0] + L[2011][0]) / 2
print('Between dips: OGLE I (fainter than 2010-11, images) | VISTA Ks magnitude (images) | Ks of the neighbour')
for y in sorted(L): print('  %d  %+.2f (%d)' % (y, L[y][0] - z, L[y][1]), ' | %.2f (%d) | %.2f' % (*K['star'][y], K['neighbour'][y][0]) if y in K['star'] and y in K['neighbour'] else '')
if 'stars' in sys.argv:
    print('Other stars of the same detector: yearly bright level against 2010-11, largest change')
    for n in '031717 031884 032209 032347 032390 032870 033237 033550 033566 033664 033905'.split():
        f = 'other_%s.dat' % n
        if not os.path.exists(f): open(f, 'wb').write(urllib.request.urlopen(urllib.request.Request(URL.replace('032340', n), headers={'User-Agent': 'generic-astro-client/1.0'}), timeout=60).read()); time.sleep(1)
        d = np.loadtxt(f); y = np.floor(year(d[:, 0])); u = np.array([np.percentile(d[y == q, 1], 35) if (y == q).sum() > 8 else np.nan for q in range(2010, 2025)]); u -= np.nanmean(u[:2]); print('  OGLE-BLG-ECL-%s %5d images  %+.3f mag' % (n, len(d), u[np.nanargmax(abs(u))]))
        if n == '032347':                           # its image times show where the target was not measured
            p = phase(d[:, 0]); D = p * P; miss = np.array([abs(t - x).min() > .002 for x in d[:, 0]]); print('    target missing on %d of its images, %.1f to %+.1f days from OGLE\'s minimum' % (miss.sum(), D[miss].min(), D[miss].max()))
            for a in (2017, 2018): k = (y == a) & (D > -5) & (D < 8); print('    %d, -5 to +8 days: missing on %d of %d' % (a, miss[k].sum(), k.sum()))
            for a in (2017, 2018, 2019): k = (y == a) & (abs(p - .02) < .07); print('    %d, within 4.5 days of mid-dip: measured on %d of %d' % (a, (~miss[k]).sum(), k.sum()))
