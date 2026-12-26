"""How the tables here were made from the downloaded archive files. Those files and the helper modules (idx, fit1, ealib) are not attached.
usage: python build_data.py <working folder>"""
import sys, os, json, numpy as np, pandas as pd
W = os.path.abspath(sys.argv[1]); O = os.path.dirname(os.path.abspath(__file__)); os.chdir(W + '/blind1'); sys.path.insert(0, 'code')
from idx import rest, spec, line, bands, LINES
import fit1
from ecl import flux
# --- the star's two LAMOST spectra, observed wavelengths, and the shift that brings each to rest
ref = spec('98904182')[:2]; S = {}
for y, o in ((2012, '98904182'), (2019, '711211048')):
    w, f, iv, m, h = spec(o); v = rest(o, ref, 68.)[4]; S[y] = (w, f, iv, v + 68.); print(y, o, 'shift km/s %.2f' % (v + 68.))
r = []
for y, (w, f, iv, v) in S.items():
    k = (w > 3850) & (w < 8950); r.append(pd.DataFrame(dict(year=y, shift_kms=round(v, 2), wavelength=w[k].round(3), flux=f[k].round(1), ivar=iv[k].round(7))))
pd.concat(r).to_csv(O + '/spectra.csv', index=False)
# --- line and band strengths of all stars
d = pd.read_csv('out/idx.csv'); d['obsid'] = d.obsid.astype(str).str.replace(r'\.0$', '', regex=True); j = pd.read_csv('out/idx2.csv'); j['obsid'] = j.obsid.astype(str); j = j[~j.obsid.isin(d.obsid)]
L = pd.concat([pd.read_csv('data/got_li.csv'), pd.read_csv('data/got_li2.csv')]).dropna(subset=['obsid']); L['obsid'] = L.obsid.astype(int).astype(str); L = L.drop_duplicates('obsid').set_index('obsid')
G = pd.read_csv('data/list_giants.csv'); G['obsid'] = G.ObsID.astype(str); G = G.set_index('obsid')
a = pd.concat([d.drop(columns=['Teff']), j]); a['type'] = a.type.replace({'C-Rred': 'C-R', 'target': 'this star'})
a['name'] = [L.name.get(o, G.Target.get(o, 'J055619.63+161325.8')) for o in a.obsid]; a['snr_g'] = [L.snrg.get(o, G.snrg.get(o, np.nan)) for o in a.obsid]
a.loc[a.obsid == '98904182', 'snr_g'] = 43.4; a.loc[a.obsid == '711211048', 'snr_g'] = 52.2
for c in ('Teff', 'logg', '[Fe/H]'): a[c] = [G[c].get(o, np.nan) for o in a.obsid]
a = a[a.snr_g > 20].copy()      # 8 noisy spectra left out, all of type C-J
def c13(o): w, f = rest(o, ref, 68.)[:2]; m = lambda x, y: np.median(f[(w > x) & (w < y)]); q = m(4760, 4775); return (1 - m(4743.5, 4747) / q) / (1 - m(4734.5, 4738) / q)
a['C13_ratio'] = [c13(o) if x > .25 else np.nan for o, x in zip(a.obsid, a.C2_4737)]      # depth of the band head with one carbon-13 atom, relative to the normal head
K = ['Ba4554', 'Ba4934', 'Ba6142', 'Ba6497', 'Sr4077', 'C2_4737', 'C2_5165', 'C2_5635', 'CN7900', 'C13_ratio']
a = a[['name', 'obsid', 'type', 'snr_g', 'Teff', 'logg', '[Fe/H]'] + K]; a[K] = a[K].round(3); a.to_csv(O + '/indices.csv', index=False); print(a.type.value_counts())
# --- median spectra near the three barium lines, for the figure
q = a[(a.type == 'C-R') & (a.C2_4737 > .4) & (a.snr_g > 50)]; sets = {'normal giants': a[a.type == 'giant'].obsid, 'strong-C2 C-R': q.obsid, 'C-H and Ba stars': a[a.type.isin(['C-H', 'Ba']) & a.C2_4737.between(.25, .6)].obsid}
r = []
for l0, lo, hi in ((4555.31, 4535, 4576), (4935.45, 4915, 4956), (6143.41, 6123, 6164)):
    g = np.arange(lo, hi, .5)
    def cut(o): w, f, iv, h, v = rest(o, ref, 68.); y = np.interp(g, w, f); return y / np.percentile(y, 90)
    for n, os_ in sets.items():
        A = np.array([cut(o) for o in os_]); r.append(pd.DataFrame(dict(line=l0, curve=n, n=len(A), wavelength=g, flux=np.median(A, 0).round(4), low=np.percentile(A, 5, 0).round(4), high=np.percentile(A, 95, 0).round(4))))
    for y, o in ((2012, '98904182'), (2019, '711211048')): r.append(pd.DataFrame(dict(line=l0, curve=f'this star {y}', n=1, wavelength=g, flux=cut(o).round(4), low=np.nan, high=np.nan)))
pd.concat(r).to_csv(O + '/line_stacks.csv', index=False)
# --- brightness: Gaia, ZTF g, TESS, ASAS-SN, and the eclipse model
D = fit1.data(); x = np.load('out/fit2_best.npy'); M = fit1.mods(x, D); q = dict(zip(fit1.N, x)); P, T0 = q['P'], q['T0']; r = []
for (n, b, t, y, s), m in zip(D, M):
    c = np.median(y / m) if n[0] != 'T' else 1; fm = flux(t, P, T0, q['ec'], q['es'], q['cosi'], q['rs'] / (1 + q['k']), q['rs'] * q['k'] / (1 + q['k']), q['l' + b], fit1.LD1[b], fit1.LD2[b], q['l3T'] if b == 'T' else 0)
    y = y / m * fm if n[0] == 'T' else y      # TESS: slow trend from the fit taken out
    r.append(pd.DataFrame(dict(source=dict(T='TESS ' + n[1:], Z='ZTF g', G='Gaia ' + dict(G='G', B='BP', R='RP').get(b, ''))[n[0]], mjd=np.round(t, 4), rel_flux=np.round(y, 5))))
n = pd.read_csv(W + '/asassn_nights.csv'); r.append(pd.DataFrame(dict(source='ASAS-SN ' + n.band, mjd=(n.bjd - 2400000.5).round(4), rel_flux=(10 ** (-.4 * n.y)).round(5))))
pd.concat(r).to_csv(O + '/brightness.csv', index=False)
t = np.r_[np.arange(T0 - 7, T0 + 7, .05), np.arange(59208.6 - 390.05 - 7, 59208.6 - 390.05 + 7, .05)]; r1 = q['rs'] / (1 + q['k'])
pd.DataFrame(dict(mjd=t.round(3), **{b: flux(t, P, T0, q['ec'], q['es'], q['cosi'], r1, q['rs'] - r1, q['l' + k], fit1.LD1[k], fit1.LD2[k]).round(5) for b, k in (('G', 'G'), ('g', 'g'), ('TESS', 'T'))})).to_csv(O + '/model.csv', index=False)
# --- Gaia position measurements, one row per visit
from ealib import read_ea
d = read_ea('data/dl_EPOCH_ASTROMETRY.raw'); ok = (d['ccd'] > 0) & (d['e'] > 0) & (d['e'] < 20) & ~d['blended']; r = []
for tr in np.unique(d['tr'][ok]):
    k = ok & (d['tr'] == tr); w = 1 / (d['e'][k] ** 2 + .05 ** 2); y = d['w'][k]; m0 = np.median(y); g = abs(y - m0) < max(1., 5 * 1.48 * np.median(abs(y - m0))); w, y = w[g], y[g]; m = (w * y).sum() / w.sum()
    r.append((d['t'][k][g].mean() * 365.25 + 57936.375, np.degrees(d['th'][k][g].mean()), d['pf'][k][0], m, max(w.sum() ** -.5, np.sqrt((w * (y - m) ** 2).sum() / w.sum() / max(len(y) - 1, 1)))))
pd.DataFrame(r, columns=['mjd', 'scan_angle_deg', 'parallax_factor', 'position_mas', 'error_mas']).round(5).to_csv(O + '/positions.csv', index=False)
