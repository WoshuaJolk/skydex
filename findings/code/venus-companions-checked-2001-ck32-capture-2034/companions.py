"""Do Venus's listed companions share its orbit now?
pip install numpy rebound reboundx jplephem skyfield-data
python3 companions.py WORKDIR [variants=60] [years=500] [names, comma separated]     about 80 minutes on one core at the defaults
Rule: theta = mean longitude of asteroid minus Venus (5-yr running mean). From today each way: R = turns back by 20 deg
before moving 360 deg, S = neither in the time span, L = moves 360 deg without turning. HELD = R or S on both sides."""
import csv, json, os, sys, urllib.parse, urllib.request
import numpy as np, rebound, reboundx
import orbits as ap
HERE = os.path.dirname(os.path.abspath(__file__)); W = sys.argv[1] if len(sys.argv) > 1 else '.'
NC = int(sys.argv[2]) if len(sys.argv) > 2 else 60; YRS = int(sys.argv[3]) if len(sys.argv) > 3 else 500; YR = 365.25
NAMES = sys.argv[4].split(',') if len(sys.argv) > 4 else [r['asteroid'] for r in csv.DictReader(open(HERE+'/companions-25.csv'))]
rng = np.random.default_rng(8)

def planet(n, jd):
    p, v = ap.spkf[0, n].compute_and_differentiate(jd); return ap.RE @ p/ap.AU, ap.RE @ v/ap.AU

def system(jd, venus=1.):
    s = rebound.Simulation(); s.G = ap.GMS
    for n in (10, 1, 2, 3, 4, 5, 6, 7, 8):
        x, v = planet(n, jd); m = 1 if n == 10 else (venus if n == 2 else 1)/ap.INV[n]
        s.add(m=m, x=x[0], y=x[1], z=x[2], vx=v[0], vy=v[1], vz=v[2])
    s.N_active = 9; s.integrator = 'ias15'; return s

def add(s, X, V, x0, v0):
    for x, v in zip(X+x0, V+v0): s.add(x=x[0], y=x[1], z=x[2], vx=v[0], vy=v[1], vz=v[2])

def get(s):
    X, V = np.zeros((s.N, 3)), np.zeros((s.N, 3)); s.serialize_particle_data(xyz=X, vxvyvz=V); return X, V

def variants(name):
    f = W+'/'+name.replace(' ', '_')+'.json'
    if not os.path.exists(f):
        u = 'https://ssd-api.jpl.nasa.gov/sbdb.api?'+urllib.parse.urlencode({'sstr': name, 'cov': 'mat', 'full-prec': 1})
        open(f, 'wb').write(urllib.request.urlopen(u, timeout=60).read())
    o = json.load(open(f))['orbit']; c = o['covariance']; jd = float(c['epoch'])
    el = {k['name']: float(k['value']) for k in (c.get('elements') or o['elements'])}; al = {'node': 'om', 'peri': 'w'}
    lab = c['labels'][:6]; m = np.array([el[k] if k in el else el[al[k]] for k in lab]); C = np.array(c['data'], float)[:6, :6]
    d = np.vstack([m, rng.multivariate_normal(m, C, NC-1, method='eigh')]); g = lambda k: d[:, lab.index(k)]
    a = g('q')/(1-g('e')); M = np.sqrt(ap.GMS/a**3)*(jd-g('tp'))
    X, V = ap.kepstate(g('e'), a, np.deg2rad(g('i')), np.deg2rad(g('node')), np.deg2rad(g('peri')), M)
    s = system(jd); add(s, X, V, *planet(10, jd)); s.integrate(ap.JD-jd); X, V = get(s); return X[9:]-X[0], V[9:]-V[0]

def angles(X, V, sign, venus):
    s = system(ap.JD, venus); add(s, X, V, *planet(10, ap.JD)); s.move_to_com()
    rx = reboundx.Extras(s); gr = rx.load_force('gr_potential'); rx.add_force(gr); gr.params['c'] = 173.1446326742403; out = []
    for j in range(YRS+1):
        s.integrate(sign*j*YR); x, v = get(s); x, v = x[1:]-x[0], v[1:]-v[0]; a, e, i, O, w = ap.elems(x, v, ap.GMS)
        E = np.arctan2((x*v).sum(1)/np.sqrt(ap.GMS*np.abs(a)), 1-np.sqrt((x*x).sum(1))/a); L = O+w+E-e*np.sin(E); out.append(L[8:]-L[1])
    T = np.degrees(np.unwrap(np.array(out), axis=0)); P = np.pad(T, ((2, 2), (0, 0)), mode='edge')
    c = np.cumsum(np.vstack([np.zeros(T.shape[1]), P]), 0); return (c[5:]-c[:-5])/5

def way(t):
    hi = lo = 0.
    for v in t-t[0]:
        hi, lo = max(hi, v), min(lo, v)
        if (hi >= 20 and v <= hi-20) or (lo <= -20 and v >= lo+20): return 'R'
        if abs(v) >= 360: return 'L'
    return 'S'

S = [variants(n) for n in NAMES]; X = np.vstack([s[0] for s in S]); V = np.vstack([s[1] for s in S])
for venus, tag in ((1., 'with Venus'), (0., 'Venus massless')):
    B, F = angles(X, V, -1, venus), angles(X, V, 1, venus)
    for k, n in enumerate(NAMES):
        w = [(way(B[:, q]), way(F[:, q])) for q in range(k*NC, (k+1)*NC)]
        print(f"{tag:15s} {n:11s} held {sum('L' not in q for q in w)}/{NC}, turns or stays in the past {sum(q[0] != 'L' for q in w)}, in the future {sum(q[1] != 'L' for q in w)}", flush=True)
