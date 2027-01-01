#!/usr/bin/env python3
"""Counts-only audit for muse_lmcbf (LMC 1018+1006 brighter-fatter).
No shape-vs-flux statistic of any kind: exposure/key inventories from
data/index/keys.tsv, the frozen selection rule applied to exposure IDs
only, on-disk slim-cache file counts, and Skydex-index novelty greps.
Run from project root on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob, json, re
from collections import Counter, defaultdict

WORK = "work/muse_lmcbf"
os.makedirs(WORK, exist_ok=True)
out = {"sources": {}}
IMAGING1006 = {"f062", "f087", "f106", "f129", "f146", "f158", "f184", "f213"}

def even_indices(n, k):
    if n <= 0: return []
    if k == 1 or n == 1: return [0]
    idx = []
    for i in range(k):
        j = int(round(i * (n - 1) / (k - 1)))
        if j not in idx: idx.append(j)
    return idx

# --- key inventory from keys.tsv (tab: key, modified, size) ---
keys_by_prog = {"1018": [], "1006": []}
pat = re.compile(r"^roman/public/(\d+)/L4/(r\d+_\d+)_wfi(\d+)_([a-z0-9]+)_cat\.parquet$")
with open("data/index/keys.tsv") as fh:
    for line in fh:
        if not (line.startswith("roman/public/1018/L4/") or line.startswith("roman/public/1006/L4/")):
            continue
        parts = line.rstrip("\n").split("\t")
        if len(parts) < 3: continue
        m = pat.match(parts[0])
        if not m: continue
        prog, exp, det, filt = m.group(1), m.group(2), m.group(3), m.group(4)
        keys_by_prog[prog].append(dict(key=parts[0], exp=exp, det=int(det),
                                       filt=filt.lower(), size=int(parts[2])))
for prog in ("1018", "1006"):
    rows = keys_by_prog[prog]
    exps = sorted({r["exp"] for r in rows})
    info = {"n_direct_cat_keys": len(rows), "total_GB": round(sum(r["size"] for r in rows) / 1e9, 2),
            "n_exposures": len(exps),
            "keys_per_filt": dict(sorted(Counter(r["filt"] for r in rows).items()))}
    out["sources"][prog] = info
    print(prog, info, flush=True)

# --- frozen selection rule (exposure-id based only; RULES.md freezes it verbatim) ---
selected = {}  # exp -> (prog, grp, seg, raw_filt)
lines = []
# 1018 F146: E1 r0101801003*, E2 r0101802001*, 4 evenly spaced exposures each
exps1018 = sorted({r["exp"] for r in keys_by_prog["1018"]})
for seg_name, prefix, grp in (("E1", "r0101801003", "F146E1"), ("E2", "r0101802001", "F146E2")):
    exps = sorted(e for e in exps1018 if e.startswith(prefix))
    idx = even_indices(len(exps), 4)
    sel = [exps[j] for j in idx]
    lines.append(f"1018 {grp}: N={len(exps)} indices={idx} selected={sel}")
    for e in sel: selected[e] = ("1018", grp, seg_name, "f146")
other = [e for e in exps1018 if not (e.startswith("r0101801003") or e.startswith("r0101802001"))]
lines.append(f"1018 other-segment exposures excluded: {len(other)} {other[:5]}")
# 1006: per (imaging filter, seg=exp[10]): indices 0 and N-1 (2 per filt-seg)
exps1006 = sorted({r["exp"] for r in keys_by_prog["1006"]})
filt_of = {}
for r in keys_by_prog["1006"]:
    filt_of.setdefault(r["exp"], r["filt"])
groups = defaultdict(list)
for e in exps1006:
    f = filt_of[e]
    if f not in IMAGING1006: continue
    groups[(f, e[10] if len(e) > 10 else "?")].append(e)
for (f, seg), exps in sorted(groups.items()):
    exps.sort()
    idx = sorted({0, len(exps) - 1}) if exps else []
    sel = [exps[j] for j in idx]
    lines.append(f"1006 {f.upper()} seg{seg}: N={len(exps)} indices={idx} selected={sel}")
    for e in sel: selected[e] = ("1006", f.upper(), seg, f)
out_tokens = sorted({filt_of[e] for e in exps1006 if filt_of[e] not in IMAGING1006})
lines.append(f"1006 out-of-scope filt tokens: {out_tokens}")

sel_rows = [r for prog in ("1018", "1006") for r in keys_by_prog[prog] if r["exp"] in selected]
lines.append(f"TOTAL selected: {len(selected)} exposures, {len(sel_rows)} cat files, "
             f"{sum(r['size'] for r in sel_rows)/1e9:.2f} GB full-file (range reads fetch part)")
out["selection"] = {"n_exposures": len(selected), "lines": lines,
                    "selected": {e: list(v) for e, v in sorted(selected.items())}}
with open(f"{WORK}/cat_keys.json", "w") as fh:
    json.dump(sel_rows, fh)
# annotate seg/grp on selected rows for 02_build_slim.py
for r in sel_rows:
    r["prog_t"], r["grp"], r["seg"] = selected[r["exp"]][0], selected[r["exp"]][1], selected[r["exp"]][2]
out["sources"]["selected_nfiles"] = len(sel_rows)

# --- on-disk caches (counts only) ---
caches = {}
for label, d in (("muse_lmcpsfspatial_slim", "work/muse_lmcpsfspatial/cat_slim"),
                 ("lmc_lc_ref", "work/lmc/lc")):
    files = sorted(glob.glob(os.path.join(d, "*.parquet")))
    caches[label] = {"dir": d, "nparquet": len(files)}
out["caches_at_audit"] = caches
print(caches, flush=True)

# --- novelty greps (index + sibling folders; text only) ---
nov = {}
idx = "work/skydex_index/findings.csv"
if os.path.exists(idx):
    hits = []
    for ln in open(idx, errors="ignore"):
        low = ln.lower()
        if "brighter-fatter" in low or "brighter fatter" in low or "flux-dependent psf" in low or "flux dependent psf" in low:
            hits.append(ln.strip()[:200])
    nov["skydex_index_brighter_fatter_hits"] = hits
nov["sibling_bf_folders"] = sorted([d for d in glob.glob("code/muse_*bf*") + glob.glob("work/muse_*bf*")])
out["novelty"] = nov
print(nov, flush=True)

with open(f"{WORK}/audit.json", "w") as fh:
    json.dump(out, fh, indent=1)
with open(f"{WORK}/audit.txt", "w") as fh:
    fh.write("\n".join(lines) + "\n")
print("AUDIT_DONE")
