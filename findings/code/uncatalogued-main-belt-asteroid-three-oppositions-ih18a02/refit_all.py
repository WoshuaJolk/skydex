"""Final orbit of each pilot asteroid from every linked position: TESS stack detections + DECam (Gaia-based re-measurement) + VST. python refit_all.py [OBJECT ...]
Each ground position is weighted by its own error (0.05" floor added). Prints every residual and updates X, cov and a 'fit' summary in results/tess_pilot_chain_N.json."""
import sys, json, numpy as np, warnings; sys.path[:0] = ['tess3i', '.']; warnings.filterwarnings('ignore')
from linkfit import *; from itf_scan import target; from astropy.time import Time
W84, X11 = int.from_bytes(b'W84', 'big'), int.from_bytes(b'X11', 'big'); eps = np.radians(23.4392911)
def elements(S):
    Rm = np.array([[1, 0, 0], [0, np.cos(eps), np.sin(eps)], [0, -np.sin(eps), np.cos(eps)]]); x, v = Rm @ S[:3], Rm @ S[3:]; r = np.linalg.norm(x); h = np.cross(x, v); ev = np.cross(v, h) / GM - x / r; e = np.linalg.norm(ev); a = 1 / (2 / r - v @ v / GM); node = np.arctan2(h[0], -h[1]); nv = np.array([np.cos(node), np.sin(node), 0]); hh = h / np.linalg.norm(h)
    w = np.arctan2(np.cross(nv, ev) @ hh, nv @ ev); nu = np.arctan2(np.cross(ev, x) @ hh, ev @ x); E_ = 2 * np.arctan(np.sqrt((1 - e) / (1 + e)) * np.tan(nu / 2)); return dict(a=a, e=e, i=np.degrees(np.arccos(hh[2])), node=np.degrees(node) % 360, peri=np.degrees(w) % 360, M=np.degrees(E_ - e * np.sin(E_)) % 360)
for n in (sys.argv[1:] or ['2', '5', '1']):
    P_ = 'results/tess_pilot_chain_%s.json' % n; ST = json.load(open(P_)); T = target(n); OT = T['OT']; nt = len(OT['t']); t0 = ST['t0']; rows = []
    V = ST.get('vst', []); V = [o for o in V if (o.get('stack') and not any(not q.get('stack') and q['snr'] >= 7 and abs(q['mjd'] - o['mjd']) < .2 for q in V)) or (not o.get('stack') and o['snr'] >= 7)]   # a night measured in single exposures is not also counted as a stack
    for o in ST['obs'] + V:
        if o.get('weak'): continue
        g = o.get('gaia', {}); stn = o.get('stn', 'W84'); rows.append(dict(mjd=o['mjd'], ra=g.get('ra', o['ra']), dec=g.get('dec', o['dec']), sig=float(np.hypot((g.get('rmsRA', .2) + g.get('rmsDec', .2)) / 2, .05)), stn=stn, code=int.from_bytes(stn.encode(), 'big'), tag='%s %s%s' % (stn, o['filt'], ' stack of %d' % o['nstack'] if o.get('stack') else ''), has=bool(g)))
    for o in ST.get('itf', []): rows.append(dict(mjd=o['mjd'], ra=o['ra'], dec=o['dec'], sig=.25, stn=o['stn'], code=int.from_bytes(o['stn'].encode(), 'big'), tag='%s %s ITF %s' % (o['stn'], o['filt'], o['trk']), has=True))   # tracklets already in the MPC's unlinked file
    rows.sort(key=lambda r: r['mjd']); OX = ground([r['mjd'] for r in rows], [r['ra'] for r in rows], [r['dec'] for r in rows], [r['code'] for r in rows], np.array([r['sig'] for r in rows])); nx = len(rows)
    X, r, cov = fit(np.array(ST['X']), t0, join(OT, OX)); rt = np.r_[r[:nt], r[nt + nx:2 * nt + nx]]; rg = np.c_[r[nt:nt + nx], r[2 * nt + nx:]]; sg = np.array([q['sig'] for q in rows]); res = rg * sg[:, None]; Xa, ra_, _ = fit(np.array(ST['X']), t0, OT)
    nights = sorted({int(q['mjd'] + .5 - (-70.8 / 360)) for q in rows}); el = elements(integ(X, t0, [2458400.5])[0, 0])
    print('\nobject %s: %d ground positions on %d nights (%s to %s, %.0f days) + %d TESS stack detections' % (n, nx, len(nights), Time(rows[0]['mjd'], format='mjd').iso[:10], Time(rows[-1]['mjd'], format='mjd').iso[:10], rows[-1]['mjd'] - rows[0]['mjd'], nt))
    print('   ground residuals rms %.3f" (weighted chi2 %.1f for %d numbers); TESS chi2 %.1f with ground, %.1f alone (%d numbers)' % (np.sqrt((res ** 2).mean()), (rg ** 2).sum(), 2 * nx, rt @ rt, ra_ @ ra_, 2 * nt))
    print('   orbit at JD 2458400.5: a %.4f au, e %.4f, i %.3f deg, node %.3f, peri %.3f, M %.3f' % tuple(el[k] for k in 'a e i node peri M'.split()))
    for q, d in zip(rows, res): q['res'] = [float(d[0]), float(d[1])]; print('   %s  MJD %.5f  %-16s +-%.2f"  residual E %+.2f" N %+.2f"%s' % (Time(q['mjd'], format='mjd').iso[:16], q['mjd'], q['tag'], q['sig'], d[0], d[1], '   (reported by the survey, in the ITF)' if 'ITF' in q['tag'] else '' if q['has'] else '   (survey WCS position)'))
    ST.update(X=X.tolist(), cov=cov.tolist(), fit=dict(rows=[{k: v for k, v in q.items() if k != 'code'} for q in rows], rms=float(np.sqrt((res ** 2).mean())), chi2_ground=float((rg ** 2).sum()), tess_chi2=float(rt @ rt), tess_alone=float(ra_ @ ra_), nights=len(nights), elements=el, epoch_jd=2458400.5)); json.dump(ST, open(P_, 'w'), indent=1)
