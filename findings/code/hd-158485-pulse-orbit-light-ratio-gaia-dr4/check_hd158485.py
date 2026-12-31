#!/usr/bin/env python3
"""HD 158485: Gaia DR4 positions fitted together with the orbit from its two pulsation clocks.

Needs numpy; reads two small tables next to it. No network. About a minute.
Timing orbit: Lv et al. 2026 (arXiv:2610.14371), Table 2. Time of closest approach: this work, from TESS.
"""
import csv, math, os
import numpy as np

H = os.path.dirname(os.path.abspath(__file__)); AU_S, J2017, JIT = 499.00478, 936.875, 0.0359
t, psi, plx, y, s0 = np.loadtxt(os.path.join(H, "hd158485_transits.csv"), delimiter=",", skiprows=1).T
sig = np.hypot(s0, JIT); s, c = np.sin(psi), np.cos(psi); n = len(t)
base = np.column_stack([s, c, t / 365.25 * s, t / 365.25 * c, plx])
P0, sP, E0, sE, AA, sAA, AB, sAB = 382.80, 0.78, 0.242, 0.0455, 195.8, 9.05, 239.7, 6.8
b = list(csv.DictReader(open(os.path.join(H, "hd158485_timing_samples.csv"), encoding="utf-8")))
kT = next(k for k in b[0] if k.lower().startswith("tp")); kW = next(k for k in b[0] if k.lower().startswith(("w", "om")))
S = np.array([[float(r[kT]), float(r[kW])] for r in b]); mu = np.array([981.04, 126.9]); Ci = np.linalg.inv(np.cov(S.T))
print(f"0. TIMING: closest approach {mu[0]:.1f} +/- {S[:,0].std():.1f} (BJD-2457000), angle {mu[1]:.0f} +/- {S[:,1].std():.0f} deg, {len(S)} resampled copies")


def XY(P, e, Tp):
    M = np.mod(2 * np.pi * (t - Tp) / P + np.pi, 2 * np.pi) - np.pi; E = M + e * np.sin(M)
    for _ in range(12):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return np.cos(E) - e, math.sqrt(1 - e * e) * np.sin(E)


def lsq(D, sg):
    A = D / sg[:, None]; q = np.linalg.lstsq(A, y / sg, rcond=None)[0]
    return float(((y / sg - A @ q) ** 2).sum()), q, A


def free(P, e, sg, m=96):
    """any tilt, direction and phase"""
    f = lambda T: lsq(np.column_stack([base] + [k for v in XY(P, e, T) for k in (v * c, v * s)]), sg)[0]
    g = np.arange(m) / m * P; v = [f(T) for T in g]; T = g[int(np.argmin(v))]
    for h in (P / m, P / m / 10):
        g = T + np.linspace(-h, h, 21); v = [f(x) for x in g]; T = g[int(np.argmin(v))]
    return min(v), T


for sg, lab in ((s0, "no extra error"), (sig, f"extra error {JIT} mas")):
    r = [free(P, e, sg)[0] for P, e in ((P0, E0), (380.47, 0.453), (41.7152, 0.311))]
    print(f"1. POSITIONS, {n} passes, {lab}: chi2 no orbit {lsq(base, sg)[0]:.1f}; timing orbit {r[0]:.1f}; Gaia 380.5 d {r[1]:.1f}; Gaia 41.7 d {r[2]:.1f}  ({n-10} dof)")


def shape(p, sense):
    """columns for a0 cos(node), a0 sin(node) at tilt p[4]"""
    P, e, w, Tp, i = p; X, Y = XY(P, e, Tp - J2017); w = math.radians(w); ci = sense * math.cos(math.radians(i))
    U = X * math.cos(w) - Y * math.sin(w); V = (X * math.sin(w) + Y * math.cos(w)) * ci
    return U * c + V * s, U * s - V * c              # north = U cosN - V sinN, east = U sinN + V cosN


def joint(p, sense):
    P, e, w, Tp, i = p
    if not (0 <= e < 0.8 and 5 < i <= 90):
        return 1e9, None
    d = np.array([Tp - mu[0], w - mu[1]]); pr = ((P - P0) / sP) ** 2 + ((e - E0) / sE) ** 2 + d @ Ci @ d
    x, q, _ = lsq(np.column_stack([base, *shape(p, sense)]), sig)
    return x + pr, math.hypot(q[5], q[6])


rng = np.random.default_rng(158485); chain = []
for sense in (1, -1):
    for start in (35.0, 65.0):
        p = np.array([P0, E0, mu[1], mu[0], start]); f, a = joint(p, sense); keep = 0
        for k in range(16000):
            z = p + rng.normal(0, 1, 5) * np.array([0.5, 0.03, 7, 7, 9]) * 0.75; z[4] = 180 - z[4] if z[4] > 90 else z[4]
            g, b2 = joint(z, sense)
            if math.log(rng.random()) < (f - g) / 2 + math.log(max(math.sin(math.radians(z[4])), 1e-9) / math.sin(math.radians(p[4]))):
                p, f, a = z, g, b2; keep += 1
            if k > 2000 and k % 7 == 0:
                chain.append([*p, a, f, sense, start])
C = np.array(chain); bad = C[:, 6] > C[:, 6].min() + 30; print(f"   dropped {bad.sum()} of {len(C)} samples: the opposite sense of rotation, chi2 {C[bad, 6].min():.0f} or more"); C = C[~bad]
inc, a0, x2 = C[:, 4], C[:, 5], C[:, 6]
pc = lambda v, q=(16, 50, 84): " ".join(f"{z:.3f}" for z in np.percentile(v, q))
print("   two starts agree on the tilt:", [f"{np.median(inc[C[:,8]==u]):.1f}" for u in (35, 65)])
print(f"2. JOINT FIT: lowest chi2 {x2.min():.1f} (positions and timing); photocentre orbit {pc(a0)} mas; tilt {pc(inc)} deg, 95% {pc(inc,(2.5,97.5))}")
print(f"   closest approach {pc(C[:,3])}; angle {pc(C[:,2])}; e {pc(C[:,1])}")
for lo in (25, 30, 32.5, 40, 45, 50, 60):
    k = abs(inc - lo) < 2
    if k.sum() > 5: print(f"   near tilt {lo}: lowest chi2 {x2[k].min():.1f}, orbit {np.median(a0[k]):.3f} mas, total mass {(((AA+AB)/AU_S/math.sin(math.radians(lo)))**3/(P0/365.25)**2):.2f} Suns")
m = len(C); par = 8.368
print("3. LIGHT RATIO, fainter clock B over clock A (two mirror answers)")


def ratio(aA, saA, aB, saB, k, lab):
    A, B = rng.normal(aA, saA, m)[k], rng.normal(aB, saB, m)[k]; si = np.sin(np.radians(inc[k]))
    rel = (A + B) / AU_S / si * par; qf = A / (A + B)
    for nm, sgn in (("light centre on A's side", -1), ("on B's side", 1)):
        L = qf + sgn * a0[k] / rel; L = L / (1 - L); print(f"   {lab}: {nm}: {pc(L,(2.5,50,97.5))}")


allk = np.ones(m, bool); Mt = ((AA + AB) / AU_S / np.sin(np.radians(inc))) ** 3 / (P0 / 365.25) ** 2; heavy = (Mt > 3) & (Mt < 4.6)
ratio(AA, sAA, AB, sAB, allk, "published sizes, any tilt"); ratio(AA, sAA, AB, sAB, heavy, "published sizes, total mass 3.0 to 4.6"); ratio(170.6, 17.5, 237.3, 9.9, allk, "our own sizes, any tilt")
q0 = AA / AB
for i in (32.5, 54, 90):
    rel = (AA + AB) / AU_S / math.sin(math.radians(i)) * par
    print(f"4. At tilt {i}: a light ratio of 0.42 needs a photocentre orbit of {rel*(q0/(1+q0)-0.42/1.42):.2f} mas; a dark B needs {rel*q0/(1+q0):.2f}")
A, B = rng.normal(AA, sAA, m), rng.normal(AB, sAB, m); fr = a0 / ((A + B) / AU_S / np.sin(np.radians(inc)) * par)
gq = np.linspace(0.6, 1, 4001); gv = gq / (1 + gq) - gq ** 4.329 / (1 + gq ** 4.329)
qq = np.interp(-fr, -gv, gq); print(f"5. If light follows mass^4.329, the positions need a mass ratio of {pc(qq,(2.5,50,97.5))}; timing gives {q0:.3f} +/- {np.std(A/B):.3f}")

print("6. PARALLAX CORRECTED FOR ITS BIAS (Gaia DR4 tentative_parallax_bias -0.052 mas)")
par = 8.368 + 0.052
ratio(AA, sAA, AB, sAB, allk, "published sizes, corrected parallax")
gq = np.linspace(0.6, 1, 4001); gv = gq / (1 + gq) - gq ** 4.329 / (1 + gq ** 4.329)
fr = a0 / ((A + B) / AU_S / np.sin(np.radians(inc)) * par)
print(f"   mass ratio needed if light follows mass^4.329: {pc(np.interp(-fr, -gv, gq), (2.5, 50, 97.5))}")
