#!/usr/bin/env python3
"""check_j1740.py: check the PSR J1740-5340A third-body numbers.

Standard library only. No network. Runs in under 10 s.
Prints published and corrected numbers with PASS or FAIL.
PASS = the printed and recomputed numbers agree within a factor 1.5.
FAIL = the printed number disagrees with the paper's own formula.
Exit code 0 if the controls pass and the expected printed errors are found.
"""
import math
import os
import sys
import time

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))

# CODATA / IAU constants
G = 6.67430e-11
C = 2.99792458e8
MSUN = 1.98847e30
AU = 1.495978707e11
PC = 3.0856775814913673e16
YR = 365.25 * 86400.0
DAY = 86400.0
MEARTH = 3.0034896e-6

# Paper inputs (Orosz & van Kerkwijk 2003, A&A 397, 237, p. 244)
P_SPIN = 3.65032889720e-3          # D'Amico et al. 2001b Table 1
PDOT_OVER_P_OLD = 4.6e-17          # paper p. 244
PDOT_OLD = PDOT_OVER_P_OLD * P_SPIN
PDOT_NEW = 4.0e-20                 # Possenti et al. 2005
PDOT_OVER_P_NEW = PDOT_NEW / P_SPIN
M_INNER = 1.7
M3 = 0.1
F_NEW = 1.0
P3_CRIT = 7.0

checks = []


def report(name, printed, ours, unit, printed_label="printed", note=""):
    ratio = ours / printed if printed else float("nan")
    ok = (1.0 / 1.5) <= ratio <= 1.5
    res = "PASS" if ok else "FAIL"
    checks.append((name, res))
    print(f"{name:<44} {printed_label:>10} {printed:>12.6g} {unit:<8} | recomputed {ours:>12.6g} "
          f"| ratio {ratio:>8.3f} | {res}" + (f"  [{note}]" if note else ""))
    return res


def kepler_a_au(mtot, p_yr):
    return ((G * mtot * MSUN * (p_yr * YR / (2 * math.pi)) ** 2) ** (1.0 / 3.0)) / AU


def kepler_p_yr(mtot, a_au):
    return 2 * math.pi * math.sqrt((a_au * AU) ** 3 / (G * mtot * MSUN)) / YR


def a3_au(m3, pdot, f=1.0):
    return math.sqrt(f * G * m3 * MSUN * P_SPIN / (pdot * C)) / AU


def p3_yr(a3, mtot):
    return 2 * math.pi * math.sqrt((a3 * AU) ** 3 / (G * mtot * MSUN)) / YR


def p3_from_m3(m3, mtot, pdot, f=1.0):
    return p3_yr(a3_au(m3, pdot, f), mtot)


def m3_limit(p3_crit, mtot_base, pdot, f=1.0):
    lo, hi = 1e-12, 5.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if p3_from_m3(mid, mtot_base + mid, pdot, f) < p3_crit:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def cluster_pull(ml):
    """Phinney 1.1 G Sigma_M / c; Sigma_V = 18 mag/arcsec^2 within 0.55'."""
    mu_sun = 4.83 + 2.5 * math.log10((206264.806 / 10.0) ** 2)  # 26.40 mag/arcsec^2
    sigma_l = 10.0 ** (-0.4 * (18.0 - mu_sun))                   # Lsun/pc^2
    sigma_m = sigma_l * ml                                       # Msun/pc^2
    a_max = 1.1 * G * sigma_m * MSUN / PC ** 2
    rate = a_max / C
    return a_max, rate, rate * P_SPIN


print("PSR J1740-5340A third-body check - Orosz & van Kerkwijk 2003, A&A 397, 237, p. 244")
print("=" * 118)
print("\n1. Published statements against the paper's own formulas")
a3_p = a3_au(M3, PDOT_OLD, F_NEW)
p3_incl = p3_from_m3(M3, M_INNER + M3, PDOT_OLD, F_NEW)
p3_only = p3_from_m3(M3, M_INNER, PDOT_OLD, F_NEW)
report("a3 normalisation at fM3=0.1 Msun", 200.0, a3_p, "AU", "printed", "paper 200 (fM3/0.1)^(1/2) AU")
report("P3 normalisation, M3 in total mass", 400.0, p3_incl, "yr", "printed", "paper 400 (fM3/0.1)^(3/2) yr")
print(f"{'P3 with M = 1.7 only (for reference)':<44} {'':>10} {p3_only:>12.6g} yr         | ratio {p3_only/400.0:>8.3f} | FAIL (same wrong line)")
e_printed = 1.5
e_ours = math.log(p3_from_m3(0.4, M_INNER, PDOT_OLD) / p3_from_m3(0.1, M_INNER, PDOT_OLD)) / math.log(4.0)
report("Exponent of (f M3)", e_printed, e_ours, "power", "printed 3/2", "correct 3/4")
m3_lim_old = m3_limit(P3_CRIT, M_INNER, PDOT_OLD, 1.0)
report("M3 min for P3 > 7 yr, f = 1", 0.007, m3_lim_old, "Msun", "printed", "paper 0.007 Msun")
print(f"{'   in Earth masses':<44} {'':>10} {m3_lim_old/MEARTH:>12.6g} Mearth   | (0.007 Msun = {0.007/MEARTH:.0f} Mearth)")
print(f"{'   in Jupiter masses':<44} {'':>10} {m3_lim_old/MEARTH/317.83:>12.6g} Mjup     | (0.007 Msun = {0.007/MEARTH/317.83:.2f} Mjup)")
print(f"{'   at f = 0.1':<44} {'':>10} {m3_lim_old/0.1:>12.6g} Msun")

print("\n2. Corrected numbers")
print(f" P3 at fM3=0.1 Msun, M=1.7+0.1 Msun : {p3_incl:.1f} yr (M3 included in total mass)")
print(f" P3 at fM3=0.1 Msun, M=1.7 Msun only: {p3_only:.1f} yr")
print(f" a3 at fM3=0.1 Msun                 : {a3_p:.2f} AU")
print(f" M3 min for P3 > 7 yr, f=1, 2003 Pdot : {m3_lim_old:.4e} Msun = {m3_lim_old/MEARTH:.2f} Mearth")
print(f" M3 min for P3 > 7 yr, f=1, new Pdot  : {m3_limit(P3_CRIT, M_INNER, PDOT_NEW, 1.0):.4e} Msun")
for e in (0.5, 0.9):
    m3e = m3_lim_old * (1.0 - e) ** 2
    a3e = a3_au(m3e, PDOT_OLD, 1.0)
    p3e = p3_yr(a3e, M_INNER + m3e) / (1.0 - e) ** 1.5
    print(f" eccentric e={e}: M3 min={m3e:.3e} Msun, a3={a3e:.2f} AU, P3,max={p3e:.2f} yr")
a_l_old = C * PDOT_OVER_P_OLD
a_l_new = C * PDOT_OVER_P_NEW
print(f" acceleration scale c Pdot/P: 2003 {a_l_old:.3e} m/s^2 ; new Pdot {a_l_new:.3e} m/s^2")
for ml in (3.0, 1.42):
    amax, rate, pddot = cluster_pull(ml)
    print(f" cluster pull max (M/L={ml}): a_max={amax:.3e} m/s^2, rate={rate:.3e} s^-1, "
          f"Pdot_acc={pddot:.2e} s/s = {100*rate/PDOT_OVER_P_NEW:.1f}% of new Pdot/P, {100*rate/PDOT_OVER_P_OLD:.1f}% of old")
a_test = kepler_a_au(M_INNER, 400.0)
a_400 = ((G * M_INNER * MSUN * (400.0 * YR / (2 * math.pi)) ** 2) ** (1.0 / 3.0)) / AU
print(f" origin of 400: 200 AU with M=1.7 Msun gives {p3_yr(200.0, 1.7):.0f} yr; 400 yr needs a={a_400:.1f} AU; "
      f"400 = sqrt(200^3/50) numerically ({math.sqrt(200**3/50):.1f}); origin NOT FOUND")

print("\n3. Controls (Step 7): Step 3 code on B1620-26 and J0337+1715")
a_b = kepler_a_au(1.7 + 1.2e-3, 61.8)
report("B1620-26: P=61.8 yr -> a", 19.0, a_b, "AU", "published", "M=1.7+0.0012 Msun")
p_b = kepler_p_yr(1.7 + 1.2e-3, 19.0)
report("B1620-26: a=19 AU -> P", 61.8, p_b, "yr", "published", "reverse")
m_j = 1.4378 + 0.19751 + 0.4101
p_j_yr = 327.257541 / 365.25
a_j = kepler_a_au(m_j, p_j_yr)
a_j_printed = (118.04 * m_j / 0.4101) * C / AU  # printed pulsar outer a_O times Mtot/M_outer
report("J0337+1715: P=327.257541 d -> a_rel", a_j_printed, a_j, "AU", "published", "a_O=118.04 lt-s, masses printed")
p_j = kepler_p_yr(m_j, a_j) * 365.25
report("J0337+1715: a_rel -> P", 327.257541, p_j, "d", "published", "reverse")
mf = 4 * math.pi ** 2 * (74.6727101 * C) ** 3 / (G * (327.257541 * DAY) ** 2) / MSUN
mf_m = (0.4101 * math.sin(math.radians(39.243))) ** 3 / m_j ** 2
report("J0337+1715: outer mass function", mf_m, mf, "Msun", "printed", "from (a sin i)_O=74.6727 lt-s; i=39.243 deg")

n_pass = sum(r == "PASS" for _, r in checks)
n_fail = sum(r == "FAIL" for _, r in checks)
controls_ok = all(r == "PASS" for name, r in checks if "B1620" in name or "J0337" in name)
print(f"\nSUMMARY: {len(checks)} checks; {n_pass} agree, {n_fail} disagree (the printed P3 value, exponent and M3 limit); "
      f"controls {'agree' if controls_ok else 'DISAGREE'}; {time.time() - T0:.2f} s")
sys.exit(0 if controls_ok and n_fail >= 3 else 1)
