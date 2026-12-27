"""Every number on the page, from visits.csv and stars.csv in this folder. Usage: uv run --with numpy python measure.py
A visit is one crossing of Gaia's camera. along_scan_mas is where the star was seen, measured along the scan from the published 2017.5 position."""
import csv, os, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(HERE, n))))
S = {r['source_id']: r for r in rd('stars.csv')}; V = collections.defaultdict(list)
for v in rd('visits.csv'): V[v['source_id']].append(v)
T0, T1 = 2018.072, 2018.108          # 27 January to 9 February 2018
CLOSE = {'Sirius', 'Acrux', 'Alnitak'}   # Sirius has too few good visits; some visits to Acrux and Alnitak caught the companion instead
num = lambda r, k: float(r[k]) if r[k] not in ('', None) else np.nan
def arrays(sid):
    L = V[sid]; g = lambda k: np.array([float(v[k]) for v in L]); return g('epoch_tcb'), np.radians(g('scan_angle_deg')), g('parallax_factor'), g('along_scan_mas'), g('ccd_scatter_mas'), g('n_ccd_used_by_esa') > 0
def reduce(s, t, th, pf, y, T=2017.5, src='hip'):
    """take out parallax and proper motion (catalogue values), leaving the position offset at epoch T"""
    return y - num(s, src+'_plx')*pf - (t-T)*(num(s, src+'_pmra')*np.sin(th) + num(s, src+'_pmdec')*np.cos(th))
def fit(z, th, use):
    A = np.c_[np.sin(th), np.cos(th)]; x = np.linalg.lstsq(A[use], z[use], rcond=None)[0]; return x, z - A@x, np.linalg.inv(A[use].T@A[use])
def clean(z, th, use):
    """position from the visits in `use`; visits more than 50 mas off are dropped one by one, worst first"""
    use = use.copy()
    while True:
        x, r, C = fit(z, th, use); k = np.argmax(np.where(use, abs(r), 0))
        if abs(r[k]) < 50 or use.sum() <= 3: return x, r, C, use
        # drop the visit whose removal helps most
        best = min((np.sum(fit(z, th, use & (np.arange(len(z)) != i))[1][use & (np.arange(len(z)) != i)]**2), i) for i in np.where(use)[0]); use[best[1]] = False
def move(s, p, T, T00=1991.25):
    """catalogue position p at T00 carried to T in a straight line through space, degrees"""
    a, d = np.radians(num(s, p+'_ra')), np.radians(num(s, p+'_dec')); m = np.radians(1/3.6e6); u = T-T00; rv = num(s, 'rv_used_in_astrometry'); rv = 0 if np.isnan(rv) else rv
    R, P, Q = np.array([np.cos(d)*np.cos(a), np.cos(d)*np.sin(a), np.sin(d)]), np.array([-np.sin(a), np.cos(a), 0]), np.array([-np.sin(d)*np.cos(a), -np.sin(d)*np.sin(a), np.cos(d)])
    v = R*(1 + rv*num(s, p+'_plx')/4.740470463*m*u) + (P*num(s, p+'_pmra') + Q*num(s, p+'_pmdec'))*m*u; v /= np.linalg.norm(v); return np.degrees(np.arctan2(v[1], v[0])) % 360, np.degrees(np.arcsin(v[2]))
out = {}; allv = []; res = {}
for sid, s in S.items():
    t, th, pf, y, sc, used = arrays(sid); win = (t > T0) & (t < T1); z = reduce(s, t, th, pf, y); n = len(t)
    if s['name'] == 'Sirius': continue
    x, r, C, ref = clean(z, th, ~win)
    for i in range(n):
        if win[i]: d, k = r[i], int(ref.sum())
        else:                                  # a visit outside the fortnight is compared with the star's other visits outside it
            o = ~win; o[i] = False
            if o.sum() < 2 or np.linalg.svd(np.c_[np.sin(th), np.cos(th)][o])[1][-1] < 0.3: continue
            q = clean(z, th, o); d, k = q[1][i], int(q[3].sum())
        allv.append(dict(name=s['name'], transit_id=V[sid][i]['transit_id'], date_tcb=V[sid][i]['date_tcb'], epoch=t[i], in_fortnight=int(win[i]), displacement_mas=round(float(d), 1), reference_visits=k, ccd_scatter_mas=sc[i], centroid_error_mas=float(V[sid][i]['centroid_error_mas']), used_by_esa=int(used[i])))
W = [v for v in allv if v['in_fortnight'] and v['name'] not in CLOSE]; O = [v for v in allv if not v['in_fortnight'] and v['name'] not in CLOSE]
D = [v for v in W if abs(v['displacement_mas']) > 100]; DO = [v for v in O if abs(v['displacement_mas']) > 100]
print(f"fortnight: {len(W)} visits, {len(D)} displaced by more than 100 mas, from {min(v['displacement_mas'] for v in D)} to {max(v['displacement_mas'] for v in D)}; the other {len(W)-len(D)} by at most {max(abs(v['displacement_mas']) for v in W if v not in D)}")
print('  dates of the displaced visits', min(v['date_tcb'] for v in D), 'to', max(v['date_tcb'] for v in D))
U = [v for v in D if v['used_by_esa']]; print(f"  used by ESA: {len(U)}, for {len({v['name'] for v in U})} stars:", dict(collections.Counter(v['name'] for v in U)), '; not used:', dict(collections.Counter(v['name'] for v in D if not v['used_by_esa'])))
print('  CCD scatter, median: displaced', np.median([v['ccd_scatter_mas'] for v in D]), 'lowest', min(v['ccd_scatter_mas'] for v in D), '| fortnight, not displaced:', [(v['name'], v['date_tcb'], v['displacement_mas'], float(v['ccd_scatter_mas'])) for v in W if v not in D and v['ccd_scatter_mas'] > 10])
print('  CCD scatter above 12 mas:', sum(v['ccd_scatter_mas'] > 12 for v in D), 'of', len(D), 'displaced visits,', sum(v['ccd_scatter_mas'] > 12 for v in O), 'of', len(O), 'visits at other times')
print(f"other times: {len(O)} visits, {len(DO)} displaced:", [(v['name'], v['date_tcb'], v['displacement_mas'], v['reference_visits']) for v in DO], 'CCD scatter median', np.median([v['ccd_scatter_mas'] for v in O]))
bad = {v['transit_id'] for v in D} | {v['transit_id'] for v in W if v['ccd_scatter_mas'] > 100}   # plus one Bellatrix visit whose CCDs disagree by 300 mas
nine = sorted({v['name'] for v in U}); print('\nstar | visits kept | mean epoch | new position (deg) +- mas | rms of kept visits | largest change when one visit is left out | published error | published - new at 2017.5 | published - USNO at 2017.5 | new - USNO at mean epoch (USNO error) flag | broken visits kept, Hipparcos motion: miss')
def star(s, sid):
    t, th, pf, y, sc, used = arrays(sid); good = np.array([v['transit_id'] not in bad for v in V[sid]]); x, r, C, keep = clean(reduce(s, t, th, pf, y), th, good); T = float(t[keep].mean())
    xT, rT, C, keep = clean(reduce(s, t, th, pf, y, T), th, good); nk = int(keep.sum()); rms = float(np.sqrt(np.sum(rT[keep]**2)/max(nk-2, 1)))
    loo = [np.hypot(*(fit(reduce(s, t, th, pf, y, T), th, keep & (np.arange(len(t)) != i))[0]-xT)) for i in np.where(keep)[0] if np.linalg.svd(np.c_[np.sin(th), np.cos(th)][keep & (np.arange(len(t)) != i)])[1][-1] > 0.3]
    ra, dec, cd = num(s, 'ra'), num(s, 'dec'), np.cos(np.radians(num(s, 'dec'))); pos = (ra+xT[0]/3.6e6/cd, dec+xT[1]/3.6e6)
    d = np.array([[num(s, 'hip_e_plx')*np.linalg.lstsq(np.c_[np.sin(th), np.cos(th)][keep], pf[keep], rcond=None)[0][j]] for j in (0, 1)])[:, 0]
    vis = max(rms, 3.0); e = np.sqrt(np.diag(C)*vis**2 + d**2)   # at least 3 mas a visit; plus the Hipparcos parallax error
    o = dict(kept=nk, epoch=round(T, 3), ra_deg=round(float(pos[0]), 8), dec_deg=round(float(pos[1]), 8), err_mas=np.round(e, 1).tolist(), rms_mas=round(rms, 1), leave_one_out_mas=round(float(max(loo)), 1) if loo else None, published_error_mas=[round(num(s, 'ra_error')), round(num(s, 'dec_error'))], published_minus_new_mas=np.round(-x).tolist(), published_off_mas=round(float(np.hypot(*x))))
    if s['usno_ra']:
        u = move(s, 'usno', 2017.5); w = move(s, 'usno', T); o['published_minus_usno_mas'] = [round((ra-u[0])*3.6e6*cd), round((dec-u[1])*3.6e6)]; o['new_minus_usno_mas'] = [round(float((pos[0]-w[0])*3.6e6*cd), 1), round(float((pos[1]-w[1])*3.6e6), 1)]; o['usno_error_mas'] = [round(float(np.hypot(num(s, 'usno_e_ra'), num(s, 'usno_e_pmra')*(T-1991.25))), 1), round(float(np.hypot(num(s, 'usno_e_dec'), num(s, 'usno_e_pmdec')*(T-1991.25))), 1)]; o['usno_flag'] = int(s['usno_source'])
        # same fit with the USNO motion and parallax instead of the Hipparcos ones
        x2 = fit(reduce(s, t, th, pf, y, T, 'usno'), th, keep)[0]; o['new_with_usno_motion_minus_new'] = np.round(x2-xT, 1).tolist()
    z = reduce(s, t, th, pf, y); o['broken_kept_miss_mas'] = round(float(np.hypot(*(fit(z, th, used)[0]-x)))); o['visits_used_by_esa'] = int(used.sum()); return o
for sid, s in S.items():
    if s['name'] in nine or s['name'] in ('Sargas', 'Castor', 'Shaula', 'Spica'): out[s['name']] = star(s, sid)
for n in nine+['Sargas', 'Castor', 'Shaula', 'Spica']: print(n, out[n])
print('\nvisits to leave out:', len(bad), 'of', len({v['name'] for v in allv if v['transit_id'] in bad}), 'stars')
print('published position off by, nine stars:', min(out[n]['published_off_mas'] for n in nine), 'to', max(out[n]['published_off_mas'] for n in nine), '; in units of the published error, per axis, at most', round(max(abs(out[n]['published_minus_new_mas'][j])/out[n]['published_error_mas'][j] for n in nine if n != 'Lambda Velorum' for j in (0, 1)), 2))
g = [n for n in nine if out[n]['usno_flag'] != 2]; o4 = [n for n in nine if n not in g]; size = lambda n, k: float(np.hypot(*out[n][k]))
print('USNO source flag 1 or 3 (Flagstaff telescope):', g, 'new - USNO', [round(size(n, 'new_minus_usno_mas'), 1) for n in g], 'mas; published - USNO', [round(size(n, 'published_minus_usno_mas')) for n in g])
print('USNO source flag 2 (URAT telescope):', o4, 'new - USNO', [round(size(n, 'new_minus_usno_mas'), 1) for n in o4], 'mas; published - USNO', [round(size(n, 'published_minus_usno_mas')) for n in o4])
# how far the USNO positions are from Gaia for bright stars whose published position is good (error below 8 mas) and used no displaced visit
for lab, fl in (('flag 1 or 3', '13'), ('flag 2', '2')):
    L = {}
    for s in S.values():
        if s['usno_source'] and s['usno_source'] in fl and s['name'] not in nine and s['name'] not in CLOSE | {'Procyon', 'Dubhe', 'Castor'} and max(num(s, 'ra_error'), num(s, 'dec_error')) < 8:
            u = move(s, 'usno', 2017.5); L[s['name']] = float(np.hypot((num(s, 'ra')-u[0])*np.cos(np.radians(num(s, 'dec'))), num(s, 'dec')-u[1])*3.6e6)
    print(f"  unaffected stars, USNO {lab}: {len(L)} stars, published Gaia - USNO {min(L.values()):.0f} to {max(L.values()):.0f} mas, median {np.median(list(L.values())):.0f}")
# Lambda Velorum: position, parallax and motion all free, with and without the two broken visits
sid, s = next((k, r) for k, r in S.items() if r['name'] == 'Lambda Velorum'); t, th, pf, y, sc, used = arrays(sid); good = np.array([v['transit_id'] not in bad for v in V[sid]])
print('\nLambda Velorum published motion', s['pmra'], s['pmra_error'], s['pmdec'], s['pmdec_error'], 'ruwe', s['ruwe'], 'Hipparcos', s['hip_pmra'], s['hip_pmdec'], 'other ruwe', sorted([float(r['ruwe']) for r in S.values() if r['ruwe']])[-2:])
for lab, k in (('all visits ESA used', used), ('without the broken ones', used & good)):
    A = np.c_[np.sin(th), np.cos(th), pf, (t-2017.5)*np.sin(th), (t-2017.5)*np.cos(th)]; x = np.linalg.lstsq(A[k], y[k], rcond=None)[0]; r = y-A@x; sg = np.sqrt(np.sum(r[k]**2)/(k.sum()-5)); e = sg*np.sqrt(np.diag(np.linalg.inv(A[k].T@A[k]))); print(f"  {lab}: {k.sum()} visits, rms {sg:.1f} mas, position offset {x[0]:.0f} {x[1]:.0f}, motion {x[3]:.1f} +- {e[3]:.1f}, {x[4]:.1f} +- {e[4]:.1f}, parallax {x[2]:.1f} +- {e[2]:.1f}"); res[lab] = dict(n=int(k.sum()), rms=sg, x=x.tolist(), e=e.tolist())
# Betelgeuse against the ALMA position of 2015.854 (Harper et al. 2017, Table 1), moved with their combined motion and parallax
b = out['Betelgeuse']; ra0, de0 = (5+55/60+10.33142/3600)*15, 7+24/60+25.5646/3600; c = np.cos(np.radians(de0))
def sun(T):   # Earth's position (au, equatorial), good to 0.001 au
    n = (T-2000)*365.25; g = np.radians(357.528+0.9856003*n); L = np.radians(280.460+0.9856474*n+1.915*np.sin(g)+0.020*np.sin(2*g)); R = 1.00014-0.01671*np.cos(g); e = np.radians(23.439); return -R*np.array([np.cos(L), np.sin(L)*np.cos(e), np.sin(L)*np.sin(e)])
a, d = np.radians(ra0), np.radians(de0); E = sun(2015.854); par = 4.51*np.array([E[0]*np.sin(a)-E[1]*np.cos(a), E[0]*np.cos(a)*np.sin(d)+E[1]*np.sin(a)*np.sin(d)-E[2]*np.cos(d)])
f = lambda ra, de, T: np.array([(ra-ra0)*3.6e6*c + par[0] - 26.42*(T-2015.854), (de-de0)*3.6e6 + par[1] - 9.60*(T-2015.854)])
s = next(r for r in S.values() if r['name'] == 'Betelgeuse'); m1, m2 = f(b['ra_deg'], b['dec_deg'], b['epoch']), f(num(s, 'ra'), num(s, 'dec'), 2017.5)
print('Betelgeuse minus ALMA track: new', m1.round(1), round(np.hypot(*m1)), 'mas; published', m2.round(), round(np.hypot(*m2)), 'mas')
json.dump(dict(stars=out, lambda_velorum=res, betelgeuse_minus_alma=dict(new=m1.tolist(), published=m2.tolist())), open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
with open(os.path.join(HERE, 'displacements.csv'), 'w', newline='') as fo:
    w = csv.DictWriter(fo, list(allv[0])+['leave_out'], lineterminator='\n'); w.writeheader(); w.writerows([{**v, 'epoch': f"{v['epoch']:.5f}", 'leave_out': int(v['transit_id'] in bad)} for v in sorted(allv, key=lambda v: v['epoch'])])
with open(os.path.join(HERE, 'positions.csv'), 'w', newline='') as fo:
    w = csv.writer(fo, lineterminator='\n'); w.writerow('name,visits_kept,mean_epoch_tcb,ra_deg_at_mean_epoch,dec_deg_at_mean_epoch,err_ra_mas,err_dec_mas,published_position_off_by_mas,new_minus_usno_ra_mas,new_minus_usno_dec_mas'.split(','))
    for n in nine: o = out[n]; w.writerow([n, o['kept'], o['epoch'], f"{o['ra_deg']:.8f}", f"{o['dec_deg']:.8f}", *o['err_mas'], o['published_off_mas'], *o['new_minus_usno_mas']])
