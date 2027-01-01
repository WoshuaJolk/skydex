#!/usr/bin/env python3
"""Inventory ONLY for muse_1061psfspatial: list public 1061 L4 keys/sizes.
No catalogue content is read. Run from the project root."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, sys
from collections import Counter
sys.path.insert(0, "code")
from s3util import ls  # noqa: E402
WORK = "work/muse_1061psfspatial"
os.makedirs(WORK, exist_ok=True)
IMAGING = {"f062", "f106", "f146", "f158", "f213"}
_, keys = ls("roman/public/1061/L4/")
cats = [(k, m, s) for k, m, s in keys if k.endswith("_cat.parquet") and "_p_" not in k]
rows = []
lines = [f"program 1061: L4 cat keys {len(cats)} total {sum(s for _,_,s in cats)/1e9:.2f} GB"]
for k, m, s in cats:
    base = os.path.basename(k)[:-len("_cat.parquet")]
    parts = base.rsplit("_", 2)
    if len(parts) != 3:
        lines.append(f"UNPARSED {k}"); continue
    exp, det, filt = parts
    rows.append(dict(key=k, prog="1061", exp=exp, det=det, filt=filt.lower(), size=s, modified=m))
by_filt = Counter(r["filt"] for r in rows)
lines.append(f"keys per filt: {dict(sorted(by_filt.items()))}")
lines.append(f"in-scope imaging filts: {sorted(IMAGING)}")
sel = [r for r in rows if r["filt"] in IMAGING]
exps = sorted({r["exp"] for r in sel})
per_exp = Counter(r["exp"] for r in sel)
lines.append(f"in-scope: {len(sel)} keys, {len(exps)} exposures, dets {sorted({r['det'] for r in sel})}")
lines.append(f"keys/exp min {min(per_exp.values()) if per_exp else 0} max {max(per_exp.values()) if per_exp else 0}")
lines.append(f"exposures per filt: {dict(sorted(Counter(r['filt'] for r in [{"exp": e, 'filt': next(x['filt'] for x in sel if x['exp']==e)} for e in exps]).items()))}")
for f in sorted(IMAGING):
    ef = sorted({r["exp"] for r in sel if r["filt"] == f})
    lines.append(f"{f}: {len(ef)} exposures; first {ef[:2]} last {ef[-2:] if len(ef)>=2 else ef}")
out_of_scope = sorted({r["filt"] for r in rows if r["filt"] not in IMAGING})
lines.append(f"out-of-scope filt tokens present: {out_of_scope} (excluded by RULES)")
with open(f"{WORK}/cat_keys.json", "w") as fh: json.dump(rows, fh)
with open(f"{WORK}/inventory.txt", "w") as fh: fh.write("\n".join(lines)+"\n")
print("\n".join(lines), flush=True)
print("INVENTORY_DONE")
