import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import re, collections, pandas as pd

os.makedirs("work/muse_cosmodwarf/results", exist_ok=True)
catcells = set(f[:-8] for f in os.listdir("work/highz/cat/1049") if f.endswith(".parquet"))
f158 = collections.defaultdict(list)
f062 = collections.defaultdict(list)
sizes = {}
for line in open("data/index/keys.tsv"):
    if "/1049/L3/" not in line:
        continue
    parts = line.rstrip("\n").split("\t")
    k = parts[0]
    m = re.match(r"roman/public/1049/L3/r01049_p_(v[^_]+)_([^_]+)_f158_coadd\.asdf$", k)
    if m:
        f158[m.group(2)].append(m.group(1)); sizes[k] = int(parts[2]); continue
    m = re.match(r"roman/public/1049/L3/r01049_p_(v[^_]+)_([^_]+)_f062_coadd\.asdf$", k)
    if m:
        f062[m.group(2)].append(m.group(1))

def choose158(cell):
    return sorted(set(f158[cell]))[0]  # lexicographically earliest F158 visit (frozen)

def choose062(cell, v158):
    if cell not in f062:
        return None
    vs = sorted(set(f062[cell]))
    return vs[0]  # lexicographically earliest F062 visit (frozen; F062 visit tokens never match F158 tokens in 1049)

rows = []
for cell in sorted(f158):
    v158 = choose158(cell)
    rows.append(dict(cell=cell, in_cached_cat=cell in catcells, n_f158_visits=len(set(f158[cell])),
                     visit_chosen=v158, f062_visit_chosen=choose062(cell, v158) or "",
                     f062_same_visit=bool(f062.get(cell) and v158 in set(f062[cell]))))
df = pd.DataFrame(rows)
foot = df[df.in_cached_cat].copy()
foot.to_csv("work/muse_cosmodwarf/results/footprint.csv", index=False)
df[~df.in_cached_cat].to_csv("work/muse_cosmodwarf/results/excluded_no_cached_cat.csv", index=False)
excl = pd.DataFrame([dict(cell=c, reason="cached catalogue cell, no F158 coadd in keys.tsv") for c in sorted(catcells - set(f158))])
excl.to_csv("work/muse_cosmodwarf/results/excluded_no_f158_coadd.csv", index=False)
print(f"F158 distinct cells={len(df)} cached={len(catcells)} footprint(intersection)={len(foot)}")
print(f"excluded no-F158-coadd={len(excl)} excluded no-cache={int((~df.in_cached_cat).sum())}")
print("chosen F158 visit counts:")
print(foot.visit_chosen.value_counts().to_string())
print("cells with an F062 coadd:", int((foot.f062_visit_chosen != "").sum()),
      " F062 same visit token as F158 chosen:", int(foot.f062_same_visit.sum()))
foot.to_csv("work/muse_cosmodwarf/results/inventory_summary.csv", index=False)
