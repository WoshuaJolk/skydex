"""Works out the answers of this page again from visits.csv. Python 3, nothing to install: python3 answers.py

Fall:   the brightest visit at 4.6 micrometers, then the visits 150 to 215 days and 300 to 430 days later.
        pass: at least 3 magnitudes fainter on one of them. fail: less than 3 fainter on both, and both measured.
Before: the visit 150 to 215 days before the first one at 8.7 or brighter. yes: a light of 10.5 or brighter was there.
A limit says "usually fainter than this". An overexposed value is rough. The program reads it as "about this, or brighter".
NASA says that its list gives such stars too bright. visits.csv has the values as listed and, in the last column, with
NASA's correction. The answers are worked out with both. Not one differs.
For the 12 confirmed novae it also gives the word that the check counted."""
import csv
V, C = {}, {}
for r in csv.DictReader(open("visits.csv")):
    if r["band"] == "4.6" and r["magnitude"]:
        for W, m in ((V, r["magnitude"]), (C, r["corrected_with_nasa_table"] or r["magnitude"])): W.setdefault(r["name"], []).append((float(r["mjd"]), float(m), r["state"]))

def fall(v):
    lit = [x for x in v if x[2] != "limit"]; t, m, s = min(lit, key=lambda x: x[1]); known = []
    if m > 8.7: return "too faint"
    for lo, hi in ((150, 215), (300, 430)):
        x = next((x for x in v if lo <= x[0] - t <= hi), None)
        if x is None: continue
        low, high = s == "overexposed" or x[2] == "limit", x[2] == "overexposed"
        known.append((x[1] - m, "open" if low and high else "at least" if low else "at most" if high else "value"))
    if any(d >= 3 and k in ("value", "at least") for d, k in known): return "pass"
    if len(known) == 2 and all(d < 3 and k in ("value", "at most") for d, k in known): return "fail"
    return "can't be told"

def before(v):
    first = next((x for x in v if x[2] != "limit" and x[1] <= 8.7), None)
    if first is None or first is v[0]: return "can't be told"
    w = [x for x in v if 150 <= first[0] - x[0] <= 215]
    if any(x[2] != "limit" and x[1] <= 10.5 for x in w): return "yes"
    if any(x[2] == "seen" or (x[2] == "limit" and x[1] >= 10.5) for x in w): return "no"
    return "can't be told"

wrong = 0; n = {}
for f in ("stars.csv", "listed.csv"):
    for r in csv.DictReader(open(f)):
        a, b = fall(sorted(V[r["name"]])), before(sorted(V[r["name"]])); same = (a, b) == (r["fall"], r["before"]) == (fall(sorted(C[r["name"]])), before(sorted(C[r["name"]]))); w = ""
        if r.get("group") == "confirmed nova":
            w = "not like most novae" if a == "fail" or b == "yes" or r["lists"] == "yes" else "acts like a nova" if a == "pass" and b == "no" and r["spitzer"] != "there" else "can't tell"
            same = same and w == r["check_full_correction"]; n[w] = n.get(w, 0) + 1
        wrong += not same; print(r["name"].ljust(30), a.ljust(14), b.ljust(14), w, "" if same else "  <-- DIFFERENT FROM THE TABLE, OR CHANGED BY THE CORRECTION")
print("the check on 12 confirmed novae:", n); print("different from the table:", wrong)
