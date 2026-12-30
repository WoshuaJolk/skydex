"""make_tables.py : turns the image pieces written by make_hubble.py, make_later.py and make_grism.py (hubble_stamps.npz, later_apertures.npz, grism_2d.npz, grism_halves.npz) into the text tables that measure.py reads."""
import csv, numpy as np
from measure import visit
Z = np.load('hubble_stamps.npz'); FR = {'F606W': ['jffufcd7q', 'jffufcdaq', 'jffufuqjq', 'jffufuqmq'], 'F435W': ['jffufcddq', 'jffufcdhq', 'jffufuqsq', 'jffufuqwq']}
a, b, c = [csv.writer(open(n, 'w', newline=''), lineterminator='\n') for n in ('hubble_frames.csv', 'hubble_pixels.csv', 'hubble_galaxies.csv')]
a.writerow('frame filter visit mjd nJy_per_electron x0 y0 shift_E_arcsec shift_N_arcsec'.split()); b.writerow(['frame', 'row'] + ['c%d' % i for i in range(31)]); c.writerow(['filter', 'ra', 'dec'] + ['visit%d_r%d' % (v, r) for r in (3, 4, 5) for v in (1, 2)])
for f, names in FR.items():
    E, X, K = Z[f + '_e'].astype(float), Z[f + '_xy'], Z[f + '_nJy_per_e']
    for i, n in enumerate(names):
        a.writerow([n, f, i // 2 + 1, '%.3f' % Z[f + '_mjd'][i], '%.6f' % K[i], '%.3f' % X[0, i, 0], '%.3f' % X[0, i, 1], '%.4f' % Z[f + '_shift'][i, 0], '%.4f' % Z[f + '_shift'][i, 1]])
        for j in range(31): b.writerow([n, j - 15] + [int(q) for q in E[0, i, j]])
    for i in range(1, len(E)): c.writerow([f, '%.6f' % Z[f + '_radec'][i, 0], '%.6f' % Z[f + '_radec'][i, 1]] + ['%.1f' % visit(E[i][s], X[i][s], K[s], r)[2] for r in (3, 4, 5) for s in (slice(0, 2), slice(2, 4))])
A = np.load('later_apertures.npz'); q = {n: A[k + '_r0.2'] for n, k in (('Hubble_F098M', 'iffugx030_drz.fits'), ('Hubble_F098M_frame_1', 'iffugxcpq_flt.fits'), ('Hubble_F098M_frame_2', 'iffugxcsq_flt.fits'), ('Roman_F158', 'r01049_p_v02002001002001_149p03x30y43_f158_coa'), ('Roman_F062', 'r01049_p_v02002001001002_149p03x30y43_f062_coa'))}
with open('later_apertures.csv', 'w') as f:
    f.write(','.join(q) + '\n'); n = max(map(len, q.values()))
    for i in range(n): f.write(','.join('%.1f' % v[i] if i < len(v) else 'nan' for v in q.values()) + '\n')
G, h = np.load('grism_2d.npz'), np.load('grism_halves.npz'); lam, K = G['lam'], G['uJy_per_unit']; NY = 80; S, M = G['spectrum'].astype(float), G['neighbours'].astype(float)
SHARE = .79        # part of a point source's light in 5 rows: four unsaturated stars in the F444W image give 0.77 to 0.81
def spec(S, M, c):
    """5 rows around row c after taking off the neighbours, minus the median of 8 rows on either side; microJy"""
    D = (S - M) * K; r = np.r_[np.arange(c - 12, c - 4), np.arange(c + 5, c + 13)]; return (D[c - 2:c + 3].sum(0) - 5 * np.median(D[r], 0)) / SHARE
near = lambda c, a, b: (M[c - 2:c + 3] * K).sum(0)[(lam >= a) & (lam < b)].mean(); bands = ((3.95, 4.15), (4.2, 4.85), (3.95, 4.85))
rows = [c for c in range(14, 2 * NY - 13) if abs(c - NY) > 14 and min(near(c, *b) for b in bands) < 1.5]
cols = [spec(S, M, NY)] + [spec(h[q].astype(float), M[NY - 30:NY + 31], 30) for q in ('odd', 'even')] + [spec(S, M, c) for c in rows]
np.savetxt('grism_spectra.csv', np.array([lam] + cols).T, delimiter=',', fmt=['%.6f'] + ['%.2f'] * 3 + ['%.1f'] * len(rows), comments='', header=','.join(['wavelength_um', 'transient', 'transient_exposures_135', 'transient_exposures_246'] + ['empty_%+d' % (c - NY) for c in rows]).replace('+', 'p').replace('-', 'm'))
with open('grism_empty_rows.csv', 'w') as f:
    f.write('row,' + ','.join('neighbours_%.2f_%.2f' % b for b in bands) + '\n')
    for c in rows: f.write(('empty_%+d' % (c - NY)).replace('+', 'p').replace('-', 'm') + ',' + ','.join('%.3f' % near(c, *b) for b in bands) + '\n')
