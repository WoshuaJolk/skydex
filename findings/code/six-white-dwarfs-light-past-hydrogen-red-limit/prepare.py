"""How spectra.csv, controls.csv and control_mean.csv were made (kept for reference; needs the public files named below, not part of the reproduce command).
DESI DR1 co-added spectra of the nine stars and of 3,600 DA and 600 DC white dwarfs drawn at random from the tables of Kilic et al. 2026 (G < 19.6, S/N > 3), and the SDSS DR17 spectra
of three of the nine: NOIRLab SPARCL service, by target number. WDJ0413-0613 in SDSS-V: SDSS DR20 files spec-103626-60319-63050395125417546 and spec-103626-60320-63050395125417546.
475 other SDSS and BOSS white dwarf spectra (SDSS DR17 'lite' files) as controls. Repeated copies of the same co-add are dropped; different co-adds of one star are added with their weights.
The two further stars (spectra_two_more.csv): DESI DR1 through SPARCL as well, the co-adds named by programme (dark, bright).
usage: prepare.py DESI_FOLDER SAMPLE_TABLE SDSS_FOLDER SDSSV_FOLDER OLD_CONTROLS_TABLE TWO_MORE_FILE"""
import sys, glob, os, json, numpy as np, pandas as pd
from astropy.io import fits
from analyze import excess
D, SAMPLE, SD, SV, OLD, TWO = sys.argv[1:7]; H = os.path.dirname(os.path.abspath(__file__)) + '/'
W = np.arange(3600, 9824.1, .8); k = (W > 6900) & (W < 7760); w = W[k]; S = {}; s = pd.read_parquet(SAMPLE); name = dict(zip(s.targetid, s['name'])); typ = dict(zip(s.targetid, s.grp))
nine = {r['targetid']: r['name'] for r in json.load(open(D + '/../nine.json')) if r['rel'] == 'DESI-DR1'}; rows = []; spec = []
for fn in sorted(glob.glob(D + '/*.npz')):
    z = np.load(fn); f = z['flux'][:, k].astype(float); v = z['ivar'][:, k].astype(float); bad = ~np.isfinite(f) | ~np.isfinite(v) | (v <= 0); f[bad] = 0; v[bad] = 0
    for t, a, b in zip(z['tid'], f, v):
        q = S.setdefault(int(t), [])
        if not any(np.array_equal(a, x) and np.array_equal(b, y) for x, y in q): q.append((a, b))
def put(star, src, w, f, v):
    g = (w > 7000) & (w < 7600) & (v > 0); m = np.median(f[g & (w > 7300)]); spec.extend((star, src, '%.2f' % a, '%.4f' % (b/m), '%.4f' % (c**-.5/m)) for a, b, c in zip(w[g], f[g], v[g]))
n0 = 0; num = np.zeros(len(w)); den = np.zeros(len(w)); side = ((w >= 7340) & (w <= 7385)) | ((w >= 7510) & (w <= 7585)); X = np.array([np.ones_like(w), (w - 7470)/100])
for t, q in S.items():
    v = sum(b for _, b in q); f = sum(a*b for a, b in q)/np.where(v > 0, v, 1)
    if t in nine: put(nine[t], 'DESI', w, f, v); continue
    x = excess(w, f, v)
    if x:                                                                                    # mean control spectrum: each star divided by its own straight level, errors under 20 per cent
        c = side & (v > 0); L = np.linalg.solve((X[:, c]*v[c])@X[:, c].T, (X[:, c]*v[c])@f[c])@X; i = v*L*L; g = (i > 25) & (abs(f/L - 1) < 1); num[g] += i[g]*(f[g]/L[g] - 1); den[g] += i[g]
        rows.append(('DESI', name[t], typ[t], '%.2f' % (100*x[0]), '%.2f' % (100*x[1])))
    else: n0 += 1
print('DESI controls', len(rows), 'left out for missing data', n0)
full = {n[3:7]: n for n in nine.values()}
for p in sorted(glob.glob(SD + '/sdss_[01]*.npz')): z = np.load(p); b = os.path.basename(p); y = {'SDSS_sdss': 'SDSS', 'SDSS_segue2': 'SDSS (SEGUE-2)', 'BOSS_boss': 'BOSS'}[b[10:-4]]; put(full[b[5:9]], y, z['w'], z['f'], z['v'])
for p in sorted(glob.glob(SV + '/*/*/*/*.fits')):
    with fits.open(p) as h: q = h[1].data; put(full['0413'], 'SDSS-V MJD ' + p.split('/')[-2], 10**np.asarray(q['LOGLAM'], float), np.asarray(q['FLUX'], float), np.asarray(q['IVAR'], float))
o = pd.read_csv(OLD); o = o[o['sn'] > 5]
for r in o.itertuples(): rows.append(('SDSS' if r.legacy else 'BOSS', r.name, str(r.cls).split('|')[0], '%.2f' % (100*r.x), '%.2f' % (100*r.e)))
pd.DataFrame(rows, columns='survey star type excess_pct error_pct'.split()).to_csv(H + 'controls.csv', index=False); pd.DataFrame(spec, columns='star source wave_vac flux error'.split()).to_csv(H + 'spectra.csv', index=False)
j = (w > 7300) & (w < 7600); j = np.where(j)[0]; j = j[:len(j)//5*5].reshape(-1, 5); pd.DataFrame(dict(wave_vac=w[j].mean(1).round(2), excess_pct=(100*num[j].sum(1)/den[j].sum(1)).round(3))).to_csv(H + 'control_mean.csv', index=False)
z = np.load(TWO); spec.clear(); w = z['wave'].astype(float)
for t, n in ((39632940354765692, 'WDJ102242.40+330550.42'), (39627616453403359, 'WDJ020346.75-070136.89')):
    q = [(str(p), np.where(v > 0, f, 0).astype(float), np.where(v > 0, v, 0).astype(float)) for i, p, f, v in zip(z['tid'], z['prog'], z['flux'], z['ivar']) if i == t]; v = sum(b for _, _, b in q); put(n, 'DESI', w, sum(a*b for _, a, b in q)/np.where(v > 0, v, 1), v)
    if n[3:7] == '0203': [put(n, 'DESI ' + p.split()[1], w, a, b) for p, a, b in q]
pd.DataFrame(spec, columns='star source wave_vac flux error'.split()).to_csv(H + 'spectra_two_more.csv', index=False)
