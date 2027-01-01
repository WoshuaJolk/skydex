#!/usr/bin/env python3
"""Recompute every number in the entry from the CSV files in this folder. Standard library only, offline."""
import csv, math, random
from pathlib import Path

here = Path(__file__).parent
def load(name):
    with open(here / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
def num(t):
    return float(t) if t not in ("", None) else None
def digit(v):
    return int(round(abs(v) * 10)) % 10
def median(x):
    x = sorted(x); n = len(x)
    return (x[n // 2] + x[(n - 1) // 2]) / 2

# Huang and Gies
H = load("huang_gies_rows.csv")
def paper(r):
    return [v for v in (num(r["paper_rv1"]), num(r["paper_rv2"]), num(r["paper_rv3"]), num(r["paper_rv4"])) if v is not None]
M = [r for r in H if paper(r)]
agree = sum(int(r["simbad_value"]) in {digit(v) for v in paper(r)} for r in M)
random.seed(1)
sets = [{digit(v) for v in paper(r)} for r in M]
ctl = 0.0
for _ in range(200):
    p = sets[:]; random.shuffle(p)
    ctl += sum(int(r["simbad_value"]) in s for r, s in zip(M, p)) / len(M)
ctl /= 200
print(f"Huang & Gies: single-digit rows {len(H)}, matched {len(M)}, agree {agree}, shuffled {ctl:.0%}")
own = [r for r in H if r["default_source"] == "2006ApJ...648..580H" and paper(r)]
ok = sum(any(abs(num(r["simbad_default"]) - v) < 0.06 for v in paper(r)) for r in own)
print(f"defaults taken from the paper: {ok} of {len(own)} rows equal a paper velocity")

# Furesz and others, NGC 2264: the two decimal digits
F = load("furesz_rows.csv")
fs = [{int(round(abs(num(r[c])) * 100)) % 100 for c in ("paper_rv1", "paper_rv2") if r[c]} for r in F]
fagree = sum(int(r["simbad_value"]) in x for r, x in zip(F, fs))
fctl = 0.0
for _ in range(200):
    p = fs[:]; random.shuffle(p)
    fctl += sum(int(r["simbad_value"]) in x for r, x in zip(F, p)) / len(F)
fctl /= 200
print(f"Furesz et al.: {fagree} of {len(F)} table values are the two decimal digits, shuffled {fctl:.1%}")

# Kolpak
K = load("kolpak_rows.csv")
d = [digit(num(r["paper_vr"])) for r in K]
kagree = sum(int(r["simbad_table_value"]) == x for r, x in zip(K, d))
kctl = 0.0
for _ in range(1000):
    p = d[:]; random.shuffle(p)
    kctl += sum(int(r["simbad_table_value"]) == x for r, x in zip(K, p)) / len(K)
kctl /= 1000
print(f"Kolpak: {kagree} of {len(K)} table values are the decimal digit, shuffled {kctl:.0%}")

def lsr_term(ra, dec):
    # equatorial J2000 -> galactic, then the standard solar motion (10.3, 15.3, 7.7 km/s)
    R = ((-0.0548755604, -0.8734370902, -0.4838350155),
         (0.4941094279, -0.4448296300, 0.7469822445),
         (-0.8676661490, -0.1980763734, 0.4559837762))
    a, b = math.radians(ra), math.radians(dec)
    e = (math.cos(b) * math.cos(a), math.cos(b) * math.sin(a), math.sin(b))
    g = [sum(R[i][j] * e[j] for j in range(3)) for i in range(3)]
    return 10.3 * g[0] + 15.3 * g[1] + 7.7 * g[2]

D = {}
for r in K:
    if r["simbad_default"]:
        D[r["object"]] = lsr_term(num(r["ra_deg"]), num(r["dec_deg"]))
print(f"Kolpak defaults: {len(D)} objects, LSR term {min(D.values()):.1f} to {max(D.values()):.1f}, median {median(list(D.values())):.1f}")
V = {r["object"]: (num(r["simbad_default"]), num(r["independent_vlsr"]), lsr_term(num(r["ra_deg"]), num(r["dec_deg"])))
     for r in K if r["independent_vlsr"]}
diff = [v - l for v, l, k in V.values()]
print(f"against radio catalogues: {len(V)} objects, median difference {median(diff):.1f}, "
      f"within 2: {sum(abs(x) < 2 for x in diff)}, within 5: {sum(abs(x) < 5 for x in diff)}, "
      f"within 2 of heliocentric: {sum(abs(v - (l - k)) < 2 for v, l, k in V.values())}, "
      f"within 5 of heliocentric: {sum(abs(v - (l - k)) < 5 for v, l, k in V.values())}")
C = load("control_miras.csv")
conv = sum(abs(num(r["simbad_default"]) - (num(r["independent_vlsr"]) - num(r["lsr_term"]))) < 2 for r in C)
raw = sum(abs(num(r["simbad_default"]) - num(r["independent_vlsr"])) < 2 for r in C)
print(f"control, 2000MNRAS.317..460F: {len(C)} matched, converted {conv}, left in LSR {raw}")
for o in D:  # the default is the first velocity the paper gives for the object
    assert any(abs(num(r["simbad_default"]) - num(r["paper_vr"])) < 0.05 for r in K if r["object"] == o)
assert agree == len(M) == len(H) == 949 and fagree == len(F) == 516 and kagree == len(K) == 51
assert ctl < 0.3 and kctl < 0.3 and fctl < 0.05
print("ALL CHECKS PASS")
