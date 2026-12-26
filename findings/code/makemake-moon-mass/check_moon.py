"""Re-derives the numbers of the entry from the attached tables (about a minute): uv run --with numpy,scipy python check_moon.py
The moon runs on a circle around Makemake; geometry (east, north and scan directions, mas per km, light time) is in the tables. Gaia: 6 numbers for Makemake's own orbit round the Sun are always fitted."""
import csv, numpy as np
from scipy.optimize import least_squares
T0 = 2458180.; R = list(csv.DictReader(open('moon_places.csv'))); f = lambda k: np.array([float(r[k]) for r in R]); name = [r['visit'] for r in R]; used = f('used') > 0
t, k, E, N = f('t_tdb'), f('mas_per_km'), f('east_mas'), f('north_mas'); e = np.stack([f('ex'), f('ey'), f('ez')], 1); n = np.stack([f('nx'), f('ny'), f('nz')], 1)
G = np.genfromtxt('gaia_makemake.csv', delimiter=',', names=True); al = np.stack([G['scan_x'], G['scan_y'], G['scan_z']], 1); J = np.stack([G[f'p{i}'] for i in range(1, 7)], 1)
def axes(ra, de):
    a, d = np.radians(ra), np.radians(de); w = np.array([np.cos(d)*np.cos(a), np.cos(d)*np.sin(a), np.sin(d)]); x = np.array([-np.sin(a), np.cos(a), 0]); return w, x, np.cross(w, x)
def moon(p, tt): _, x, y = axes(p[2], p[3]); q = np.radians(p[4]) + 2*np.pi*(tt - T0)/p[1]; return p[0]*(np.cos(q)[:, None]*x + np.sin(q)[:, None]*y)
def miss(p): v = moon(p, t); return (v*e).sum(1)*k - E, (v*n).sum(1)*k - N
def res(p): a, b = miss(p); return np.r_[a[used], b[used]]
def mass(p): return 4*np.pi**2*p[0]**3/(p[1]*86400)**2/6.6743e-20
def gaia(p, sel=slice(None), noise=None, orbit=moon):   # one free number: moon's share of the system mass, if the wobble is the reflex motion; extra noise so that chi2 = degrees of freedom
    A = np.column_stack([J, -(orbit(p, G['t_tdb'])*al).sum(1)*G['mas_per_km']])[sel]; y = G['al_residual_mas'][sel]; v = G['al_error_mas'][sel]**2
    def one(j, A):
        s = np.sqrt(v + j*j); B = A/s[:, None]; c = B.std(0) + 1e-30; b, *_ = np.linalg.lstsq(B/c, y/s, rcond=1e-12); C = np.linalg.pinv((B/c).T @ (B/c), rcond=1e-13); return ((y/s - B/c @ b)**2).sum(), b[-1]/c[-1], C[-1, -1]**.5/c[-1]
    def own(A):
        lo, hi = 0., 50.; dof = len(y) - A.shape[1]
        if one(0, A)[0] < dof: return 0.
        for _ in range(50): m = (lo + hi)/2; lo, hi = (m, hi) if one(m, A)[0] > dof else (lo, m)
        return hi
    j1 = own(A) if noise is None else noise; return *one(j1, A), j1, own(A[:, :6]), one(j1, A[:, :6])[0]
best = {}
for lab, ra, de in (('chosen', 275, -10), ('mirror', 255, -12), ('mirror', 287, 10), ('chosen', 95, 10)):      # all four ways to tilt the circle
    for P in (18.0, 18.02, 18.045, 18.07):
        for L in range(0, 360, 45):
            q = least_squares(res, [23000, P, ra, de, L], x_scale=[500, .003, 3, 3, 5])
            if q.x[0] > 0 and 17.9 < q.x[1] < 18.2: best[round(q.cost, 1), round(q.x[2] % 360), round(q.x[3])] = q
S = sorted(best.values(), key=lambda q: q.cost); p = S[0].x; dof = 2*used.sum() - 5; sc = (2*S[0].cost/dof)**.5; sd = np.sqrt(np.diag(np.linalg.inv(S[0].jac.T @ S[0].jac)))*sc
if abs(p[3]) > 90: p = np.r_[p[:2], p[2] + 180, -180 - p[3] if p[3] < 0 else 180 - p[3], p[4] + 180]
print(f'Hubble, {used.sum()} visits, circular orbit: P {p[1]:.5f} +- {sd[1]:.5f} d, a {p[0]:.0f} +- {sd[0]:.0f} km, pole {p[2] % 360:.2f} {p[3]:+.2f}, scatter {sc:.1f} mas, system mass {mass(p)/1e21:.3f}e21 kg')
seen = []
for q in S:                                 # the same orbit can be written with several angles: list each pole once
    w = axes(q.x[2], q.x[3])[0]; ra, de = np.degrees(np.arctan2(w[1], w[0])) % 360, np.degrees(np.arcsin(w[2]))
    if (round(ra), round(de)) not in seen and len(seen) < 4: seen.append((round(ra), round(de))); print(f'   pole {ra:.0f} {de:+.0f}: P {q.x[1]:.4f} d, a {q.x[0]:.0f} km, scatter {(2*q.cost/dof)**.5:.1f} mas')
a, b = miss(p); print('   miss of every visit (mas):', ', '.join(f'{name[i]}{"" if used[i] else " (not in the fit)"} {np.hypot(a[i], b[i]):.0f}' for i in range(len(t))))
g = gaia(p); M = mass(p); print(f'Gaia, orbit held fixed: share {g[1]:.5f} +- {g[2]:.5f}; extra noise per pass {g[4]:.2f} mas without the moon, {g[3]:.2f} with it; moon {g[1]*M/1e18:.1f} +- {g[2]*M/1e18:.1f}e18 kg; wobble {g[1]*p[0]:.0f} km')
gn = gaia(p, noise=g[4]); print(f'   with the larger noise left in: {gn[1]:.5f} +- {gn[2]:.5f} ({gn[1]/gn[2]:.1f} sigma)')
LI = 18.0431809198483, 23084.014264087928, 1.3222231120632657, .0807645588609099, -.11603171482489616      # orbit of Wentao Li (Skydex makemake-mk2-orbit, parameters.csv): period, radius, node, cos of tilt, longitude at MJD 58184.5 UTC
def li(p, tt):                              # his axes: east, north and line of sight at visit idmg03
    j = name.index('idmg03'); q = p[4] + 2*np.pi*(tt - 2400000.5 - 69.184/86400 - 58184.5)/p[0]; X = np.array([np.cos(p[2]), np.sin(p[2]), 0]); Y = np.array([-np.sin(p[2])*p[3], np.cos(p[2])*p[3], np.sqrt(1 - p[3]**2)])
    return p[1]*(np.cos(q)[:, None]*X + np.sin(q)[:, None]*Y) @ np.stack([e[j], n[j], np.cross(e[j], n[j])])
v = li(LI, t); d = np.hypot((v*e).sum(1)*k - E, (v*n).sum(1)*k - N)[used]; q = gaia(LI, orbit=li); print(f'   with the orbit of W. Li instead: {q[1]:.5f} +- {q[2]:.5f}; our ten places lie {d.min():.0f} to {d.max():.0f} mas from his orbit')
fov = G['field_of_view']; half = G['t_tdb'] < np.median(G['t_tdb'])
for lab, s in (('field of view 1', fov == 1), ('field of view 2', fov != 1), ('first half', half), ('second half', ~half)): q = gaia(p, s); print(f'   {lab}: {q[1]:.5f} +- {q[2]:.5f}')
vis = G['visit']; L = [gaia(p, vis != v)[1] for v in np.unique(vis)]; print(f'   leaving out one visit at a time: {min(L):.5f} to {max(L):.5f}')
def drop(P, dL=(0., 90.)):                  # same plane, free phase, other periods
    s = np.hypot(G['al_error_mas'], g[4]); X = np.stack([(moon([*p[:1], P, p[2], p[3], p[4] + d], G['t_tdb'])*al).sum(1)*G['mas_per_km'] for d in dL], 1)/s[:, None]; Q = np.linalg.qr(J/s[:, None])[0]; X = X - Q @ (Q.T @ X); y = G['al_residual_mas']/s; y = y - Q @ (Q.T @ y); return ((np.linalg.qr(X)[0].T @ y)**2).sum()
F = np.arange(1/100, 1/3, 4e-5); D = np.array([drop(1/x) for x in F]); far = np.abs(F - 1/p[1]) > 1/1900; q = D[far].argmax(); print(f'   chi2 falls by {drop(p[1]):.1f} at the moon\'s period; best other period from 3 to 100 d: {D[far][q]:.1f} at {1/F[far][q]:.2f} d')
F = np.arange(1/19.5, 1/16.7, 2e-6); D = np.array([drop(1/x) for x in F]); print(f'   Gaia alone, near the moon\'s period (same plane, free phase): best at {1/F[D.argmax()]:.3f} d')
ratio = np.median(f('brightness_ratio')[used]); print(f'brightness ratio in Hubble\'s F350LP band {ratio:.6f} = {-2.5*np.log10(ratio):.2f} mag')
for rho in (1000, 1500, 2000, 3000): d = 2*(3*g[1]*M/4/np.pi/rho)**(1/3)/1e3; print(f'   density {rho/1000:.1f} g/cm3: diameter {d:.0f} km, albedo {0.82*ratio*(1430/d)**2:.3f} (Makemake: 1430 km, albedo 0.82)')
u = np.genfromtxt('sun_to_makemake.csv', delimiter=',', names=True); b = np.stack([u['x'], u['y'], u['z']], 1) @ axes(p[2], p[3])[0]; z = np.where(np.diff(np.sign(b)))[0]; s = np.degrees(np.arcsin(b)); lim = np.degrees(np.arcsin((715 + 95)/p[0])); c = u['year'][np.abs(s) < lim]; print('orbit edge-on to the Sun in', u['year'][z].round(1), f'eclipses possible (tilt under {lim:.1f} deg) {c.min():.0f} to {c.max():.0f}')
