"""Builds the small tables of this entry from the public NED-D files. Standard library only, about a minute.

usage: python scan_table.py <folder holding the NED-D csv files from https://ned.ipac.caltech.edu/Archive/Distances/>
The current release (NED30.5.1-D-17.1.2-20200415.csv) must be there; older releases go into releases.csv."""
import csv, glob, math, os, random, re, sys
from pathlib import Path
H = Path(__file__).parent
CURRENT = "NED30.5.1-D-17.1.2-20200415.csv"
folder = sys.argv[1]
csv.field_size_limit(10**7)


def num(x):
    try:
        return float(x)
    except ValueError:
        return None


def load(path):
    """Rows as dicts. Column positions are read from the header line of each release."""
    head = None
    text = open(path, encoding="latin-1").read()
    if "m-M" not in text[:5000]:          # release 6.1.0 has no header lines
        head = {"g": 2, "mu": 3, "e": 4, "D": 5, "ref": 7, "z": 9, "h": 10}
    for r in csv.reader(text.splitlines()):
        low = [c.strip().lower() for c in r]
        if head is None:
            if "m-m" in low:
                if low[0] == "frn":
                    low = low[1:]
                find = lambda p: next((i for i, c in enumerate(low) if c.startswith(p)), None)
                head = {k: find(p) for k, p in (("g", "galaxy"), ("mu", "m-m"), ("e", "err"), ("D", "d ("), ("ref", "refcode"), ("z", "redshift"), ("h", "hubble"))}
                if head["z"] is None:
                    head["z"] = head["h"] - 1          # the redshift column has no title in the current file
            continue
        if len(r) <= head["h"] or "999999" in (r[0], r[1]):       # 999999 rows repeat other rows
            continue
        row = {k: r[i].strip() for k, i in head.items()}
        row["sn"], row["notes"] = r[head["ref"] + 1].strip(), r[-1].strip()
        mu, D = num(row["mu"]), num(row["D"])
        if mu is not None and D and D > 0:
            yield row


def residual(r):
    """5 log10(D (1+z)) + 25 - (m-M). Zero when D = D_L/(1+z)."""
    return 5 * math.log10(float(r["D"]) * (1 + (num(r["z"]) or 0))) + 25 - float(r["mu"])


def classify(r):
    x, z, h = residual(r), num(r["z"]) or 0, num(r["h"])
    if abs(x) <= max(5 * math.log10(1.03), num(r["e"]) or 0):
        return ""
    lz = 5 * math.log10(1 + z)
    if z > 0.03 and abs(x + lz) < 0.04:
        return "divided_twice"
    if z > 0.03 and abs(x - lz) < 0.04:
        return "not_divided"
    if h and abs(abs(x) - abs(5 * math.log10(100 / h))) < 0.05:
        return "h0_factor"
    return "other"


def write(name, header, rows):
    with open(H / name, "w", newline="", encoding="utf8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


R = list(load(os.path.join(folder, CURRENT)))
bad = [(classify(r), r) for r in R]
clean = [r for k, r in bad if not k]
bad = [(k, r) for k, r in bad if k]
K = ["g", "sn", "ref", "mu", "e", "D", "z", "h", "notes"]
write("flagged.csv", ["class", "galaxy", "sn_id", "refcode", "m_M", "err", "D_Mpc", "z", "H0", "notes"], [[k] + [r[c] for c in K] for k, r in bad])
withz = [r for r in clean if (num(r["z"]) or 0) > 0]
write("unaffected_with_z.csv", ["m_M", "D_Mpc", "z", "err"], [[r["mu"], r["D"], r["z"], r["e"]] for r in withz])
write("counts.csv", ["name", "value"], [["rows", len(R)], ["flagged", len(bad)], ["rows_without_z", sum(not num(r["z"]) for r in R)]])
rel = []
for p in sorted(glob.glob(os.path.join(folder, "NED*.csv")), key=lambda s: [int(x) for x in re.search(r"-D-([\d.]+)-", s).group(1).split(".")]):
    rows = list(load(p))
    c = [classify(r) for r in rows]
    rel.append([os.path.basename(p), len(rows)] + [c.count(k) for k in ("divided_twice", "not_divided", "h0_factor")])
write("releases.csv", ["file", "rows_read", "divided_twice", "not_divided", "h0_factor"], rel)
rng = random.Random(20270101)
pts = [[r["g"], r["z"], "%.4f" % 10 ** (residual(r) / 5), "200 other rows drawn at random"] for r in rng.sample(withz, 200)]
names = {"divided_twice": "divided by 1+z twice", "not_divided": "not divided by 1+z"}
pts += [[r["g"], r["z"], "%.4f" % 10 ** (residual(r) / 5), names[k]] for k, r in bad if k in names]
refs = sorted({r["ref"] for k, r in bad if k in names})
write("paper_totals.csv", ["refcode", "rows_with_z_in_file", "rows_divided_twice_or_not_divided"],
      [[ref, sum(r["ref"] == ref and (num(r["z"]) or 0) > 0 for r in R), sum(r["ref"] == ref and k in names for k, r in bad)] for ref in refs])
write("chart.csv", ["galaxy", "z", "ratio", "group"], pts)
print(len(R), len(bad), {k: sum(a == k for a, _ in bad) for k in ("divided_twice", "not_divided", "h0_factor", "other")}, len(withz))
for x in rel:
    print(x)
