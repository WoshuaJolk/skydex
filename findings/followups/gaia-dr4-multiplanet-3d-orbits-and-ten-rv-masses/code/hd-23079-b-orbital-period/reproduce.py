"""HD 23079 b: one closed orbit fitted to 70 Gaia DR4 passes at a held period, at 626 and at 735.74 days.  Needs Python 3 and numpy.
  python3 reproduce.py     fits the star, sums up the planted copies in the table, and writes period-scan.csv (a few seconds)
hd23079-passes.csv   one row per Gaia pass, averaged from the public DR4 epoch astrometry: barycentric time (JD), scan angle (radians),
                     parallax factor, error (mas), position along the scan (mas)
planted-copies.csv   what the same fit gave for planted orbits: in made-up noise on these passes, and in the real positions of 100 other
                     stars of like brightness and colour that Gaia lists as single.
                     Kind 'control' = an orbit planted with the listed tilt and size; kind 'error bars' = the best orbit of this star planted again
period-scan.csv      strength of the best orbit at each period, eccentricity 0.073
Strength = (70 - 9) ln(rest without the orbit / rest with it).  Size = half the long axis of the star's own orbit (mas).
Not fitted: the star's speeds.  Mass: star of 1.10 Suns at 33.54 parsecs, errors of both left out."""
import csv, math, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
d = np.loadtxt(os.path.join(HERE, "hd23079-passes.csv"), delimiter=",", skiprows=1)
T0, YEAR, PLX, STAR, JUP = 2457936.875, 365.25, 1000 / 33.54, 1.10, 1 / 1047.57
ORBITS = {"735.74": (735.74, 0.07348), "626": (626.0, 0.02)}          # period (days), eccentricity: Delisle et al. 2025; the parent entry
t, psi, plx, err, y = d.T; s, c = np.sin(psi), np.cos(psi); yr = (t - T0) / YEAR
BASE = np.column_stack([s, c, yr * s, yr * c, plx])                   # place, motion, parallax
JITTER = np.r_[0, np.geomspace(0.004, 3, 24)]                         # extra noise tried (mas)
def shapes(P, e):
    out = []; n = 16 if e < 0.05 else 24
    for k in range(n):
        M = 2 * np.pi * (t - T0 - k / n * P) / P; M = np.mod(M + np.pi, 2 * np.pi) - np.pi; E = M + e * np.sin(M)
        for _ in range(60): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        X, Y = np.cos(E) - e, math.sqrt(1 - e * e) * np.sin(E); out.append(np.column_stack([X * c, X * s, Y * c, Y * s]))
    return out
def rest(A, v, w): r = v * w; return r - (A * w[:, None]) @ np.linalg.lstsq(A * w[:, None], r, rcond=None)[0]
def jitter(A, v):
    L = [(rest(A, v, (err**2 + j * j)**-.5)**2).sum() + np.log(err**2 + j * j).sum() for j in JITTER]; return JITTER[int(np.argmin(L))]
def fit(v, S):
    j = jitter(BASE, v)
    for i in range(4):
        w = (err**2 + j * j)**-.5; c1 = [(rest(np.hstack([BASE, K]), v, w)**2).sum() for K in S]; k = int(np.argmin(c1))
        if i < 3: j = jitter(np.hstack([BASE, S[k]]), v)
    A, B, F, G = np.linalg.lstsq(np.hstack([BASE, S[k]]) * w[:, None], v * w, rcond=None)[0][-4:]
    u = (A * A + B * B + F * F + G * G) / 2; q = A * G - B * F; a = math.sqrt(u + math.sqrt(max(u * u - q * q, 0)))
    return (len(v) - 9) * math.log((rest(BASE, v, w)**2).sum() / c1[k]), a, math.degrees(math.acos(max(-1, min(1, q / a / a)))), j
def mass(a, P):
    m = 0.
    for _ in range(60): m = a / PLX * (STAR + m)**(2 / 3) / (P / YEAR)**(2 / 3)
    return m / JUP
if __name__ == "__main__":
    for name, (P, e) in ORBITS.items():
        S, a, i, j = fit(y, shapes(P, e)); print(f"period held at {name} days: strength {S:.1f}, size {a:.3f} mas, tilt {i:.1f} degrees, mass {mass(a, P):.2f} Jupiters, extra noise {j:.3f} mas")
    sini = 54.386 * 735.74 * 86400 * math.sqrt(1 - 0.07348**2) / 2 / math.pi / 1.495978707e11 * PLX
    f = fit(y, shapes(*ORBITS["735.74"])); low = f[1] * math.sin(math.radians(f[2])); print(f"size x sin(tilt) that the speeds ask for at 735.74 days: {sini:.3f} mas; from the fit above: {low:.3f}")
    R = list(csv.DictReader(open(os.path.join(HERE, "planted-copies.csv"), encoding="utf8")))
    for key in sorted({(r["kind"], r["planted_period_days"], r["planted_tilt_deg"], r["noise"]) for r in R}):
        L = [r for r in R if (r["kind"], r["planted_period_days"], r["planted_tilt_deg"], r["noise"]) == key]; a0 = float(L[0]["planted_size_mas"]); a = np.array([float(r["found_size_mas"]) for r in L]); i = np.array([float(r["found_tilt_deg"]) for r in L]); m = np.array([mass(x, float(key[1])) for x in a]); q = lambda x: "%.4g (%.4g to %.4g)" % tuple(np.quantile(x, [.5, .16, .84]))
        print(f"{key[0]}, {key[1]} days, tilt {float(key[2]):.0f}, size {a0:.3f}, {key[3]}: {len(L)} copies, found size {q(a)}, tilt {q(i)}, mass {q(m)}, within 25 % and 15 degrees {100 * np.mean((abs(a / a0 - 1) <= .25) & (abs(i - float(key[2])) <= 15)):.0f} in 100" + (f", size x sin(tilt) as low as this star's in {100 * np.mean(a * np.sin(np.radians(i)) <= low):.0f} in 100" if key[0] == "control" else ""))
    w = 1 / err; r0 = (rest(BASE, y, w)**2).sum(); grid = np.unique(np.r_[np.geomspace(400, 1300, 180), 626, 735.74])
    C = [(61 * math.log(r0 / min((rest(np.hstack([BASE, K]), y, w)**2).sum() for K in shapes(P, 0.07348))), P) for P in grid]
    print("period scan with eccentricity 0.073: best %.1f at %.0f days" % max(C), "| at 626 days %.1f, at 735.74 days %.1f" % tuple(next(v for v, P in C if P == p) for p in (626, 735.74)))
    with open(os.path.join(HERE, "period-scan.csv"), "w") as f: f.write("period_days,strength\n" + "".join(f"{P:.2f},{v:.2f}\n" for v, P in C))
