#!/usr/bin/env python3
"""Inventory ONLY: verify frozen 1043 selection keys exist in keys.tsv.
Selection source (read-only sibling structure): work/muse_1043psfspatial/
exposures_1043.json, filters F062/F158, 3 epochs. No L2 pixel read."""
import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v,"1")
import json
WORK="work/muse_1043cosmic"; os.makedirs(WORK,exist_ok=True)
SEL_D=[1,3,5,7,9,11,13,15,17]
src=json.load(open("work/muse_1043psfspatial/exposures_1043.json"))
sel=[]
for r in src:
    if r["filt"] in ("F062","F158"):
        sel.append((int(r["epoch"]),r["date"],r["filt"].lower(),r["exp"]))
sel=sorted(sel)
print("selected exposures",len(sel),flush=True)
for s in sel: print(s,flush=True)
assert len(sel)==24, len(sel)
# repeats exactly _0001.._0004 per (epoch,date,filt)
from collections import defaultdict
g=defaultdict(list)
for e,d,f,x in sel: g[(e,d,f)].append(x.rsplit("_",1)[1])
for k,v in sorted(g.items()):
    assert sorted(v)==["0001","0002","0003","0004"],(k,v)
assert len(g)==6
# verify keys in index (scan once)
need=set()
for e,d,f,x in sel:
    for det in SEL_D: need.add(f"roman/public/1043/L2/{x}_wfi{det:02d}_{f}_cal.asdf")
found=set()
with open("data/index/keys.tsv") as fh:
    for line in fh:
        k=line.split("\t",1)[0].strip()
        if k in need: found.add(k)
print(f"keys found {len(found)}/{len(need)}",flush=True)
missing=sorted(need-found)
if missing:
    print("MISSING",missing[:20],flush=True); raise SystemExit("selected keys missing from index; see RULES amendment rule")
pilot=sel[0][3]
lines=[f"program 1043 L2 keys verified in data/index/keys.tsv for frozen selection",
 f"epochs: 0=2026-09-20 1=2026-10-23 2=2026-11-15 (main pointing, diff1007 sel dates via muse_1043psfspatial exposures_1043.json)",
 "filters f062 f158; detectors wfi01,03,05,07,09,11,13,15,17; repeats _0001.._0004",
 f"exposures {len(sel)}; detector-exposures {len(sel)*len(SEL_D)}; cells(date,filter,det) {6*9}"]
for e,d,f,x in sel: lines.append(f" {e} {d} {f} {x}")
lines.append(f"pilot {pilot} wfi01 f062")
open(f"{WORK}/inventory.txt","w").write("\n".join(lines)+"\n")
with open(f"{WORK}/selected_exposures.txt","w") as fh:
    for e,d,f,x in sel: fh.write(f"{e} {d} {f} {x}\n")
    fh.write(f"pilot {pilot}\n")
print("INVENTORY_DONE",flush=True)
