"""A second long run, written apart from swing.py: other planet masses, other copies (from forecast.py's own fits), another rule for the beginning.
usage: python3 second.py "with both, A" 100 table.csv      needs numpy, rebound and forecast.py with its states.json
Rule: the state ends at the last pass through Jupiter's longitude that is followed (further back) by 500 years without a pass."""
import json, math, sys
import numpy as np, rebound
from forecast import MU, T0, body
y, C = (np.array(q) for q in json.load(open("states.json"))[sys.argv[1]]); n = int(sys.argv[2]); scale = np.array([1e-4] * 3 + [1e-6] * 3)
val, vec = np.linalg.eigh(C / np.outer(scale, scale)); Y = y + ((vec * np.sqrt(np.maximum(val, 0))) @ np.random.default_rng(5).normal(size=(6, n))).T * scale; Y[0] = y
def join(*b): m = sum(MU[q] for q in b); return m, sum(MU[q] * body(q, T0, True) for q in b) / m
s = rebound.Simulation(); s.G = 1.
for b in ((10, 1), (2,), (399, 301), (4,), (5,), (6,), (7,), (8,)): m, p = join(*b); s.add(m=m, x=p[0], y=p[1], z=p[2], vx=p[3], vy=p[4], vz=p[5])   # Mercury goes into the Sun, the Moon into the Earth
s.N_active = 8; m0 = s.particles[0].m
for v in Y: s.add(m=0., x=v[0], y=v[1], z=v[2], vx=v[3], vy=v[4], vz=v[5])
s.integrator = "ias15"; s.dt = -5.; e = math.radians(84381.448 / 3600); R = np.array([[1, 0, 0], [0, math.cos(e), math.sin(e)], [0, -math.sin(e), math.cos(e)]])
def longitude(r, v, mu):
    r, v = r @ R.T, v @ R.T; d = np.linalg.norm(r, axis=1); h = np.cross(r, v); a = 1 / (2 / d - (v * v).sum(1) / mu); ev = np.cross(v, h) / mu - r / d[:, None]; e = np.linalg.norm(ev, axis=1); O = np.arctan2(h[:, 0], -h[:, 1]); N = np.stack([np.cos(O), np.sin(O), 0 * O], 1)
    w = np.arctan2((np.cross(N, ev) * h).sum(1) / np.linalg.norm(h, axis=1), (N * ev).sum(1)); E = np.arctan2((r * v).sum(1) / np.sqrt(mu * a), 1 - d / a); return np.degrees(O + w + E - e * np.sin(E))
T = np.arange(0, 10000.1, 4.); G = np.zeros((len(T), n)); P, V = np.zeros((s.N, 3)), np.zeros((s.N, 3))
for k, t in enumerate(T): s.integrate(-t * 365.25); s.serialize_particle_data(xyz=P, vxvyvz=V); r, v = P - P[0], V - V[0]; G[k] = (longitude(r[8:], v[8:], m0) - longitude(r[4:5], v[4:5], m0 + MU[5]) + 180) % 360 - 180
rows = []
for g in G.T:
    last = 0
    for k in np.nonzero((g[:-1] * g[1:] <= 0) & (abs(g[:-1] - g[1:]) < 180))[0]:
        if T[k] - T[last] > 500: break
        last = k
    if T[last] > 9500: rows.append((10000, "still in the state", "", "")); continue
    q = g[last + 30:last + 330]; kind = "behind Jupiter" if (q < 0).all() and q.min() > -179 else "ahead of Jupiter" if (q > 0).all() and q.max() < 179 else "other"; rows.append((int(T[last]), kind, round(q.min()), round(q.max())))
open(sys.argv[3], "w").write("copy,years,before,least_degrees,most_degrees\n" + "".join("%d,%s,%s,%s,%s\n" % (i, *r) for i, r in enumerate(rows)))
b = np.array([r[0] for r in rows]); near = G[T <= 300]
print(sys.argv[1], "| copies", n, "| angle from Jupiter in the last 300 years: %.0f to %.0f degrees, every copy passes Jupiter's longitude at least %d times" % (near.min(), near.max(), min(((g[:-1] * g[1:] <= 0) & (abs(g[:-1] - g[1:]) < 180)).sum() for g in near.T)))
print("  began less than 4,250 years ago: %d (least %d), earlier within the run: %d, still in the state 10,000 years ago: %d, middle %d" % ((b < 4250).sum(), b.min(), ((b >= 4250) & (b < 10000)).sum(), (b == 10000).sum(), np.median(b)))
print("  before that:", {k: sum(r[1] == k for r in rows) for k in ("behind Jupiter", "ahead of Jupiter", "other")})
