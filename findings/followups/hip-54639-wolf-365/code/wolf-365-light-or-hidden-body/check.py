#!/usr/bin/env python3
"""Wolf 365: counts the numbers of this follow-up again from the attached tables. No network, a few seconds. Needs numpy and scipy.

    python3 check.py            prints every number and whether it is the one in the text
    python3 check.py --write    also writes the table behind the chart
"""
import csv
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FIRST = os.path.join(HERE, "..", "gemini-north-speckle-2025", "check.py")      # the first follow-up's own program
total = [0, 0]


def say(what, value, text):
    value = tuple(v.item() if hasattr(v, "item") else v for v in value) if isinstance(value, tuple) else value.item() if hasattr(value, "item") else value
    same = value == text
    total[0] += 1
    total[1] += not same
    print("  %-92s %s  %s" % (what, value, "as in the text" if same else "TEXT SAYS %s" % (text,)))


def rows(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def direction(east, north):
    return np.degrees(np.arctan2(east, north)) % 360


def turn(a, b):
    """smallest angle between two lines through the star, in degrees (a line has no front or back)"""
    return (a - b + 90) % 180 - 90


# 1. The camera: known pairs give its scale and its direction. In red the picture is a mirror image of the sky, in blue it isn't.
def camera(pairs, mirrored):
    x, y, d, w = (np.array([float(p[k]) for p in pairs]) for k in ("x_pixels", "y_pixels", "gaia_distance_mas", "gaia_direction_deg"))
    scale = np.mean(d / np.hypot(x, y))
    angles = np.radians(2 * (w - direction(mirrored * x, y)))
    return scale, np.degrees(np.arctan2(np.sin(angles).mean(), np.cos(angles).mean())) / 2, mirrored


def on_the_sky(x, y, cam):
    return cam[0] * np.hypot(x, y), (direction(cam[2] * x, y) + cam[1]) % 360


PAIRS = {c: [p for p in rows("pairs.csv") if p["color"] == c] for c in ("red", "blue")}
cams = {}
print("1. The camera")
for color, mirrored in (("red", -1), ("blue", 1)):
    def misfit(m):
        cam = camera(PAIRS[color], m)
        return max(abs(turn(on_the_sky(float(p["x_pixels"]), float(p["y_pixels"]), cam)[1], float(p["gaia_direction_deg"]))) for p in PAIRS[color])
    cams[color] = camera(PAIRS[color], mirrored)
    say(color + ": mirrored or not fits the pairs better", min((1, -1), key=misfit), mirrored)
say("red: mas a pixel", round(cams["red"][0], 2), 10.58)
say("our search begins 8 pixels from the star, mas", round(8 * cams["red"][0]), 85)
say("known pairs for red and for blue", (len(PAIRS["red"]), len(PAIRS["blue"])), (4, 2))
for color, mirrored, text in (("red", -1, (2.7, 0.8)), ("blue", 1, (0.4, 0.3))):
    off = []
    for p in PAIRS[color]:
        d, w = on_the_sky(float(p["x_pixels"]), float(p["y_pixels"]), camera([q for q in PAIRS[color] if q is not p], mirrored))
        off.append((abs(d / float(p["gaia_distance_mas"]) - 1) * 100, abs(turn(w, float(p["gaia_direction_deg"])))))
    say(color + ": a pair left out comes back within (percent, degrees)", (round(max(o[0] for o in off), 1), round(max(o[1] for o in off), 1)), text)
diagonals = sorted(on_the_sky(1, s, cams["red"])[1] % 180 for s in (1, -1))
say("the camera's two diagonals on the sky, degrees", tuple(round(v) for v in diagonals), (46, 136))

# 2. The two maps. Rows: y = 0 to 45 pixels, columns: x = -45 to 45, steps of half a pixel. The other half is its mirror image.
print("\n2. The light")
say("Wolf 365: light-years for a parallax of 12.17 mas", round(3261.6 / 12.17), 268)
y, x = np.mgrid[0:91, -90:91] / 2.
r = np.hypot(x, y)
MAP = {c: np.loadtxt(os.path.join(HERE, c + "-map.csv"), delimiter=",") for c in ("red", "blue")}


def far(a, b):
    """distance of every point of the map from (a, b) or its mirror point"""
    return np.minimum(np.hypot(x - a, y - b), np.hypot(x + a, y + b))


def spots(m, how_many):
    """highest spots 8 to 40 pixels from the star, without the camera's own rows and columns: place, height, height over the scatter in the ring"""
    out, ok = [], (r >= 8) & (r <= 40) & (abs(x) > 1.5) & (y > 1.5)
    top = np.zeros_like(ok)
    top[1:-1, 1:-1] = np.all([m[1:-1, 1:-1] >= m[1 + i:90 + i, 1 + j:180 + j] for i in (-1, 0, 1) for j in (-1, 0, 1)], axis=0)
    for i, j in sorted(zip(*np.where(ok & top)), key=lambda q: -m[q])[:how_many]:
        a, b, c = x[i, j], y[i, j], m[i - 1:i + 2, j - 1:j + 2]
        ring = m[(abs(r - r[i, j]) < 4) & (far(a, b) > 4)]
        a += .25 * (c[1, 2] - c[1, 0]) / (2 * c[1, 1] - c[1, 0] - c[1, 2])
        b += .25 * (c[2, 1] - c[0, 1]) / (2 * c[1, 1] - c[0, 1] - c[2, 1])
        out.append((a, b, m[i, j], m[i, j] / (1.4826 * np.median(abs(ring - np.median(ring))))))
    return out


red, blue = spots(MAP["red"], 1), spots(MAP["blue"], 2)
place = {}
say("a coin of 2 cm at 20 km, mas", round(.02 / 20000 * 206264806, -1), 210.0)
for name, s, cam, text in (("red", red[0], cams["red"], (205, 315, 11.5)), ("blue", blue[0], cams["blue"], (203, 314, 4.6)), ("blue, second highest", blue[1], cams["blue"], (135, 310, 2.2))):
    d, w = on_the_sky(s[0], s[1], cam)
    w = max(w, (w + 180) % 360)                 # of the two mirror points the western one
    place[name] = d, w
    say("%s: mas from the star, degrees, times the scatter" % name, (round(d), round(w), round(float(s[3]), 1)), text)
say("blue: second highest spot, height against the highest", round(blue[1][2] / blue[0][2], 2), 0.65)
say("red light: degrees from the camera's diagonal", round(min(abs(turn(place["red"][1], v)) for v in diagonals), 1), 0.4)
say("where a pattern of the telescope would stand in blue, mas", round(place["red"][0] * 562 / 832), 138)
say("light of the star against the light, for 4.79 magnitudes", round(10 ** (.4 * 4.79)), 82)
rec = {c: np.array([[float(q["x_pixels"]), float(q["y_pixels"])] for q in rows("recordings.csv") if q["color"] == c]) for c in ("red", "blue")}
for c, s, n in (("red", red[0], 6), ("blue", blue[0], 2)):
    near = [min(np.hypot(*(q - s[:2])), np.hypot(*(q + s[:2]))) <= 1.5 for q in rec[c]]
    say("%s: single recordings whose highest spot is this one, of six" % c, sum(near), n)
ring = np.pi * (40 ** 2 - 8 ** 2) / 2
say("blue: luck puts the highest spot within 1.5 pixels, percent: anywhere, only near a diagonal", (round(100 * np.pi * 1.5 ** 2 / ring, 1), round(100 * np.pi * 1.5 ** 2 / ring / (80 / 360), 1)), (0.3, 1.3))

# 3. Orbits that fit the swing. Gemini isn't used in them.
print("\n3. The swing: 72,000 orbits, 18,000 for each of four assumptions")
N = rows("orbit-counts.csv")
KINDS = list(dict.fromkeys(q["assumption"] for q in N))


def counted(kind, quantity):
    """every orbit's value, to the lower end of its step"""
    q = [p for p in N if (p["assumption"], p["quantity"]) == (kind, quantity)]
    return np.repeat([float(p["from"]) for p in q], [int(p["orbits"]) for p in q])


far_out, masses, lines = ([counted(k, q) for k in KINDS] for q in ("distance_mas", "mass_suns", "direction_deg_at_185_to_215_mas"))


def least_and_most(values, digits=0):
    return tuple(round(float(f(values)), digits) if digits else round(float(f(values))) for f in (min, max))


def range95(lists, digits=0):
    ends = np.array([np.percentile(v, [2.5, 97.5]) for v in lists])
    return tuple(round(float(v), digits) if digits else round(float(v)) for v in (ends[:, 0].min(), ends[:, 1].max()))


say("orbits", sum(map(len, far_out)), 72000)
say("mass, 95 percent, widest of the four, suns", (range95(masses, 3)[0], range95(masses, 2)[1]), (0.023, 0.42))
say("orbits at 185 to 215 mas on 18 February 2025, of 100: least and most", least_and_most([100 * ((d >= 185) & (d < 215)).mean() for d in far_out]), (4, 7))
say("orbits there or farther, of 100: least and most", least_and_most([100 * (d >= 185).mean() for d in far_out]), (6, 12))
say("orbits closer than 85 mas, of 100: least and most", least_and_most([100 * (d < 85).mean() for d in far_out]), (49, 63))
say("distance in the middle orbit, mas, to the lower end of its step: least and most", least_and_most([np.median(d) for d in far_out]), (73, 86))
say("direction of the orbits at 185 to 215 mas, 95 percent, widest of the four", range95(lines), (301, 322))
say("chance that any direction falls into 298 to 328 degrees (3 degrees added for errors): one in", round(180 / (328 - 298)), 6)
say("camera's diagonals that cross these directions, of two", sum(298 <= v + 180 <= 328 for v in diagonals), 1)

# 4. If the light is the hidden body
print("\n4. Orbits that also have to pass through the light")
L = rows("orbits-with-the-light.csv")


def widest(quantity, used=None, digits=0):
    q = [p for p in L if p["quantity"] == quantity and used in (None, p["used"])]
    lo, hi = min(float(p["p2.5"]) for p in q), max(float(p["p97.5"]) for p in q)
    return (round(lo, digits), round(hi, digits)) if digits else (round(lo), round(hi))


say("mass with place and brightness, suns", widest("mass_suns", "place and brightness", 2), (0.10, 0.18))
say("mass with the place alone, suns", widest("mass_suns", "place", 2), (0.09, 0.49))
say("one turn, years", widest("period_years"), (55, 276))
say("December 2006, mas", widest("distance_december_2006_mas"), (27, 83))
say("middle of 2017, mas and degrees", widest("distance_mid_2017_mas") + widest("direction_mid_2017_deg"), (133, 195, 300, 310))
say("spring 2027, mas and degrees", widest("distance_spring_2027_mas") + widest("direction_spring_2027_deg"), (191, 217, 315, 320))
say("speed in early 2009 against the middle of 2017, km/s", widest("speed_early_2009_minus_mid_2017_km_s", digits=2), (-0.95, -0.40))
middle = [float(p["p50"]) for p in L if p["quantity"] == "direction_mid_2017_deg"]
say("spot in Gaia's own picture (315 degrees): off by at least, and from the middle value", (315 - widest("direction_mid_2017_deg")[1], round(315 - sum(middle) / len(middle))), (5, 10))
fault = place["red"][0], max(diagonals) + 180
say("a fault on the camera's diagonal, camera not turned: mas and degrees", tuple(round(v) for v in fault), (205, 316))
say("     inside the range for the hidden body in spring 2027", all(widest(q)[0] <= v <= widest(q)[1] for q, v in zip(("distance_spring_2027_mas", "direction_spring_2027_deg"), fault)), True)
move = np.array([-0.568, -0.514]) * 2.1
start = place["red"][0] / 1000 * np.array([np.sin(np.radians(place["red"][1])), np.cos(np.radians(place["red"][1]))])
say("a star far behind, spring 2027: arcseconds from Wolf 365", round(float(np.hypot(*(start - move))), 1), 1.6)

# 5. The first follow-up's own program with one line changed
print("\n5. One line in the first follow-up's program")
half = np.loadtxt(os.path.join(HERE, "blue-average.csv"), delimiter=",")       # y = -128 to 0. The rest is its mirror image
full = np.zeros((256, 256))
full[:129] = half
full[129:, 1:] = half[127:0:-1, :0:-1]
full[129:, 0] = half[127:0:-1, 0]
source = open(FIRST, encoding="utf-8").read()
OLD = "w[(Y == 0) | (X == 0)] = 0"
say("the line is in the program once", source.count(OLD), 1)


def highest(line):
    program = {"__file__": FIRST, "__name__": "copy"}
    exec(compile(source.replace(OLD, line), "copy of the first follow-up's program", "exec"), program)
    image = program["response"](full, 562)
    got = program["measure"](image, 562, (14.6974, 14.5947))
    b, a = (np.indices(image.shape) - 256) / 2
    rest = np.where(np.minimum(np.hypot(a - got[0], b - got[1]), np.hypot(a + got[0], b + got[1])) > 3, image, -np.inf)
    second = program["measure"](rest, 562, (14.6974, 14.5947))              # the same search without the highest spot
    return tuple(float(v) for v in got[:2]), round(float(got[3]), 2), tuple(float(v) for v in second[:2]), round(100 * float(second[3] / got[3]))


say("as published: highest spot in the averaged blue map, pixels, and its score", highest(OLD)[:2], ((16.5, 0.0), 0.36))
for n, text in ((1, ((9.0, 10.5), 78)), (2, ((9.0, 10.5), 89)), (3, ((8.5, 11.0), 86))):
    got = highest("w[(abs(Y) <= %d) | (abs(X) <= %d)] = 0" % (n, n))
    say("rows and columns up to %d from the middle left out, too" % n, got[0], (14.0, 15.0))
    say("     second highest spot, and its height in percent of the highest", got[2:], text)
say("distance from the place where the first follow-up expects the red light in blue, pixels", round(float(np.hypot(14 - 14.6974, 15 - 14.5947)), 1), 0.8)

o = rows("orbits.csv")                       # 4,000 of the 72,000 orbits
east, north = (np.array([float(q[k]) for q in o]) for k in ("east_mas_2025.13", "north_mas_2025.13"))

# The table behind the chart: every fourth of them, the light and its mirror point
ORBIT, LIGHT, MIRROR = "Hidden body, one orbit each", "The light", "Its mirror point"
e, n = (place["red"][0] * f(np.radians(place["red"][1])) for f in (np.sin, np.cos))
chart = [("east_mas", "north_mas", "what")] + [("%d" % a, "%d" % b, ORBIT) for a, b in zip(east[::4], north[::4])] + [("%d" % round(e), "%d" % round(n), LIGHT), ("%d" % round(-e), "%d" % round(-n), MIRROR)]
if "--write" in sys.argv:
    with open(os.path.join(HERE, "chart.csv"), "w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(chart)
print("\n6. The chart")
with open(os.path.join(HERE, "chart.csv"), newline="") as f:
    say("chart.csv is the same as this calculation", [tuple(q) for q in csv.reader(f)] == chart, True)
say("orbits in the chart", len(chart) - 3, 1000)

print("\n%d numbers, %d not as in the text." % tuple(total))
raise SystemExit(1 if total[1] else 0)
