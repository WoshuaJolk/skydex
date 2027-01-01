#!/usr/bin/env python3
"""Inventory ONLY for muse_eclipticpsfspatial: list public 1020/1083 L4 keys/sizes.
No catalogue content is read. Run from the project root."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, sys
from collections import Counter
sys.path.insert(0, "code")
from s3util import ls  # noqa: E402
WORK = "work/muse_eclipticpsfspatial"
os.makedirs(WORK, exist_ok=True)
allrows = []
lines = []
for prog in ("1020", "1083"):
    _, keys = ls(f"roman/public/{prog}/L4/")
    cats = [(k, m, s) for k, m, s in keys if k.endswith("_cat.parquet") and "_p_" not in k]
    lines.append(f"== program {prog}: L4 cat keys {len(cats)} total {sum(s for _,_,s in cats)/1e9:.2f} GB")
    rows = []
    for k, m, s in cats:
        base = os.path.basename(k)[:-len("_cat.parquet")]
        parts = base.rsplit("_", 2)
        if len(parts) != 3:
            lines.append(f"UNPARSED {k}"); continue
        exp, det, filt = parts
        rows.append(dict(key=k, prog=prog, exp=exp, det=det, filt=filt.lower(), size=s, modified=m))
    allrows += rows
    exps = sorted({r["exp"] for r in rows})
    cnt_filt = Counter(r["filt"] for r in rows)
    cnt_exp_filt = Counter((r["exp"][:12], r["filt"]) for r in rows)
    # deeper prefixes to reveal subfield/visit structure (counts only)
    for plen in (12, 15, 18, 21):
        c = Counter((r["exp"][:plen], r["filt"]) for r in rows)
        lines.append(f"prog {prog} prefix{plen} x filt:")
        for k in sorted(c): lines.append(f"  {k}: {c[k]} keys, {c[k]//18} exposures if 18 dets")
    per_exp = Counter(r["exp"] for r in rows)
    lines.append(f"prog {prog}: exposures {len(exps)} dets {sorted({r['det'] for r in rows})} keys/exp min {min(per_exp.values())} max {max(per_exp.values())}")
    lines.append(f"prog {prog} keys per filt: {dict(cnt_filt)}")
    # exposure id examples grouped
    lines.append(f"prog {prog} first exposures: {exps[:3]} ... {exps[-3:]}")
with open(f"{WORK}/cat_keys.json", "w") as fh: json.dump(allrows, fh)
with open(f"{WORK}/inventory.txt", "w") as fh: fh.write("\n".join(lines)+"\n")
print("\n".join(lines), flush=True)
print("INVENTORY_DONE")
