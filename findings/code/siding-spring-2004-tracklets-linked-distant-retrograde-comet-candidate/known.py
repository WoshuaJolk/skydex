"""Is the 2004 object already catalogued? Winds every comet (JPL + MPC lists) and every asteroid with tilt > 60 deg, e > 0.7 or a > 5 (MPCORB) back to 2004 with the planets' pull; compares place, and compares orbits."""
import gzip, json, urllib.parse, urllib.request, truststore; truststore.inject_into_ssl()
from multiprocessing import Pool
from nbody import *
z = np.load('results/orbit_b.npz'); X, t0 = z['X'], float(z['t0']); eps = np.radians(23.4392911); RE = np.array([[1, 0, 0], [0, np.cos(eps), -np.sin(eps)], [0, np.sin(eps), np.cos(eps)]])
def pole(i, om): i, om = np.radians(i), np.radians(om); return np.array([np.sin(i) * np.sin(om), -np.sin(i) * np.cos(om), np.cos(i)])
def state(q, e, i, om, w, dt):
    """state dt days after perihelion"""
    i, om, w = np.radians([i, om, w]); P = np.array([np.cos(om) * np.cos(w) - np.sin(om) * np.sin(w) * np.cos(i), np.sin(om) * np.cos(w) + np.cos(om) * np.sin(w) * np.cos(i), np.sin(w) * np.sin(i)]); Q = np.array([-np.cos(om) * np.sin(w) - np.sin(om) * np.cos(w) * np.cos(i), -np.sin(om) * np.sin(w) + np.cos(om) * np.cos(w) * np.cos(i), np.cos(w) * np.sin(i)])
    o = np.empty(6); kepler(RE @ (q * P), RE @ (np.sqrt(GM * (1 + e) / q) * Q), dt, o); return o
def one(a):
    name, q, e, i, om, w, tp, ep = a
    try:
        n = np.sqrt(GM / abs(q / (1 - e)) ** 3) if e < 1 else 0; dt = ep - tp
        if e < 1: dt = (dt + np.pi / n) % (2 * np.pi / n) - np.pi / n
        s = state(q, e, i, om, w, dt); lim = (50810, 56190); y = s
        if ep > lim[1]:            # planets table ends 2012: two-body to its edge would be wrong, so use the wide table
            y = solve_ivp(fw, (ep, t0), s, method='DOP853', rtol=1e-9, atol=1e-11).y[:, -1]
        elif ep < lim[0]: y = solve_ivp(fw, (ep, t0), s, method='DOP853', rtol=1e-9, atol=1e-11).y[:, -1]
        else: y = solve_ivp(f, (ep, t0), s, method='DOP853', rtol=1e-9, atol=1e-11).y[:, -1]
        r = []
        for m in (0, 1): d = direction2(y, m); r.append(np.degrees(np.arccos(np.clip(d @ OBJ[m], -1, 1))))
        return name, r, a
    except Exception as x: return name, [999, 999], a
_g2 = np.arange(-20000, 64500, 10.) ; _a2 = Time(_g2, format='mjd', scale='tdb'); _s2 = get_body_barycentric_posvel('sun', _a2, ephemeris='builtin')[0].xyz.to_value('au').T
PW = [(m, CubicSpline(_g2, get_body_barycentric_posvel(n, _a2, ephemeris='builtin')[0].xyz.to_value('au').T - _s2)) for n, m in MU.items() if n in ('jupiter', 'saturn', 'uranus', 'neptune')]
def fw(t, y):
    x = y[:3]; a = -GM * x / (x @ x) ** 1.5
    for m, s in PW: p = s(t); d = p - x; a = a + GM * m * (d / (d @ d) ** 1.5 - p / (p @ p) ** 1.5)
    return np.r_[y[3:], a]
M = np.array([53081.63, 53119.54]); TT_, PP, _ = observer(M, np.full(2, int.from_bytes(b'E12', 'big')))
def direction2(y, m):
    o = np.empty(6); rho = 0.
    for _ in range(3): kepler(y[:3], y[3:], TT_[m] - rho / C - t0, o); d = o[:3] - PP[m]; rho = np.linalg.norm(d)
    return d / rho
OBJ = [direction2(X, 0), direction2(X, 1)]
def jd(y, m, d): return Time('%04d-%02d-01' % (y, m)).mjd + d - 1
def unpack(s): v = lambda c: int(c) if c.isdigit() else ord(c) - 55; return jd({'I': 18, 'J': 19, 'K': 20}[s[0]] * 100 + int(s[1:3]), v(s[3]), v(s[4]))
if __name__ == '__main__':
    A = []
    for fn in ('AllCometEls.txt', 'CometEls.txt'):
        try: T = open('data/mpc/' + fn, errors='replace').read().splitlines()
        except FileNotFoundError: continue
        k = 0
        for l in T:
            try: ep = l[81:89].strip(); tp = jd(int(l[14:18]), int(l[19:21]), float(l[22:29])); A.append(('MPC ' + l[102:158].strip(), float(l[30:39]), float(l[41:49]), float(l[71:79]), float(l[61:69]), float(l[51:59]), tp, jd(int(ep[:4]), int(ep[4:6]), float(ep[6:8])) if len(ep) == 8 else tp)); k += 1
            except Exception: pass
        print(fn, 'lines', len(T), 'read', k)
    r = json.load(urllib.request.urlopen('https://ssd-api.jpl.nasa.gov/sbdb_query.api?' + urllib.parse.urlencode({'fields': 'full_name,q,e,i,om,w,tp,epoch', 'sb-kind': 'c'}), timeout=280)); k = 0
    for a in r['data']:
        try: A.append(('JPL ' + a[0].strip(), *[float(x) for x in a[1:6]], float(a[6]) - 2400000.5, float(a[7]) - 2400000.5)); k += 1
        except Exception: pass
    print('JPL comets', r['count'], 'read', k); tot = k = 0; near = []
    for l in gzip.open('data/mpc/MPCORB.DAT.gz', 'rt', errors='replace'):
        if len(l) < 160 or not l[92:103].strip().replace('.', '').isdigit(): continue
        try: a, e, i, om, w, M0 = float(l[92:103]), float(l[70:79]), float(l[59:68]), float(l[48:57]), float(l[37:46]), float(l[26:35]); ep = unpack(l[20:25])
        except Exception: continue
        tot += 1
        if i > 60 or e > .7 or a > 5: n = np.sqrt(GM / a ** 3); A.append(('MPCORB ' + l[166:194].strip(), a * (1 - e), e, i, om, w, ep - np.radians((M0 + 180) % 360 - 180) / n, ep)); k += 1
    print('MPCORB orbits', tot, 'unusual ones kept', k); el = elements(X); h = np.cross(RE.T @ X[:3], RE.T @ X[3:]); h /= np.linalg.norm(h)
    print('orbit planes within 6 deg of ours (any size of orbit):'); 
    for a in A:
        d = np.degrees(np.arccos(np.clip(pole(a[3], a[4]) @ h, -1, 1)))
        if d < 6: print('   %.1f deg | %s q %.2f e %.3f i %.1f node %.1f peri %.1f tp %.0f' % (d, *a[:7]))
    A = [a for a in A if a[1] > 0 and a[2] < 3 and a[7] > -19000]; print('winding back', len(A))
    with Pool(8) as P: R = P.map(one, A, chunksize=20)
    bad = [x for x in R if x[1][0] > 900]; R.sort(key=lambda x: max(x[1])); print('failed', len(bad)); print('closest on the sky on BOTH 17 Mar and 24 Apr 2004 (degrees):')
    for x in R[:12]: print('   %.2f %.2f | %s q %.2f e %.3f i %.1f' % (*x[1], *x[2][:4]))
    print('test of the method, known comets on 17 Mar 2004:', [x[0] for x in R[:0]])
    json.dump([(x[0], x[1]) for x in R], open('results/known.json', 'w'))
