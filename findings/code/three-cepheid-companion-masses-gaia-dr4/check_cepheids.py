"""Tilt of three Cepheid orbits from Gaia DR4 positions, with the published speed orbit held within its errors, and the companion masses.
Needs numpy and scipy. Under a minute."""
import csv, math, os
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
H = os.path.dirname(os.path.abspath(__file__))
V = {}
for r in csv.DictReader(open(os.path.join(H, "gaia_visits.csv"))):
    V.setdefault(r["star"], []).append([float(r[k]) for k in ("day", "position_mas", "error_mas", "scan_angle_rad", "parallax_factor")])
V = {k: np.array(v).T for k, v in V.items()}
# arXiv:2405.19840: period, error, eccentricity, error, angle of closest approach, error (None: orbit is circular), a1 sin i (au), error, Cepheid mass
# last: Gaia DR4 parallax with its bias correction (mas)
S = {"FO Car": (1667.57, 2.82, .3776, .0020, 85.26, .6, 2.1194, .0059, 6.1, .2380),
     "IT Car": (1249.33, .79, .5843, .0020, 116.70, .2, .8327, .0028, 6.0, .6079),
     "SY Nor": (551.92, .77, .0011, .0032, None, None, .7777, .0030, 6.8, .4387)}
def solve(star, p, ci):
    t, y, s, q, pf = V[star]; P, e, f, O, w = p
    M = 2*np.pi*((t/P - f) % 1); E = M + e*np.sin(M)
    for _ in range(40): E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    X, Y = np.cos(E) - e, math.sqrt(1-e*e)*np.sin(E); sn, cs = np.sin(q), np.cos(q)
    cO, sO, cw, sw = math.cos(O), math.sin(O), math.cos(w), math.sin(w)
    A, B, F, G = cw*cO-sw*sO*ci, cw*sO+sw*cO*ci, -sw*cO-cw*sO*ci, -sw*sO+cw*cO*ci
    D = np.c_[sn, cs, t/365.25*sn, t/365.25*cs, pf, (A*X+F*Y)*cs+(B*X+G*Y)*sn]/s[:, None]
    th = np.linalg.lstsq(D, y/s, rcond=None)[0]; return y/s - D@th, th
def mass(star, tilt, m1, d=0):
    P, _, _, _, _, _, a, ea = S[star][:8]; f = ((a+d*ea)/math.sin(math.radians(tilt)))**3/(P/365.25)**2; x = 1.
    for _ in range(300): x = (f*(m1+x)**2)**(1/3)
    return x
def run(star):
    P, eP, e, ee, w, ew, a, ea, m1, plx = S[star]
    def fun(z, ci):
        r = [solve(star, (P*math.exp(z[0]), z[1], z[2], z[3], z[4]), ci)[0], [P*(math.exp(z[0])-1)/eP, (z[1]-e)/ee]]
        if w is not None: r.append([math.sin(z[4]-math.radians(w))/math.radians(ew)])
        return np.concatenate(r)
    def go(i, st):
        ci = math.cos(math.radians(i))
        return min((least_squares(fun, z, args=(ci,), bounds=([-.05, 0, -9, -20, -20], [.05, .95, 9, 20, 20]), x_scale=[.005, .01, .03, .3, .1 if w else .3], max_nfev=60) for z in st), key=lambda r: r.cost)
    st = [[0, e, f, O, math.radians(w) if w else 0] for f in np.arange(0, 1, .1) for O in np.arange(0, 6.3, .8)]
    k = {i: go(i, sorted(st, key=lambda z: float((fun(z, math.cos(math.radians(i)))**2).sum()))[:5]) for i in (30, 60, 90, 120, 150)}
    for step, half in ((3, 84), (1, 16)):
        b = min(k, key=lambda j: k[j].cost) if step == 1 else 90
        for i in np.arange(max(6, b-half), min(174, b+half)+.1, step): k[float(i)] = go(i, [k[j].x for j in sorted(k, key=lambda j: abs(j-i))[:2]])
    b = min(k, key=lambda j: k[j].cost); c = 2*k[b].cost; ok = [j for j in sorted(k) if 2*k[j].cost - c < 9]; z = k[b].x
    th = solve(star, (P*math.exp(z[0]), z[1], z[2], z[3], z[4]), math.cos(math.radians(b)))[1]
    span = [mass(star, i, m, d) for i in np.linspace(ok[0], ok[-1], 41) for m in (.8*m1, 1.2*m1) for d in (-1, 1)]
    tilt_only = [mass(star, i, m1) for i in np.linspace(ok[0], ok[-1], 41)]
    # the same with every visit error doubled
    ok2 = [j for j in sorted(k) if 2*k[j].cost - c < 36]
    return [star, len(V[star][0]), round(c, 1), b, ok[0], ok[-1], round(mass(star, b, m1), 2), round(min(tilt_only), 2), round(max(tilt_only), 2), round(min(span), 2), round(max(span), 2),
            round(abs(th[5])/plx, 2), round(a/math.sin(math.radians(b)), 2), round(th[4], 3), ok2[0], ok2[-1], {j: round(2*k[j].cost - c, 1) for j in np.arange(6., 175., 3.)}]
if __name__ == "__main__":
    h = "star,visits,chi2,tilt_deg,tilt_low_3sigma,tilt_high_3sigma,companion_msun,low_from_tilt,high_from_tilt,low_all,high_all,orbit_gaia_au,orbit_speeds_au,fitted_parallax_mas,tilt_low_6sigma,tilt_high_6sigma".split(",")
    with Pool(3) as p: R = p.map(run, list(S))
    rise = [r.pop() for r in R]
    with open(os.path.join(H, "companions.csv"), "w", newline="") as f: csv.writer(f).writerows([h]+R)
    with open(os.path.join(H, "tilt_scan.csv"), "w", newline="") as f:
        csv.writer(f).writerows([["tilt_deg", "fo_car", "it_car", "sy_nor"]] + [[int(j)] + [q[j] if q[j] <= 100 else "" for q in rise] for j in rise[0]])
    for r in R: print(", ".join(f"{a} {b}" for a, b in zip(h, r)))
    print("FO Car with the star mass Gaia DR4 lists (5.11): companion", round(mass("FO Car", R[0][3], 5.11), 2), "; tilt that would give Gaia's 5.64:", next(round(i, 1) for i in np.arange(90, 10, -.1) if mass("FO Car", i, 5.11) > 5.64))
