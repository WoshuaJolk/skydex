"""make_tables.py RAW OUT : turns the raw downloads into the four small tables used by check_numbers.py and make_figure.py.
Needs the raw data (not attached); kept here to show exactly what was selected. File names under RAW are those of our own downloads."""
import sys, json, glob, numpy as np, pandas as pd
RAW, OUT = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/'; S = 5616795162696331520
R = []; add = lambda mjd, tel, band, mag, err, n, note='': R.append((round(float(mjd), 4), tel, band, round(float(mag), 3), None if err is None else round(float(err), 3), n, note))
# sky survey plates: two separate measurements each, calibrated on field stars
for mjd, b, m, e, n in ((34397, 'r', 18.48, .24, 'first'), (34397, 'r', 18.65, .20, 'second'), (44289, 'i', 19.33, .21, 'first'), (44289, 'i', 19.37, .21, 'second'), (44315, 'g', 20.45, .32, 'first'), (44315, 'g', 20.47, .20, 'second'), (49752, 'r', 17.37, .15, 'second')): add(mjd, 'plate', b, m, e, 1, n + ' measurement')
add(45753, 'plate', 'R', 17.07, .2, 1, 'SuperCOSMOS'); add(49752, 'plate', 'R', 17.15, None, 1, 'Guide Star Catalog 2')
t = pd.read_csv(RAW + 'blind1/data/2mass.csv').query("designation=='07251365-2426285'").iloc[0]
for b in 'jhk': add(t.jdate - 2400000.5, '2MASS', b.upper(), t[b + '_m'], t[b + '_cmsig'], 1)
p = pd.read_csv(RAW + 'data/ps1_I07230.csv'); p = p[(p.psfQf > .95) & (p.psfFlux > 0)]; p['f'] = p.filterID.map({1: 'g', 2: 'r', 3: 'i', 4: 'z', 5: 'y'}); p['m'] = 8.9 - 2.5 * np.log10(p.psfFlux)
for (d, f), q in p.groupby([p.obsTime.round(), 'f']): add(q.obsTime.mean(), 'Pan-STARRS', f, q.m.median(), max(.01, q.m.std() / len(q)**.5 if len(q) > 1 else .01), len(q), 'good-pixel flag 0 in the catalogue' if (q.psfQfPerfect < .9).all() else '')
g = pd.read_parquet(RAW + f'data/lc/{S}.parquet').dropna(subset=['g_mag'])
for q in g.sort_values('g_obs_time').itertuples():
    for b, m, f, e in (('G', q.g_mag, q.g_flux, q.g_flux_error), ('BP', q.bp_mag, q.bp_flux, q.bp_flux_error), ('RP', q.rp_mag, q.rp_flux, q.rp_flux_error)):
        if np.isfinite(m): add(q.g_obs_time + 55197, 'Gaia', b, m, 1.086 * e / f, 1)
z = json.load(open(RAW + f'data/ztf/{S}.json')); z = pd.DataFrame([(o['meta']['filter'][1], x['mjd'], x['mag'], x['magerr']) for o in z.values() for x in o['lc']], columns=['f', 'mjd', 'm', 'e'])
for (f, n), q in z.groupby(['f', z.mjd.astype(int)]): add(q.mjd.mean(), 'ZTF', f, q.m.median(), q.e.median() / len(q)**.5, len(q))
c = pd.read_csv(RAW + 'blind1/data/ztf_own.csv'); c = c[(c.f == 'r') & (c.mjd > 60960) & (c.err < 11)]
for q in c.itertuples(): add(q.mjd, 'ZTF images', 'r', 23.9 - 2.5 * np.log10(q.flux), 1.086 * q.err / q.flux, 1, 'our photometry of the public images, Pan-STARRS scale')
sys.path.insert(0, RAW + 'blind1/scripts')
def tbl(f):
    L = [l.rstrip('\n') for l in open(f) if l[0] != '\\']; H = [l for l in L if l[0] == '|']; b = [i for i, x in enumerate(H[0]) if x == '|']; n = [H[0][i + 1:j].strip() for i, j in zip(b, b[1:])]; return pd.DataFrame([dict(zip(n, [l[i + 1:j + 1].strip() for i, j in zip(b, b[1:])])) for l in L if l[0] != '|'])
w = pd.concat([pd.read_csv(RAW + 'blind1/data/' + f, dtype=str) for f in ('allsky1b.csv', 'post1b.csv')] + [tbl(RAW + 'blind1/data/neowise.tbl')])
for k in ('mjd', 'w1mpro', 'w2mpro', 'qi_fact', 'w1rchi2'): w[k] = pd.to_numeric(w[k], errors='coerce')
w = w[(w.qi_fact > 0) & (w.w1rchi2 < 30) & w.w1mpro.notna() & w.w2mpro.notna() & w.moon_masked.str[:2].isin(['00', '0'])]
for k, q in w.groupby(((w.mjd - 55299) / 182.6).round()):
    for b, m in (('W1', q.w1mpro), ('W2', q.w2mpro)): add(q.mjd.median(), 'WISE', b, m.median(), 1.4826 * (m - m.median()).abs().median() / len(m)**.5, len(m))
D = pd.DataFrame(R, columns=['mjd', 'telescope', 'band', 'mag', 'mag_err', 'n_exposures', 'note']); D.insert(1, 'date', pd.to_datetime(D.mjd, unit='D', origin='1858-11-17').dt.strftime('%Y-%m-%d')); D.to_csv(OUT + 'brightness.csv', index=False)
a = pd.read_csv(RAW + f'data/asn/{S}.csv', comment='#'); a['mjd'] = (a.bjd - 2400000.5).round(4); a = a[(a.quality == 0) & (a.flux_err > 0) & (a.flux_err < .6)].sort_values('mjd'); a[['mjd', 'band', 'camera', 'flux', 'flux_err']].round(3).to_csv(OUT + 'asassn.csv', index=False)
s = pd.read_csv(RAW + 'blind1/sx/data/phot/T.csv'); s = s[s.flux.notna() & (s.lost < .3) & (s.err > 0)]; m = pd.read_csv(RAW + 'tmp/my_sx.csv'); s['k'] = s.mjd.round(5); m['k'] = m.mjd.round(5); m['l'] = m.lam.round(3); s['l'] = s.lam.round(3)
s = s.merge(m[['src', 'k', 'l', 'f']], on=['src', 'k', 'l'], how='left'); s = s[s.src.isin([0, 4, 8])].sort_values(['src', 'mjd']); s['star'] = s.src.map({0: 'target', 4: 'comparison_1', 8: 'comparison_2'}); s['wavelength_um'] = s.lam.round(3); s['flux_mjy'] = (s.flux / 1e3).round(3); s['err_mjy'] = (s.err / 1e3).round(3); s['aperture_mjy'] = s.f.round(3); s['mjd'] = s.mjd.round(4)
s[['star', 'mjd', 'wavelength_um', 'flux_mjy', 'err_mjy', 'aperture_mjy']].to_csv(OUT + 'spherex.csv', index=False)
j = json.load(open(RAW + 'data/alerce_lc.json'))['detections']; pd.DataFrame([(round(x['mjd'], 4), {1: 'g', 2: 'r', 3: 'i'}[x['fid']], x['isdiffpos'], round(x['magpsf'], 3), round(x['sigmapsf'], 3)) for x in sorted(j, key=lambda x: x['mjd'])], columns=['mjd', 'band', 'sign', 'difference_mag', 'err']).to_csv(OUT + 'ztf_alerts.csv', index=False)
print({f: len(open(OUT + f).readlines()) - 1 for f in ('brightness.csv', 'asassn.csv', 'spherex.csv', 'ztf_alerts.csv')})
