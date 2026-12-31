"""python3 verify.py              counts the numbers of the entry again from the attached tables (a few seconds, standard library only)
python3 verify.py online 25    also takes 25 sightings at random and asks others: JPL Horizons where the asteroid stood at the middle of the exposure, the GAVO data centre what the SuperCOSMOS archive lists there"""
import csv, json, math, os, random, re, statistics as st, sys, urllib.parse, urllib.request
from collections import Counter, defaultdict
from coding import everything
HERE = os.environ.get("OUT", os.path.dirname(os.path.abspath(__file__))); read = lambda n: list(csv.DictReader(open(os.path.join(HERE, n), newline=""))); J = json.load(open(os.path.join(HERE, "counts.json"))); bad = []
SITE = {"Palomar": "675", "Siding Spring": "260", "La Silla": "809"}


def say(name, got, want): ok = got == want; print(("ok    " if ok else "WRONG ") + f"{name}: {got}" + ("" if ok else f"   expected {want}")); bad.extend([] if ok else [name])


def fetch(url, data=None): return urllib.request.urlopen(url, urllib.parse.urlencode(data).encode() if data else None, timeout=120).read().decode()


def horizons(asteroid, site, mjd):
    """right ascension, declination (degrees, J2000), motion east and north (arcsec per hour) of the asteroid as seen from the observatory, middle of the exposure in Universal Time"""
    q = dict(format="text", COMMAND=f"'{asteroid};'", OBJ_DATA="NO", EPHEM_TYPE="OBSERVER", CENTER=f"'{site}@399'", TLIST=str(mjd + 2400000.5), QUANTITIES="'1,3,9'", ANG_FORMAT="DEG", CSV_FORMAT="YES", EXTRA_PREC="YES", TIME_TYPE="UT")
    t = fetch("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q)); c = [x.strip() for x in t.split("$$SOE")[1].split("$$EOE")[0].strip().split(",")]; return tuple(float(x) for x in c[3:7]) + (float(c[7]) if c[7] != "n.a." else None,)


def archive(ra, de):
    """what the archive lists within half an arcsec of the place, from one photograph only"""
    q = "SELECT objidb, objidr1, objidr2, objidi, epoch FROM supercosmos.sources WHERE nplates = 1 AND 1 = CONTAINS(POINT(raj2000, dej2000), CIRCLE(%.6f, %.6f, 0.00014))" % (ra, de)
    return list(csv.reader(fetch("https://dc.g-vo.org/tap/sync", dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q)).strip().split("\n")))[1:]


P = read("plates.csv"); S = list(everything(HERE)); n = Counter(s[0]["plate_id"] for s in S); old = [s for s in S if s[5]]; C = read("controls.csv"); f = lambda k: sum(float(r[k]) for r in C)
print("--- all sightings"); say("sightings, photographs, asteroids", (len(S), len(P), len({s[1] for s in S})), tuple(J[k] for k in ("sightings", "photographs_with_sightings", "asteroids"))); say("  photographs whose number of sightings differs from plates.csv", sum(n[p["plate_id"]] != int(p["asteroids"]) for p in P), 0)
say("  whole trails", sum(s[4] == "W" for s in S), J["whole_trails"]); say("  the same asteroid twice on one photograph", len(S) - len({(s[0]["plate_id"], s[1]) for s in S}), 0); say("  farther than 3.5 degrees from the centre of the photograph in declination", sum(abs(s[3] - float(s[0]["dec"])) > 3.5 for s in S), 0); say("  measured before by others", sum(s[6] for s in S), J["measured_before_by_others"])
say("older than any known observation: sightings, asteroids", (len(old), len({s[1] for s in old})), (J["sightings_before_first_known"], J["asteroids_before_first_known"])); say("dates of the oldest and the latest photograph", (min(p["middle_UT"] for p in P)[:10], max(p["middle_UT"] for p in P)[:10]), (J["oldest"], J["latest"]))
first = {}
for s in old: t = 2000 + (float(s[0]["middle_MJD"]) - 51544.5) / 365.25; first[s[1]] = min(first.get(s[1], (9999,)), (t, s[5]))
for k in ("1", "5", "10", "20", "30", "40"): a, b = (sum(y + d - t >= int(k) for t, y in first.values()) for d in (0, 1)); say(f"  asteroids, older by at least {k} years: {J['at_least_years'][k]}, and the table, which has the year only, gives {a} to {b}", a <= J["at_least_years"][k] <= b, True)
print("--- by chance"); say("several objects, one object of the right brightness: found, beside the track", (int(f("several_pieces")), int(f("one_object_right_brightness")), round(f("several_by_chance") + f("one_by_chance"))), (J["several_pieces"], J["one_object"], round(J["sightings_by_chance"])))
E = [r for k in range(1, 100) if os.path.exists(os.path.join(HERE, f"early_{k}.csv")) for r in read(f"early_{k}.csv")]; print("--- at least 25 years older"); say("asteroids, of them at least 40 years", (len(E), sum(float(r["years_before"]) >= 40 for r in E)), (J["at_least_years"]["25"], J["at_least_years"]["40"]))
place = {(s[0]["plate_id"], s[1]): s for s in old}; far = sum(math.hypot((float(r["ra"]) - s[2]) * math.cos(math.radians(s[3])), float(r["dec"]) - s[3]) * 3600 > .15 for r in E if r["asteroid"].isdigit() for s in [place[r["plate_id"], int(r["asteroid"])]]); say("  places that differ from the packed table by more than 0.15 arcsec", far, 0)
L = read("pixels.csv") if os.path.exists(os.path.join(HERE, "pixels.csv")) else []; print("--- light along the computed trail on the other scan (pixels.csv, signal above 3)")
for w, d, k in (("the same photograph", "DSS2", "yes"), ("another photograph of the field", "DSS2", "no"), ("the photographs of the first Palomar survey", "DSS1", "yes")) if L else (): u = [r for r in L if r["same_photograph"] == k and r["scan"] == d]; a, b = (sum(float(r[c]) > 3 for r in u) for c in ("signal", "signal_beside")); print(f"      {d} used {w}: {len(u)} trails, light along {a} of them ({100 * a / len(u):.0f} in 100), along {b} of the lines 14 arcsec beside ({100 * b / len(u):.0f} in 100)")
T = sorted(abs(float(r["trail_from"]) + float(r["trail_to"])) / 2 for r in L if r["trail_from"])
if T: print(f"      middle of {len(T)} bright trails measured in the pictures: half of them within {T[len(T) // 2]:.1f} minutes of the middle of the exposure, 9 of 10 within {T[int(len(T) * .9)]:.1f}")
W = read("late.csv") if os.path.exists(os.path.join(HERE, "late.csv")) else []; m = [(abs(float(r["light_from"]) + float(r["light_to"])) / 2, abs((float(r["light_from"]) + float(r["light_to"])) / 2 + float(r["minutes_after_list"]))) for r in W if r["light_from"]]
if m: say("  photographs whose listed middle is more than 10 minutes off", len(W), J["listed_middle_more_than_10_minutes_off"]); print(f"      in the pictures of {len(m)} of them the light of all trails together could be measured: nearer to our time than to the listed one on {sum(a < b for a, b in m)}; its middle is at most {max(a for a, b in m):.0f} minutes from ours")
G = Counter(r["photograph"] for r in read("blue.csv")) if os.path.exists(os.path.join(HERE, "blue.csv")) else {}
if G: print(f"--- photographs of the first Palomar survey, by the grain of the pictures: {G['red']} red, {G['blue']} blue, {G['?']} not settled")
if sys.argv[1:2] == ["online"]:
    print("--- others are asked"); D = []
    for r, a, ra, de, *_ in random.sample([s for s in S if s[1] < 10 ** 7], int(sys.argv[2])):
        h = horizons(a, SITE[r["observatory"]], float(r["middle_MJD"])); dx, dy = (ra - h[0]) * math.cos(math.radians(de)) * 3600, (de - h[1]) * 3600; v = math.hypot(h[2], h[3]); across, minutes = (dx * h[3] - dy * h[2]) / v, (dx * h[2] + dy * h[3]) / v / v * 60; o = archive(ra, de); D.append(abs(across))
        print(f"  {a:>7} {r['survey']}, plate {r['plate']}, {r['middle_UT']}: the object lies {across:+.2f} arcsec beside the path of JPL Horizons, where the asteroid stood {minutes:+.1f} minutes after the middle of the {r['exposure_min']}-minute exposure; the archive lists {len(o)} object(s) of one photograph there, epoch {o[0][4] if o else '-'}")
    print("  median distance from the path: %.2f arcsec, largest %.2f" % (st.median(D), max(D)))
print("\nall numbers agree" if not bad else f"\n{len(bad)} numbers differ: {bad}"); raise SystemExit(bool(bad))
