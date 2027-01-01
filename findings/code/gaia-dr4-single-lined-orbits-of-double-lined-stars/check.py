#!/usr/bin/env python3
"""Recompute the entry's numbers from pairs.csv (standard library, offline).
One row per binary in SB9 (the ninth catalogue of spectroscopic binary orbits)
with a Gaia DR4 orbit of the same period within 5 per cent. A star that SB9
lists more than once counts once (the double-lined row if there is one)."""
import csv, math, os, random, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
def num(x):
    return float(x) if x not in ("", None) else None
rows = list(csv.DictReader(open(os.path.join(HERE, "pairs.csv"), encoding="utf-8")))
print("rows in the file:", len(rows))
rows.sort(key=lambda r: r["double"] != "1")
seen = set()
rows = [r for r in rows if not (r["sid"] in seen or seen.add(r["sid"]))]
for r in rows:
    for k in ("K_sb9", "K2_sb9", "K_dr4", "P", "e", "q", "phot_g_mean_mag", "vbroad", "gof", "grade", "P_dr4", "e_K_dr4"):
        r[k] = num(r[k])
    r["two"] = r["double"] == "1"
    r["ratio"] = r["K_dr4"] / r["K_sb9"]
    r["sol"] = "two-star" if "SB2" in r["type"] else "astro+velocity" if r["type"] == "AstroSpectroSB1" else "one-star"

random.seed(7)
def median_ci(v, n=4000):
    b = sorted(st.median(random.choices(v, k=len(v))) for _ in range(n))
    return st.median(v), b[int(0.025*n)], b[int(0.975*n)]

def show(label, sel):
    v = [r["ratio"] for r in sel]
    m, lo, hi = median_ci(v)
    low = 100*sum(x < 0.9 for x in v)/len(v)
    print(f"{label:52s} n={len(v):4d} median {m:.3f} ({lo:.3f}-{hi:.3f}); below 0.9: {low:.0f}%")
    return m

one = [r for r in rows if r["sol"] != "two-star"]
dbl = [r for r in one if r["two"]]
sng = [r for r in one if not r["two"]]
print("different stars:", len(rows))
for lab, sel in (("double-lined", True), ("single-lined", False)):
    for s in ("one-star", "astro+velocity", "two-star"):
        show(f"{lab} in SB9, DR4 {s} solution", [r for r in rows if r["two"] == sel and r["sol"] == s])
show("RESULT double-lined, DR4 single-star solutions", dbl)
show("CONTROL single-lined, DR4 single-star solutions", sng)

print("\nhow the median moves with the choice of orbits")
for lab, keep in (("SB9 grade 4 or 5", lambda r: r["grade"] is not None and r["grade"] >= 4),
                  ("SB9 grade below 4 or none", lambda r: r["grade"] is None or r["grade"] < 4),
                  ("periods within 1 per cent", lambda r: abs(r["P_dr4"]/r["P"]-1) < 0.01),
                  ("DR4 swing error under 5 per cent", lambda r: r["e_K_dr4"] is not None and r["e_K_dr4"] < 0.05*r["K_dr4"])):
    show("double-lined, " + lab, [r for r in dbl if keep(r)])
    show("control, " + lab, [r for r in sng if keep(r)])
near2 = [r for r in dbl if abs(r["K_dr4"]/r["K2_sb9"]-1) < abs(r["ratio"]-1)]
print("double-lined systems where DR4 is nearer the second star's swing:", len(near2))
show("double-lined, without those", [r for r in dbl if r not in near2])
print(f"double-lined median over control median: {st.median(r['ratio'] for r in dbl)/st.median(r['ratio'] for r in sng):.3f}")
alld = [r for r in rows if r["two"]]
for a, b in ((0, 40), (40, 80), (80, 1000)):
    s = [r for r in alld if a <= r["K_sb9"]+r["K2_sb9"] < b]
    print(f"K1+K2 {a} to {b} km/s: DR4 uses one set of velocities for {sum(r['sol'] != 'two-star' for r in s)} of {len(s)}")

slopes = []
for a in sng:
    for b in random.sample(sng, 60):
        if a["phot_g_mean_mag"] != b["phot_g_mean_mag"]:
            slopes.append((b["ratio"]-a["ratio"])/(b["phot_g_mean_mag"]-a["phot_g_mean_mag"]))
print(f"control: slope of ratio per magnitude {st.median(slopes):+.4f}")

def bins(label, sel, key, edges):
    out = []
    for a, b in zip(edges, edges[1:]):
        s = [r for r in sel if key(r) is not None and a <= key(r) < b]
        out.append((a, b, show(f"{label} {a} to {b}", s), len(s)))
    return out
print("\ndouble-lined, by mass ratio q (1 = equal)")
bins("q", dbl, lambda r: r["q"], [0, 0.6, 0.75, 0.85, 0.95, 1.01])
print("\ndouble-lined, by (K1+K2) / Gaia line broadening")
wid = lambda r: (r["K_sb9"]+r["K2_sb9"])/r["vbroad"] if r["vbroad"] else None
out = bins("(K1+K2)/vbroad", dbl, wid, [0, 2, 4, 6, 1000])
with open(os.path.join(HERE, "chart.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["separation_over_width", "double_lined", "single_lined_control"])
    ctl = st.median([r["ratio"] for r in sng])
    for x, (a, b, m, n) in zip((1, 3, 5, 7), out):
        w.writerow([x, f"{m:.3f}", f"{ctl:.3f}"])

def companion(K, r, m1=1.0):
    """smallest companion mass in Suns for a 1 solar mass primary, edge-on"""
    f = 1.0361e-7*(1-r["e"]**2)**1.5*K**3*r["P"]
    lo, hi = 0.0, 200.0
    for _ in range(80):
        m = 0.5*(lo+hi)
        lo, hi = (m, hi) if m**3/(m1+m)**2 < f else (lo, m)
    return lo
e = [r for r in dbl if r["e"] is not None]
print("\nmass function, DR4 over SB9, median:", f"{st.median(r['ratio']**3 for r in e):.2f}")
print("smallest companion mass, DR4 over SB9, median:",
      f"{st.median(companion(r['K_dr4'], r)/companion(r['K_sb9'], r) for r in e):.2f}")

print("\nwarning columns (threshold = value exceeded by 5% of the single-lined control)")
thr = {}
for s in ("one-star", "astro+velocity"):
    for k in ("gof", "vbroad"):
        v = sorted(r[k] for r in sng if r["sol"] == s and r[k] is not None)
        thr[s, k] = v[int(0.95*len(v))]
def warned(r, keys):
    return any(r[k] is not None and r[k] > thr[r["sol"], k] for k in keys)
low = [r for r in dbl if r["ratio"] < 0.9]
for keys in (("gof",), ("vbroad",), ("gof", "vbroad")):
    n = sum(warned(r, keys) for r in low)
    fa = 100*sum(warned(r, keys) for r in sng)/len(sng)
    print(f"{'+'.join(keys):12s} warns {n} of {len(low)} low systems ({100*n/len(low):.0f}%); also flags {fa:.0f}% of the control")
