"""Orbit of 2022 LQ7 with a program of its own: fits the places of 2022, foretells 2011, adds 2011, foretells 2021, adds 2021.
usage: python3 forecast.py > forecast.txt      needs numpy, scipy, astropy, jplephem, naif-de440. Ten minutes.
Forces: Sun, planets, Moon and Pluto from JPL's DE440, with the Sun's relativity. Light time and the observers' places are included.
Three weightings of the 52 places of 2022: A trusts the big telescopes more, B gives every place 0.5 arcseconds, C is like A but steeper."""
import json, math
import numpy as np, naif_de440
from astropy.coordinates import EarthLocation
from astropy.time import Time
from astropy.utils import iers
import astropy.units as u
from jplephem.spk import SPK
from scipy.integrate import solve_ivp
iers.conf.auto_download = False; iers.conf.iers_degraded_accuracy = "warn"
AU, DAY = 149597870.7, 86400.; LIGHT = 299792.458 * DAY / AU; T0 = 2459800.5
GM = {10: 132712440041.279419, 1: 22031.868551, 2: 324858.592, 399: 398600.435507, 301: 4902.800118, 4: 42828.375816, 5: 126712764.1, 6: 37940584.8418, 7: 5794556.4, 8: 6836527.10058, 9: 975.5}
MU = {b: g * DAY ** 2 / AU ** 3 for b, g in GM.items()}; K = SPK.open(naif_de440.de440)
STATIONS = {"221": (16.3617, 0.919631, -0.392203), "568": (204.5278, 0.94171, 0.33725), "807": (289.1941, 0.8656, -0.4998), "E23": (151.07119, 0.833596, -0.550574), "F51": (203.74409, 0.936241, 0.351543), "F52": (203.74409, 0.936239, 0.351545), "J04": (343.488177, 0.881471, 0.471466), "W84": (289.19358, 0.865572, -0.499793), "W94": (291.82019, 0.921646, -0.387713), "W95": (291.82012, 0.921639, -0.387712), "X74": (309.49422, 0.931569, -0.362525)}   # longitude east, rho cos phi, rho sin phi (Minor Planet Center)
SIGMA = {"A": {"F51": .15, "F52": .15, "W94": .3, "W95": .3, "807": .3, "E23": .4, "J04": .4, "X74": .6, "221": .6}, "B": {}, "C": {"F51": .1, "F52": .1, "W94": .5, "W95": .5, "807": .5, "E23": .5, "J04": .5, "X74": 1., "221": 1.}}
STEP = np.array([1e-6] * 3 + [1e-8] * 3); SCALE = np.array([1e-4] * 3 + [1e-6] * 3)

def body(b, t, speed=False):
    def part(i, j):
        if speed: p, v = K[i, j].compute_and_differentiate(t); return np.r_[p / AU, v / AU]
        return K[i, j].compute(t) / AU
    return part(0, 3) + part(3, b) if b in (399, 301) else part(0, b)

def pull(t, y):
    a = np.zeros(3)
    for b, m in MU.items(): d = body(b, t) - y[:3]; a += m * d / (d @ d) ** 1.5
    s = body(10, t, True); x, w = y[:3] - s[:3], y[3:] - s[3:]; q = np.linalg.norm(x); m = MU[10]
    return np.r_[y[3:], a + m / (LIGHT ** 2 * q ** 3) * ((4 * m / q - w @ w) * x + 4 * (x @ w) * w)]

class Way:
    """the path between two days through the state y at T0"""
    def __init__(s, y, lo, hi):
        f = lambda end: solve_ivp(pull, (T0, end), y, method="DOP853", rtol=1e-11, atol=1e-13, dense_output=True).sol
        s.back, s.on = f(min(lo, T0 - 1)), f(max(hi, T0 + 1))
    def __call__(s, t): return (s.back if t < T0 else s.on)(t)

def observer(jd_utc, code):
    lon, rc, rs = STATIONS[code]; lon = math.radians(lon); A = 6378.137 * u.km; t = Time(jd_utc, format="jd", scale="utc")
    p, _ = EarthLocation.from_geocentric(rc * math.cos(lon) * A, rc * math.sin(lon) * A, rs * A).get_gcrs_posvel(t); return t.tdb.jd, body(399, t.tdb.jd) + p.xyz.to_value(u.au)

def seen(way, t, site):
    late = 0.
    for _ in range(4): d = way(t - late)[:3] - site; r = np.linalg.norm(d); late = r / LIGHT
    return math.degrees(math.atan2(d[1], d[0])) % 360, math.degrees(math.asin(d[2] / r))

def off(way, q, o): r, d = seen(way, *o); return [((q[1] - r + 180) % 360 - 180) * 3600 * math.cos(math.radians(d)), (q[2] - d) * 3600]

def slopes(f, y): return np.stack([(f(y + e) - f(y - e)) / 2 / s for s, e in zip(STEP, np.diag(STEP))], 1)

def fit(obs, sites, sig, y):
    lo, hi = min(o[0] for o in sites) - 2, max(o[0] for o in sites) + 2; f = lambda y: (lambda way: np.array([off(way, q, o) for q, o in zip(obs, sites)]).ravel())(Way(y, lo, hi)); w = np.repeat(1 / np.array(sig) ** 2, 2)
    for _ in range(5):
        r = f(y); J = slopes(f, y) * SCALE; N = J.T @ (J * w[:, None]); d = -np.linalg.solve(N, J.T @ (r * w)); y = y + d * SCALE
        if abs(d).max() < 1e-6: break
    r = f(y); return y, np.linalg.inv(N) * np.outer(SCALE, SCALE), r, (r * r * w).sum()

def size(y):
    s = body(10, T0, True); r, v = y[:3] - s[:3], y[3:] - s[3:]; return 1 / (2 / np.linalg.norm(r) - v @ v / MU[10])

def fore(y, C, q):
    o = observer(q[0], q[3]); f = lambda y: np.array(off(Way(y, o[0] - 2, T0 + 1), q, o)); d = f(y); J = slopes(f, y); V = J @ C @ J.T
    way = Way(y, o[0] - 2, T0 + 1); a, b = (seen(way, *observer(q[0] + h, q[3])) for h in (-1 / 48, 1 / 48)); m = np.array([(b[0] - a[0]) * 3600 * math.cos(math.radians(q[2])), (b[1] - a[1]) * 3600]); e = m / np.hypot(*m); n = np.array([-e[1], e[0]])
    w, U = np.linalg.eigh(V); print("   %s: found minus foretold %.2f along the line on which it is expected (error %.2f), %.2f across that line (%.2f), the line runs toward position angle %.0f" % (q[4], d @ U[:, 1], math.sqrt(w[1]), d @ U[:, 0], math.sqrt(w[0]), math.degrees(math.atan2(*U[:, 1])) % 180))
    print("      the same along the motion %.2f (%.2f), across it %.2f (%.2f) | moves %.1f arcseconds an hour toward position angle %.0f | chi-square of the offset with 0.15 arcseconds for the place itself: %.1f" % (d @ e, math.sqrt(e @ V @ e), d @ n, math.sqrt(n @ V @ n), np.hypot(*m), math.degrees(math.atan2(*m)) % 360, d @ np.linalg.solve(V + np.eye(2) * .15 ** 2, d)))

def read(name):
    out = []
    for l in open(name):
        if len(l) < 80: continue
        y, m, d = l[15:32].split(); D = float(d); jd = Time("%s-%s-%02d" % (y, m, int(D)), scale="utc").jd + D - int(D); h, g = l[32:44].split(), l[44:56].strip(); p = g[1:].split() if g[0] in "+-" else g.split()
        out.append((jd, 15 * (float(h[0]) + float(h[1]) / 60 + float(h[2]) / 3600), (-1 if g[0] == "-" else 1) * (float(p[0]) + float(p[1]) / 60 + float(p[2]) / 3600), l[77:80]))
    return out

if __name__ == "__main__":
    O = read("places-2022.txt"); S = [observer(q[0], q[3]) for q in O]; start = np.array(json.load(open("orbit.json"))["state_au_au_per_day"]); keep = {}
    A = (2455859.08817, 53.691269, 44.821520, "568", "24 October 2011"); B = (2459336.674993, 193.516526, -28.241672, "W84", "2 May 2021")
    for w in "ABC":
        sig = [SIGMA[w].get(q[3], .5) for q in O]; say = lambda t, y, C, r, c, n: print("%s: a %.7f, error %.7f, chi-square %.1f for %d numbers less six" % (t, size(y), math.sqrt((lambda g: g @ C @ g)(slopes(lambda y: np.array([size(y)]), y)[0])), c, n))
        print("\nweighting", w); y, C, r, c = fit(O, S, sig, start); say("places of 2022 alone", y, C, r, c, 104); fore(y, C, A)
        for s in (.3, .05):
            y, C, r, c = fit(O + [A], S + [observer(A[0], A[3])], sig + [s], start); say("with 2011, allowed error %.2f" % s, y, C, r, c, 106); fore(y, C, B)
            if s == .3: keep["without 2021, " + w] = (y.tolist(), C.tolist())
        y, C, r, c = fit(O + [A, B], S + [observer(q[0], q[3]) for q in (A, B)], sig + [.3, .3], start); say("with both, allowed errors 0.30", y, C, r, c, 108); print("   left over: 2011 %.2f east %.2f north, 2021 %.2f east %.2f north" % tuple(r[-4:])); keep["with both, " + w] = (y.tolist(), C.tolist())
    json.dump(keep, open("states.json", "w"))
