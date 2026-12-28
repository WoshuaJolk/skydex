"""Is 2022 LQ7 a quasi-satellite of Jupiter? Writes results.json and figure.png.
Needs: pip install numpy matplotlib rebound jplephem naif-de440. About a minute on four cores.
The orbit and covariance come from the JPL SBDB API and are saved beside this script on first use."""
import json, os, urllib.parse, urllib.request
from multiprocessing import Pool
import numpy as np, rebound
from jplephem.spk import SPK
import qs_screen as S
from qs_screen import k, track, smooth, classify, turning, meanlon, add, state
H = os.path.dirname(os.path.abspath(__file__)); BODIES = {'2022 LQ7': '2022_LQ7.json'}
SAMP, SM = 1, 24          # years between samples, years of smoothing

def orbit(name):
    f = os.path.join(H, BODIES[name])
    if not os.path.exists(f):
        u = 'https://ssd-api.jpl.nasa.gov/sbdb.api?' + urllib.parse.urlencode({'sstr': name, 'cov': 'mat', 'full-prec': 'true'})
        open(f, 'wb').write(urllib.request.urlopen(u, timeout=60).read())
    return json.load(open(f))['orbit']

def clones(o, n, scale=1.):
    cv = o['covariance']; lb = cv['labels'][:6]; C = np.array(cv['data'], float)[:6, :6]*scale**2
    el = {e['name']: float(e['value']) for e in cv.get('elements') or o['elements']}
    x0 = np.array([el[{'node': 'om', 'peri': 'w'}.get(l, l)] for l in lb]); I = {l: j for j, l in enumerate(lb)}; ep = float(cv['epoch'])
    X = np.random.default_rng(28).multivariate_normal(x0, C, n, method='svd'); X[0] = x0; out = []
    for c in X:
        a = c[I['q']]/(1-c[I['e']]); out.append((a, c[I['e']], *np.radians([c[I['i']], c[I['node']], c[I['peri']]]), k/a**1.5*(ep-c[I['tp']])))
    return ep, out

def pct(v): return [round(float(x)) for x in np.percentile(v, [5, 50, 95])]

def job(a):
    name, kind = a; S.K = SPK.open(S.naif_de440.de440); o = orbit(name)
    if kind in ('clones', 'clones_10x_errors', 'jupiter_massless'):
        ep, els = clones(o, 200, 10. if kind == 'clones_10x_errors' else 1.); yrs = 1500 if kind == 'jupiter_massless' else 10000
        if kind == 'jupiter_massless': S.IM[4] = 1e30
        u, c = track('jupiter', ep, els, yrs, 20, SAMP); Y = [smooth(x, c, SM) for x in u]; Q = [classify(y, c, SAMP) for y in Y]; g = [q for q in Q if q]
        near = [y[c-1476:c+1477] for y in Y]
        r = dict(clones=len(Y), quasi_now=len(g), swings_through_jupiter_in_2950yr=pct([sum(y[p]*y[q] < 0 and max(abs(y[p]), abs(y[q])) < 178 for t in [turning(y)] for p, q in zip(t, t[1:])) for y in near]))
        if g and kind != 'jupiter_massless': r.update(years_back=pct([q['back'] for q in g]), years_ahead=pct([q['ahead'] for q in g]), range_deg_nominal_1500yr=[round(float(near[0].min())), round(float(near[0].max()))])
        return name, kind, r
    # independent run: best orbit, IAS15, all eight planets as separate bodies, 3,000 years each way
    ep, els = clones(o, 1); L = {}; d = 9e9; path = []
    for sg in (1, -1):
        s = rebound.Simulation(); s.G = k*k
        for b in [10]+list(range(1, 9)):
            r, v = state(b, ep); s.add(m=1 if b == 10 else 1/S.IM[b-1], x=r[0], y=r[1], z=r[2], vx=v[0], vy=v[1], vz=v[2])
        s.N_active = 9; add(s, *els[0]); s.move_to_com(); s.integrator = 'ias15'; s.dt = sg; P = np.empty((10, 3)); V = np.empty((10, 3)); L[sg] = []
        for t in np.arange(0, 3000, .25)*365.25*sg:
            s.integrate(t); s.serialize_particle_data(xyz=P, vxvyvz=V); l, _ = meanlon(P[1:]-P[0], V[1:]-V[0]); L[sg].append((l[8]-l[4]) % 360)
            d = min(d, np.linalg.norm(P[9]-P[5]))
            if sg == 1 and t <= 150*365.25:
                J = P[5]-P[0]; A = P[9]-P[0]; w = np.arctan2(J[1], J[0]); path.append([round(float(z), 3) for z in (A[0]*np.cos(w)+A[1]*np.sin(w), -A[0]*np.sin(w)+A[1]*np.cos(w))])
    f = np.array(L[-1][:0:-1]+L[1]); c = len(L[-1])-1; y = smooth(f, c, SM*4); q = classify(y, c, .25)
    return name, 'ias15', dict(quasi_now=bool(q), years_back=q and round(q['back']), years_ahead=q and round(q['ahead']), nearest_to_jupiter_au=round(float(d), 2), path=path)

def figure(R):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    ink, soft, bg = '#0b0b0b', '#52514e', '#fcfcfb'; plt.rcParams['font.family'] = 'DejaVu Sans'
    fig, x = plt.subplots(figsize=(6.4, 6.6), facecolor=bg)
    for n, col in (('2022 LQ7', '#2a78d6'),):
        p = np.array(R[n]['ias15']['path']); x.set_facecolor(bg); t = np.linspace(0, 2*np.pi, 300)
        x.plot(5.2*np.cos(t), 5.2*np.sin(t), color='#d5d4cf', lw=1); x.plot(p[:, 0], p[:, 1], color=col, lw=1, alpha=.75)
        x.plot(0, 0, 'o', color='#eda100', ms=11, mec=bg, mew=2); x.plot(5.2, 0, 'o', color=ink, ms=10, mec=bg, mew=2)
        x.annotate('Sun', (0, 0), (0, -13), textcoords='offset points', ha='center', va='top', color=ink, fontsize=10)
        x.annotate('Jupiter', (5.2, 0), (0, 10), textcoords='offset points', ha='center', color=ink, fontsize=10, bbox=dict(fc=bg, ec='none', pad=1, alpha=.85))
        x.set_title(n, color=ink, fontsize=13, loc='left'); x.set_aspect('equal'); x.set_xlim(-9.5, 9.5); x.set_ylim(-9.5, 9.5)
        x.tick_params(colors=soft, labelsize=9, length=0); x.set_xlabel('Distance from the Sun (times Earth\'s distance)', color=soft, fontsize=9)
        for s in x.spines.values(): s.set_visible(False)
    fig.text(.5, .015, '150 years of the path from 2022, turning with Jupiter so that\nJupiter stays put. The grey ring is Jupiter\'s distance.', ha='center', color=soft, fontsize=9.5)
    fig.tight_layout(rect=(0, .07, 1, 1)); fig.savefig(os.path.join(H, 'figure.png'), dpi=130, facecolor=bg)

if __name__ == '__main__':
    for n in BODIES: orbit(n)
    R = {n: {} for n in BODIES}
    with Pool(4, maxtasksperchild=1) as p:
        for n, kd, r in p.imap_unordered(job, [(n, kd) for kd in ('ias15', 'clones', 'clones_10x_errors', 'jupiter_massless') for n in BODIES], chunksize=1): R[n][kd] = r
    json.dump({n: {a: ({x: y for x, y in b.items() if x != 'path'}) for a, b in v.items()} for n, v in R.items()}, open(os.path.join(H, 'results.json'), 'w'), indent=1); figure(R)
    print(open(os.path.join(H, 'results.json')).read())
