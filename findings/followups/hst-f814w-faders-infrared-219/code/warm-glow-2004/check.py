"""Counts the numbers of this follow-up again from the tables beside it. Plain Python, no network, about two seconds:   python3 check.py"""
import csv, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
MODULUS = 29.96                                                       # distance of Messier 74: 9.8 megaparsecs
VEGA = {"0.80": 2416e6, "3.6": 280.9e6, "4.5": 179.7e6, "2.2": 666.7e6}      # microjansky for magnitude 0


def table(name): return list(csv.DictReader(open(os.path.join(HERE, name))))
def number(x): return float(x) if x != "" else math.nan
def middle(v): v = sorted(v); n = len(v); return (v[(n - 1) // 2] + v[n // 2]) / 2
def share(v, q): v = sorted(v); return v[min(int(q * len(v)), len(v) - 1)]
def scatter(v): v = [x for x in v if x == x]; m = middle(v); return 1.4826 * middle([abs(x - m) for x in v])
def body(um, T): return 1 / um ** 3 / (math.exp(14387.77 / um / T) - 1)          # light of a glowing body, by frequency


def warmth(a, b, wa, wb, low=150., high=6000.):
    "temperature of the glowing body with light a at wa and b at wb (wa is the shorter wave)"
    if a <= 0 or b <= 0: return math.nan
    for _ in range(50):
        m = (low + high) / 2
        if body(wa, m) / body(wb, m) < a / b: low = m
        else: high = m
    return low


print("The glow (Spitzer, less the mean of 23 visits of 2014 to 2019)")
visits = table("spitzer_visits.csv"); glow = {}
for um in ("3.6", "4.5"):
    v = [(r["date"], float(r["light_microjansky"]), float(r["error_microjansky"])) for r in visits if r["micrometers"] == um]
    a = [x for d, x, e in v if d[:4] == "2004"]; glow[um] = sum(a) / 2; later = [x for d, x, e in v if d > "2014"]
    print("  %s micrometers: July 2004 %.1f; %s; %d later visits, mean %.2f, highest %.1f" % (um, glow[um], ", ".join("%s %.1f +- %.1f" % x for x in v[2:6]), len(later), sum(later) / len(later), max(later)))
empty = table("empty_places.csv"); both, err = {}, {}
for um in ("3.6", "4.5"):
    a, b = [number(r["july2004_" + um]) for r in empty], [number(r["january2005_" + um]) for r in empty]
    both[um] = [y if math.isnan(x) else x if math.isnan(y) else (x + y) / 2 for x, y in zip(a, b)]; err[um] = scatter(both[um])
    err["july" + um] = scatter([x for x in a if not math.isnan(x)])
    print("  %s micrometers, %d empty places: error of July 2004 %.1f, January 2005 %.1f, of the mean of both %.2f" % (um, len(empty), scatter([x for x in a if x == x]), scatter([x for x in b if x == x]), err[um]))
strong = [i for i in range(len(empty)) if all(both[u][i] >= 3.5 * err[u] for u in err if u in both)]
stay = [i for i in strong if empty[i]["light_comes_back_later"] == "0"]
flagged = [i for i in range(len(empty)) if any(both[u][i] > 2 * err[u] for u in both)]
print("  empty places with light in both colors: %d, gone later: %d (the first program also asks for the place: 2 left); places that look flagged: %d, of the %d they hold %d" % (len(strong), len(stay), len(flagged), len(stay), len(set(stay) & set(flagged))))
for um in both:
    p = table("planted_stars.csv"); print("  planted stars, %s micrometers: " % um + ", ".join("%s back as %.2f" % (k, sum(float(r["back_" + um]) for r in p if float(r["planted"]) == k) / sum(float(r["planted"]) == k for r in p)) for k in (2, 4, 8)) + "; %d of %d within 2.5 errors" % (sum(abs(float(r["back_" + um]) - float(r["planted"])) < 2.5 * err[um] for r in p), len(p)))

random.seed(2004)
draw = [warmth(random.gauss(glow["3.6"], err["july3.6"]), random.gauss(glow["4.5"], err["july4.5"]), 3.55, 4.493) for _ in range(4000)]; draw = [x for x in draw if x == x]
print("  warmth in July 2004: %.0f K (%.0f to %.0f)" % (warmth(glow["3.6"], glow["4.5"], 3.55, 4.493), share(draw, .16), share(draw, .84)))

print("\nHow bright would known supernovae have been at 4.5 micrometers in July 2004?")
print("  They are put where our light had Hubble's 14.77 microjansky at 0.80 micrometers while still in their bright first months (absolute magnitude -16.8 in that light)")
known = table("supernovae_at_that_age.csv")
for kinds, name in ((("II-P", "II-P/L"), "II-P"), (("II-P", "II-P/L", "II"), "all ordinary type II"), (("Ib",), "Ib"), (("Ic",), "Ic"), (("IIb",), "IIb"), (("IIn",), "IIn, which run into old gas")):
    k = [r for r in known if r["type"] in kinds]; m = [14.77 * VEGA["4.5"] / VEGA["0.80"] * 10 ** (.4 * (-16.8 - float(r["absolute_magnitude_4.5"]))) for r in k]
    print("  %-28s %2d measurements of %2d supernovae: middle %.1f, brightest %.1f" % (name, len(k), len({r["name"] for r in k}), middle(m), max(m)))
top = min(float(r["absolute_magnitude_4.5"]) for r in known if r["type"] in ("II-P", "II-P/L", "II"))
print("  the brightest type II would reach 18.1 if it had already sunk to absolute magnitude %.1f in November" % (-16.8 + 2.5 * math.log10(18.08 / (14.77 * VEGA["4.5"] / VEGA["0.80"] * 10 ** (.4 * (-16.8 - top))))))

print("\nA supernova hidden in Messier 74")
models = table("hidden_supernovae.csv"); august = "light_0.8_micrometers_august_2003"; faint = [r for r in models if float(r[august]) <= 14.77]
print("  second count: %d ways to fit, %d supernovae; brighter in August than in November: %d. The others: %s" % (len(models), len({r["supernova"] for r in models}), len(models) - len(faint), ", ".join("%s %d" % (n, sum(r["supernova"] == n for r in faint)) for n in sorted({r["supernova"] for r in faint}))))

print("\nNovember 2003")
light = table("light_2003.csv"); hubble = {r["micrometers"]: float(r["light_microjansky"]) for r in light if r["telescope"] == "Hubble" and r["date"] == "2003-11-20"}
print("  August 2003: at most (2 errors) " + ", ".join("%.1f at %s" % (2 * float(r["error_microjansky"]), r["micrometers"]) for r in light if r["date"] == "2003-08"))
DUST = {"0.43": 1.33, "0.54": 1.02, "0.80": .60, "1.65": .182, "2.2": .114}; WAVE = {"0.43": .433, "0.54": .536, "0.80": .8045, "1.65": 1.636, "2.2": 2.198}
star = {}
for T in (3500, 4000, 5500, 7500, 10000, 15000):                      # a star of this warmth behind as much dust as Hubble's three colors ask for
    best = None
    for av in [i * .05 for i in range(141)]:
        d = {b: math.log(hubble[b] / body(WAVE[b], T)) + .921 * DUST[b] * av for b in hubble}; m = sum(d.values()) / 3; c = sum((x - m) ** 2 for x in d.values())
        if best is None or c < best[0]: best = (c, av, m)
    star[T] = {b: math.exp(best[2]) * body(WAVE[b], T) * math.exp(-.921 * DUST[b] * best[1]) for b in ("1.65", "2.2")}
print("  a star with Hubble's colors gives %.0f to %.0f microjansky at 2.2 micrometers" % (min(s["2.2"] for s in star.values()), max(s["2.2"] for s in star.values())))
for way in ("first, too low", "all 18 pictures", "four pictures, straight against the 2MASS star", "second agent without names"):
    w = {r["micrometers"]: (float(r["light_microjansky"]), float(r["error_microjansky"])) for r in light if r["way"] == way}; (k, ek), (h, eh) = w["2.2"], w["1.65"]
    if "2MASS" in way: ek = math.hypot(ek, .08 * k)                   # the 2MASS star itself is good to 8 in 100 there; the other errors hold it already
    s = star[5500]; f = []
    for _ in range(3000):
        a, b = random.gauss(k, ek) - s["2.2"], random.gauss(h, eh) - s["1.65"]
        if a > 0 and b > 0: T = warmth(b, a, 1.636, 2.198); f.append(a * body(3.55, T) / body(2.198, T))
    T = warmth(h - s["1.65"], k - s["2.2"], 1.636, 2.198); f0 = (k - s["2.2"]) * body(3.55, T) / body(2.198, T)
    print("  %-47s %3.0f +- %2.0f at 2.2: %.1f to %.1f times the star; the rest as dust of %.0f K gives %.0f (%.0f to %.0f) at 3.6 micrometers, %.0f (%.0f to %.0f) times the light of July 2004" % ((way, k, ek, k / max(x["2.2"] for x in star.values()), k / min(x["2.2"] for x in star.values()), T, f0, share(f, .16), share(f, .84)) + tuple(x / glow["3.6"] for x in (f0, share(f, .16), share(f, .84)))))

print("\nHow fast do known mergers fall at 3.6 micrometers? Largest fall in 200 to 300 days")
curves = {}
for r in table("mergers_at_3.6_micrometers.csv"): curves.setdefault(r["name"], []).append((float(r["modified_julian_day"]), float(r["light_microjansky"])))
for n, v in sorted(curves.items()):
    v.sort(); f = [(p[1] / q[1], q[0] - p[0]) for i, p in enumerate(v) for q in v[i + 1:] if 200 <= q[0] - p[0] <= 300]
    if f: print("  %-12s %2d values: %.1f times in %.0f days" % ((n, len(v)) + max(f)))

print("\nThe second agent's twelve cases without names")
second = table("second_measurement.csv"); good = [abs(float(r["measured_without_names"]) - float(r["true_light"])) <= 2.5 * float(r["error"]) for r in second if r["true_light"]]
print("  known values right within 2.5 errors: %d of %d" % (sum(good), len(good)))
ours = {"4.5": (12.3, 1.2), "3.6": (7.3, 1.0), "2.2": (184.6, 15.1), "1.65": (57.4, 6.3), "1.25": (30.8, 9.0)}; catalog = {"2.2": .08, "1.65": .05, "1.25": .04}      # error of the 2MASS star's brightness
for r in second:
    if r["kind"] == "the place":
        u = r["micrometers"]; m = float(r["measured_without_names"]); e = math.hypot(float(r["error"]), catalog.get(u, 0) * m)
        print("  this light at %s: %.1f +- %.1f, first program %.1f +- %.1f, %.1f joint errors apart" % (u, m, e, ours[u][0], ours[u][1], abs(m - ours[u][0]) / math.hypot(e, ours[u][1])))

print("\nSupernova 2003gd in the same pictures, July 2004 less January 2005, against Meikle and others 2007")
for u, m, e, p, q in (("3.6", 18.8, 1.6, 15.6, 1.3), ("4.5", 76.6, 2.3, 72.2, 2.3)): print("  %s micrometers: %.1f against %.1f, %.1f joint errors" % (u, m, p, (m - p) / math.hypot(e, q)))
