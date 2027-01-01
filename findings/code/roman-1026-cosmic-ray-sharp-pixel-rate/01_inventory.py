#!/usr/bin/env python3
"""Inventory ONLY (RULES.md frozen audit): verify program 1026 has exactly
ONE exposure stem with 18 detector _cal keys (wfi01..18, f146) and 18
per-detector _cat keys in data/index/keys.tsv; record the visit-index row.
No L2 pixel read."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
WORK = "work/muse_1026cosmic"; os.makedirs(WORK, exist_ok=True)
EXP = "r0102601001001001001_0001"; FILT = "f146"
DETS = list(range(1, 19))
need_cal = {f"roman/public/1026/L2/{EXP}_wfi{d:02d}_{FILT}_cal.asdf" for d in DETS}
need_cat = {f"roman/public/1026/L4/{EXP}_wfi{d:02d}_{FILT}_cat.parquet" for d in DETS}
found_cal, found_cat, all_stems = set(), set(), set()
with open("data/index/keys.tsv") as fh:
    for line in fh:
        k = line.split("\t", 1)[0].strip()
        if k in need_cal: found_cal.add(k)
        if k in need_cat: found_cat.add(k)
        if k.startswith("roman/public/1026/L2/") and k.endswith("_cal.asdf"):
            all_stems.add(k.split("/")[-1].rsplit("_wfi", 1)[0])
print(f"1026 L2 cal keys found {len(found_cal)}/{len(need_cal)}; L4 per-det cat keys {len(found_cat)}/{len(need_cat)}", flush=True)
print("unique exposure stems in L2 index:", sorted(all_stems), flush=True)
assert len(found_cal) == 18 and len(found_cat) == 18, (len(found_cal), len(found_cat))
assert all_stems == {EXP}, all_stems
# visit index row (first column = program)
vrow = None
with open("work/transients/followup/CT1_third_roman_visits.csv") as fh:
    hdr = fh.readline()
    for line in fh:
        if line.split(",", 1)[0] == "1026":
            vrow = line.strip(); break
print("visit row:", vrow, flush=True)
assert vrow and EXP in vrow, vrow
lines = [
    "program 1026 exposure audit (keys.tsv + visit index only; no pixel read)",
    f"unique L2 exposure stems: {sorted(all_stems)} (exactly 1)",
    f"{EXP} {FILT} detectors wfi01..wfi18: cal keys {len(found_cal)}/18, per-detector cat keys {len(found_cat)}/18",
    f"visit index row: {vrow}",
    "frozen selection (RULES.md): the single exposure, all 18 detectors, 18 detector-exposures, batch_count 18",
    f"pilot wfi01 {FILT} {EXP}",
]
open(f"{WORK}/inventory.txt", "w").write("\n".join(lines) + "\n")
with open(f"{WORK}/selected_exposures.txt", "w") as fh:
    fh.write(f"0 2026-10-23 {FILT} {EXP}\n")
    fh.write(f"pilot {EXP}\n")
print("INVENTORY_DONE", flush=True)
