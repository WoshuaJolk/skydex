"""Recomputes the numbers in the text from orbits.csv, uv.csv and the constants below. Python with numpy."""
import csv, pathlib, sys
import numpy as np
D = pathlib.Path(__file__).parent
rng = np.random.default_rng(3); N = 200000
bad = []
def ok(name, got, want, tol):
    good = abs(got - want) <= tol
    print(("ok   " if good else "FAIL ") + f"{name}: {got:.3f} (text {want})")
    if not good: bad.append(name)

def other(m1, x):
    """Companion mass from m2^3/(m1+m2)^2 = x."""
    m1 = np.asarray(m1, float); lo, hi = np.zeros_like(m1 + x), np.full_like(m1 + x, 100.)
    for _ in range(60):
        mid = (lo + hi) / 2; up = mid**3 / (m1 + mid)**2 > x
        hi = np.where(up, mid, hi); lo = np.where(up, lo, mid)
    return (lo + hi) / 2

# Gaia DR4 velocity orbit of HDE 332077 (rvs_two_body_orbit)
K, P, e, tilt = (26.6192, .19135), (666.088, 1.983), (.1290, .0315), (68.535, .910)
k, p, ec, i = [rng.normal(*v, N) for v in (K, P, e, tilt)]
x = 1.0361e-7 * k**3 * p * (1 - ec**2)**1.5 / np.sin(np.radians(i))**3
ok("equal mass", np.median(4*x), 6.3, .05); ok("its error", np.std(4*x), .2, .03)
ok("3-sigma low", np.percentile(4*x, .135), 5.7, .05)
x0 = np.median(x)
for m, w in ((1.6, 3.4), (3.09, 4.5), (3.72, 4.9), (4.36, 5.3), (4.55, 5.4)): ok(f"companion for giant {m}", float(other(m, x0)), w, .06)
xc = rng.normal(1.25, .02, N) / np.sin(np.radians(i))**3
ok("equal mass, old CORAVEL orbit", np.median(4*xc), 6.2, .05)

f4 = 4 * 1.0361e-7 * k**3 * p * (1 - ec**2)**1.5
ok("equal mass if edge-on", np.median(f4), 5.1, .05); ok("its error", np.std(f4), .1, .05); ok("edge-on, 1998 orbit", 4*1.25, 5.0, .01)
ok("companion for giant 1.03 (FLAME)", float(other(1.03, x0)), 2.9, .06)
ok("width of the giant, mas", 2*250*6.957e5/1.495979e8*(.66818+.04811), 1.7, .05)

def lobe(m1):
    m2 = float(other(m1, x0)); q = m1/m2; a = ((m1+m2) * (P[0]/365.25)**2)**(1/3) * 214.94
    return a * .49*q**(2/3) / (.6*q**(2/3) + np.log(1+q**(1/3)))
def least(R):
    lo, hi = .3, 20.
    for _ in range(60):
        mid = (lo+hi)/2
        if lobe(mid) > R: hi = mid
        else: lo = mid
    return mid
ok("radius from line width", 17.5986*P[0]*86400/(2*np.pi)/6.957e5/np.sin(np.radians(tilt[0])), 249, 1)
for R, w in ((220, 3.1), (241, 4.0), (267, 5.4)): ok(f"least giant mass, radius {R}", least(R), w, .06)
ok("companion for 4.0", float(other(4.0, x0)), 5.1, .06); ok("companion for 5.4", float(other(5.4, x0)), 5.8, .06)
ok("light period", 1/.0029875221, 334.7, .1); ok("half the orbit", P[0]/2, 333.0, .1)
a1 = K[0]*P[0]*86400*np.sqrt(1-e[0]**2)/(2*np.pi)/1.495979e8/np.sin(np.radians(tilt[0]))
ok("size ratio", 1.21717/(.66818+.04811)/a1, .98, .01); ok("size ratio, parallax as listed", 1.21717/.66818/a1, 1.05, .01)

top = 0; seen = {}
for r in csv.DictReader(open(D/"orbits.csv")):
    v = 4*rng.normal(float(r["mass_function"]), float(r["mass_function_error"]), N)/np.sin(np.radians(rng.normal(float(r["tilt_deg"]), float(r["tilt_error_deg"]), N)))**3
    seen[r["star"]] = float(np.median(v)); print("     equal mass", r["star"], round(seen[r["star"]], 2))
rest = [v for s, v in seen.items() if s not in ("HDE 332077", "HD 191589")]
ok("number of other stars", len(rest), 12, 0); ok("largest of them", max(rest), .41, .02); ok("HD 191589", seen["HD 191589"], 1.67, .01)

def chi(star, col):
    s = 0
    for r in csv.DictReader(open(D/"uv.csv")):
        if r["star"] == star and int(r["from_A"]) >= 1700:
            m = float(r[col]); s += (float(r["flux_1e-15"])-m)**2/(float(r["error"])**2+(.1*m)**2)
    return s
for star, best in (("57 Peg", "model_8000K"), ("HD 191589", "model_7500K"), ("HDE 332077", "model_8500K")):
    c = {t: round(chi(star, t), 1) for t in ("model_7500K", "model_8000K", "model_8500K", "model_17000K")}
    print("     misfit", star, c)
    if min(c, key=c.get) != best: bad.append(star)

fits = list(csv.DictReader(open(D/"uv_fits.csv")))
usual = {int(r["temperature_K"]): float(r["misfit_13_bands"]) for r in fits if r["dust_law_Rv"] == "3.1"}
ok("usual dust law, best temperature", min(usual, key=usual.get), 8500, 0)
ok("worst misfit from 8000 to 17000 K, 13 bands", max(float(r["misfit_13_bands"]) for r in fits if int(r["temperature_K"]) >= 8000), 18.6, .5)
ok("7000 K misfit is far worse", min(float(r["misfit_13_bands"]) for r in fits if int(r["temperature_K"]) == 7000) > 40, 1, 0)
ok("least dust in fits from 8000 K", min(float(r["E_BV"]) for r in fits if int(r["temperature_K"]) >= 8000), .6, .01)

with open(D/"chart.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["giant_mass", "companion_mass", "low", "high", "equal"])
    lo, hi = np.percentile(x, [2.5, 97.5])
    for m in np.arange(1, 7.01, .25): w.writerow([m]+[round(float(other(m, v)), 3) for v in (x0, lo, hi)]+[m])
print("PASS" if not bad else "FAIL " + str(bad)); sys.exit(bool(bad))
