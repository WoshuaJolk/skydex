"""Works out the numbers of the entry again from the tables beside this file. Plain Python 3, no packages, no internet:
python3 recount.py"""
import csv, math, os
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


rows = table("light-curve.csv")
FLARE = 2  # third visit, 16 and 17 March 2015
others = [i for i in range(len(rows)) if i != FLARE]
assert rows[FLARE]["date"] == "2015-03-16" and len(rows) == 21


def col(name):
    return [float(r[name]) for r in rows]


days = col("mjd")
near = [i for i in others if abs(days[i] - days[FLARE]) <= 730.5]
# error of a visit in the first measurement: scatter of one exposure x 1.2533 / root of the number of exposures
light, error = {}, {}
for band in "12":
    light["first", band] = col(f"first_w{band}_flux")
    error["first", band] = [1.2533 * s / math.sqrt(n) for s, n in zip(col(f"first_w{band}_scatter"), col(f"first_w{band}_exposures"))]
    light["second", band] = col(f"second_w{band}_counts")
    error["second", band] = col(f"second_w{band}_error")

# magnitude of a light of 1, from the table itself
zero = {(m, b): median(mag + 2.5 * math.log10(x) for mag, x in zip(col(f"{m}_w{b}_mag"), light[m, b])) for m in ("first", "second") for b in "12"
        if min(light[m, b]) > 0}
print("The flare of March 2015")
for m in ("first", "second"):
    for b, micron in (("1", "3.4"), ("2", "4.6")):
        x = light[m, b]
        print(f"  {m:6} measurement, {micron} microns: magnitude {rows[FLARE][f'{m}_w{b}_mag']}, "
              f"{x[FLARE] / median(x[i] for i in others):4.1f} times the middle of all other visits, "
              f"{x[FLARE] / median(x[i] for i in near):4.1f} times that of the {len(near)} within two years; "
              f"half a year before and after: {100 * x[1] / x[FLARE]:.0f} and {100 * x[3] / x[FLARE]:.0f} in 100 of the flare")
m2010 = 17.177  # AllWISE, pictures of 2010
print(f"  against AllWISE of 2010 (17.18 +- 0.17): {10 ** (0.4 * (m2010 - float(rows[FLARE]['first_w1_mag']))):.0f} times")

print("The slow rise from March 2016 to September 2020, 3.4 microns")
i, j = 4, 13
assert rows[i]["date"].startswith("2016-03") and rows[j]["date"].startswith("2020-09")
for m in ("first", "second"):
    x, e = light[m, "1"], error[m, "1"]
    print(f"  {m:6} measurement: {x[j] / x[i]:.1f} times, {(x[j] - x[i]) / math.hypot(e[i], e[j]):.1f} errors")

print("Second measurement against the first, all visits but the flare (positive: the second is brighter)")
for b, micron in (("1", "3.4"), ("2", "4.6")):
    d = [float(rows[k][f"first_w{b}_mag"]) - float(rows[k][f"second_w{b}_mag"]) for k in others]
    weak = sum(light["first", b][k] < 3 * error["first", b][k] for k in others)
    print(f"  {micron} microns: middle {median(d):+.2f} magnitudes, brighter in {sum(v > 0 for v in d)} of {len(d)}; "
          f"first measurement below 3 errors in {weak} of {len(others)}")

print("Color (light at 3.4 minus light at 4.6, in magnitudes)")
for m in ("first", "second"):
    z = zero[m, "1"] - zero[m, "2"]

    def color(sel):
        mean = {}
        for b in "12":
            w = [1 / error[m, b][k] ** 2 for k in sel]
            mean[b] = sum(p * light[m, b][k] for p, k in zip(w, sel)) / sum(w), 1 / math.sqrt(sum(w))
        a, c = mean["1"], mean["2"]
        return z + 2.5 * math.log10(c[0] / a[0]), 1.0857 * math.hypot(a[1] / a[0], c[1] / c[0])

    flare, rest = color([FLARE]), color(others)
    print(f"  {m:6} measurement: flare {flare[0]:.2f} +- {flare[1]:.2f}, all other visits {rest[0]:.2f} +- {rest[1]:.2f}, "
          f"{(flare[0] - rest[0]) / math.hypot(flare[1], rest[1]):.1f} errors apart")

print("The ten points of the second measurement")
points = table("test-points.csv")
for p in points:
    diff = ""
    if p["what_it_was"].startswith("planted flare"):
        assert p["answer"] == "flare" and p["flare_in_visit"] == p["answer_visit"]
        diff = f"right visit, off by {float(p['w1_mag_answer']) - float(p['w1_mag_true']):+.2f} and {float(p['w2_mag_answer']) - float(p['w2_mag_true']):+.2f} magnitudes"
    elif p["what_it_was"] == "planted steady light":
        diff = f"off by {float(p['w1_mag_answer']) - float(p['w1_mag_true']):+.2f} and {float(p['w2_mag_answer']) - float(p['w2_mag_true']):+.2f} magnitudes"
    print(f"  {p['point']} {p['what_it_was']:21} answer: {p['answer']:8}{diff}")
assert not any(p["answer"] == "flare" for p in points if "flare" not in p["what_it_was"] and "Orion" not in p["what_it_was"])

lists = table("lists.csv")
sky = [r for r in lists if r["why_asked"] == "covers the place by the map"]
sure = [r for r in sky if r["source_within_3_arcseconds"]]
named = [r for r in lists if r["why_asked"] == "asked by name"]
print(f"Lists: {len(sky)} cover the place, {len(sure)} answered, {sum(r['source_within_3_arcseconds'] == 'yes' for r in sure)} have the source; "
      f"{len(named)} more asked by name, {sum(r['source_within_3_arcseconds'] == 'yes' for r in named)} have it")
