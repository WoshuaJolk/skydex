#!/usr/bin/env python3
"""Inventory ONLY (no pixel values): list public L2 _cal keys for programs
1018 and 1006, group exposures by filter/segment, fetch _wcs headers for
segment-representative exposures (pointing/time/filter/exptime only),
and print the procedural frozen-sample candidates. Pixel counting starts
only after RULES.md is frozen."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, re, sys
from collections import Counter, defaultdict
sys.path.insert(0, "code")
from s3util import ls
import requests

WORK = "work/muse_lmchotpixels"
os.makedirs(WORK, exist_ok=True)
B = "https://stpubdata.s3.amazonaws.com/"
UA = {"User-Agent": "python-requests"}

def wcs_meta(exp, filt):
    key = f"roman/public/{exp[:7]}/L2/{exp}_wcs.asdf"
    # shorter: program from exp id r0101801... -> 1018, r0100601... -> 1006
    prog = exp[1:5].lstrip("0") or "0"
    # exp ids like r0101801003001001216_0001: digits 1:5 = 0101 -> use known map below
    prog = {"r01018": "1018", "r01006": "1006"}.get(exp[:6], prog)
    key = f"roman/public/{prog}/L2/{exp}_wfi01_{filt}_wcs.asdf"
    try:
        import asdf, io
        content = requests.get(B + key, headers=UA, timeout=120).content
        with asdf.open(io.BytesIO(content)) as af:
            t = af.tree
            # walk for useful scalars
            def find(d, want, path=""):
                if isinstance(d, dict):
                    for k, v in d.items():
                        if k in want:
                            yield path + "/" + k, v
                        yield from find(v, want, path + "/" + str(k))
                elif isinstance(d, (list, tuple)):
                    for i, v in enumerate(d):
                        yield from find(v, want, f"{path}[{i}]")
            want = {"target_ra", "target_dec", "ra_ref", "dec_ref", "start_time",
                    "end_time", "effective_exposure_time", "optical_element",
                    "s_region", "exposure_time", "readout_pattern"}
            out = {}
            for p, v in find(t, want):
                s = str(v)
                if len(s) < 200:
                    out[p] = s
            return out
    except Exception as e:
        return {"_error": f"{type(e).__name__}: {e}"}

allrows = {}
for prog in ("1018", "1006"):
    _, keys = ls(f"roman/public/{prog}/L2/")
    rows = []
    for k, m, s in keys:
        if not k.endswith("_cal.asdf"):
            continue
        base = os.path.basename(k)[:-len("_cal.asdf")]
        parts = base.rsplit("_", 2)
        if len(parts) != 3:
            print("UNPARSED", k, flush=True); continue
        exp, det, filt = parts
        rows.append(dict(key=k, exp=exp, det=det, filt=filt.lower(), size=s, modified=m))
    allrows[prog] = rows
    exps = sorted({r["exp"] for r in rows})
    byfilt = defaultdict(set)
    for r in rows:
        byfilt[r["filt"]].add(r["exp"])
    print(f"PROG {prog} L2 cal keys={len(rows)} exposures={len(exps)}", flush=True)
    for f in sorted(byfilt):
        print(f"  filt {f}: {len(byfilt[f])} exposures, first {sorted(byfilt[f])[0]}, last {sorted(byfilt[f])[-1]}", flush=True)
    # segments: exp id up to the last 4-digit counter is group; use prefix before final _NNNN and group by [0:13] and by visit digits
    segs = defaultdict(list)
    for e in exps:
        segs[e[:13]].append(e)
    for k in sorted(segs):
        v = sorted(segs[k])
        filts = Counter()
        for e in v:
            filts[next(r["filt"] for r in rows if r["exp"] == e)] += 1
        print(f"  segment13 {k}: n={len(v)} filts={dict(filts)} first={v[0]} last={v[-1]}", flush=True)

# _wcs for segment representatives of 1018 (first exp of each segment13) and a few 1006
lines = []
for prog in ("1018", "1006"):
    rows = allrows[prog]
    exps = sorted({r["exp"] for r in rows})
    segs = defaultdict(list)
    for e in exps:
        segs[e[:13]].append(e)
    filt_of = {}
    for r in rows:
        filt_of[r["exp"]] = r["filt"]
    for k in sorted(segs):
        v = sorted(segs[k])
        reps = [v[0]]
        if prog == "1006":
            # first F146 exposure in segment for reference
            f146 = [e for e in v if filt_of[e] == "f146"]
            if f146 and f146[0] not in reps:
                reps.append(f146[0])
        for e in reps:
            meta = wcs_meta(e, filt_of[e])
            line = f"{prog} {e} filt={filt_of[e]} seg={k} nseg={len(v)} last={v[-1]} meta={json.dumps(meta)}"
            print(line, flush=True)
            lines.append(line)

with open(f"{WORK}/inventory.txt", "w") as fh:
    fh.write("\n".join(lines) + "\n")
with open(f"{WORK}/l2_keys.json", "w") as fh:
    json.dump(allrows, fh)
print("INVENTORY_DONE", flush=True)
