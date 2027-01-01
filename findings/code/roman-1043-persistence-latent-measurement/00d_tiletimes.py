import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
"""Inventory part 4: wfi01 Level-4 schema metadata (start/end, exposure time,
wcsinfo ra_ref/dec_ref) by HTTP range reads for every exposure-filter of the
five predecessor tiles involved in separated pairs (all filters). Times and
pointings only; no fluxes measured. This brackets the last same-tile
illumination before each separated successor."""
import sys, time, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catread import read_remote_parquet_columns
ROOT = "the project root"; W = ROOT + "/work/muse_1043persistence/"
TILES = ["r0104302002", "r0104303001", "r0104304001", "r0104305001", "r0104306001"]
def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])
def gate():
    while load1() >= 40.0:
        if load1() >= 48.0: print("ABORT", flush=True); sys.exit(3)
        print("GATE WAIT", load1(), flush=True); time.sleep(15)
SIZES = {}
for line in open(ROOT + "/data/index/keys.tsv"):
    if "_cat.parquet" in line and "_p_v" not in line:
        p = line.rstrip("\n").split("\t")
        if len(p) >= 3 and any(p[0].startswith(f"roman/public/1043/L4/{t}") for t in TILES) and "_wfi01_" in p[0]:
            SIZES[p[0]] = int(p[2])
print("wfi01 catalogue files for tiles:", len(SIZES), flush=True)
rows = []
for key in sorted(SIZES):
    gate()
    try:
        out, meta, nb = read_remote_parquet_columns(key, SIZES[key], ["ra_psf"])
    except Exception as e:
        print("FAIL", key, repr(e)[:120], flush=True); continue
    base = key.split("/")[-1].replace("_wfi01_", "_").replace("_cat.parquet", "")
    exp, filt = base.rsplit("_", 1)
    rows.append(dict(exp=exp, filt=filt, tile=exp[:12],
                     start=meta.get("roman.meta.exposure.start_time", ""),
                     end=meta.get("roman.meta.exposure.end_time", ""),
                     exptime=meta.get("roman.meta.exposure.effective_exposure_time", ""),
                     ra_ref=meta.get("roman.meta.wcsinfo.ra_ref", ""),
                     dec_ref=meta.get("roman.meta.wcsinfo.dec_ref", ""),
                     quality=meta.get("roman.meta.exposure.engineering_quality", "")))
    if len(rows) % 20 == 0: print(len(rows), key, flush=True)
D = pd.DataFrame(rows).sort_values("start")
D.to_csv(W + "tile_exposure_times.csv", index=False)
with open(W + "tile_times_summary.txt", "w") as fh:
    for t, g in D.groupby("tile"):
        fh.write(f"tile {t}: n={len(g)} filters={sorted(g.filt.unique())} "
                 f"ra_ref med={pd.to_numeric(g.ra_ref, errors='coerce').median():.4f} dec_ref med={pd.to_numeric(g.dec_ref, errors='coerce').median():.4f} "
                 f"start {g.start.min()} .. {g.end.max()} exptimes={sorted(g.exptime.unique())}\n")
        fh.write(g[["exp", "filt", "start", "end"]].to_string(index=False) + "\n\n")
print(open(W + "tile_times_summary.txt").read()[:3000], flush=True)
print("DONE 00d n=", len(D), flush=True)
