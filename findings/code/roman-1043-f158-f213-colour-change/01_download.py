import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Compact per-exposure L4 catalogues for F158/F213 (program 1043), 1 worker sequential.
Reuse sibling compact caches read-only when present and meta-complete:
F158 from work/muse_1043deepvar/cache/catcompact, F213 from
work/muse_1043brightflux/cache/catcompact; otherwise download from the public
bucket into our own cache (full reproducibility path). Raw parquet deleted
after compaction. Exposure index -> work/muse_1043colvar213/exposures.csv"""
import sys, re, time, json, glob, warnings
sys.path.insert(0, "code")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd, requests
import pyarrow as pa, pyarrow.parquet as pq
from astropy.time import Time
from s3util import ls, B

W = "work/muse_1043colvar213"
OUT = f"{W}/cache/catcompact"
TMP = f"{W}/cache/rawtmp"
SIB = {"f158": "work/muse_1043deepvar/cache/catcompact",
       "f213": "work/muse_1043brightflux/cache/catcompact"}
for d in (OUT, TMP): os.makedirs(d, exist_ok=True)
UA = {"User-Agent": "colvar213/1.0"}
WANT = ["f158", "f213"]
COLS_REQ = ["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err",
            "aper02_flux", "aper02_flux_err", "sharpness", "is_extended",
            "image_flags", "psf_flags", "label", "nn_distance"]

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])

def gate(tag):
    L = load1()
    if L >= 48:
        print(f"LOAD {L:.1f} >=48 abort at {tag}", flush=True); sys.exit(3)
    while L >= 40:
        print(f"load {L:.1f} >=40 waiting ({tag})", flush=True); time.sleep(15); L = load1()
        if L >= 48: print("LOAD >=48 abort", flush=True); sys.exit(3)
    return L

_, keys = ls("roman/public/1043/L4/")
pat = re.compile(r"roman/public/1043/L4/(r01043\d+_\d{4})_wfi(\d\d)_(f158|f213)_cat\.parquet$")
groups = {}
for k, m, s in keys:
    mm = pat.match(k)
    if mm: groups.setdefault((mm.group(1), mm.group(3)), []).append((k, int(mm.group(2))))
groups = {k: v for k, v in sorted(groups.items())}
print("exposure-filters (F158/F213):", len(groups), flush=True)

metas = []; reused = 0; downloaded = 0
for gi, ((exp, filt), items) in enumerate(groups.items()):
    dest = f"{OUT}/{exp}_{filt}.parquet"; edest = f"{OUT}/{exp}_{filt}.meta.json"
    sib = f"{SIB[filt]}/{exp}_{filt}.parquet"; esib = f"{SIB[filt]}/{exp}_{filt}.meta.json"
    if os.path.exists(dest) and os.path.exists(edest):
        metas.append(json.load(open(edest))); continue
    if os.path.exists(sib) and os.path.exists(esib):
        metas.append(json.load(open(esib))); reused += 1; continue  # read-only sibling reuse, no copy
    if gi % 5 == 0: gate(f"group {gi}")
    tabs = []; mjd_mid = None; t0s = None
    for k, det in sorted(items, key=lambda x: x[1]):
        raw = os.path.join(TMP, os.path.basename(k))
        for attempt in range(4):
            try:
                with requests.get(B + k, headers=UA, timeout=300, stream=True) as r:
                    r.raise_for_status()
                    with open(raw, "wb") as f:
                        for ch in r.iter_content(1 << 20): f.write(ch)
                break
            except Exception:
                if attempt == 3: raise
        t = pq.read_table(raw)
        md = t.schema.metadata or {}
        if mjd_mid is None:
            t0 = Time(md[b"roman.meta.exposure.start_time"].decode()); t1 = Time(md[b"roman.meta.exposure.end_time"].decode())
            mjd_mid = 0.5 * (t0.mjd + t1.mjd); t0s = str(t0.isot)
        cols = [c for c in COLS_REQ if c in t.column_names]
        t = t.select(cols)
        for c in COLS_REQ:
            if c not in t.column_names:
                t = t.append_column(c, pa.array(np.zeros(t.num_rows, np.int64)))
        n = t.num_rows
        t = t.append_column("det", pa.array(np.full(n, det, np.int16)))
        tabs.append(t); os.remove(raw)
    tt = pa.concat_tables(tabs) if len(tabs) > 1 else tabs[0]
    pq.write_table(tt, dest + ".part", compression="zstd"); os.replace(dest + ".part", dest)
    meta = dict(exp=exp, filt=filt, mjd_mid=float(mjd_mid), start=t0s, ndet=len(items), nrows=int(tt.num_rows))
    json.dump(meta, open(edest, "w")); metas.append(meta); downloaded += 1
    if downloaded % 10 == 0: print("downloaded", downloaded, exp, filt, tt.num_rows, flush=True)

ex = pd.DataFrame(metas).sort_values("mjd_mid").reset_index(drop=True)
ex["date"] = (pd.Timestamp("1858-11-17") + pd.to_timedelta(ex["mjd_mid"], unit="D")).dt.strftime("%Y-%m-%d")
ex.to_csv(f"{W}/exposures.csv", index=False)
print("reused sibling:", reused, "downloaded:", downloaded)
print(ex.groupby("filt").agg(n=("exp", "count"), dates=("date", "nunique")).to_string())
print("done", len(ex))
