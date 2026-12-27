"""How far from the Sun is Neptune if a long run starts from the approximate planet formulas in ERFA, which Astropy uses as its 'builtin' ephemeris?
Prints Neptune's mean distance over 300,000 years for several start dates. Start positions from JPL DE440 give 30.065 au.   uv run --with "rebound<5,numpy,pyerfa" python old_formulas.py"""
import csv
import numpy as np, erfa, rebound
from run import elements
P = np.array([[float(v) for v in r[1:]] for r in list(csv.reader(open('planets.csv')))[1:]]); m = P[:, 0]*365.25**2; g = {1: 4.9125e-11, 2: 7.2435e-10, 3: 8.997e-10, 4: 9.5495e-11}
def start(jd):
    h, b = erfa.epv00(jd, 0.); s = np.concatenate([b['p']-h['p'], b['v']-h['v']]); f = lambda k: np.concatenate([b['p'], b['v']]) if k == 3 else s+np.concatenate([erfa.plan94(jd, 0., k)[c] for c in 'pv'])
    return np.array([((P[0, 0]-sum(g.values()))*s+sum(g[k]*f(k) for k in g))/P[0, 0]]+[f(k) for k in (5, 6, 7, 8)])
def mean_distance(Z):
    Z = Z.copy(); Z[:, 3:] *= 365.25; Z -= (m[:, None]*Z).sum(0)/m.sum(); s = rebound.Simulation(); X = np.zeros((5, 3)); V = np.zeros((5, 3)); A = []
    for k in range(5): s.add(m=m[k], x=Z[k, 0], y=Z[k, 1], z=Z[k, 2], vx=Z[k, 3], vy=Z[k, 4], vz=Z[k, 5])
    s.integrator = 'whfast'; s.dt = .5; s.ri_whfast.safe_mode = 0; s.ri_whfast.corrector = 11
    for t in np.linspace(0, 3e5, 3001): s.integrate(t, exact_finish_time=0); s.synchronize(); s.serialize_particle_data(xyz=X, vxvyvz=V); A.append(elements(X-(m[:, None]*X).sum(0)/m.sum(), V-(m[:, None]*V).sum(0)/m.sum(), m.sum())[4, 0])
    return np.mean(A)
print(f'JPL DE440, 2025-11-21: {mean_distance(P[:, 1:]):.3f} au')
for jd, d in ((2455197.5, '2010-01-01'), (2459000.5, '2020-05-31'), (2459983.5, '2023-02-08'), (2460400.5, '2024-03-31'), (2461000.5, '2025-11-21'), (2461200.5, '2026-06-09')): print(f"approximate formulas, {d}: {mean_distance(start(jd)):.3f} au", flush=True)
