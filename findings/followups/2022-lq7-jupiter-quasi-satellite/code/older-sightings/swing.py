"""Follows copies of 2022 LQ7 back or ahead for 10,000 years with REBOUND's IAS15 and lists where its angle from Jupiter turns.
usage: python3 swing.py orbit.json COPIES [ahead] [mercury] [table.csv]      needs numpy, rebound, jplephem, naif-de440. Three to five minutes for 200 copies.
"unbroken" means: from now on back (or ahead), every swing goes through Jupiter's own longitude and never over the far side of the Sun.
"mercury" runs Mercury as a body of its own (three times slower). orbit.json holds the place and speed of the best orbit and six error steps (one standard error each)."""
import json, sys
import numpy as np, rebound, naif_de440
from jplephem.spk import SPK
AU, k = 149597870.7, 0.01720209895
IM = [6023600, 408523.71, 328900.56, 3098708, 1047.3486, 3497.898, 22902.98, 19412.24]   # Sun's mass over the planet's, Mercury to Neptune
eps = np.radians(84381.448 / 3600); R = np.array([[1, 0, 0], [0, np.cos(eps), np.sin(eps)], [0, -np.sin(eps), np.cos(eps)]])
K = SPK.open(naif_de440.de440); Z = json.load(open(sys.argv[1])); t0, n, sign = Z["epoch_jd_tdb"], int(sys.argv[2]), 1 if "ahead" in sys.argv else -1
best, steps = np.array(Z["state_au_au_per_day"]), np.array(Z["error_steps"])
copies = best + np.vstack([np.zeros(6), np.random.default_rng(7).standard_normal((n - 1, 6)) @ steps])

def longitude(p, v):
    """mean longitude in degrees from places and speeds seen from the Sun"""
    r = np.linalg.norm(p, axis=1); h = np.cross(p, v); H = np.linalg.norm(h, axis=1); ev = np.cross(v, h) / k ** 2 - p / r[:, None]; e = np.linalg.norm(ev, axis=1)
    node = np.arctan2(h[:, 0], -h[:, 1]); N = np.stack([np.cos(node), np.sin(node), 0 * node], 1); M = np.cross(h / H[:, None], N)
    w = np.arctan2((ev * M).sum(1), (ev * N).sum(1)); f = np.arctan2((p * M).sum(1), (p * N).sum(1)) - w
    E = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(f / 2), np.sqrt(1 + e) * np.cos(f / 2)); return np.degrees(node + w + E - e * np.sin(E))

def turns(x, least=5.):
    """where the angle turns by at least 5 degrees"""
    out, hi, lo, d = [], 0, 0, 0
    for j in range(1, len(x)):
        if x[j] > x[hi]: hi = j
        if x[j] < x[lo]: lo = j
        if d >= 0 and x[hi] - x[j] > least: out.append(hi); d = -1; lo = hi = j
        elif d <= 0 and x[j] - x[lo] > least: out.append(lo); d = 1; hi = lo = j
    return out

s = rebound.Simulation(); s.G = k ** 2
def state(b): r, v = K[0, b].compute_and_differentiate(t0); return np.array([R @ r / AU, R @ v / AU])
own = "mercury" in sys.argv; sun, mercury = state(10), state(1); first = [(1., sun), (1 / IM[0], mercury)] if own else [(1 + 1 / IM[0], (sun + mercury / IM[0]) / (1 + 1 / IM[0]))]   # Mercury goes into the Sun, both at their common center of mass
for m, (r, v) in first + [(1 / IM[j - 1], state(j)) for j in range(2, 9)]:
    s.add(m=m, x=r[0], y=r[1], z=r[2], vx=v[0], vy=v[1], vz=v[2])
s.N_active = len(first) + 7; J = len(first) + 3
for y in copies: r, v = R @ y[:3], R @ y[3:]; s.add(m=0, x=r[0], y=r[1], z=r[2], vx=v[0], vy=v[1], vz=v[2])
s.move_to_com(); s.testparticle_type = 0; s.integrator = "ias15"; s.dt = float(sign); P = np.empty((s.N, 3)); V = np.empty((s.N, 3)); U = []
for t in np.arange(0, 10001, 2.) * 365.25 * sign: s.integrate(t); s.serialize_particle_data(xyz=P, vxvyvz=V); q = longitude(P[1:] - P[0], V[1:] - V[0]); U.append((q[J + 3:] - q[J - 1]) % 360)
since, before = [], []
for u in np.array(U).T:
    x = np.degrees(np.unwrap(np.radians(u))); x = np.convolve(np.pad(x, (6, 5), "edge"), np.ones(12) / 12, "valid"); x -= 360 * np.round(x[0] / 360); T = [(2 * j, x[j]) for j in turns(x)]; i = 1
    while i < len(T) - 1 and T[i][1] * T[i + 1][1] < 0 and max(abs(T[i][1]), abs(T[i + 1][1])) < 178: i += 1
    since.append(T[i][0]); before.append([round(q[1]) for q in T[i + 1:i + 6]])
o = np.argsort(since); full = [b for b in before if len(b) >= 4]
print("copies", n, "| unbroken swing through Jupiter's longitude for (years): least %d, middle %d, most %d" % (min(since), np.median(since), max(since)))
print("began less than 4,250 years away:", sum(x < 4250 for x in since), "| lasts to the end of the run:", sum(x > 9500 for x in since))
print("of", len(full), "copies whose beginning is seen, turned only between 50 and 100 degrees behind Jupiter before it:", sum(all(-100 < q < -50 for q in b) for b in full), "| ahead of it:", sum(all(50 < q < 100 for q in b) for b in full))
for j in o[:: max(1, n // 10)]: print(since[j], "years; the turns next to that (degrees from Jupiter):", before[j])
for name in sys.argv[3:]:
    if name.endswith(".csv"): open(name, "w").write("copy,years,next_turns_degrees_from_jupiter\n" + "".join("%d,%d,%s\n" % (j, since[j], " ".join(map(str, before[j]))) for j in range(n)))
