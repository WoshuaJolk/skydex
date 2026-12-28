"""Recompute the quoted numbers from the tables here. Standard library only.
model_depth.csv and speed_forecast.csv are the forecasts as first written, from the eclipse times before the light travel correction."""
import csv, os, math
H = os.path.dirname(os.path.abspath(__file__))
raw = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
rd = lambda n: [{k: float(v) for k, v in r.items()} for r in raw(n)]
T, E, M, A = rd("tess_depths.csv"), rd("eclipse_times.csv"), rd("model_depth.csv"), rd("asas_depths.csv")
V, F, J = rd("gaia_speeds.csv"), rd("speed_forecast.csv"), rd("joint_model_depth.csv")
Q = {r["quantity"]: float(r["value"]) for r in raw("joint_fit.csv")}
PAIR, ECLIPSE = 5.650579, 1329.8549  # days; main eclipse, BJD - 2457000
OUTER, FASTEST = 67.43, 1038.7       # days; foretold moment of greatest speed away


def least_squares(X, y):
    """Solve the normal equations. Returns numbers, their errors, leftovers and scatter."""
    n, k = len(X), len(X[0])
    a = [[sum(r[i] * r[j] for r in X) for j in range(k)] + [float(i == j) for j in range(k)] + [sum(r[i] * v for r, v in zip(X, y))] for i in range(k)]
    for i in range(k):
        p = max(range(i, k), key=lambda q: abs(a[q][i]))
        a[i], a[p] = a[p], a[i]
        a[i] = [v / a[i][i] for v in a[i]]
        for q in range(k):
            if q != i:
                a[q] = [u - a[q][i] * v for u, v in zip(a[q], a[i])]
    c = [r[-1] for r in a]
    left = [v - sum(p * q for p, q in zip(c, r)) for r, v in zip(X, y)]
    s2 = sum(v * v for v in left) / (n - k)
    return c, [math.sqrt(s2 * a[i][k + i]) for i in range(k)], left, math.sqrt(s2)


def terms(period=None):
    """Steady speed, slitless shift, 5.65-day orbit and, if asked, an outer orbit."""
    out = []
    for v in V:
        t = v["bjd_minus_2457000"]
        r = [1.0, v["offset_along_scan_arcsec"], -math.sin(2 * math.pi * (t - ECLIPSE) / PAIR)]
        if period:
            w = 2 * math.pi * (t - FASTEST) / period
            r += [math.cos(w), math.sin(w)]
        out.append(r)
    return out


Y = [v["speed_moving_star_km_s"] for v in V]


def pair_speeds():
    """(days from the foretold fastest moment, speed of the pair as a whole) after shift and inner orbit are removed"""
    c = least_squares(terms(OUTER), Y)[0]
    return [((v["bjd_minus_2457000"] - FASTEST + OUTER / 2) % OUTER - OUTER / 2, y - sum(a * b for a, b in zip(c[:3], r))) for v, y, r in zip(V, Y, terms())]


if __name__ == "__main__":
    print("deepest %.2f%%, shallowest %.2f%% in %.1f" % (max(t["main_depth_percent"] for t in T), *min((t["main_depth_percent"], t["year"]) for t in T)))
    r = [e["minutes_late"] - e["model_minutes_late"] for e in E]
    w = [1 / (e["error_min"] ** 2 + 0.35 ** 2) for e in E]
    print("%d eclipse times, weighted scatter about the first three-star model %.2f min" % (len(r), math.sqrt(sum(a * b * b for a, b in zip(w, r)) / sum(w))))
    shift = [e["light_travel_correction_s"] for e in E]
    wrong = max(abs((e["mid_btjd_tdb"] - e["mid_as_first_printed"]) * 86400 - s) for e, s in zip(E, shift))
    print("light travel corrections from %.0f to %+.0f s, table consistent to %.2f s" % (min(shift), max(shift), wrong))
    at = lambda y: min(M, key=lambda m: abs(m["year"] - y))["model_main_depth_percent"]
    new = lambda y: min(J, key=lambda m: abs(m["year"] - y))["joint_fit_main_depth_percent"]
    for y in (2027.0, 2027.5): print("depth %.1f: first model %.2f%%, joint fit curve %.2f%%" % (y, at(y), new(y)))
    chi = lambda f: sum(((a["main_depth_percent"] - f(a["year_middle"])) / a["error_percent"]) ** 2 for a in A)
    print("ASAS seasons, chi2 for 7 points: model %.1f, no eclipses %.1f, always 6.4%% %.1f" % (chi(at), chi(lambda y: 0), chi(lambda y: 6.4)))

    s0 = least_squares(terms(), Y)[3]
    c, e, _, s1 = least_squares(terms(OUTER), Y)
    swing = math.hypot(c[3], c[4])
    err = math.sqrt((c[3] * e[3]) ** 2 + (c[4] * e[4]) ** 2) / swing
    late = math.atan2(c[4], c[3]) / 2 / math.pi * OUTER
    f = [q["forecast_km_s"] for q in F]
    print("%d Gaia visits. Slitless shift %.1f km/s per arcsec (instrument alone: %.1f)" % (len(V), c[1], 0.0245 / 858 * 299792.458 / 0.0589))
    print("swing %.1f +- %.1f km/s, foretold 12.7 (%.1f as drawn, averaged over many laps); fastest away BJD %.1f, foretold %.1f" % (swing, err, (max(f) - min(f)) / 2, 2457000 + FASTEST + late, 2457000 + FASTEST))
    print("scatter without a third star %.1f km/s, with one %.1f" % (s0, s1))
    grid = [1 / (1 / 400 + i / 20000) for i in range(1951)]
    scan = sorted((least_squares(terms(p), Y)[3] ** 2 * (len(Y) - 5) / s1 ** 2, p) for p in grid)
    other = next(q for q in scan if abs(1 / q[1] - 1 / OUTER) > 1 / 1700)
    print("best rhythm from 10 to 400 days: %.1f days; the next, %.1f days, is worse by %.0f in chi2" % (scan[0][1], other[1], other[0] - scan[0][0]))

    pair, third = Q["brighter_of_pair"] + Q["fainter_of_pair"], Q["third_star"]
    size = ((pair + third) * (Q["outer_period"] / 365.25) ** 2) ** (1 / 3)  # au
    k = third / (pair + third) * size * 1.495978707e8 * 2 * math.pi / (Q["outer_period"] * 86400) * math.sin(math.radians(Q["outer_orbit_tilt_to_sky"]))
    print("joint fit weights %.2f, %.2f and %.2f Suns mean a swing of %.1f km/s; the measured swing alone asks for a third star of %.2f" % (Q["brighter_of_pair"], Q["fainter_of_pair"], third, k, third * (swing / k) ** 3))
    a, p, m = Q["gaia_star_a_orbit_size"] / Q["gaia_star_a_parallax"], Q["gaia_star_a_orbit_period"] / 365.25, 0.1
    for _ in range(100): m = (a ** 3 / p ** 2 * (0.97 + m) ** 2) ** (1 / 3)
    print("star A, Gaia's %.0f-day orbit: an unseen companion of about %.2f Suns if A weighs 0.97" % (Q["gaia_star_a_orbit_period"], m))
