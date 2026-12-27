"""Follows copies of the orbit with REBOUND (WHFast, half-year steps) and asks whether the resonant angle stays confined.
quick check, about two minutes:  python run.py            best orbit and four copies, 10 million years, compared with results.csv
full run:                        python run.py <run>      the runs are listed in RUNS below; results are appended to results.csv
Rule fixed before the runs: a copy is LOCKED if the angle p*L - q*L_Neptune - (p-q)*(longitude of perihelion) never visits a range of at least 60 degrees."""
import sys, csv, json, os, time
import numpy as np, rebound
B = json.load(open('body.json')); p, q = B['p'], B['q']; YR = 365.25; HEAD = 'run,copy,a_start_au,locked,empty_range_deg,centre_deg,a_mean_au,a_min_au,a_max_au,q_min_au,q_max_au,i_min_deg,i_max_deg,windows_locked,a_last_au\n'
#        case, copies, Myr, options
RUNS = {'forward': ('all', 100, 10, {}), 'backward': ('all', 100, -10, {}), 'long': ('all', B.get('long_copies', 10), 100, {}), 'other_method': ('all', 5, 10, dict(method='ias15')),
        'neptune_massless': ('all', 20, 10, dict(neptune=0.)), 'old_planet_formulas': ('all', 20, 10, dict(old=True)), 'mpc_only': ('mpc', 50, 10, {}), 'remeasured': ('remeasured', 50, 10, {}),
        'longer': ('all', 25, 200, {}), 'shifted': ('shift', 0, 10, {}), 'random': ('random', 300, 10, {})}

def elements(R, V, mu):
    rn = np.sqrt((R*R).sum(1)); h = np.cross(R, V); hn = np.sqrt((h*h).sum(1)); a = 1/(2/rn-(V*V).sum(1)/mu); ev = np.cross(V, h)/mu-R/rn[:, None]; e = np.sqrt((ev*ev).sum(1)); i = np.arccos(h[:, 2]/hn)
    O = np.arctan2(h[:, 0], -h[:, 1]); N = np.stack([np.cos(O), np.sin(O), 0*O], 1); w = np.arctan2((np.cross(N, ev)*h).sum(1)/hn, (N*ev).sum(1)); s = (R*V).sum(1)/np.sqrt(mu*abs(a)); E = np.arctan2(s, 1-rn/a)
    return np.stack([a, e, i, E-s, O, w], 1)       # au, -, rad: mean anomaly, node, argument of perihelion

def state(a, e, i, M, O, w, mu):
    E = M
    for _ in range(200): E -= (E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n = np.sqrt(mu/a**3); s = np.sqrt(1-e*e); r = a*np.array([np.cos(E)-e, s*np.sin(E), 0]); v = a*n/(1-e*np.cos(E))*np.array([-np.sin(E), s*np.cos(E), 0])
    z = lambda t: np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1]]); x = lambda t: np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]]); Q = z(O)@x(i)@z(w); return np.concatenate([Q@r, Q@v])

def old_planets(P):
    """the approximate planet formulas behind Astropy's 'builtin' ephemeris (Simon et al. 1994, as coded in ERFA)"""
    import erfa
    jd = 2461000.5; h, b = erfa.epv00(jd, 0.); s = np.concatenate([b['p']-h['p'], b['v']-h['v']]); g = {1: 4.9125e-11, 2: 7.2435e-10, 3: 8.997e-10, 4: 9.5495e-11}; m = P[0, 0]; sun = m-sum(g.values()); x = sun*s
    pv = lambda k: np.concatenate([b['p'], b['v']]) if k == 3 else s+np.concatenate([erfa.plan94(jd, 0., k)[c] for c in 'pv'])
    P = P.copy(); P[0, 1:] = (x+sum(g[k]*pv(k) for k in g))/m
    for j, k in enumerate((5, 6, 7, 8)): P[j+1, 1:] = pv(k)
    return P

def widest_gap(x):
    s = np.sort(x % 360, 0); d = np.vstack([np.diff(s, axis=0), s[:1]+360-s[-1:]]); k = d.argmax(0); g = d.max(0); return g, (s[(k+1) % len(s), np.arange(s.shape[1])]+(360-g)/2) % 360

def follow(case, n, myr, neptune=1., old=False, method='whfast', keep=None):
    P = np.array([[float(v) for v in r[1:]] for r in list(csv.reader(open('planets.csv')))[1:]]); P = old_planets(P) if old else P; m = P[:, 0]*YR**2
    S = lambda c: np.array([[float(v) for v in r[2:8]] for r in csv.reader(open('starts.csv')) if r[0] == c])
    base = S('all') if case in ('shift', 'random') else S(case)[:n]; Z = np.vstack([P[:, 1:], base]); Z[:, 3:] *= YR
    Z -= (m[:, None]*Z[:5]).sum(0)/m.sum(); L = (m[:, None]*np.cross(Z[:5, :3], Z[:5, 3:])).sum(0); z = L/np.linalg.norm(L); x = np.cross([0, 0, 1.], z); x /= np.linalg.norm(x); Q = np.array([x, np.cross(z, x), z])
    Z = np.hstack([Z[:, :3]@Q.T, Z[:, 3:]@Q.T]); mu = m.sum(); tag = None
    if case in ('shift', 'random'):       # controls made from the best orbit
        rng = np.random.default_rng(5); E = elements(Z[5:, :3], Z[5:, 3:], mu); T = []; tag = []
        if case == 'shift':
            for d in (-.5, -.3, -.2, -.1, -.05, .05, .1, .2, .3, .5):
                for k in range(10): e = E[k].copy(); e[0] += d; T.append(e); tag.append(f'{d:+.2f}')
        else:
            for k in range(n): T.append([E[0, 0]+rng.uniform(-1.5, 1.5), E[0, 1], E[0, 2], *rng.uniform(0, 2*np.pi, 3)])
        Z = np.vstack([Z[:5], [state(*e, mu) for e in T]])
    m = m*np.array([1, 1, 1, 1, neptune]); mu = m.sum(); sim = rebound.Simulation(); sim.G = 1.
    for k, y in enumerate(Z): sim.add(m=m[k] if k < 5 else 0., x=y[0], y=y[1], z=y[2], vx=y[3], vy=y[4], vz=y[5])
    sim.N_active = 5; sim.integrator = method; sim.dt = .5*np.sign(myr); N = len(Z)
    if method == 'whfast': sim.ri_whfast.safe_mode = 0; sim.ri_whfast.corrector = 11
    X = np.zeros((N, 3)); V = np.zeros((N, 3)); T = np.linspace(0, myr*1e6, 10001); D = np.zeros((len(T), N-1, 6))
    for j, t in enumerate(T):
        sim.integrate(t, exact_finish_time=int(method == 'ias15')); sim.synchronize(); sim.serialize_particle_data(xyz=X, vxvyvz=V)
        D[j] = elements((X-(m[:, None]*X[:5]).sum(0)/mu)[1:], (V-(m[:, None]*V[:5]).sum(0)/mu)[1:], mu)
    W = D[:, 4:]; lam = lambda E: E[..., 3]+E[..., 4]+E[..., 5]; ang = np.degrees(p*lam(W)-q*lam(D[:, 3])[:, None]-(p-q)*(W[..., 4]+W[..., 5])) % 360
    if keep: np.savez_compressed(keep, t=T, angle=ang.astype('f4'), a=W[..., 0], e=W[..., 1], i=np.degrees(W[..., 2]), peri=np.degrees(W[..., 5]) % 360)
    g, c = widest_gap(ang); w = np.array([widest_gap(k)[0] for k in np.array_split(ang, 10)]); peri = W[..., 0]*(1-W[..., 1]); I = np.degrees(W[..., 2]); a = W[..., 0]
    print(f"   Neptune's mean distance {D[:, 3, 0].mean():.3f} au, so {p}:{q} is at {D[:, 3, 0].mean()*(p/q)**(2/3):.2f} au", flush=True)
    return [(tag[k] if tag else k, f'{a[0, k]:.4f}', int(g[k] >= 60), f'{g[k]:.1f}', f'{c[k]:.1f}', f'{a[:, k].mean():.3f}', f'{a[:, k].min():.3f}', f'{a[:, k].max():.3f}', f'{peri[:, k].min():.2f}', f'{peri[:, k].max():.2f}', f'{I[:, k].min():.1f}', f'{I[:, k].max():.1f}', int((w[:, k] >= 60).sum()), f'{a[-1000:, k].mean():.3f}') for k in range(a.shape[1])]

if __name__ == '__main__':
    t0 = time.time()
    if len(sys.argv) == 1:
        R = follow('all', 5, 10); T = {r['copy']: r for r in csv.DictReader(open('results.csv')) if r['run'] == 'forward'}; ok = 1
        for r in R:
            o = T[str(r[0])]; ok &= r[2] == int(o['locked']); print(f"copy {r[0]}: {'locked' if r[2] else 'not locked'} in {p}:{q}, empty range {r[3]} deg (results.csv: {o['empty_range_deg']}), perihelion {r[8]} to {r[9]} au ({o['q_min_au']} to {o['q_max_au']})")
        print('same classes as results.csv' if ok else 'CLASSES DIFFER', f'({time.time()-t0:.0f} s)'); sys.exit(not ok)
    name = sys.argv[1]; c, n, myr, o = RUNS[name]; R = follow(c, n, myr, keep=sys.argv[2] if len(sys.argv) > 2 else None, **o)
    new = not os.path.exists('results.csv'); f = open('results.csv', 'a'); f.write(HEAD if new else ''); f.writelines(','.join(map(str, (name, *r)))+'\n' for r in R); f.close()
    print(f"{B['body']} {name}: {sum(r[2] for r in R)} of {len(R)} locked in {p}:{q} for {myr} million years ({time.time()-t0:.0f} s)")
