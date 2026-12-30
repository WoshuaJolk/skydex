"""Counts the numbers of the entry again, from the tables beside it. Plain Python, no packages.

    python3 recount.py
    python3 recount.py --chart     (also writes chart.csv)
"""
import csv
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
GAS = -62.7                                   # km/s, radio frame: Arvidsson and others 2009, brightest radio light
CLUSTER = (317.9589, 52.3790)                 # the crowded middle that one sees, 5 arcseconds from the place in Kronberger and others 2006
RADIO_PEAK = (318.120417, 52.539722)          # Arvidsson and others 2009
BUBBLE = (92.921, 2.823, 24.8)                # Anderson and others 2014, columns of the catalog: galactic place, radius in arcminutes
STARS = {"A": (317.968753, 52.363282), "B": (317.963285, 52.379799), "C": (317.842664, 52.362912), "D": (318.281640, 52.426214)}
# Gaia DR4: parallax, its error, Gaia's own bias, in thousandths of an arcsecond. B has no usable value.
PARALLAX = {"A": (-0.1206, 0.0324, -0.0529), "C": (0.0051, 0.0330, -0.0525), "D": (0.0677, 0.0256, -0.0525)}
NAN = float("nan")


def num(text):
    try:
        return float(text)
    except ValueError:
        return NAN


def table(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def median(v):
    v = sorted(v)
    n = len(v)
    return (v[(n - 1) // 2] + v[n // 2]) / 2


def apart(p, q):
    """arcminutes between two places"""
    a, d, b, e = (math.radians(x) for x in (*p, *q))
    c = math.sin((d - e) / 2) ** 2 + math.cos(d) * math.cos(e) * math.sin((a - b) / 2) ** 2
    return 60 * math.degrees(2 * math.asin(math.sqrt(c)))


def from_galactic(lon, lat):
    pole_ra, pole_dec, node = (math.radians(x) for x in (192.85948, 27.12825, 122.93192))
    l, b = math.radians(lon), math.radians(lat)
    d = math.asin(math.sin(b) * math.sin(pole_dec) + math.cos(b) * math.cos(pole_dec) * math.cos(node - l))
    a = pole_ra + math.atan2(math.cos(b) * math.sin(node - l), math.sin(b) * math.cos(pole_dec) - math.cos(b) * math.sin(pole_dec) * math.cos(node - l))
    return math.degrees(a) % 360, math.degrees(d)


def radio_speed(r):
    """the speed as radio astronomers count it: the Sun moves 20 km/s toward 270.96, +30.00 degrees"""
    a, d, p, q = (math.radians(x) for x in (num(r["ra_deg"]), num(r["dec_deg"]), 270.96, 30.0))
    return num(r["speed_sun_km_s"]) + 20 * (math.sin(d) * math.sin(q) + math.cos(d) * math.cos(q) * math.cos(a - p))


def usable(r):
    return num(r["speed_error"]) <= 5 and not num(r["temperature_gaia_k"]) > 7000 and not math.isnan(num(r["speed_sun_km_s"]))


def mean_parallax(rows):
    """each star less Gaia's own bias, errors times 1.3, stars more than 4 errors off the median left out once, 0.015 as an error all share"""
    use = [r for r in rows if num(r["parallax_error"]) < 0.06 and num(r["ruwe"]) < 1.4 and not math.isnan(num(r["gaia_parallax_bias"]))]
    p = [num(r["parallax_mas"]) - num(r["gaia_parallax_bias"]) for r in use]
    e = [1.3 * num(r["parallax_error"]) for r in use]
    m = median(p)
    keep = [i for i in range(len(p)) if abs(p[i] - m) < 4 * e[i]]
    w = [1 / e[i] ** 2 for i in keep]
    mean = sum(a * p[i] for a, i in zip(w, keep)) / sum(w)
    out = [use[i] for i in range(len(use)) if i not in keep]
    return mean, math.hypot(sum(w) ** -0.5, 0.015), len(keep), out


def solve(m, y):
    """a small set of linear equations; gives the inverse, too"""
    n = len(m)
    a = [list(m[i]) + [y[i]] + [1.0 if j == i else 0.0 for j in range(n)] for i in range(n)]
    for i in range(n):
        k = max(range(i, n), key=lambda r: abs(a[r][i]))
        a[i], a[k] = a[k], a[i]
        a[i] = [x / a[i][i] for x in a[i]]
        for r in range(n):
            if r != i:
                a[r] = [x - a[r][i] * z for x, z in zip(a[r], a[i])]
    return [r[n] for r in a], [r[n + 1:] for r in a]


# the line, the even light beside it, the shape of the even light, and the least error of one picture
RULES = {"6": ((4.735, 4.792), ((4.56, 4.62), (4.69, 4.72), (4.81, 4.93)), lambda x: math.log(x / 4.76), 0.02),
         "4": ((3.045, 3.135), ((2.84, 2.99), (3.38, 3.58)), lambda x: x ** -1.6 - 3.09 ** -1.6, 0.03)}


def extra_light(rows, detector):
    """light above the even light, as a share of it: one slope for all visits, one height for each visit"""
    line, sides, shape, floor = RULES[detector]
    q = sorted((num(r["day_mjd"]), num(r["color_micrometers"]), num(r["light_millijansky"]), num(r["error"])) for r in rows if r["detector"] == detector and num(r["light_millijansky"]) > 0)
    typical = median([p[3] for p in q])
    q = [p for p in q if p[3] <= 2 * typical]
    visit, visits = 0, []
    for i, p in enumerate(q):
        visit += i > 0 and p[0] - q[i - 1][0] > 20
        visits.append(visit)
    side = [any(a < p[1] < b for a, b in sides) for p in q]
    good = [v for v in range(visit + 1) if sum(s for s, w in zip(side, visits) if w == v) >= 2]
    pick = [i for i in range(len(q)) if visits[i] in good]
    q, visits, side = [q[i] for i in pick], [visits[i] for i in pick], [side[i] for i in pick]
    y = [math.log(p[2]) for p in q]
    w = [1 / math.hypot(p[3] / p[2], floor) for p in q]
    a = [[shape(p[1])] + [1.0 if v == g else 0.0 for g in good] for p, v in zip(q, visits)]
    n, keep = len(good) + 1, list(side)
    for _ in range(4):
        k = [i for i in range(len(q)) if keep[i]]
        m = [[sum(a[i][r] * a[i][c] * w[i] ** 2 for i in k) for c in range(n)] for r in range(n)]
        fit, inverse = solve(m, [sum(a[i][r] * y[i] * w[i] ** 2 for i in k) for r in range(n)])
        off = [(y[i] - sum(s * t for s, t in zip(a[i], fit))) * w[i] for i in range(len(q))]
        limit = 3 * max(1, 1.4826 * median([abs(o) for o, s in zip(off, side) if s]))
        new = [s and abs(o) < limit for o, s in zip(off, side)]
        if sum(new) < n + 1 or any(not any(b and v == g for b, v in zip(new, visits)) for g in good) or new == keep:
            break
        keep = new
    spread = max(1, 1.4826 * median([abs(o) for o, b in zip(off, keep) if b]))
    k = [i for i in range(len(q)) if line[0] < q[i][1] < line[1]]
    total = sum(w[i] ** 2 for i in k)
    x = math.exp(sum(off[i] * w[i] for i in k) / total) - 1
    g = [sum(a[i][r] * w[i] ** 2 for i in k) / total for r in range(n)]
    error = spread * math.sqrt(1 / total + sum(g[r] * inverse[r][c] * g[c] for r in range(n) for c in range(n))) * (1 + max(x, 0))
    return x, error, [(p[1], math.exp(o / b)) for p, o, b in zip(q, off, w)]


def main():
    middle = from_galactic(*BUBBLE[:2])
    clusters = len(table("clusters-around.csv"))
    print("THE PLACE")
    for word, place in (("the middle of the bubble's dust", middle), ("the brightest radio light", RADIO_PEAK)):
        d = apart(CLUSTER, place)
        print("  cluster to %s: %.1f arcminutes; one of %d clusters on 200 square degrees lies so near by chance in 1 of %.0f cases" % (word, d, clusters, 200 / (clusters * math.pi * (d / 60) ** 2)))
    for n, p in STARS.items():
        print("  star %s: %.1f arcminutes from the cluster, %.1f from the bubble's middle (radius %.1f)" % (n, apart(p, CLUSTER), apart(p, middle), BUBBLE[2]))

    members = table("members.csv")
    print("\nTEST 1, SPEED")
    fast = sorted((radio_speed(r), num(r["speed_error"]), r["gaia_dr3"]) for r in members if usable(r))
    for v, e, name in fast:
        print("  %s %.1f ± %.1f km/s" % (name, v, e))
    m = median([v for v, _, _ in fast])
    print("  %d members, middle value %.1f, off the gas by %.1f" % (len(fast), m, abs(m - GAS)))
    rough = [radio_speed(r) for r in members if num(r["speed_error"]) > 5]
    print("  left out for errors above 5: %d members, %.0f to %.0f km/s" % (len(rough), min(rough), max(rough)))
    every = median(rough + [v for v, _, _ in fast])
    print("  with all %d the middle value would be %.1f, off by %.1f" % (len(rough) + len(fast), every, abs(every - GAS)))
    twice = {"2175527177401128448", "2175534564744942464"}
    m = median([v for v, _, name in fast if name not in twice])
    print("  without the two that also count as hot: middle value %.1f, off by %.1f" % (m, abs(m - GAS)))
    others = [radio_speed(r) for r in table("other-far-stars.csv") if usable(r)]
    near = sum(abs(v - GAS) <= 10 for v in others)
    print("  other far stars within 10 km/s of the gas: %d of %d, %.0f in 100" % (near, len(others), 100 * near / len(others)))
    below, above = sum(v < GAS - 10 for v in others) / len(others), sum(v > GAS + 10 for v in others) / len(others)
    three = lambda p: sum(math.comb(5, k) * p ** k * (1 - p) ** (5 - k) for k in (3, 4, 5))
    print("  middle value of five such stars within 10 km/s of the gas: %.0f in 100" % (100 * (1 - three(below) - three(above))))

    print("\nTEST 2, DISTANCE")
    p, e, n, _ = mean_parallax(table("berkeley-55.csv"))
    print("  Berkeley 55: %.4f ± %.4f from %d stars; known 0.3518; %.1f errors off" % (p, e, n, abs(p - 0.3518) / e))
    found = [r for r in members if r["found_in_dr4"] == "yes"]
    p, e, n, out = mean_parallax(found)
    cluster_parallax = p
    distance = 1 / p
    print("  Kronberger 80: %d members, %d found in Gaia DR4, %.4f ± %.4f from %d stars (left out: %s)" % (len(members), len(found), p, e, n, ", ".join(r["gaia_dr3"] for r in out)))
    print("  distance %.1f kiloparsecs (%.1f to %.1f), %.0f light years" % (distance, 1 / (p + e), 1 / (p - e), distance * 3261.6))
    for d in (4.3, 5.8, 7.0, 7.2, 10.0):
        print("  %.1f kiloparsecs: %.1f errors off" % (d, abs(1 / d - p) / e))
    for name, (value, error, bias) in PARALLAX.items():
        print("  star %s: %.3f ± %.3f, %.1f errors off the cluster" % (name, value - bias, 1.3 * error, abs(value - bias - cluster_parallax) / (1.3 * error)))
    print("  against 4.3 the bubble needs %.1f times the light; 170 by 420 parsecs become %.0f by %.0f" % ((distance / 4.3) ** 2, 170 * distance / 4.3, 420 * distance / 4.3))
    print("  from the cluster to the brightest radio light and to star D: %.0f and %.0f parsecs there" % tuple(distance * 1000 * math.radians(a / 60) for a in (apart(CLUSTER, RADIO_PEAK), apart(CLUSTER, STARS["D"]))))

    print("\nTEST 3, HOT HELIUM (extra light in percent)")
    light = {}
    for r in table("helium-light.csv"):
        light.setdefault(r["star"], []).append(r)
    rows, curves, most = table("helium.csv"), {}, []
    for r in rows:
        x, e, curve = extra_light(light[r["star"]], "6")
        if r["star"] in STARS:
            y, g, _ = extra_light(light[r["star"]], "4")
            curves[r["star"]] = curve
            print("  %s: %.1f ± %.1f at 4.76 and %.1f ± %.1f at 3.09 micrometers" % (r["star"], 100 * x, 100 * e, 100 * y, 100 * g), "| second agent: %.0f and %.0f" % (num(r["second_agent_4763"]), num(r["second_agent_309"])) if r["second_agent_4763"] else "")
        else:
            curves[r["star"]] = curve
            most.append((100 * x, 100 * e, r["star"], r["kind"]))
    print("  the other %d stars: %d reach 10 percent; the highest is %s with %.1f ± %.1f" % (len(most), sum(x >= 10 for x, *_ in most), max(most)[2], *max(most)[:2]))
    for kind in dict.fromkeys(r["kind"] for r in rows):
        q = [r for r in rows if r["kind"] == kind]
        print("  %s: %d measured, %d clear" % (kind, len(q), sum(r["helium_word"] == "clear" for r in q)))
    nine = [r for r in rows if r["second_agent_4763"] and r["star"] not in STARS]
    print("  second agent, %d comparison stars: highest %.0f percent" % (len(nine), max(num(r["second_agent_4763"]) for r in nine)))

    print("\nTEST 4, LIGHT")
    distance = 8.21
    need = 4.5e49 * (distance / 4.3) ** 2
    print("  needed at %.1f kiloparsecs: %.1e ultraviolet photons a second" % (distance, need))
    for dust in (0.66, 0.49):
        hot = []
        for r in members:
            j, h, k = (num(r[c]) for c in ("j_mag", "h_mag", "k_mag"))
            if math.isnan(j + h + k) or any(apart((num(r["ra_deg"]), num(r["dec_deg"])), p) < 2 / 60 for p in STARS.values()):
                continue
            if (j - h) - 1.83 * (h - k) < 0.1 and k - 5 * math.log10(distance * 100) - dust * (j - k + 0.21) <= -3.3:
                hot.append(r)
        sure = [r for r in hot if all(c in "ABCD" for c in r["2mass_quality"][:3])]
        for word, n in (("all", len(hot)), ("with good brightnesses", len(sure)), ("those less the two with a good speed", len(sure) - 2), ("all less these two", len(hot) - 2)):
            print("  dust ratio %.2f, %d hot members (%s): %.1f times the need at least, %.1f with middle values" % (dust, n, word, (4 * 4e48 + n * 1e48) / need, (4 * 1.3e49 + n * 6e48) / need))
        print("  with a third of the middle value for each of these %d: %.1f times the need" % (len(hot), (4 * 1.3e49 + len(hot) * 2e48) / need))
        cool = [r for r in hot if num(r["temperature_gaia_k"]) < 7000]
        print("  Gaia's program puts %d of these %d below 7,000 degrees" % (len(cool), len(hot)))
    print("  the four stars alone: %.1f times the need with middle values" % (4 * 1.3e49 / need))

    if "--chart" in sys.argv:
        with open(HERE / "chart.csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["color_micrometers", "light", "star"])
            groups = [("Star " + n, curves[n]) for n in "DACB"] + [("47 other stars", [p for n in curves if n not in STARS for p in curves[n]])]
            for name, points in groups:                 # middle values in steps of 0.02 micrometers
                steps = {}
                for x, y in points:
                    if 4.56 <= x < 4.94:
                        steps.setdefault(int((x - 4.56) / 0.02 + 1e-9), []).append(y)
                w.writerows([["%.2f" % (4.57 + 0.02 * k), "%.2f" % median(v), name] for k, v in sorted(steps.items())])


if __name__ == "__main__":
    main()
