import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Slim L4 per-detector catalogues for program 1007, exposure _0001 of each
visit, all 8 filters, all 18 detectors (RULES A1). Sequential, 1 worker,
load gate rechecked every 20 files (wait >=40, abort >=48). Raw file
deleted after slimming. Slim keeps rows with psf mag < 21.5 or aper16
mag < 21.5 (retention only; analysis cuts are in 04_gates.py)."""
import sys, re, time, json, warnings
sys.path.insert(0, "code")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd, requests
import pyarrow as pa, pyarrow.parquet as pq
from astropy.time import Time
from s3util import ls, B

OUT = "work/muse_1007brightflux/cache/catcompact"; TMP = "work/muse_1007brightflux/cache/rawtmp"
for d in (OUT, TMP): os.makedirs(d, exist_ok=True)
UA = {"User-Agent": "brightflux1007/1.0"}
COLS = ["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err",
        "aper02_flux", "aper02_flux_err", "aper08_flux", "aper16_flux",
        "sharpness", "is_extended", "image_flags", "image_flags2",
        "psf_flags", "warning_flags", "label", "nn_distance", "psf_gof"]

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])
def gate(tag):
    L = load1()
    while L >= 40:
        if L >= 48: print(f"LOAD {L:.1f} >=48 abort {tag}", flush=True); sys.exit(3)
        print(f"load {L:.1f} >=40 waiting ({tag})", flush=True); time.sleep(15); L = load1()
    return L

_, keys = ls("roman/public/1007/L4/")
pat = re.compile(r"roman/public/1007/L4/(r\d+_0001)_wfi(\d\d)_(f\d+)_cat\.parquet$")
items = []
for k, m, s in keys:
    mm = pat.match(k)
    if mm: items.append((k, mm.group(1), int(mm.group(2)), mm.group(3)))
items.sort()
print("files to fetch:", len(items), flush=True)
metas = {}
t0 = time.time(); nskip = 0
for i, (k, exp, det, filt) in enumerate(items):
    dest = f"{OUT}/{exp}_{filt}.parquet"
    # we store per exposure-filter combined across detectors (one file per group, built incrementally below)
    if i % 20 == 0: gate(f"file {i}")
    # per-detector slim temp (resume-friendly)
    sdest = f"{OUT}/{exp}_{filt}_wfi{det:02d}.parquet"
    if os.path.exists(sdest):
        nskip += 1; continue
    raw = os.path.join(TMP, os.path.basename(k))
    ok = False
    for attempt in range(10):
        try:
            with requests.get(B + k, headers=UA, timeout=(10, 30), stream=True) as r:
                r.raise_for_status()
                with open(raw, "wb") as f:
                    for ch in r.iter_content(1 << 20): f.write(ch)
            ok = True; break
        except Exception as e:
            print("retry", k, attempt, repr(e)[:120], flush=True); time.sleep(min(3 + 3 * attempt, 30))
    if not ok: raise RuntimeError(k)
    t = pq.read_table(raw)
    md = t.schema.metadata or {}
    cols = [c for c in COLS if c in t.column_names]
    t = t.select(cols)
    for c in COLS:
        if c not in t.column_names: t = t.append_column(c, pa.array(np.full(t.num_rows, np.nan)))
    # retention: psf mag < 21.5 or aper16 mag < 21.5 or non-finite flux rows dropped
    pf = t.column("psf_flux").to_numpy(zero_copy_only=False); a16 = t.column("aper16_flux").to_numpy(zero_copy_only=False)
    with np.errstate(divide="ignore", invalid="ignore"):
        m1 = np.where(pf > 0, 31.4 - 2.5 * np.log10(np.where(pf > 0, pf, 1)), 99)
        m2 = np.where(a16 > 0, 31.4 - 2.5 * np.log10(np.where(a16 > 0, a16, 1)), 99)
    keep = (m1 < 21.5) | (m2 < 21.5)
    t = t.filter(pa.array(keep))
    t = t.append_column("det", pa.array(np.full(t.num_rows, det, np.int16)))
    # exposure mid time once (from first detector file of the group)
    if (exp, filt) not in metas:
        try:
            ta = Time(md[b"roman.meta.exposure.start_time"].decode()); tb = Time(md[b"roman.meta.exposure.end_time"].decode())
            metas[(exp, filt)] = dict(exp=exp, filt=filt, mjd_mid=float(0.5 * (ta.mjd + tb.mjd)), start=str(ta.isot), exptime=float(t.schema.metadata[b"roman.meta.exposure.exposure_time"].decode()))
        except Exception:
            metas[(exp, filt)] = dict(exp=exp, filt=filt, mjd_mid=float("nan"), start="", exptime=float("nan"))
    pq.write_table(t, sdest + ".part", compression="zstd"); os.replace(sdest + ".part", sdest)
    os.remove(raw)
    if i % 100 == 0: print(i, exp, filt, det, "kept", t.num_rows, "elapsed", round(time.time() - t0, 1), flush=True)

# combine per exposure-filter + exposures.csv
# Group list derived from slim files on disk (resume-safe: metas from earlier
# process lifetimes are lost); mjd/exptime recovered from the visit index.
import csv as _csv, glob as _glob
_vi = {}
for _r in _csv.DictReader(open("work/transients/followup/CT1_third_roman_visits.csv")):
    if _r["prog"] == "1007" and _r["exp"].endswith("_0001"):
        _vi[_r["exp"]] = _r
_groups = set()
for _p in _glob.glob(f"{OUT}/*_wfi??.parquet"):
    _m = re.match(r"(.+)_(f\d+)_wfi\d+\.parquet$", _p.split("/")[-1])
    if _m: _groups.add((_m.group(1), _m.group(2)))
for _g in _groups:
    metas.setdefault(_g, dict(exp=_g[0], filt=_g[1],
                              mjd_mid=float(_vi[_g[0]]["mjd_mid"]) if _g[0] in _vi else float("nan"),
                              start=_vi[_g[0]]["start"] if _g[0] in _vi else "",
                              exptime=float(_vi[_g[0]]["exptime"]) if _g[0] in _vi else float("nan")))
rows = []
for (exp, filt), meta in sorted(metas.items()):
    parts = []
    for det in range(1, 19):
        p = f"{OUT}/{exp}_{filt}_wfi{det:02d}.parquet"
        if os.path.exists(p): parts.append(pq.read_table(p))
    if not parts: continue
    tt = pa.concat_tables(parts) if len(parts) > 1 else parts[0]
    dest = f"{OUT}/{exp}_{filt}.parquet"
    pq.write_table(tt, dest + ".part", compression="zstd"); os.replace(dest + ".part", dest)
    meta = dict(meta); meta["nrows"] = int(tt.num_rows); meta["ndet"] = len(parts); rows.append(meta)
ex = pd.DataFrame(rows).sort_values(["filt", "exp"]).reset_index(drop=True)
ex["date"] = (pd.Timestamp("1858-11-17") + pd.to_timedelta(ex["mjd_mid"], unit="D")).dt.strftime("%Y-%m-%d")
ex.to_csv("work/muse_1007brightflux/exposures.csv", index=False)
print(ex.groupby("filt").agg(n=("exp", "count"), ndet=("ndet", "first"), rows=("nrows", "sum")).to_string())
print("done files", len(items), "skipped(resume)", nskip, "elapsed", round(time.time() - t0, 1))
