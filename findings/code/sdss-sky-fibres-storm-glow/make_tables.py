"""Makes the tables of this folder from what measure.py extracted.
usage: python make_tables.py SKY.npz SKY2.npz OMNI_DIR ROOT     (SKY: files.csv, SKY2: files_second_spectrograph.csv, ROOT: folder with the spectra)"""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure as M

def share(t, k):
    """share of storm nights (Dst <= -100) above the 99th percentile of calm nights (Dst > -30) of the same site and period"""
    lim = t[t.dst > -30].groupby('period')[k].quantile(.99); s = t[t.dst <= -100]; return (s[k] > s.period.map(lim)).mean()

def shifted(D, N, dst):
    """the same shares with the whole Dst series moved by a number of days"""
    g = D.sort_values(['period', 'night']); first = np.r_[0, np.where(np.diff(g.groupby(['period', 'night']).ngroup().values))[0] + 1]; rows = []
    for s in [0] + [s for s in range(-400, 401) if abs(s) >= 10] + [round(365.25 * y) for y in range(-24, 25) if abs(y) >= 2]:
        i = g.hour.values + 24 * s; ok = (i >= 0) & (i < len(dst)); v = np.where(ok, dst[np.clip(i, 0, len(dst) - 1)], np.nan)
        q = N.assign(dst=np.fmin.reduceat(v, first)); q = q[np.isfinite(q.dst)]
        if len(q) >= .6 * len(N): rows.append((s, len(q), int((q.dst <= -100).sum()), share(q, 'R3914'), share(q, 'R4278')))
    return pd.DataFrame(rows, columns=['shift_days', 'nights', 'storm_nights', 'share_3914', 'share_4278'])

def storm_minus_calm(D, blue):
    """mean spectrum of storm nights after taking off the calm spectrum (scaled) and a straight line, both fitted together with the N2+ band"""
    R = []
    for site in ('APO', 'LCO'):
        for v2, lo, hi in ((0, 3850, 3950), (1, 4225, 4325)):
            g = (M.GB >= lo) & (M.GB <= hi); w = M.GB[g]; B = M.band(v2, w); E = []
            for p, i in D.groupby('period').groups.items():
                if not p.startswith(site): continue
                i = np.array(i); T = pd.DataFrame(blue[i][:, g] / M.rayleigh(w.mean(), M.DIAM[p])).groupby(D.night.values[i]).median(); d = pd.Series(D.dst.values[i]).groupby(D.night.values[i]).min().values
                A = np.c_[np.median(T.values[d > -30], 0), np.ones(g.sum()), w - w.mean(), B]
                E += [y - A[:, :3] @ np.linalg.lstsq(A, y, rcond=None)[0][:3] for y in T.values[d <= -100]]
            R += list(zip([site] * len(w), w.astype(int), np.mean(E, 0).round(3), B.round(4)))
    return pd.DataFrame(R, columns=['site', 'wavelength_A', 'storm_minus_calm_R_per_A', 'N2plus_model_area_1'])

def whole(root, path, expno, G=np.arange(3800., 6801.)):
    """sky spectra 3800-6800 A of the given exposures in one file: blue camera below 5950 A, red above"""
    from astropy.io import fits
    o = {}
    with fits.open(os.path.join(root, path), memmap=False) as h:
        for x in h[1:]:
            if x.name[:1] not in 'BR' or not x.name[1:2].isdigit() or int(x.header['EXPOSURE']) not in expno: continue
            w = 10.**x.data['loglam'].astype(float) * (1 + x.header['HELIO_RV'] / M.C); s = x.data['sky'].astype(float); k = np.isfinite(s) & (s != 0); i = np.argsort(w[k])
            m = (G < 5950) if x.name[0] == 'B' else (G >= 5950); o.setdefault(int(x.header['EXPOSURE']), np.full(len(G), np.nan))[m] = np.interp(G, w[k][i], s[k][i], np.nan, np.nan)[m]
    return list(o.values())

def second(sky, sky2, omni):
    """nights seen by both spectrographs, each with its own sky fibres, measured with one common prediction"""
    a, b = np.load(sky), np.load(sky2); k = np.isin(a['period'], ['APO 2000-2009', 'APO 2009-2020']); z = {q: np.concatenate([a[q][k], b[q]]) for q in a.files}; z['expno'][k.sum():] += 10**9
    np.savez('both.npz', **z); D = M.exposures('both.npz', omni)[0]; os.remove('both.npz'); D['e'] = D.expno % 10**9
    q = D[D.expno < 10**9].merge(D[D.expno > 10**9], on=['period', 'night', 'e'], suffixes=('_1', '_2'))
    return q.groupby(['period', 'night']).agg(exposures=('e', 'size'), dst=('dst_1', 'min'), first_3914=('R3914_1', 'median'), second_3914=('R3914_2', 'median'), first_4278=('R4278_1', 'median'), second_4278=('R4278_2', 'median')).reset_index()

if __name__ == '__main__':
    sky, sky2, omni, root = sys.argv[1:5]; D, blue, red, dst, n = M.exposures(sky, omni); print('exposures: read, usable, Moon down and unlit below 1000 km, sky level in range:', n)
    N = M.by_night(D); N.insert(2, 'date', [str(np.datetime64('1858-11-17') + int(x)) for x in N.night]); shifted(D, N, dst).round(4).to_csv('shifted_dst.csv', index=False)
    Q = M.by_night(D[D.dark_to > 5000])[['period', 'night', 'dst', 'R3914', 'R4278']]; Q.columns = ['period', 'night'] + [c + '_5000km' for c in Q.columns[2:]]; N = N.merge(Q, on=['period', 'night'], how='left')
    N['ut_first'] %= 1; N['ut_first'] *= 24; N['ut_last'] %= 1; N['ut_last'] *= 24; N['dst'] = N.dst.astype(int); N.round(2).to_csv('nights.csv', index=False); storm_minus_calm(D, blue).to_csv('storm_minus_calm.csv', index=False)
    # hydroxyl airglow (lines near 6554, 6569 and 6577 A) on calm nights: should look about equally bright everywhere, so it tests the brightness scale
    W = lambda a, b: (M.GR >= a) & (M.GR <= b); c = np.nanmean(np.c_[red[:, W(6583, 6595)], red[:, W(6543, 6549)]], 1); oh = sum((red[:, W(x - 3, x + 3)] - c[:, None]).sum(1) for x in (6555.4, 6570.6, 6579.1))
    D['OH_R'] = oh / np.array([M.rayleigh(6568., M.DIAM[p]) for p in D.period]); D[(D.dst > -30) & (D.alt > 50)].groupby('period').OH_R.median().round(1).to_csv('hydroxyl.csv')
    P = D[D.period == 'APO 2000-2009']; S = [y for p, g in P[P.night == 51999].groupby('path') for y in whole(root, p, set(g.expno))]
    P = P[(P.dst > -15) & (P.dark_to > 2000)]; c = [y for p in P.path.drop_duplicates().sample(80, random_state=1) for y in whole(root, p, set(P.expno[P.path == p]))]; print('31 March 2001:', len(S), 'exposures; calm:', len(c))
    pd.DataFrame(dict(wavelength_A=np.arange(3800, 6801), storm_2001_03_31=np.nanmean(S, 0).round(2), calm_median=np.nanmedian(c, 0).round(2))).to_csv('spectrum_2001_03_31.csv', index=False)
    second(sky, sky2, omni).round(2).to_csv('two_spectrographs.csv', index=False)
