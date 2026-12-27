"""Neptune resonance test. Reads states.json (Sun with the inner planets, Jupiter, Saturn, Uranus, Neptune; then the best-fit orbit
and 10 orbits drawn from the fit covariance; barycentric ecliptic J2000, au and au/day, masses as GM).
Usage: python3 resonance.py [million years, default 1]. Needs rebound and numpy."""
import json, os, sys, numpy as np, rebound
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(os.path.join(H, 'states.json')))
Myr = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0; p, q = D['resonance']          # Neptune makes p turns while the object makes q
s = rebound.Simulation(); s.integrator = 'whfast'; s.dt = 180.0; s.ri_whfast.safe_mode = 0
for m, x, y, z, vx, vy, vz in D['states']: s.add(m=m, x=x, y=y, z=z, vx=vx, vy=vy, vz=vz)
s.N_active = 5; s.move_to_com(); n = int(1000 * Myr); k = len(D['states']) - 5; phi = np.zeros((n, k))
for i, T in enumerate(np.linspace(0, Myr * 365.25e6, n)):
    s.integrate(T, exact_finish_time=0); s.synchronize(); c = s.com(); N = s.particles[4].orbit(primary=s.particles[0])
    for j in range(k):
        o = s.particles[5 + j].orbit(primary=c); phi[i, j] = (p * o.l - q * N.l - (p - q) * o.pomega) % (2 * np.pi)
for j in range(k):
    W = []
    for b in np.array_split(phi[:, j], max(1, round(2 * Myr))):                         # windows of 0.5 Myr
        h = np.sort(b); g = np.diff(np.r_[h, h[0] + 2 * np.pi]); a = g.argmax(); W.append((np.degrees(g[a]), np.degrees(h[a] + g[a] / 2 + np.pi) % 360))
    W = np.array(W); print('best fit' if j == 0 else f'clone {j:2d}', f'librates in {(W[:, 0] > 20).sum()} of {len(W)} windows, centre {np.median(W[:, 1]):.0f} deg, half-width {180 - np.median(W[:, 0]) / 2:.0f} deg')
