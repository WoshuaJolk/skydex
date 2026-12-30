"""Orbit of one body from its published positions, and copies of it drawn from the errors. Writes starts.csv and planets.csv.
usage: python fit.py <path to de440s.bsp>   (32 MB, https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp)
Forces: Sun, eight planets and Pluto at their JPL DE440 places. Every position gets an error of 0.1 arcsec per coordinate."""
import sys, csv, json, os
from datetime import datetime
import numpy as np, erfa
from jplephem.spk import SPK
from scipy.integrate import solve_ivp
B = json.load(open('body.json')); K = SPK.open(sys.argv[1]); T0 = 2461000.5     # start of all runs: 2025-11-21, TDB
AU = 149597870.7; C = 299792.458*86400/AU; EPS = np.radians(84381.448/3600)
GM = {k: v*86400**2/AU**3 for k, v in {10: 132712440041.279419, 1: 22031.868551, 2: 324858.592, 3: 403503.235502, 4: 42828.375816, 5: 126712764.1,
      6: 37940584.8418, 7: 5794556.4, 8: 6836527.10058, 9: 975.5}.items()}; MT = sum(GM.values())
SITE = {'X05': (289.25058, .864981, -.500958), 'W84': (289.19358, .865572, -.499793)}   # MPC list of observatories

def place(row_source, code, iso, ra, dec):
    """one measured position with the observatory's place at that moment"""
    t = datetime.fromisoformat(iso.rstrip('Z')[:26]); u1, u2 = erfa.dtf2d('UTC', t.year, t.month, t.day, t.hour, t.minute, t.second+t.microsecond/1e6)
    t1, t2 = erfa.taitt(*erfa.utctai(u1, u2)); lon, rc, rs = SITE[code]; R = 6378.1366
    x = np.array([R*rc*np.cos(np.radians(lon)), R*rc*np.sin(np.radians(lon)), R*rs]); jd = t1+t2       # TDB = TT to 2 ms
    e = K[0, 3].compute(jd)+K[3, 399].compute(jd); return dict(src=row_source, iso=iso, t=jd, ra=float(ra), dec=float(dec), obs=(e+erfa.c2t06a(t1, t2, u1, u2, 0, 0).T@x)/AU)

def acc(t, y):
    y = y.reshape(-1, 6); a = np.zeros((len(y), 3))
    for k, g in GM.items():
        d = K[0, k].compute(t)/AU-y[:, :3]; a += g*d/((d*d).sum(1)**1.5)[:, None]
    return np.hstack([y[:, 3:], a]).ravel()

def predict(Y, O):
    """places on the sky (deg) of the states Y at the times of O, light travel time included"""
    f = {s: solve_ivp(acc, (T0, end), Y.ravel(), method='DOP853', rtol=1e-12, atol=1e-14, dense_output=True).sol
         for s, end in ((0, min(o['t'] for o in O)-2), (1, max(max(o['t'] for o in O), T0)+2))}; out = np.zeros((len(Y), len(O), 2))
    for j, o in enumerate(O):
        t = np.full(len(Y), o['t'])
        for _ in range(4):
            d = np.array([f[int(x >= T0)](x).reshape(-1, 6)[m, :3] for m, x in enumerate(t)])-o['obs']; t = o['t']-np.sqrt((d*d).sum(1))/C
        out[:, j, 0] = np.degrees(np.arctan2(d[:, 1], d[:, 0])) % 360; out[:, j, 1] = np.degrees(np.arcsin(d[:, 2]/np.sqrt((d*d).sum(1))))
    return out

def misses(P, O):
    ra = np.array([o['ra'] for o in O]); de = np.array([o['dec'] for o in O])
    return np.stack([((ra-P[..., 0]+180) % 360-180)*np.cos(np.radians(de))*3600, (de-P[..., 1])*3600], -1)

def state(a, e, i, node, peri, M, mu=MT):
    i, node, peri, M = np.radians([i, node, peri, M]); E = M
    for _ in range(200): E -= (E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n = np.sqrt(mu/a**3); s = np.sqrt(1-e*e); r = a*np.array([np.cos(E)-e, s*np.sin(E), 0]); v = a*n/(1-e*np.cos(E))*np.array([-np.sin(E), s*np.cos(E), 0])
    z = lambda t: np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]]); x = lambda t: np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]])
    Q = x(EPS)@z(node)@x(i)@z(peri); return np.concatenate([Q@r, Q@v])

def elements(y, mu=MT):
    R = np.array([[1, 0, 0], [0, np.cos(EPS), np.sin(EPS)], [0, -np.sin(EPS), np.cos(EPS)]]); r = R@y[:3]; v = R@y[3:]; rn = np.linalg.norm(r); h = np.cross(r, v)
    e = np.linalg.norm(np.cross(v, h)/mu-r/rn); a = 1/(2/rn-v@v/mu); return a, e, np.degrees(np.arccos(h[2]/np.linalg.norm(h))), a*(1-e)

def fit(O, y, name, n, seed):
    h = np.array([3e-5]*3+[3e-8]*3)
    for it in range(12):
        r = misses(predict(np.vstack([y]+[y+s*h*np.eye(6)[m] for m in range(6) for s in (1, -1)]), O), O)/0.1
        J = np.stack([((r[1+2*m]-r[2+2*m])/(2*h[m])).ravel() for m in range(6)], 1); sc = np.sqrt((J**2).sum(0)); st = np.linalg.lstsq(J/sc, -r[0].ravel(), rcond=None)[0]; y = y+st/sc
        if it > 2 and abs(st).max() < 1e-4: break
    r = misses(predict(y[None], O), O)[0]; chi = (r**2).sum()/.01/(2*len(O)-6); cov = np.linalg.inv((J/sc).T@(J/sc))/np.outer(sc, sc)*max(1, chi); D = np.sqrt(np.diag(cov))
    g = np.random.default_rng(seed).standard_normal((n-1, 6)); Y = np.vstack([y, y+(g@np.linalg.cholesky(cov/np.outer(D, D)).T)*D]); E = np.array([elements(c) for c in Y]); s = E[1:].std(0)
    print(f"{name}: {len(O)} positions, rms per coordinate {np.sqrt((r**2).mean()):.3f} arcsec, largest miss {np.hypot(*r.T).max():.2f}, chi2/dof {chi:.2f}\n"
          f"   a {E[0,0]:.4f} +- {s[0]:.4f} au, e {E[0,1]:.5f} +- {s[1]:.5f}, i {E[0,2]:.3f}, q {E[0,3]:.3f} +- {s[3]:.3f}", flush=True)
    return y, Y

def positions():
    """rows of the parent entry's table; kind: mpc (Minor Planet Center), itf (its Isolated Tracklet File), alert (Rubin alerts), author (measured by the entry's author)"""
    O = []
    for r in csv.DictReader(open(B['positions'])):
        if r.get('object', B['body']) != B['body']: continue
        s = r['source']; kind = 'mpc' if 'mpc' in s.lower() else 'itf' if s.startswith('itf') else 'alert' if s.startswith('Rubin') else 'author'
        O.append(place(kind, r.get('stn') or r['obscode'], r.get('utc_mid') or r['utc_iso'], r['ra_deg'], r['dec_deg']))
    return O

if __name__ == '__main__':
    A = positions(); O = [o for o in A if o['iso'] != B.get('left_out')]; X = [o for o in A if o['iso'] == B.get('left_out')]; el = B['start_orbit']; n = np.degrees(np.sqrt(MT/el['a_au']**3)); print({k: sum(o['src'] == k for o in O) for k in ('mpc', 'itf', 'alert', 'author')})
    y0 = state(el['a_au'], el['e'], el['inc_deg'], el['node_deg'], el['peri_deg'], el['M_deg']+n*(T0-el['epoch_tdb_jd'])); y, Y = fit(O, y0, 'all', 100, 1); cases = {'all': Y}
    cases['no_author'] = fit([o for o in O if o['src'] != 'author'], y, 'no_author (nothing measured by the author of the entry)', 100, 3)[1]
    cases['mpc'] = fit([o for o in O if o['src'] == 'mpc'], y, 'mpc (Minor Planet Center rows alone, one season)', 50, 2)[1]
    if os.path.exists('remeasured.csv'):     # our own places from the entry's archive images instead of the author's
        own = [place('own', 'W84', r['utc_iso'], r['ra_deg'], r['dec_deg']) for r in csv.DictReader(open('remeasured.csv'))]; cases['remeasured'] = fit([o for o in O if o['src'] != 'author']+own, y, 'remeasured (our own places instead of the author\'s)', 100, 5)[1]
    if X:
        x = misses(predict(y[None], X), X)[0][0]; print(f"left out: {X[0]['src']} {X[0]['iso']}, {np.hypot(*x):.2f} arcsec off this orbit; the fit with it:"); fit(O+X, y, 'all positions', 100, 4)
    with open('starts.csv', 'w') as f:
        f.write('case,copy,x_au,y_au,z_au,vx_au_d,vy_au_d,vz_au_d,a_au,e,i_deg,q_au\n')
        for c, Y in cases.items():
            for k, s in enumerate(Y): f.write(f"{c},{k},"+','.join(repr(float(v)) for v in s)+',%.5f,%.6f,%.4f,%.4f\n' % elements(s))
    with open('planets.csv', 'w') as f:
        f.write('body,gm_au3_d2,x_au,y_au,z_au,vx_au_d,vy_au_d,vz_au_d\n'); inner = [10, 1, 2, 3, 4]; S = {k: np.concatenate([np.array(x)/AU for x in K[0, k].compute_and_differentiate(T0)]) for k in GM}
        m = sum(GM[k] for k in inner); P = [('Sun with Mercury to Mars', m, sum(GM[k]*S[k] for k in inner)/m)]+[(nm, GM[k], S[k]) for nm, k in (('Jupiter', 5), ('Saturn', 6), ('Uranus', 7), ('Neptune', 8))]
        for nm, g, s in P: f.write(f"{nm},{g!r},"+','.join(repr(float(v)) for v in s)+'\n')
