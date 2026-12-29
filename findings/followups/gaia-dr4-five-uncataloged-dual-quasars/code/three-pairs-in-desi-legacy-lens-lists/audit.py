"""Which of the five pairs are already listed as lensed/binary-quasar candidates by Dawes et al. (2023) or He et al. (2023)?
usage: audit.py dual_quasars.csv   (the table published with the entry). Control: the same search at 120 positions shifted by up to 0.25 deg."""
import sys, csv, math, urllib.request, concurrent.futures as cf
B = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-out.max=99999&-source="
S = {"Dawes+2023": "J/ApJS/269/61&-out=_RAJ2000,_DEJ2000,Name,Grade,Type,Sep", "He+2023 table 1": "J/A%2BA/672/A123/table1&-out=RAJ2000,DEJ2000,IntID,Grade,GradeLR,Sepmean",
     "He+2023 images": "J/A%2BA/672/A123/table2&-out=RAJ2000,DEJ2000,IntID,Grade,gmag,rmag"}
def load(s):
    L = [l.split("\t") for l in urllib.request.urlopen(B + s, timeout=80).read().decode().splitlines() if l and l[0] != "#"]; o = []
    for p in L:
        try: o.append((float(p[0]), float(p[1]), [x.strip() for x in p[2:]]))
        except ValueError: pass
    return o
with cf.ThreadPoolExecutor(3) as ex: C = dict(zip(S, ex.map(load, S.values())))
def near(a, d, c, r=3): return sorted((round(math.hypot((x - a) * math.cos(math.radians(d)), y - d) * 3600, 2), i) for x, y, i in c if abs(y - d) < .01 and math.hypot((x - a) * math.cos(math.radians(d)), y - d) * 3600 < r)
out = [["pair", "entry_sep_arcsec", "catalogue", "offset_arcsec", "row"]]; ctl = 0
for q in csv.DictReader(open(sys.argv[1])):
    a, d = float(q["ra_deg"]), float(q["dec_deg"]); n = 0
    for k, c in C.items():
        for s, i in near(a, d, c):
            if "Sep" in S[k] and k[0] == "D" and not i[1]: continue      # second component line without a grade
            out.append([q["jname"], round(float(q["sep_arcsec"]), 2), k, s, " | ".join(i)]); n += 1
        ctl += sum(bool(near(a + dx * .05 / math.cos(math.radians(d)), d + dy * .05, c)) for dx in range(-5, 6) for dy in range(-5, 6) if (dx, dy) != (0, 0)) if k != "He+2023 images" else 0
    if not n: out.append([q["jname"], round(float(q["sep_arcsec"]), 2), "none", "", ""])
csv.writer(open("matches.csv", "w")).writerows(out); print({k: len(c) for k, c in C.items()}); [print(*o, sep="  ") for o in out]; print("control matches at shifted positions:", ctl)
