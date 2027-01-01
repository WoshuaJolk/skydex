"""Recounts the numbers of this follow-up in plain Python (no packages, no network, a few seconds):  python3 check.py
1. Both rounds of the judges, from rounds.csv.
2. How far each light lies from the orbit through the nights of both names, which doesn't know it, and how far from an orbit of one name alone.
3. By how much the sum of squared misses grows when the light joins the common orbit (about 2 a night is normal).
4. Does the light move from picture to picture as the common orbit says?
5. How often would a stray light fall into the circle? For the pair without a light in its circle: how often as near as the light beside it?
The orbits are carried through the years by the program of the entry itself (folder findings/code/ of the same name)."""
import csv, importlib.util, os
from math import hypot, cos, radians, exp, pi
HERE = os.path.dirname(os.path.abspath(__file__)); ENTRY = os.path.join(HERE, *[".."] * 4, "code", "one-orbit-for-two-names-beyond-neptune"); s = importlib.util.spec_from_file_location("entry", os.path.join(ENTRY, "check.py")); entry = importlib.util.module_from_spec(s); s.loader.exec_module(entry)
read = lambda f, folder=HERE: list(csv.DictReader(open(os.path.join(folder, f)))); bad = []
def say(text, ok=True): print(("" if ok else "NOT AS ON THE PAGE: ") + text); ok or bad.append(text)

R = read("rounds.csv"); say("1. The judges")
for n, want in (("1", ((3, 6), (0, 26, 2), (5, 6))), ("2", ((6, 7), (0, 26, 3), (4, 5), (13, 13)))):
    q = lambda place, group=None: [r["answer"] for r in R if r["round"] == n and r["place"] == place and group in (None, r["group"])]; a, b, c, d = q("foretold", "counted"), q("empty"), q("foretold", "joined by the Center"), q("planted"); k = lambda x, w="light": x.count(w)
    say("   round %s: pairs with a light %d of %d; empty places called light %d of %d (%d can't tell); pairs joined by the Center %d of %d; lights put in by hand %d of %d" % (n, k(a), len(a), k(b), len(b), k(b, "unclear"), k(c), len(c), k(d), len(d)), ((k(a), len(a)), (k(b), len(b), k(b, "unclear")), (k(c), len(c)), *([(k(d), len(d))] if d else [])) == want)
far = [hypot(float(r["said_east"]) - float(r["planted_east"]), float(r["said_north"]) - float(r["planted_north"])) for r in R if r["place"] == "planted"]; say("   the judge put the %d planted lights within %.1f arcseconds of where they were" % (len(far), max(far)), max(far) < .5)

O = {(r["first"], r["second"], r["orbit"]): r for r in read("orbits.csv")}; N, G, X = {}, {}, {}
for r in read("nights.csv", ENTRY): N.setdefault(r["name"], []).append(r)
for f, d in (("lights.csv", G), ("exposures.csv", X)):
    for r in read(f): d.setdefault((r["first"], r["second"]), []).append(r)
arcsec = lambda q: [dict(r, error=1) for r in q]; total = lambda o, q: sum(m * m for m in entry.misses(o, q)); alone, joined = [], []
say("2. and 3. The lights (distances in arcseconds)\n   %-25s %8s %8s %10s %11s %8s   %s" % ("pair", "circle", "common", "first only", "second only", "growth", "judge"))
for (a, b), g in G.items():
    both, one, two = [max(entry.misses(O[a, b, k], arcsec(g))) for k in ("both", "first", "second")]; old = N[a] + N[b]; grow = total(O[a, b, "both with light"], old + g) - total(O[a, b, "both"], old); circle = float(g[0]["circle_arcsec"]); inside = both <= circle
    say("   %-11s + %-11s %8.1f %8.2f %10.0f %11.0f %4.1f for %d   %s" % (a, b, circle, both, one, two, grow, 2 * len(g), g[0]["judge"]), inside == (g[0]["judge"] == "light") and (grow < 3.5 * 2 * len(g)) == inside)
    if inside and a != "2019 GR140": alone += [one, two]; joined.append(both)
say("   the six pairs: one name alone misses the light by %.0f to %.0f arcseconds, both together by %.1f to %.1f" % (min(alone), max(alone), min(joined), max(joined)), len(joined) == 6 and round(min(alone)) == 10 and round(max(alone)) == 686 and max(joined) < 3.8)
say("4. Movement between the first and the last picture of a night (arcseconds)")
def ahead(o, r):
    """where the orbit wants the body, seen from the light: arcseconds east and north (from the distances to three test places)"""
    d = lambda e, n: entry.misses(o, [dict(r, ra=float(r["ra"]) + e / 3600 / cos(radians(float(r["dec"]))), dec=float(r["dec"]) + n / 3600, error=1)])[0]**2
    return (d(0, 0) - d(1, 0) + 1) / 2, (d(0, 0) - d(0, 1) + 1) / 2
W = {"2016 FR203": (1.6, 1.4), "2011 HL103": (5.6, 5.5), "2011 KW48": (3.2, 3.0)}; moving = []
for (a, b), q in X.items():
    for date in sorted({r["time"][:10] for r in q}):
        e = [r for r in q if r["time"][:10] == date]
        if len(e) < 2: continue
        u, v = e[0], e[-1]; o = O[a, b, "both"]; move = [(float(v["ra"]) - float(u["ra"])) * 3600 * cos(radians(float(u["dec"]))), (float(v["dec"]) - float(u["dec"])) * 3600]; told = [m + y - x for m, x, y in zip(move, ahead(o, u), ahead(o, v))]; off = hypot(move[0] - told[0], move[1] - told[1]); yes = hypot(*told) > 1 and off < hypot(*told) / 2
        if yes: moving.append(a)
        say("   %-11s + %-11s %s, %3.0f minutes: moved %.1f, foretold %.1f, apart by %.1f: %s" % (a, b, date, (float(v["day"]) - float(u["day"])) * 1440, hypot(*move), hypot(*told), off, "moves as foretold" if yes else "can't tell"), not yes or (round(hypot(*move), 1), round(hypot(*told), 1)) == W.get(a))
say("   moving as foretold: " + ", ".join(sorted(moving)), sorted(moving) == sorted(W))
say("5. Stray lights: how often does a spot as strong as the light fall into the circle by chance?")
odds = {"2015 KY178": 367, "2016 FR203": 43, "2003 GM53": 15, "2011 KW48": 18, "2016 FY59": 172, "2011 HL103": 7, "2019 GR140": 5}
for (a, b), g in G.items():
    for r in g:
        out = r["judge"] != "light"; reach = entry.misses(O[a, b, "both"], arcsec([r]))[0] if out else float(r["circle_arcsec"]); p = 1 - exp(-float(r["spots"]) / float(r["area_arcsec2"]) * pi * reach**2); say("   %-11s + %-11s %s: %s%s" % (a, b, r["date"], "1 in %.0f" % (1 / p) if p > .001 else "less than 1 in 1,000", ", out to the light beside the circle (%.1f)" % reach if out else ""), a not in odds or abs(1 / p - odds[a]) < .05 * odds[a] + .5)
near = min(float(r["nearest_listed_arcsec"]) for g in G.values() for r in g); say("   the nearest body of the Paris list (SkyBoT) lies %.0f arcseconds from a light" % near, near > 70)
print("everything as on the page" if not bad else "%d numbers differ" % len(bad)); raise SystemExit(bool(bad))
