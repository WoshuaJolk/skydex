"""Pieces shared by the two check scripts"""
from orbitfit import *
from scipy.stats import norm
def mean(x): h = x['t']-x['t'].mean(); return dict(t=x['t'].mean(keepdims=1), ra=x['ra'].mean(keepdims=1), de=x['de'].mean(keepdims=1), O=np.stack([np.polyval(np.polyfit(h, x['O'][:, j], min(2, len(h)-1)), 0.) for j in range(3)])[None])
def speeds(x): h = (x['t']-x['t'].mean())*24; return np.polyfit(h, x['ra']*3600*np.cos(np.radians(x['de'].mean())), 1)[0], np.polyfit(h, x['de']*3600, 1)[0]
def span(v, f='%.2f'): return (f+' to '+f) % (v.min(), v.max())
def report(o, Q, lab, T):
    s, k = own_lines(o, *T) if T else (0, 1); e = o.el(Q); print('%s: %d positions, %.1f days, one orbit bound to the Sun: scatter %.4f" per coordinate, chi-square %.1f for %d%s' % (lab, len(o.t), np.ptp(o.t), o.rms, o.chi2, o.dof, '; each date about its own straight line: %.4f"' % np.sqrt(s/k) if T else ''))
    print('   bound orbits within +4 in chi-square: distance from the Sun on 15 December %s au, from Roman %s au; inclination %s deg, node %s deg, a %s au, e %s, nearest point to the Sun %s au, farthest %s au' % (*span15(o, Q), span(e['i']), span(e['node']), span(e['a'], '%.1f'), span(e['e']), span(e['q'], '%.1f'), span(e['a']*(1+e['e']), '%.0f')))
def span15(o, Q): t = tdb(61389.345); r = fly(*o.state(Q), o.t0, np.array([t]))[0][:, 0]; return span(np.linalg.norm(r-SP(t)[0], axis=1)), span(np.linalg.norm(r-ROMAN15, axis=1))
def leave_out(D, use, out, lab, rhos):
    """the place on the left-out date allowed by the other dates"""
    o = Orbit(*[D[k] for k in use]).fit((17, 30, 40, 50)); Q = o.grid(rhos, nf=9); x = D[out]; m = mean(x); q = o.sky(Q, m['t'], m['O'])[:, 0]; X = np.ravel(o.plane(unit(m['ra'], m['de']))); U = np.linalg.svd(q-q.mean(0), full_matrices=False)[2]; w = (q-q.mean(0))@U.T; j = np.argmin(np.sum((q-X)**2, 1)); g = o.sky(Q[j], x['t'], x['O'])[0]; h = (x['t']-x['t'].mean())*24
    print('   %s: orbits at %.1f to %.1f au from Roman fit; allowed place %.0f" long and %.1f" wide; seen %.2f" from the nearest allowed orbit; motion of that orbit %+.3f %+.3f "/h (east, north), seen %+.3f %+.3f' % (lab, (1/Q[:, 2]).min(), (1/Q[:, 2]).max(), np.ptp(w[:, 0]), np.ptp(w[:, 1]), np.sqrt(np.sum((q[j]-X)**2)), np.polyfit(h, g[:, 0], 1)[0], np.polyfit(h, g[:, 1], 1)[0], *speeds(x)))
EARLY = {'CT1': ('CT1-1112', 'CT1-1208'), 'MOV-1049-A': ('MOV-1049-A',), 'MOV-1049-B': ('MOV-1049-B',), 'J100200.6+021644': ('J100200.6-1024', 'J100200.6-1112')}
def pairs(D, only=None):
    L = [k for k in D if D[k]['t'][0] > 61389]
    for e, T in EARLY.items():
        if only and e not in only: continue
        for l in L: o = Orbit(*[D[k] for k in T+(l,)]).fit((4, 9, 17, 40)); print('   %-17s + %-17s best bound orbit misses by %8.3f" (rms)' % (e, l, o.rms), flush=True)
_d = tracks(); ROMAN15 = CubicSpline(_d['J100300.0+020042']['t'], _d['J100300.0+020042']['O'])(tdb(61389.345))
def shifts(N, lo=15, hi=240, seed=11): rng = np.random.default_rng(seed); r = np.sqrt(rng.uniform(lo**2, hi**2, N)); a = rng.uniform(0, 2*np.pi, N); return np.c_[r*np.cos(a), r*np.sin(a)]
def near(f='alerts_near_path.csv', one_night=False, n_det=1):
    R = [r for r in rd(f) if int(r['n_det']) >= n_det and (not one_night or float(r['span_h']) < 7)]; g = lambda k: np.array([float(r[k]) for r in R]); o = np.argsort(g('mjd_utc')); return np.array([int(r['night_mjd']) for r in R])[o], tdb(g('mjd_utc'))[o], g('ra_deg')[o], g('dec_deg')[o], np.stack([g('x_au'), g('y_au'), g('z_au')], 1)[o], [R[i]['alert_object'] for i in o]
def radec(o, xy): v = o.n+xy[0]/AS*o.e+xy[1]/AS*o.k; return np.degrees(np.arctan2(v[1], v[0]))%360, np.degrees(np.arcsin(v[2]/np.linalg.norm(v)))
def where_next(o, Q):
    """middle and size of the place allowed by the orbits Q (chi-square within +4) on three later dates, seen from Rubin"""
    for r in rd('rubin_places.csv'):
        t = tdb([float(r['mjd_utc'])]); O = np.array([[float(r[k]) for k in ('x_au', 'y_au', 'z_au')]]); q = o.sky(Q, t, O)[:, 0]; m = (q.min(0)+q.max(0))/2; U = np.linalg.svd(q-q.mean(0), full_matrices=False)[2]; w = (q-q.mean(0))@U.T; print('   %s UTC: RA %.4f, Dec %+.4f deg, allowed place %.1f" long and %.1f" wide' % (r['date_utc'], *radec(o, m), np.ptp(w[:, 0]), np.ptp(w[:, 1])))
def brightness(ids, F):
    """alerts against the Roman F062 fluxes and errors (nJy) in the parent entry's table; the last number is the mean flux of a source of Roman's brightness when noise lifts it over the alert threshold of 5 times the noise"""
    f, e = np.array(F).T; m = np.sum(f/e**2)/np.sum(e**-2.); r = [x for x in rd('rubin_alerts.csv') if x['alert_object'] in ids]; d, s, t, q = (np.array([float(x[k]) for x in r]) for k in ('diff_flux_nJy', 'diff_flux_err', 'template_flux_nJy', 'snr')); z = 5-m/s
    print('   brightness: Roman F062 %.0f +- %.0f nJy; Rubin alerts %s nJy, signal-to-noise %s, mean %.2f times Roman; with the reference image\'s flux (mean %.0f) added back %.2f times; expected of a source at Roman\'s brightness that passes the threshold %s nJy' % (m, np.sum(e**-2.)**-.5, d.round().astype(int).tolist(), q.round(1).tolist(), d.mean()/m, t.mean(), (d+t).mean()/m, (m+s*norm.pdf(z)/norm.sf(z)).round().astype(int).tolist()))
