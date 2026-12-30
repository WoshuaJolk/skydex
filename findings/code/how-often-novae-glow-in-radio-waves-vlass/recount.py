"""Counts the numbers of the entry again from the tables here. Plain Python 3, no packages, no network, a second.
python3 recount.py"""
import csv, datetime, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
AGES = [(0, .5, "first half year"), (.5, 1.5, "half a year to 1.5 years"), (1.5, 3, "1.5 to 3 years"), (3, 5, "3 to 5 years"), (5, 8, "5 to 8 years")]

def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def tail(k, n, p):
    """chance of k or more hits in n tries"""
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))

def solve(f):
    """where a rising function crosses zero between 0 and 1"""
    a, b = 0., 1.
    for _ in range(60):
        m = (a + b) / 2
        a, b = (a, m) if f(m) > 0 else (m, b)
    return (a + b) / 2

def exact(k, n):
    """exact 90% range of a share (Clopper and Pearson)"""
    return (solve(lambda p: tail(k, n, p) - .05) if k else 0.), (solve(lambda p: .05 - 1 + tail(k + 1, n, p) + .0) if k < n else 1.)

novae, pictures, second = read("eruptions.csv"), read("pictures.csv"), read("second-program.csv")
N = {r["nova"]: r for r in novae}
day = datetime.date.fromisoformat
for r in pictures:
    r["age"] = (day(r["date"]) - day(N[r["nova"]]["eruption_day"])).days / 365.25      # from the two days, not rounded
    r["seen"] = r["word"] == "source"
    counts = "no" if r["word"] == "not usable" else "before the eruption" if r["age"] < 0 else "yes" if r["age"] < 8 else "no, added later"
    assert abs(r["age"] - float(r["years_since_eruption"])) < .001 and r["in_the_count"] == counts, r      # the table says the same
    if r["word"] != "not usable":      # the word follows from the numbers: a source has at least 5 errors
        assert r["seen"] == (float(r["mjy"]) >= 5 * float(r["error_mjy"]) - .003), r

def shares(keep, title, seen=lambda r: r["seen"]):
    print("\n" + title)
    for lo, hi, name in AGES:
        q = [r for r in pictures if r["in_the_count"] == "yes" and r["group"] == "ordinary" and lo <= r["age"] < hi and keep(N[r["nova"]])]
        n = len({r["nova"] for r in q}); k = len({r["nova"] for r in q if seen(r)}); a, b = exact(k, n)
        no = {}
        for r in q: no[r["nova"]] = no.get(r["nova"], 1) * (1 - float(r["chance_of_a_source"]))
        print(f"  {name:25s} {k} of {n} = {100 * k / n:4.1f}%, 90% range {100 * a:.0f} to {100 * b:.0f}%, by chance {sum(1 - x for x in no.values()):.2f}")

groups = [r["group"] for r in novae]
print(f"1. THE LIST: {len(novae)} eruptions from {min(r['eruption_day'] for r in novae)} to {max(r['eruption_day'] for r in novae)}: " + ", ".join(f"{groups.count(g)} {g}" for g in ("ordinary", "giant partner", "recurrent")))
use = [r for r in pictures if r["in_the_count"] in ("yes", "before the eruption")]
print(f"  usable pictures: {len(use)} ({sum(r['in_the_count'] == 'yes' for r in use)} after the eruption), not usable: {sum(r['word'] == 'not usable' for r in pictures)}")
o = {r["nova"] for r in use if r["in_the_count"] == "yes" and r["group"] == "ordinary"}
print(f"  ordinary novae with a usable picture from the first 8 years: {len(o)}; with a source: {len({r['nova'] for r in use if r['seen'] and r['nova'] in o})}; place in doubt: {sum(N[n]['place_in_doubt'] == 'yes' for n in o)}")
e = sorted(float(r["error_mjy"]) for r in use)
print(f"  error of a picture: middle {e[len(e) // 2]:.2f} mJy, from {e[0]:.2f} to {e[-1]:.2f}. Five errors: middle {5 * e[len(e) // 2]:.2f} mJy")

shares(lambda n: True, "2. THE SHARES")
shares(lambda n: n["place_in_doubt"] == "no", "   without the novae whose lists disagree on the place")
both = {(r["nova"], r["vlass_epoch"]) for r in second if r["what_it_was"].startswith("source") and r["second_word"] == "source"}
shares(lambda n: True, "   only sources that the second program saw, too", lambda r: (r["nova"], r["vlass_epoch"]) in both)

print("\n3. BEFORE THE ERUPTION")
q = [r for r in use if r["in_the_count"] == "before the eruption" and r["group"] == "ordinary"]; no = {}
for r in q: no[r["nova"]] = no.get(r["nova"], 1) * (1 - float(r["chance_of_a_source"]))
print(f"  a source at {len({r['nova'] for r in q if r['seen']})} of {len(no)} ordinary novae, by chance {sum(1 - x for x in no.values()):.2f}")

print("\n4. THE SECOND PROGRAM")
for kind in ("planted source", "empty place beside a nova", "nothing seen by the first program", "source of the first program"):
    q = [r for r in second if r["what_it_was"] == kind]
    print(f"  {kind}: {len(q)}, called a source: {sum(r['second_word'] == 'source' for r in q)}, can't tell: {sum(r['second_word'] not in ('source', 'none') for r in q)}")
q = [r for r in second if r["what_it_was"].startswith("source") and r["second_word"] == "source"]
d = [abs(float(r["second_mjy"]) / float(r["first_mjy"]) - 1) for r in q]
print(f"  brightness of the {len(q)} shared sources: at most {100 * max(d):.0f} in 100 apart")

print("\n5. ALL SOURCES")
for n in sorted({r["nova"] for r in pictures if r["seen"]}, key=lambda n: -max(float(r["mjy"]) for r in pictures if r["nova"] == n and r["mjy"])):
    q = [r for r in pictures if r["nova"] == n and r["age"] >= 0]
    print(f"  {n} ({N[n]['group']}): " + "; ".join(f"{r['age']:.2f} y {r['mjy']} +- {r['error_mjy']}{'' if r['seen'] else ' (nothing)'}" for r in q))

print("\n6. V612 SCUTI AGAINST OTHERS")
v = next(r for r in pictures if r["nova"] == "V612 Sct" and r["vlass_epoch"] == "VLASS2.2"); D = [float(N["V612 Sct"][k]) for k in ("distance_kpc", "distance_low_kpc", "distance_high_kpc")]
L = [float(v["mjy"]) * x * x for x in D]; print(f"  brightness times distance squared: {L[0]:.0f} mJy kpc2 ({L[1]:.0f} to {L[2]:.0f})")
for name, x in (("V5667 Sgr, its highest value beyond 4 years", 53), ("V5667 Sgr at 4.6 years", 44), ("V906 Car at 3.2 years", 132)): print(f"  {name} (quoted: {x}): V612 Sct {L[0] / x:.1f} times")
