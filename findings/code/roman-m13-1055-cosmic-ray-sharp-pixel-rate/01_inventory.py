#!/usr/bin/env python3
"""Inventory ONLY for muse_m13cosmic: list public 1055 L2 F146 _cal keys/sizes,
apply the frozen staring selection (RULES.md). No image content is read."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json
import re
import sys
from collections import Counter

sys.path.insert(0, "code")
from s3util import ls  # noqa: E402

WORK = "work/muse_m13cosmic"
os.makedirs(WORK, exist_ok=True)
_, keys = ls("roman/public/1055/L2/")
rows = []
for k, m, s in keys:
    if not k.endswith("_cal.asdf"):
        continue
    base = os.path.basename(k)[:-len("_cal.asdf")]
    parts = base.rsplit("_", 2)
    if len(parts) != 3:
        print("UNPARSED", k, flush=True)
        continue
    exp, det, filt = parts
    rows.append(dict(key=k, exp=exp, det=det, filt=filt.lower(), size=s, modified=m))
print(f"L2 cal keys: {len(rows)}", flush=True)


def series(e):
    m = re.match(r"r010550([12])001001(\d{6})_\d+", e)
    return (int(m.group(1)) - 1, m.group(2)) if m else (None, None)


f146 = [r for r in rows if r["filt"] == "f146"]
exps = sorted({r["exp"] for r in f146})
staring = [e for e in exps if series(e) not in ((0, "003001"), (1, "007001"))]
sel = []
for date in (0, 1):
    de = sorted(e for e in staring if series(e)[0] == date)
    picked = de[360:366]
    sel += [(e, date) for e in picked]
    print(f"date {date}: staring {len(de)} selected indices360-365 {len(picked)}", flush=True)
    for e in picked:
        print(" sel", e, flush=True)
pilot_exp = sorted(e for e in staring if series(e)[0] == 0)[0]
print(f"pilot (excluded) date0 index0: {pilot_exp}", flush=True)
lines = [f"L2 cal keys {len(rows)}; F146 exposures {len(exps)}; staring {len(staring)}",
         f"per-date staring counts: {Counter(series(e)[0] for e in staring)}",
         "selected (frozen indices 360-365 per date):"]
for e, d in sel:
    lines.append(f" date{d} {e}")
lines.append(f"pilot excluded: date0 {pilot_exp} wfi01")
with open(f"{WORK}/inventory.txt", "w") as fh:
    fh.write("\n".join(lines) + "\n")
with open(f"{WORK}/selected_exposures.txt", "w") as fh:
    for e, d in sel:
        fh.write(f"{d} {e}\n")
    fh.write(f"pilot0 {pilot_exp}\n")
with open(f"{WORK}/l2_keys.json", "w") as fh:
    json.dump(dict(rows=rows, sel=sel, pilot=pilot_exp), fh)
print("INVENTORY_DONE", flush=True)
