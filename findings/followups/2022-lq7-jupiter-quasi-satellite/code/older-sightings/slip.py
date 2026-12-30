"""The page's own programs (findings/code/2022-lq7-jupiter-quasi-satellite/, unchanged) with start values made for two different solar masses.
usage: python3 slip.py > slip.txt      needs numpy, rebound, jplephem, naif-de440. About five minutes.
"as on the page": start values for the Sun alone, long run with a Sun that also holds the four inner planets.
"one mass": the same places and speeds, but the start values made for the heavier Sun. "own bodies": the inner planets run as bodies of their own."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); PAGE = os.path.join(HERE, "..", "..", "..", "..", "code", "2022-lq7-jupiter-quasi-satellite"); sys.path.insert(0, PAGE); sys.dont_write_bytecode = True
import qs_screen as S, analyze as A
HEAVY = 1 + sum(1 / m for m in S.IM[:4]); fold = S.make_sim

def apart(planet, epoch):
    """Sun and all eight planets as bodies of their own"""
    s = S.rebound.Simulation(); s.G = S.k ** 2
    for b in [10] + list(range(1, 9)): r, v = S.state(b, epoch); s.add(m=1 if b == 10 else 1 / S.IM[b - 1], x=r[0], y=r[1], z=r[2], vx=v[0], vy=v[1], vz=v[2])
    s.N_active = s.N; return s, 5

def elements(r, v, mass):
    mu = S.k ** 2 * mass; R = np.linalg.norm(r); h = np.cross(r, v); H = np.linalg.norm(h); ev = np.cross(v, h) / mu - r / R; e = np.linalg.norm(ev); O = np.arctan2(h[0], -h[1]); n = np.array([np.cos(O), np.sin(O), 0]); m = np.cross(h / H, n); w = np.arctan2(ev @ m, ev @ n); f = np.arctan2(r @ m, r @ n) - w
    E = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(f / 2), np.sqrt(1 + e) * np.cos(f / 2)); return 1 / (2 / R - v @ v / mu), e, np.arccos(h[2] / H), O, w, E - e * np.sin(E)

def place(el):
    """place and speed that belong to start values for the Sun alone"""
    s = S.rebound.Simulation(); s.G = S.k ** 2; s.add(m=1.); S.add(s, *el); p = s.particles[1]; return np.array([p.x, p.y, p.z]), np.array([p.vx, p.vy, p.vz])

def run(name, epoch, els, step=20, how="whfast"):
    u, c = S.track("jupiter", epoch, els, 10000, step, 1, how); q = [S.classify(S.smooth(x, c, 24), c, 1) for x in u]; g = [x for x in q if x]; p = lambda k: " ".join("%d" % round(x) for x in np.percentile([x[k] for x in g], [0, 5, 50, 95, 100]))
    print("%-42s | copies %d, quasi-satellites now %d | years back (least, 5, 50, 95 in 100, most): %s | ahead: %s" % (name, len(els), len(g), p("back"), p("ahead")), flush=True)

epoch, old = A.clones(A.orbit("2022 LQ7"), 200); P = [place(e) for e in old]; new = [elements(r, v, HEAVY) for r, v in P]
print("orbit of 2022: a %.6f for the Sun alone, %.6f for the heavier Sun, difference %.6f, error of a %.6f, speed too high by %.2f millionths" % (old[0][0], new[0][0], new[0][0] - old[0][0], np.std([e[0] for e in old]), (HEAVY ** .5 - 1) * 1e6), flush=True)
run("orbit of 2022, as on the page", epoch, old); run("orbit of 2022, one mass", epoch, new)
Z = json.load(open(os.path.join(HERE, "orbit.json"))); epoch = Z["epoch_jd_tdb"]; r0, v0 = S.state(10, epoch); X = np.array(Z["state_au_au_per_day"]) + np.vstack([np.zeros(6), np.random.default_rng(7).standard_normal((199, 6)) @ np.array(Z["error_steps"])]); P = [(S.Rx @ y[:3] - r0, S.Rx @ y[3:] - v0) for y in X]
run("new orbit, as on the page", epoch, [elements(r, v, 1.) for r, v in P]); run("new orbit, one mass", epoch, [elements(r, v, HEAVY) for r, v in P])
S.make_sim = apart; run("new orbit, inner planets as own bodies", epoch, [elements(r, v, 1.) for r, v in P[:40]], 5, "ias15")
