"""M13I: the third-body relation of arXiv:2612.37356v1 (section 4.5.1) and the correct one. Python standard library only."""
import math, random
G, C, MSUN, AU, YR = 6.6743e-11, 299792458.0, 1.98841e30, 1.495978707e11, 3.15576e7
P, PDOT, NU, NUDDOT = 6.375177292025e-3, 2.2676e-18, 156.8583827858, 1.1e-24   # Table 3 and section 3.2 of the paper
MB = 2.0                       # pulsar plus companion in solar masses, the value used in the paper's section 4.5.2
A = C * PDOT / P               # line-of-sight acceleration, m/s^2
ADOT = C * NUDDOT / NU         # 2-sigma limit on its rate of change, m/s^3

def printed(m3):               # 2 pi G M3 / a^(3/2): not a time (units m^1.5 s). Value in SI, divided by the seconds in a year
    return 2 * math.pi * G * m3 * MSUN / A ** 1.5 / YR
def rmax(m3):                  # largest separation at which m3 can supply A, metres
    return math.sqrt(G * m3 * MSUN / A)
def period(m3, r):             # Kepler's third law, circular orbit, years
    return 2 * math.pi * math.sqrt(r ** 3 / (G * (m3 + MB) * MSUN)) / YR
def mass_for(p):               # smallest m3 that supplies A in a circular orbit of p years
    lo, hi = 1e-12, 1e6
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if period(mid, rmax(mid)) < p else (lo, mid)
    return lo
def allowed(m3, n=200000, seed=1):   # share of random tilts and phases that keep the change of A below its limit
    rng, ok = random.Random(seed), 0
    for _ in range(n):
        s = math.sqrt(1 - rng.random() ** 2); ph = 2 * math.pi * rng.random()
        k = s * abs(math.cos(ph))
        w = 2 * math.pi / (period(m3, rmax(m3) * math.sqrt(k)) * YR) if k > 1e-12 else math.inf
        ok += w * abs(math.tan(ph)) * A < ADOT
    return ok / n
if __name__ == "__main__":
    print(f"acceleration {A:.4e} m/s^2, limit on its change {ADOT:.3e} m/s^3")
    print("printed relation, years:", ", ".join(f"{m:g} Msun -> {printed(m):.2g}" for m in (1e-24, 1e-18, 1e-3)))
    print("largest separation: 1e-24 Msun ->", f"{rmax(1e-24):.0f} m; 1e-18 Msun -> {rmax(1e-18)/1e3:.0f} km")
    ain = (MB * (18.2337773 / 365.25) ** 2) ** (1 / 3)
    print(f"binary separation {ain:.3f} AU, reached by r_max at {(ain * AU) ** 2 * A / G / MSUN:.2g} Msun")
    print("Msun      r_max AU   P yr   allowed share")
    for m in (1e-3, 0.01, 0.1, 0.3, 1, 10, 30):
        r = rmax(m); print(f"{m:<8g} {r/AU:9.1f} {period(m, r):7.0f}   {allowed(m):.4f}")
    print("smallest mass:", ", ".join(f"{p:g} yr -> {mass_for(p):.2g} Msun" for p in (1, 10, 100, 1000)))
    print(f"orbital period change if A is real: {18.2337773*86400*A/C:.3e} s/s")
