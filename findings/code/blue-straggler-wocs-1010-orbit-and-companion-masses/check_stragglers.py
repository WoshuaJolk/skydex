"""WOCS 1010: speeds and Gaia DR4 positions, alone and together. Five NGC 188 blue stragglers: tilt and companion mass.
Needs numpy and scipy. About a minute. Run with --chart to rewrite periods.csv."""
import csv, math, os, sys
import numpy as np
from scipy.optimize import least_squares, minimize
H = os.path.dirname(os.path.abspath(__file__))
V = {}
for r in csv.DictReader(open(os.path.join(H, "gaia_visits.csv"))):
    V.setdefault(r["star"], []).append([float(r[k]) for k in ("day", "position_mas", "error_mas", "scan_angle_rad", "parallax_factor")])
V = {k: np.array(v).T for k, v in V.items()}
R = list(csv.DictReader(open(os.path.join(H, "wocs1010_speeds.csv"))))
TR = np.array([float(r["hjd_minus_2400000"]) for r in R]) - .5 - 57936.0          # days from J2017.5
RV = np.array([float(r["speed_kms"]) for r in R])
SV = 1.13                                                                       # scatter of the speeds about their own best orbit

def anomaly(t, P, e, f):
    M = 2*np.pi*((t/P - f) % 1); E = M + e*np.sin(M)
    for _ in range(40): E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    return E
def true_anomaly(t, P, e, f):
    E = anomaly(t, P, e, f)
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2))
def orbit_column(t, q, P, e, f, w, O, ci):
    E = anomaly(t, P, e, f); X = np.cos(E) - e; Y = math.sqrt(1-e*e)*np.sin(E)
    cO, sO, cw, sw = math.cos(O), math.sin(O), math.cos(w), math.sin(w)
    A, B, F, G = cw*cO-sw*sO*ci, cw*sO+sw*cO*ci, -sw*cO-cw*sO*ci, -sw*sO+cw*cO*ci
    return (A*X+F*Y)*np.cos(q) + (B*X+G*Y)*np.sin(q)
def positions(star, p, ci, full=False):
    t, y, s, q, pf = V[star]; P, e, f, w, O = p; sn, cs = np.sin(q), np.cos(q)
    D = np.c_[sn, cs, t/365.25*sn, t/365.25*cs, pf, orbit_column(t, q, P, e, f, w, O, ci)]/s[:, None]
    th = np.linalg.lstsq(D, y/s, rcond=None)[0]
    return th if full else y/s - D@th
def speeds(P, e, f, w, K, g):
    return (RV - g - K*(np.cos(true_anomaly(TR, P, e, f) + w) + e*math.cos(w)))/SV
def companion(asini_au, P, tilt, m1):
    f = (asini_au/math.sin(math.radians(tilt)))**3/(P/365.25)**2; x = .5
    for _ in range(200): x = (f*(m1+x)**2)**(1/3)
    return x

def fit1010(P0, use, hold, e_lo=0.0, e_hi=.93):
    """use = (speeds, positions). hold: keep the period at P0."""
    def fun(z):
        P = P0*math.exp(z[0]); out = []
        if use[0]: out.append(speeds(P, z[1], z[2], z[3], z[6], z[7]))
        if use[1]: out.append(positions("WOCS 1010", (P, z[1], z[2], z[3], z[4]), z[5]))
        return np.concatenate(out)
    w = 1e-7 if hold else .05
    lo, hi = [-w, e_lo, -2, -20, -20, -1, .5, -20], [w, e_hi, 3, 20, 20, 1, 30, 20]
    st = [[0, .55, f, om, O, ci, 7, 1] for f in np.arange(0, 1, .2) for om in (1.9, 4.) for O in (0, 1.6) for ci in (.2, -.2)]
    st = sorted(st, key=lambda z: float((fun(z)**2).sum()))[:8]
    b = min((least_squares(fun, z, bounds=(lo, hi), x_scale=[.01, .05, .03, .3, .3, .1, 1, 1], max_nfev=80) for z in st), key=lambda r: r.cost)
    return 2*b.cost, P0*math.exp(b.x[0]), b.x

# period, error, eccentricity, error, a1 sin i (au), error: Geller et al. 2009 (AJ 137, 3743), a1 sin i from period, K and e
S188 = {"WOCS 2679": (1033, 8, .07, .05, .5873, .0382), "WOCS 4348": (1168, 8, .09, .05, .7164, .0430), "WOCS 4581": (546.7, 1.6, .269, .015, .4066, .0049),
        "WOCS 4970": (1002.6, 2.4, .095, .013, .7101, .0085), "WOCS 5434": (1277, 9, .551, .018, .7641, .0318)}
def tilt188(star):
    P, eP, e, ee, a, ea = S188[star]
    def fun(z, ci): return np.r_[positions(star, (P*math.exp(z[0]), z[1], z[2], z[3], z[4]), ci), P*(math.exp(z[0])-1)/eP, (z[1]-e)/ee]
    def go(ci, st): return min((least_squares(fun, z, args=(ci,), bounds=([-.05, 0, -9, -20, -20], [.05, .95, 9, 20, 20]), x_scale=[.01, .02, .03, .3, .3], max_nfev=60) for z in st), key=lambda r: r.cost)
    st = [[0, e, f, w, O] for f in np.arange(0, 1, .2) for w in (0, 1.5, 3, 4.5) for O in (0, 1.5)]
    known = {}
    for i in (40, 70, 90, 110, 140): 
        ci = math.cos(math.radians(i)); known[i] = go(ci, sorted(st, key=lambda z: float((fun(z, ci)**2).sum()))[:5])
    for i in range(20, 161, 4):
        near = sorted(known, key=lambda k: abs(k-i))[:3]; known[i] = go(math.cos(math.radians(i)), [known[k].x for k in near])
    b = min(known, key=lambda k: known[k].cost)
    for i in np.arange(b-14, b+14.1, 1): 
        near = sorted(known, key=lambda k: abs(k-i))[:2]; known[float(i)] = go(math.cos(math.radians(i)), [known[k].x for k in near])
    b = min(known, key=lambda k: known[k].cost); c = 2*known[b].cost
    ok = [k for k in sorted(known) if 2*known[k].cost - c < 9]
    m = lambda i, m1, d=0: companion(a+d*ea, P, i, m1)
    ends = [m(i, m1, d) for i in np.linspace(ok[0], ok[-1], 41) for m1 in (1.2, 1.8) for d in (-1, 1)]
    return len(V[star][0]), c, b, ok[0], ok[-1], m(b, 1.2), m(b, 1.5), m(b, 1.8), min(ends), max(ends)

def scan(P, which):
    """Best chi-square at a held period: every eccentricity and phase, the rest solved exactly."""
    t, y, s, q, pf = V["WOCS 1010"]; sn, cs = np.sin(q), np.cos(q)
    def one(z):
        e, f = min(.93, abs(z[0])), z[1]
        if which == "speeds":
            n = true_anomaly(TR, P, e, f); D = np.c_[np.ones(len(TR)), np.cos(n), np.sin(n)]/SV; d = RV/SV
        else:
            E = anomaly(t, P, e, f); X = np.cos(E) - e; Y = math.sqrt(1-e*e)*np.sin(E)
            D = np.c_[sn, cs, t/365.25*sn, t/365.25*cs, pf, X*cs, X*sn, Y*cs, Y*sn]/s[:, None]; d = y/s
        r = d - D@np.linalg.lstsq(D, d, rcond=None)[0]; return float(r@r)
    st = sorted((one((e, f)), e, f) for e in np.arange(0, .93, .07) for f in np.arange(0, 1, .025))[:4]
    return min(minimize(one, z[1:], method="Nelder-Mead", options=dict(maxiter=120, initial_simplex=[z[1:], (z[1]+.04, z[2]), (z[1], z[2]+.015)])).fun for z in st)
def chart_row(P):
    return [P, round(scan(P, "speeds"), 1), round(scan(P, "positions"), 1)]

if __name__ == "__main__":
    if "--chart" in sys.argv:
        from multiprocessing import Pool
        with Pool(6) as pool: rows = pool.map(chart_row, range(900, 1205, 6))
        with open(os.path.join(H, "periods.csv"), "w", newline="") as f:
            w = csv.writer(f); w.writerow(["period_days", "speeds_chi2", "positions_chi2"]); w.writerows(rows)
        sys.exit()
    print("WOCS 1010, chi-square:           speeds  positions  together")
    for P in (981, 1144): print(f"  near {P} d (period free by 5%) {fit1010(P,(1,0),False)[0]:7.1f} {fit1010(P,(0,1),False)[0]:9.1f} {fit1010(P,(1,1),False)[0]:9.1f}")
    print(f"  1144 d held                    {fit1010(1144,(1,0),True)[0]:7.1f} {fit1010(1144,(0,1),True)[0]:9.1f} {fit1010(1144,(1,1),True)[0]:9.1f}")
    c, P, z = fit1010(981, (1, 1), False); i = math.degrees(math.acos(z[5])); a = z[6]*P*86400*math.sqrt(1-z[1]**2)/(2*math.pi)/1.495979e8
    print(f"  joint orbit: {P:.0f} d, e {z[1]:.2f}, tilt {i:.0f} deg, K {z[6]:.2f} km/s, a1 sin i {a:.3f} au; companion for a 2.4 Msun star {companion(a,P,i,2.4):.2f} Msun, for 2.0 {companion(a,P,i,2.0):.2f}")
    print("NGC 188: visits, chi-square, tilt (3-sigma range), companion for 1.2 / 1.5 / 1.8 Msun, full range")
    for k in S188:
        n, c, b, l, h, m1, m2, m3, x, y = tilt188(k); print(f"  {k}: {n} {c:5.1f}  {b:.0f} ({l:.0f} to {h:.0f})  {m1:.2f} / {m2:.2f} / {m3:.2f}  {x:.2f} to {y:.2f}")
