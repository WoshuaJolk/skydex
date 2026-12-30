"""Colour of the eclipse, orbit timing, masses and radius for sops-ig-6-eclipses.md, from Gaia DR4 epoch data.
Needs numpy and scipy. Takes under a minute."""
import csv, os
import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(HERE, n))))
P, TM, TE = 387.279, 2461473.3, 1.0   # plate ephemeris from verify.py
rng = np.random.default_rng(0)
# 1. velocities: when is the giant in front?
V = rd("gaia_velocities.csv"); t, v, e = (np.array([float(r[k]) for r in V]) for k in ("jd", "rv_km_s", "rv_error"))
s = np.hypot(e, .3)
def rv(p, t):
    Q, tp, K, ec, w, g = p; M = 2 * np.pi * (t - tp) / Q; E = M.copy()
    for _ in range(40): E = M + ec * np.sin(E)
    nu = 2 * np.arctan2(np.sqrt(1 + ec) * np.sin(E / 2), np.sqrt(1 - ec) * np.cos(E / 2))
    return g + K * (np.cos(nu + w) + ec * np.cos(w))
def front(p):
    Q, tp, K, ec, w, g = p; n = 1.5 * np.pi - w
    E = 2 * np.arctan2(np.sqrt(1 - ec) * np.sin(n / 2), np.sqrt(1 + ec) * np.cos(n / 2))
    T = tp + Q / 2 / np.pi * (E - ec * np.sin(E)); return T + round((2457988 - T) / Q) * Q
bd = ([370, 2457000, 1, 0, -20, -200], [405, 2458600, 60, .7, 20, 200]); sc = [1, 10, 1, .05, .3, 1]
fit = lambda j, p: least_squares(lambda q: (rv(q, t[j]) - v[j]) / s[j], p, bounds=bd, x_scale=sc)
al = np.arange(len(t))
b = min((fit(al, [P, 2457600 + d, 18, .1, w, v.mean()]) for d in range(0, 390, 60) for w in (0, 2, 4)), key=lambda r: r.cost).x
B = [fit(rng.integers(0, len(t), len(t)), b).x for _ in range(60)]; F = np.array([front(q) for q in B])
TG, SG = front(b), F.std()
print(f"{len(t)} Gaia velocities: period {b[0]:.1f} d, K {b[2]:.2f} +- {np.std([q[2] for q in B]):.2f} km/s, e {b[3]:.3f}, scatter {np.std(rv(b, t) - v):.2f} km/s")
print(f"giant in front JD {TG:.1f} +- {SG:.1f}; plates give {TM - 9 * P:.1f} +- 2.5")
def cat(Q, tp, ec, w):
    A = np.array([np.ones_like(t), rv([Q, tp, 1, ec, np.radians(w), 0], t)]).T; k = np.linalg.lstsq(A, v, rcond=None)[0]; return (v - A @ k).std()
for n, o in (("main Gaia orbit, nss_two_body_orbit SB1", (387.4961, 2457936.875 + 88.3193, .013107, 303.1637)), ("rougher Gaia orbit, rvs_two_body_orbit", (388.7862, 2457936.875 - 94.3395, .10697, 132.91))):
    q = [o[0], o[1], 1, o[2], np.radians(o[3]), 0]; print(f"{n} (P {o[0]:.2f} d): giant in front JD {front(q):.1f}, scatter {cat(*o):.2f} km/s")
# 2. colour in and out of eclipse
R = [r for r in rd("gaia_photometry.csv") if r["BP"] and r["RP"]]
T = np.array([float(r["jd"]) for r in R]); d = np.round(T); D = np.unique(d)
T, G, BP, RP = (np.array([np.mean([float(r[k]) for r, q in zip(R, d) if q == u]) for u in D]) for k in ("jd", "G", "BP", "RP"))
x = (T - TM + P / 2) % P - P / 2; c = BP - RP; i = abs(x) < 15
cy = np.unique(np.round((T[i] - TM) / P)); print(f"{i.sum()} Gaia visits within 15 d of mid-eclipse, in {len(cy)} different eclipses, JD {T[i].min():.0f} to {T[i].max():.0f}")
print(f"BP-RP in eclipse {c[i].min():.3f} to {c[i].max():.3f}; {np.sum(abs(x) > 18.5)} visits outside {c[abs(x) > 18.5].min():.3f} to {c[abs(x) > 18.5].max():.3f}")
def depth(m, nh, j):
    ph = 2 * np.pi * x[j] / P; A = [np.ones(len(j))] + [f(k * ph) for k in range(1, nh + 1) for f in (np.cos, np.sin)] + [np.clip((20.7 - abs(x[j])) / 5, 0, 1)]
    return np.linalg.lstsq(np.array(A).T, m[j], rcond=None)[0][-1]
for n, m in (("BP", BP), ("G", G), ("RP", RP)):
    print(n, "eclipse depth:", "; ".join(f"{depth(m, nh, np.arange(len(m))):.3f} +- {np.std([depth(m, nh, rng.integers(0, len(m), len(m))) for _ in range(400)]):.3f} ({nh}-term wave)" for nh in (2, 3)))
# 3. masses and radius, giant assumed 1 to 2.5 Msun
K = np.array([q[2] for q in B]); inc = np.radians(np.clip(rng.normal(83.63, 1.22, 4000), 78, 90)); W = rng.normal(36.3, .6, 4000)
for M1 in (1., 1.5, 2., 2.5):
    f = 1.0361e-7 * b[2] ** 3 * P * (1 - b[3] ** 2) ** 1.5 / np.sin(np.median(inc)) ** 3
    m2 = np.linspace(.1, 8, 80000); M2 = m2[np.argmin(abs(m2 ** 3 / (M1 + m2) ** 2 - f))]
    a = 4.2083 * (M1 + M2) ** (1 / 3) * P ** (2 / 3); th = np.pi * W / P
    r = np.sqrt(np.sin(th) ** 2 * np.sin(inc) ** 2 + np.cos(inc) ** 2); q = M1 / M2; L = .49 * q ** (2 / 3) / (.6 * q ** (2 / 3) + np.log(1 + q ** (1 / 3)))
    print(f"giant {M1} Msun: companion {M2:.2f} Msun, separation {a:.0f} Rsun, giant radius {np.median(r) * a:.0f} +- {r.std() * a:.0f} Rsun, {np.median(r) / L:.2f} of its Roche lobe")
with open(os.path.join(HERE, "gaia_folded.csv"), "w", newline="") as h:
    w = csv.writer(h); w.writerow(["days", "bp_rp"]); [w.writerow([f"{a:.1f}", f"{b:.3f}"]) for a, b in sorted(zip(x, c))]
# 4. next eclipse: plates and velocities together (plate errors at the two dates are almost the same error; velocity timing given +-1 d)
S = np.array([[2.5 ** 2, .98 * 2.5 * 2.7], [.98 * 2.5 * 2.7, 2.7 ** 2]]); g = S[1, 0] / (S[0, 0] + max(SG, 1.) ** 2)
J = TM + g * (TG - (TM - 9 * P)); print(f"next mid-eclipse JD {J:.1f} +- {np.sqrt(S[1, 1] - g * S[1, 0]):.1f}")
# 5. giant radius from its brightness and colour (V 9.30, 2MASS K 4.06, van Belle 1999 relation, parallax 1.01 to 1.07 mas)
an = 10 ** (.669 + .223 * (9.30 - 4.06) - 9.30 / 5); print(f"angular size {an:.2f} mas: radius {107.5 * an / 1.07:.0f} to {107.5 * an / 1.01:.0f} Rsun")
