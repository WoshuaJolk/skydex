#!/usr/bin/env python3
"""Inventory ONLY for muse_m13psfspatial: list public 1055 L4 catalogue keys/sizes.
No catalogue content is read. Run from the project root. Writes the exposure
list used verbatim by the frozen exposure selection in RULES.md."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import json
import sys
from collections import Counter

sys.path.insert(0, "code")
from s3util import ls  # noqa: E402

WORK = "work/muse_m13psfspatial"
os.makedirs(WORK, exist_ok=True)
_, keys = ls("roman/public/1055/L4/")
cats = [(k, m, s) for k, m, s in keys if k.endswith("_cat.parquet") and "_p_" not in k]
print(f"L4 cat keys: {len(cats)} total bytes {sum(s for _, _, s in cats)/1e9:.2f} GB", flush=True)
# key form: roman/public/1055/L4/<exp>_<det>_<filt>_cat.parquet
rows = []
for k, m, s in cats:
    base = os.path.basename(k)[:-len("_cat.parquet")]
    parts = base.rsplit("_", 2)
    if len(parts) != 3:
        print("UNPARSED", k, flush=True)
        continue
    exp, det, filt = parts
    rows.append(dict(key=k, exp=exp, det=det, filt=filt.lower(), size=s, modified=m))
rows.sort(key=lambda r: (r["exp"], r["det"]))
with open(f"{WORK}/cat_keys.json", "w") as fh:
    json.dump(rows, fh)
exps = sorted({r["exp"] for r in rows})
cnt_filt = Counter(r["filt"] for r in rows)
cnt_exp_filt = Counter()
for r in rows:
    cnt_exp_filt[(r["exp"][:12], r["filt"])] += 1
lines = [f"cat keys {len(rows)}; exposures {len(exps)}; dets {sorted({r['det'] for r in rows})}",
         f"keys per filt: {dict(cnt_filt)}",
         "exposure-prefix (first 12 chars) x filt key counts (should be 18 dets per exposure):"]
for k in sorted(cnt_exp_filt):
    lines.append(f"  {k}: {cnt_exp_filt[k]}")
# per-exposure det counts
per_exp = Counter(r["exp"] for r in rows)
lines.append(f"keys per exposure: min {min(per_exp.values())} max {max(per_exp.values())}")
sizes = sorted(r["size"] for r in rows if r["filt"] == "f146")
if sizes:
    lines.append(f"f146 cat size bytes: min {sizes[0]} median {sizes[len(sizes)//2]} max {sizes[-1]} n={len(sizes)}")
with open(f"{WORK}/inventory.txt", "w") as fh:
    fh.write("\n".join(lines) + "\n")
print("\n".join(lines), flush=True)
print("INVENTORY_DONE")
