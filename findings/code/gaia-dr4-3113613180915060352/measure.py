"""Prints the numbers of the page from the tables in this folder and writes results.json. All changes are in magnitudes against the star's mean Pan-STARRS level of 2010 to 2014; positive = fainter."""
import json, os
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)) + '/'; STAR = 3113613180915060352; OUT = {}
rob = lambda v: 1.4826*np.nanmedian(abs(v - np.nanmedian(v)))
F = pd.read_csv(H + 'field_stars.csv'); S = F[F.star == 1].iloc[0]; F['gr'] = F.ps_g - F.ps_r - (S.ps_g - S.ps_r); F['ri'] = F.ps_r - F.ps_i - (S.ps_r - S.ps_i)
print('Pan-STARRS level: g %.3f r %.3f i %.3f; scatter of single images %.3f %.3f %.3f' % tuple(S[['ps_g', 'ps_r', 'ps_i', 'ps_g_scatter', 'ps_r_scatter', 'ps_i_scatter']]))

def tie(y, ps, star, X, k):
    """y - ps of the star minus what a linear colour fit to the comparison stars k gives; scatter of one comparison star"""
    d = (y - ps).values.astype(float); X = X.astype(float); k = k & np.isfinite(d) & np.isfinite(X).all(1) & ~star
    for _ in range(8):
        c = np.linalg.lstsq(X[k], d[k], rcond=None)[0]; r = d - X @ c; s = rob(r[k]); k2 = k & (abs(r) < 3.5*s)
        if (k2 == k).all(): break
        k = k2
    return float(r[star][0]), float(s), int(k.sum())

print('\n1. Older surveys, measured against Pan-STARRS with stars of like colour in the same exposure')
EP = [('sdss1998', 'SDSS 1998-11-23', 'griz'), ('igaps2007', 'IGAPS 2007-11-23', 'ri'), ('vphas_a', 'VPHAS+ January 2012', ['g', 'r2', 'r', 'i']), ('vphas_b', 'VPHAS+ 2013-02-14', 'ri'), ('igaps2016', 'IGAPS 2016-01-06', ['r', 'r2', 'g'])]
near = (abs(F.ps_r - S.ps_r) < .7).values; st = (F.star == 1).values; X = np.c_[np.ones(len(F)), F.gr, F.ri]; OUT['surveys'] = {}
for key, lab, bands in EP:
    for b in bands:
        d, s, n = tie(F[f'{key}_{b}'], F['ps_' + b[0]], st, X, near); OUT['surveys'][f'{lab} {b}'] = [round(d, 3), round(s, 3), n]; print(f'  {lab:20s} {b:2s} {d:+.3f}  (scatter of one star {s:.3f}, {n} stars)')
q = pd.read_csv(H + 'plates.csv'); s1 = (q.star == 1).values; x1 = q.ps_g - q.ps_r; x1 = x1 - float(x1[s1].iloc[0]); m1 = q.ps_r - float(q.ps_r[s1].iloc[0])
for c, lab in (('r1955', 'Palomar plate 1955'), ('r1991', 'red plate 1991')): d, s, n = tie(q[c], q.ps_r, s1, np.c_[np.ones(len(q)), x1, m1], np.ones(len(q), bool)); OUT['surveys'][lab] = [round(d, 3), round(s, 3), n]; print(f'  {lab:20s} r  {d:+.3f}  (scatter of one star {s:.3f}, {n} stars)')
print('  H-alpha: (r - Ha) of the star minus neighbours of the same r - i')
for key, r, i, h in (('IGAPS 2007', 'igaps2007_r', 'igaps2007_i', 'igaps2007_ha'), ('VPHAS+ 2012', 'vphas_a_r', 'vphas_a_i', 'vphas_a_ha'), ('VPHAS+ 2013', 'vphas_b_r', 'vphas_b_i', 'vphas_b_ha')):
    q = F[r] - F[h]; c = F[r] - F[i]; k = (abs(c - float(c[st].iloc[0])) < .06) & near & ~st & q.notna(); e = float(q[st].iloc[0] - q[k].median()); OUT.setdefault('halpha', {})[key] = [round(e, 3), round(float(rob(q[k])), 3), int(k.sum())]; print(f'    {key}: {e:+.3f} (scatter {rob(q[k]):.3f}, {k.sum()} stars)')

print('\n2. Gaia: brightness in each half year against the value expected at the Pan-STARRS level')
g = pd.read_csv(H + 'gaia_halfyears.csv').merge(F.drop(columns=['ra', 'dec']), on='source_id'); OUT['gaia'] = {}; own = {}
for h, q in g.groupby('half'):
    q = q.reset_index(drop=True); s = (q.star == 1).values
    if not s.any(): continue
    A = np.c_[np.ones(len(q)), q.gr, q.ri, q.ps_r - S.ps_r]; k = ((abs(q.gr) < .15) & (abs(q.ri) < .12)).values; o = [tie(q[b], q[p], s, A, k) for b, p in (('G', 'ps_r'), ('BP', 'ps_g'), ('RP', 'ps_i'))]
    OUT['gaia'][round(float(q.year[s].iloc[0]), 2)] = [round(v, 3) for a in o for v in a[:2]]; print('  %.2f  visits %2d  G %+.3f (%.3f, %d stars)  BP %+.3f (%.3f)  RP %+.3f (%.3f)' % (q.year[s].iloc[0], q.n[s].iloc[0], *o[0], *o[1][:2], *o[2][:2]))
p = g.pivot(index='source_id', columns='half', values='G'); d = (p[[2019.0, 2019.5]].mean(axis=1) - p[[2014.5, 2015.0]].mean(axis=1)).dropna(); e = d.drop(STAR) - d.drop(STAR).median(); OUT['gaia_2019_minus_2014'] = dict(star=round(float(d[STAR]), 3), others=len(e), scatter=round(float(rob(e)), 4), over_0p3=int((abs(e) > .3).sum()), names=[int(x) for x in e.index[abs(e) > .3]])
print('  2019 minus 2014-15:', OUT['gaia_2019_minus_2014'])

print('\n3. ZTF comparison stars (magnitudes on the Pan-STARRS scale)')
C = pd.read_csv(H + 'ztf_comparison_seasons.csv'); C = C[C.n >= 5]; zero = {}
for b in 'gri':
    q = C[C.band == b]; m = q.groupby('source_id').apply(lambda x: (x.mag_ps_scale - x.panstarrs).median(), include_groups=False); zero[b] = float(m.median()); t = q.pivot(index='source_id', columns='season', values='mag_ps_scale'); t = t.sub(t.median(axis=1), axis=0); t = t - t.median(); r = (t.max(axis=1) - t.min(axis=1))
    if b == 'i': OUT['ztf_others_i'] = dict(stars=len(t), zero=round(zero[b], 4), zero_scatter=round(float(rob(m)), 3)); print('  i:', OUT['ztf_others_i']); continue
    c = (t[2024] - t[2018]).dropna(); OUT[f'ztf_others_{b}'] = dict(stars=len(t), zero=round(zero[b], 4), zero_scatter=round(float(rob(m)), 3), change_2018_to_2024_scatter=round(float(rob(c)), 3), largest_change=round(float(abs(c).max()), 3), largest_range=round(float(r.max()), 3), over_0p3=int((r > .3).sum())); print(f'  {b}:', OUT[f'ztf_others_{b}'])

print('\n4. The star in ZTF: data release (to October 2025) and alerts (to 28 December 2026)')
f = lambda m: 10**(-.4*(np.asarray(m, float) - 18)); mag = lambda x: 18 - 2.5*np.log10(x); PS = dict(g=S.ps_g, r=S.ps_r, i=S.ps_i)
z = pd.read_csv(H + 'ztf_release.csv'); z['F'] = f(z.mag); col = z.groupby('band').clrcoeff.median(); a = pd.read_csv(H + 'ztf_alerts.csv'); sep = np.hypot((a.ra - S.ra)*np.cos(np.radians(S.dec)), a.dec - S.dec)*3600; a['F'] = f(a.magpsf_corr)
print('  alerts: %d g, %d r, %s; median distance from the star %.2f arcsec, 95%% within %.2f' % ((a.band == 'g').sum(), (a.band == 'r').sum(), 'all fainter than the reference image' if (a.isdiffpos == -1).all() else 'signs mixed', sep.median(), sep.quantile(.95)))
use = []
for (b, ref), x in a.groupby(['band', a.reference.round(2)]):
    y = z[z.band == b].sort_values('mjd'); j = pd.merge_asof(x.sort_values('mjd'), y[['mjd', 'F']].rename(columns={'F': 'R', 'mjd': 'm2'}), left_on='mjd', right_on='m2', direction='nearest', tolerance=3e-4).dropna(subset=['R'])
    if len(j) < 5: print(f'  {b} reference {ref}: {len(x)} alerts, {len(j)} shared exposures, left out'); continue
    if b == 'g': j = j[j.mjd < 59400]          # later g images are close to the detection limit: only the brighter half is in the release
    dF = j.R - j.F; c = dF.median(); x = x.assign(F=x.F + c); use.append(x); OUT.setdefault('alert_constant', {})[b] = [float(ref), round(float(c), 5)]; r = j.R/(j.F + c); print(f'  {b} reference {ref}: {len(x)} alerts; {len(j)} exposures shared with the release: constant added {c:+.4f} (+-{1.2533*rob(dF)/len(j)**.5:.4f}; the star at r 18.6 has 0.575), scatter {1.0857*rob(r):.3f} mag')
OUT['colour_term'] = {b: round(float(col[b]), 4) for b in 'gri'}; a = pd.concat(use); year = lambda m: 2000 + (m - 51544.5)/365.25
def level(q, bands='gr'):
    m = {}; e = {}
    for b in bands:
        v = q[q.band == b].F
        if len(v) < 4: return None
        m[b] = float(mag(v.median())); e[b] = float(1.0857*1.2533*rob(v)/len(v)**.5/v.median())
    c = 1.3
    for _ in range(50): c = (m['g'] + col['g']*c - zero['g']) - (m['r'] + col['r']*c - zero['r'])
    ps = {'g': m['g'] + col['g']*c - zero['g'], 'r': m['r'] + col['r']*c - zero['r']}
    if 'i' in m:
        x = .7
        for _ in range(50): x = ps['r'] - (m['i'] + col['i']*x - zero['i'])
        ps['i'] = ps['r'] - x
    own = {b: PS[b] + zero[b] - col[b]*(PS['g'] - PS['r']) for b in 'gr'}          # the old level in ZTF's own filters
    o = {b: float(ps[b] - PS[b]) for b in bands}; return dict(n=[int((q.band == b).sum()) for b in bands], change={b: round(o[b], 3) for b in bands}, err={b: round(e[b], 3) for b in bands}, ratio=round(o['g']/o['r'], 3), ratio_ztf_filters=round(float((m['g'] - own['g'])/(m['r'] - own['r'])), 3))
W = [(y + h, y + h + .5) for y in range(2018, 2027) for h in (0, .5)]; OUT['ztf'] = {}
for nm, q in (('release', z), ('alerts', a)):
    for lo, hi in W:
        x = q[(year(q.mjd) >= lo) & (year(q.mjd) < hi)]; v = level(x) if len(x) else None
        if v: OUT['ztf'][f'{nm} {lo}'] = v; print(f"  {nm:8s} {lo:.1f} to {hi:.1f}: n {v['n']}  g {v['change']['g']:+.3f} ({v['err']['g']:.3f})  r {v['change']['r']:+.3f} ({v['err']['r']:.3f})  g/r {v['ratio']:.3f}")
def window(nm, q, t0, t1):
    x = q[(q.mjd >= t0) & (q.mjd < t1)]; v = level(x); OUT[nm] = v; print(f'  {nm}: {v}')
from datetime import date
M = lambda *d: date(*d).toordinal() - 678576
print('  chosen windows'); window('deepest: September to December 2022, alerts', a, M(2022, 9, 1), M(2023, 1, 1)); window('same, release', z, M(2022, 9, 1), M(2023, 1, 1)); window('January to April 2024, alerts', a, M(2024, 1, 1), M(2024, 5, 1)); window('January to April 2024, release', z, M(2024, 1, 1), M(2024, 5, 1))
window('September 2023 to April 2024, alerts', a, M(2023, 9, 1), M(2024, 5, 1)); window('September 2024 to April 2025, alerts', a, M(2024, 9, 1), M(2025, 5, 1)); window('September to October 2025, release', z, M(2025, 9, 1), M(2025, 11, 1)); window('August to October 2025, alerts', a, M(2025, 8, 1), M(2025, 11, 1)); window('November to December 2026, alerts', a, M(2026, 11, 1), M(2027, 1, 1))
r = a[(a.band == 'r')]; mo = r.assign(m=pd.to_datetime(r.mjd + 2400000.5, unit='D', origin='julian').dt.strftime('%Y-%m')).groupby('m').F.agg(['size', 'median']); mo['mag'] = mag(mo['median']); print('  r alerts, months fainter than 19.05:', mo[mo['mag'] > 19.05].mag.round(2).to_dict(), '; last alert MJD %.2f' % a.mjd.max())

print('\n5. Colour of the dimming')
i21 = z[(z.mjd > M(2020, 7, 1)) & (z.mjd < M(2021, 7, 1)) & (z.band.isin(list('gri')))]; t0, t1 = i21[i21.band == 'i'].mjd.agg(['min', 'max']); print('  i images from %.0f to %.0f' % (t0, t1)); v = level(i21[(i21.mjd >= t0 - 1) & (i21.mjd <= t1 + 1)], 'gri'); OUT['gri'] = v; q = v['change']['r']/v['change']['i']; e = q*np.hypot(np.hypot(v['err']['r'], .011)/v['change']['r'], np.hypot(v['err']['i'], .012)/v['change']['i']); OUT['r_over_i'] = [round(q, 3), round(e, 3)]; print('  g, r, i in the weeks with i images:', v, 'r/i %.2f +- %.2f' % (q, e))
for nm in ('release', 'alerts'):
    q = pd.DataFrame([dict(x=v['change']['r'], y=v['change']['g'], ex=np.hypot(v['err']['r'], .015), ey=np.hypot(v['err']['g'], .025)) for k, v in OUT['ztf'].items() if k.startswith(nm) and (nm == 'alerts' or float(k.split()[1]) < 2021.5)]); R = q.y/q.x; e = R*np.hypot(q.ex/q.x, q.ey/q.y); w = 1/e**2; m = (R*w).sum()/w.sum()
    OUT[f'ratio_{nm}'] = dict(ratio=round(float(m), 3), error=round(float(w.sum()**-.5), 3), chi2=round(float((((R - m)/e)**2).sum()), 1), values=len(q), depth=[round(float(q.x.min()), 2), round(float(q.x.max()), 2)], ratio_ztf_filters=round(float(np.median([v['ratio_ztf_filters'] for k, v in OUT['ztf'].items() if k.startswith(nm)])), 2)); print(f'  g/r {nm}:', OUT[f'ratio_{nm}'])
def shared(k):          # the same means, but with the zero-point error (0.015 in r, 0.025 in g) common to all half years, so that it does not average out
    c = np.array([(v['change']['r'], v['change']['g'], v['err']['r'], v['err']['g']) for n, v in OUT['ztf'].items() if k(n, v)]).T; x, y, ex, ey = c; R = y/x; s2 = (R*ex/x)**2 + (ey/x)**2; w = 1/(s2 + (R*.015/x)**2 + (.025/x)**2); w = w/w.sum()
    return (w*R).sum(), (w**2*s2).sum(), np.array([(w*R/x).sum()*.015, (w/x).sum()*.025]), len(x)
B = {'alerts': lambda n, v: n.startswith('alerts'), 'release': lambda n, v: n.startswith('release') and float(n.split()[1]) < 2021.5, 'alerts beyond 1.4 mag': lambda n, v: n.startswith('alerts') and v['change']['r'] > 1.4, 'alerts below 1.4 mag': lambda n, v: n.startswith('alerts') and v['change']['r'] < 1.4}; B = {k: shared(f) for k, f in B.items()}
OUT['ratio_shared_zero_point'] = {k: dict(ratio=round(float(m), 3), error=round(float((s + (q**2).sum())**.5), 3), values=n) for k, (m, s, q, n) in B.items()}; hi, lo = B['alerts below 1.4 mag'], B['alerts beyond 1.4 mag']; d = hi[0] - lo[0]; OUT['ratio_shared_zero_point']['below minus beyond'] = [round(float(d), 3), round(float((hi[1] + lo[1] + ((hi[2] - lo[2])**2).sum())**.5), 3)]
print('  g/r with a shared zero-point error (errors quoted on the page):', OUT['ratio_shared_zero_point'])
M_ = pd.read_csv(H + 'colour_models.csv'); print('  models:'); M_['Rv'] = M_.case.str.extract(r'(R_V [\d.]+)')[0].fillna('')
for (c, r), q in M_.groupby(['cause', 'Rv']): OUT.setdefault('models', {})[f'{c} {r}'.strip()] = [round(float(x), 2) for x in (q.g_over_r.min(), q.g_over_r.max(), q.r_over_i.min(), q.r_over_i.max())]; print('    %-32s g/r %.2f to %.2f, r/i %.2f to %.2f' % (f'{c} {r}', *OUT['models'][f'{c} {r}'.strip()]))

print('\n6. The object')
V = pd.read_csv(H + 'catalogue_values.csv').set_index('name').value; W4 = pd.read_csv(H + 'allwise_field.csv'); red = W4[(W4.W2mag - W4.W3mag > 3) & (W4.W4mag < 7.2) & (W4.arcmin > .05)]
OUT['object'] = dict(proper_motion_sigma=round(float(np.hypot(V.pmra/V.pmra_error, V.pmdec/V.pmdec_error)), 1), parallax_sigma=round(float(V.parallax/V.parallax_error), 1), times_brighter_12_micron=round(float(10**(.4*(V.K_UKIDSS - .1 - V.W3)))), times_brighter_22_micron=round(float(10**(.4*(V.K_UKIDSS - .1 - V.W4)))), as_red_and_bright_within_15_arcmin=len(red), chance_within_1_arcsec=float('%.1e' % (len(red)*(1/900)**2)))
print('  ', OUT['object'])
json.dump(OUT, open(H + 'results.json', 'w'), indent=1); print('\nresults.json written')
