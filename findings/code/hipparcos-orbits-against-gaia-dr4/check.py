"""Scores orbits taken from Hipparcos positions against Gaia DR4. Reads orbits.csv next to it; writes chart.csv with --write."""
import csv, math, pathlib, random, statistics as st, sys
here = pathlib.Path(__file__).resolve().parent
R = list(csv.DictReader(open(here / "orbits.csv")))
bad = []
def say(what, got, want, tol=0):
    ok = abs(got - want) <= tol; bad.extend([] if ok else [what])
    print(("ok   " if ok else "FAIL ") + f"{what}: {got:.4g} (text {want})")
d = lambda r: math.log(float(r["P_old"]) / float(r["P_dr4"]))
good = lambda r: abs(d(r)) <= 0.15
def shuffled(Q, n=3000):
    rng = random.Random(1); p = [float(r["P_dr4"]) for r in Q]; s = []
    for _ in range(n):
        rng.shuffle(p); s.append(sum(abs(math.log(float(r["P_old"]) / q)) <= 0.15 for r, q in zip(Q, p)))
    return st.mean(s), max(s)
#            listed, with DR4, good, short good, short n, long good, long n, unknown good, unknown n, shuffled unknown
want = {"goldin-makarov": (101, 92, 78, 64, 70, 14, 22, 63, 76, 15), "annex": (115, 103, 72, 70, 79, 2, 24, 67, 97, 17)}
tot = [0, 0]
for name, w in want.items():
    L = [r for r in R if r["list"] == name]; Q = [r for r in L if r["P_dr4"]]
    short = [r for r in Q if float(r["P_dr4"]) < 1200]; long = [r for r in Q if float(r["P_dr4"]) >= 1200]
    new = [r for r in Q if r["known_before"] == "0"]; m, top = shuffled(new)
    got = (len(L), len(Q), sum(map(good, Q)), sum(map(good, short)), len(short), sum(map(good, long)), len(long), sum(map(good, new)), len(new))
    for lab, g, v in zip(("stars", "with a DR4 orbit", "same period", "same, DR4 period < 1200 d", "of", "same, longer", "of", "same, no earlier velocity orbit", "of"), got, w):
        say(f"{name} {lab}", g, v)
    say(f"{name} shuffled, mean", m, w[9], 0.5); print("     shuffled, highest of 3000:", top)
    tot[0] += got[2]; tot[1] += len(Q)
    say(f"{name} median difference of agreeing periods, per cent", 100 * st.median(abs(math.exp(d(r)) - 1) for r in Q if good(r)), {"goldin-makarov": 3.5, "annex": 2.5}[name], 0.05)
say("all, same period", tot[0], 150); say("all, with a DR4 orbit", tot[1], 195)
say("share if each star without a DR4 orbit is a miss, per cent", 100 * tot[0] / len(R), 69, 0.5)
long_annex = [r for r in R if r["list"] == "annex" and r["P_dr4"] and float(r["P_dr4"]) >= 1200 and not good(r)]
say("long annex misses with the old period too short", sum(d(r) < 0 for r in long_annex), 21); say("of", len(long_annex), 22)
T = [(float(r["i_old"]), float(r["i_dr4"])) for r in R if r["P_dr4"] and r["i_dr4"] and good(r)]
say("tilts compared", len(T), 149); say("same sense of turning on the sky", sum((a - 90) * (b - 90) > 0 for a, b in T), 144)
say("median tilt difference, degrees", st.median(abs(a - b) for a, b in T), 7, 0.5)
rng = random.Random(2); b = [y for _, y in T]; s = []
for _ in range(2000):
    rng.shuffle(b); s.append(sum((x[0] - 90) * (y - 90) > 0 for x, y in zip(T, b)))
say("same sense, shuffled", st.mean(s), 74, 2)
g = [float(r["e_old"]) - float(r["e_dr4"]) for r in R if r["list"] == "goldin-makarov" and r["e_dr4"] and good(r)]
say("Goldin and Makarov eccentricity minus DR4, mean", st.mean(g), 0.09, 0.005)
O = lambda a, b: [r for r in R if r["list"] == "annex" and r["P_dr4"] and a <= float(r["P_old"]) < b]
say("1997 list, old period < 1000 d, same", sum(map(good, O(0, 1000))), 64); say("of", len(O(0, 1000)), 78)
say("1997 list, old period >= 1000 d, same", sum(map(good, O(1000, 1e9))), 8); say("of", len(O(1000, 1e9)), 25)
V = [r for r in R if r["P_dr4"] and r["P_velocity"]]
v = [r for r in V if abs(math.log(float(r["P_velocity"]) / float(r["P_dr4"]))) <= 0.15]
say("DR4 agrees with a velocity orbit", len(v), 52); say("of", len(V), 53); print("     exception:", [(r["hip"], r["P_velocity"], r["P_dr4"]) for r in V if r not in v])
print("no DR4 orbit but a velocity orbit:", [(r["hip"], r["P_old"], r["P_velocity"]) for r in R if not r["P_dr4"] and r["P_velocity"]])
wide = [r for r in V if float(r["P_dr4"]) >= 1200]; say("  of these, DR4 period above 1200 d", len(wide), 8); say("  agreeing", sum(r in v for r in wide), 8)
worst = lambda r: all(abs(math.log(float(r["P_old"]) / float(p))) <= 0.15 for p in [r["P_dr4"]] + r["other_P_dr4"].split())
say("same period if the worst DR4 period counts", sum(worst(r) for r in R if r["P_dr4"]), 144)
say("DR4 period above 2000 d", sum(float(r["P_dr4"]) > 2000 for r in R if r["P_dr4"]), 7)
miss = [r for r in R if not r["P_dr4"]]; say("no DR4 orbit", len(miss), 21); say("  brighter than magnitude 6", sum(float(r["V"]) < 6 for r in miss), 9)
rows = sorted((r for r in R if r["P_dr4"]), key=lambda r: float(r["P_dr4"]))
out = "dr4,goldin_makarov,annex,equal\n" + "".join("{0:.1f},{1},{2},{0:.1f}\n".format(float(r["P_dr4"]), r["P_old"] if r["list"] != "annex" else "", r["P_old"] if r["list"] == "annex" else "") for r in rows)
if "--write" in sys.argv: (here / "chart.csv").write_text(out, newline="\n")
elif (here / "chart.csv").read_text() != out: bad.append("chart.csv")
print("FAILED: " + ", ".join(bad) if bad else "ALL OK"); sys.exit(bool(bad))
