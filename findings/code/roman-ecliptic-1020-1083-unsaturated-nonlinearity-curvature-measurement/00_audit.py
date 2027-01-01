#!/usr/bin/env python3
"""Audit (frozen RULES.md 2026-12-14, counts/schema only) for muse_eclipticnonlin:
slim inventory per (prog,tclass,filt), exposure list, and fresh Gaia DR4 cone
queries around the 55 ecliptic subfield centres (G<22.5) with a must-return
Sirius control. No residual/curvature is computed here. Run on kurn, 1 worker."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob, io, json, time
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import requests

WORK = "work/muse_eclipticnonlin"
os.makedirs(WORK, exist_ok=True)
UA = {"User-Agent": "sky-eclipticnonlin/1.0"}
log_lines = []
def log(s):
    print(s, flush=True); log_lines.append(str(s))

# --- slim inventory (read-only reuse of muse_eclipticbf cat_slim) ---
inv = {}
exposures = []
for prog in ("1020", "1083"):
    files = sorted(glob.glob(f"work/muse_eclipticbf/cat_slim/{prog}/*.parquet"))
    log(f"{prog} slim_files={len(files)}")
    nrows = 0
    for f in files:
        pf = pq.ParquetFile(f)
        nrows += pf.metadata.num_rows
        # footer schema only: verify frozen columns exist
        cols = [c.name for c in pf.schema_arrow]
        need = ["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err",
                "is_extended", "nn_distance", "image_flags", "psf_flags",
                "prog", "tclass", "filt", "exp", "det", "exptime"]
        missing = [c for c in need if c not in cols]
        if missing:
            log(f"STOP missing columns {missing} in {f}")
            raise SystemExit(2)
    # per-group counts from one read of grouping columns (counts only)
    frames = []
    for f in files:
        t = pq.read_table(f, columns=["prog", "tclass", "filt", "exp", "det", "exptime"]).to_pandas()
        frames.append(t)
    t = pd.concat(frames, ignore_index=True)
    inv[prog] = {"n_files": len(files), "n_rows": int(nrows),
                 "groups": {f"{k[0]}|{k[1]}|{k[2]}": int(v) for k, v in
                            t.groupby(["prog", "tclass", "filt"]).size().items()},
                 "exptimes": sorted(t["exptime"].dropna().unique().tolist())}
    ex = (t.drop_duplicates(["exp"])
          .rename(columns={"exptime": "exptime"})
          .sort_values(["prog", "tclass", "filt", "exp"]))
    exposures.append(ex)
    log(f"{prog} rows={nrows} exptimes={inv[prog]['exptimes']}")
    for k, v in sorted(inv[prog]["groups"].items()):
        log(f"  {k} rows={v}")
expdf = pd.concat(exposures, ignore_index=True)
expdf.to_csv(f"{WORK}/exposures_full.csv", index=False)

# --- Gaia DR4 cones ---
centres = pd.read_csv("work/muse_eclipticbrightflux/exposures.csv",
                      usecols=["prog", "subfield", "target_ra", "target_dec"])
cen = centres.groupby(["prog", "subfield"], as_index=False).agg(
    ra=("target_ra", "mean"), dec=("target_dec", "mean"))
log(f"gaia cone centres={len(cen)} (1020={int((cen['prog']==1020).sum())} 1083={int((cen['prog']==1083).sum())})")

def tap(adql):
    url = "https://gea.esac.esa.int/tap-server/tap/sync"
    for attempt in range(2):
        try:
            r = requests.get(url, params={"REQUEST": "doQuery", "LANG": "ADQL",
                                           "FORMAT": "csv", "QUERY": adql},
                             headers=UA, timeout=300)
            if r.status_code == 200 and r.text.startswith("source_id,"):
                return r
            log(f"TAP not-usable status={r.status_code} head={r.text[:120]!r} attempt={attempt}")
            return None
        except Exception as e:
            log(f"TAP error {type(e).__name__}: {e} attempt={attempt}")
        time.sleep(10)
    return None

COLS = "source_id,ra,dec,ref_epoch,pmra,pmdec,parallax,phot_g_mean_mag,bp_rp"
# must-return control: Sirius (6.123, -16.72)
ctl = tap(f"SELECT {COLS} FROM gaiadr4.gaia_source WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',101.287171,-16.716959,0.05))=1 AND phot_g_mean_mag<22.5")
ctl_ok = False
if ctl is not None:
    try:
        c = pd.read_csv(io.StringIO(ctl.text))
        ctl_ok = len(c) > 0 and float(c["phot_g_mean_mag"].min()) < 0
        log(f"CONTROL Sirius rows={len(c)} minG={float(c['phot_g_mean_mag'].min()) if len(c) else None} ok={ctl_ok}")
    except Exception as e:
        log(f"CONTROL parse error {e}")
frames, failed = [], []
# Amendment A1 (2026-12-14): cached muse_gaiadr4ecliptic DR4 cone unions are
# the primary pool if the fresh ESA endpoint is unavailable (HTML outage).
cache_files = (sorted(glob.glob("work/muse_gaiadr4ecliptic/gaia/dr4_s1020_p*.csv")) +
               ["work/muse_gaiadr4ecliptic/gaia/dr4_1083_303stare.csv",
                "work/muse_gaiadr4ecliptic/gaia/dr4_1083_orion_irvar.csv"])
cache_files = [f for f in cache_files if os.path.exists(f) and "_tile" not in f and "dr4dr3" not in f]
for f in cache_files:
    try:
        g = pd.read_csv(f, dtype={"source_id": str})
    except Exception as e:
        log(f"CACHE parse failed {f}: {e}"); continue
    if "bp_rp" not in g.columns and "phot_bp_mean_mag" in g.columns:
        g["bp_rp"] = g["phot_bp_mean_mag"] - g["phot_rp_mean_mag"]
    keep = ["source_id", "ra", "dec", "ref_epoch", "pmra", "pmdec", "parallax",
            "phot_g_mean_mag", "bp_rp"]
    g = g[[c for c in keep if c in g.columns]]
    frames.append(g)
    log(f"CACHE {f} rows={len(g)}")

if not ctl_ok:
    log("FRESH ESA control NOT CHECKED (endpoint unavailable); using cached DR4 unions only (Amendment A1)")
    gaia = pd.concat(frames, ignore_index=True).drop_duplicates("source_id")
    gaia = gaia[(gaia["phot_g_mean_mag"] < 22.5)]
    gaia.to_csv(f"{WORK}/gaia_ecliptic.csv", index=False)
    log(f"GAIA(cache) union rows={len(gaia)} G>=19.5={int((gaia['phot_g_mean_mag']>=19.5).sum())}")
    json.dump({"inventory": inv, "control_ok": False, "fresh_checked": False,
               "cache_files": cache_files, "n_gaia": int(len(gaia)), "n_exposures": int(len(expdf))},
              open(f"{WORK}/audit.json", "w"), indent=1)
    open(f"{WORK}/gaia_query_log.txt", "w").write("\n".join(log_lines) + "\n")
    print("AUDIT_DONE_CACHE")
    raise SystemExit(0)
for i, row in cen.iterrows():
    a, d = float(row["ra"]), float(row["dec"])
    q = (f"SELECT TOP 300000 {COLS} FROM gaiadr4.gaia_source "
         f"WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{a:.6f},{d:.6f},0.6))=1 "
         f"AND phot_g_mean_mag < 22.5")
    r = tap(q)
    if r is None:
        failed.append((int(row["prog"]), int(row["subfield"])))
        log(f"CONE prog={int(row['prog'])} sub={int(row['subfield'])} FAILED")
        continue
    try:
        g = pd.read_csv(io.StringIO(r.text), dtype={"source_id": str})
    except Exception as e:
        failed.append((int(row["prog"]), int(row["subfield"])))
        log(f"CONE prog={int(row['prog'])} sub={int(row['subfield'])} PARSE {e}")
        continue
    frames.append(g)
    log(f"CONE prog={int(row['prog'])} sub={int(row['subfield'])} rows={len(g)}")
    time.sleep(0.5)

gaia = pd.concat(frames, ignore_index=True).drop_duplicates("source_id")
gaia.to_csv(f"{WORK}/gaia_ecliptic.csv", index=False)
log(f"GAIA union rows={len(gaia)} failed_cones={failed} "
    f"G>=19.5={int((gaia['phot_g_mean_mag']>=19.5).sum())} Gin19_21.5={int(((gaia['phot_g_mean_mag']>=19)&(gaia['phot_g_mean_mag']<=21.5)).sum())}")
json.dump({"inventory": inv, "control_ok": bool(ctl_ok), "n_gaia": int(len(gaia)),
           "failed_cones": failed, "n_exposures": int(len(expdf))},
          open(f"{WORK}/audit.json", "w"), indent=1)
open(f"{WORK}/gaia_query_log.txt", "w").write("\n".join(log_lines) + "\n")
print("AUDIT_DONE")
