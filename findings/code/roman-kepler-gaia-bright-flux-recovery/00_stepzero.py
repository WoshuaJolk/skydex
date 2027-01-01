import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Step zero (counts only, NO flux ratios): inventory of cached inputs for RULES freeze audit.
Gaia G<13 count in box, Roman cache counts, L2 key pattern check, footprint epoch."""
import glob, json, numpy as np, pandas as pd

ROOT = "."  # run from project root (see run_all.sh); no absolute paths in staged code
W = "work/muse_kepbrightflux"
os.makedirs(W, exist_ok=True)
summ = {}

# footprint epoch
fp = pd.read_csv(f"{ROOT}/work/pm/kepler1087/footprint_det.csv", usecols=["exp", "det", "mjd"])
summ["footprint_rows"] = int(len(fp))
summ["n_exposures_fp"] = int(fp["exp"].nunique())
summ["mjd_min"] = float(fp["mjd"].min()); summ["mjd_max"] = float(fp["mjd"].max())
summ["mjd_median"] = float(fp["mjd"].median())
summ["roman_epoch_year"] = float(2000 + (summ["mjd_median"] - 51544.5) / 365.25)
dates = pd.to_datetime(fp.drop_duplicates("exp")["mjd"], unit="D", origin="1858-11-17")  # MJD epoch (A1 fix)
summ["exp_dates"] = {str(k.date()): int(v) for k, v in dates.value_counts().sort_index().items()}
del fp

# roman L4 cache
files = sorted(glob.glob(f"{ROOT}/work/pm/kepler1087/roman/*_f146.parquet"))
summ["roman_l4_files"] = len(files)
summ["roman_l4_example"] = files[0].split("/")[-1] if files else None
import pyarrow.parquet as pq
if files:
    sch = pq.read_schema(files[0])
    summ["roman_l4_columns"] = sch.names
df = pd.read_parquet(files[0]) if files else pd.DataFrame()
summ["roman_l4_example_rows"] = int(len(df))

# obj schema only (no full describe)
try:
    sch = pq.read_schema(f"{ROOT}/work/pm/kepler1087/obj.parquet")
    summ["obj_columns"] = sch.names
    summ["obj_num_rows"] = int(sch.metadata[b"pandas"] and pq.ParquetFile(f"{ROOT}/work/pm/kepler1087/obj.parquet").metadata.num_rows)
except Exception as e:
    summ["obj_error"] = f"{type(e).__name__}: {e}"

# sample schema/count
samp = pd.read_parquet(f"{ROOT}/work/muse_kepgaia4new/sample_1087.parquet")
summ["sample1087_rows"] = int(len(samp)); summ["sample1087_columns"] = list(samp.columns)
summ["sample_mag_min"] = float(samp["mag_f146"].min()); summ["sample_mag_max"] = float(samp["mag_f146"].max())
del samp

# Gaia cache, chunked counts only (no ratios)
gaia_path = f"{ROOT}/work/muse_kepgaia4new/gaia/gaia4_1087.csv"
n_tot = n_g13 = n_g13_finite_bp_rp = 0
gmin = 99.0
for ch in pd.read_csv(gaia_path, usecols=["source_id", "phot_g_mean_mag", "phot_bp_mean_mag", "phot_rp_mean_mag"], chunksize=200000):
    n_tot += len(ch)
    g = ch["phot_g_mean_mag"].to_numpy(dtype=float)
    gmin = min(gmin, float(np.nanmin(g)))
    m = g < 13.0
    n_g13 += int(m.sum())
    sub = ch.loc[m]
    n_g13_finite_bp_rp += int((np.isfinite(sub["phot_bp_mean_mag"]) & np.isfinite(sub["phot_rp_mean_mag"])).sum())
summ["gaia_rows_total"] = n_tot
summ["gaia_Glt13"] = n_g13
summ["gaia_Glt13_finite_bprp"] = n_g13_finite_bp_rp
summ["gaia_Gmin"] = gmin

# L2 key pattern check (keys.tsv grep in python, first match)
key_exp = None
with open(f"{ROOT}/data/index/keys.tsv") as fh:
    for line in fh:
        if "1087/L2/" in line and "_f146_cal.asdf" in line:
            key_exp = line.split("\t")[0].strip(); break
summ["l2_key_example"] = key_exp

# sibling folder states at step zero
sib = {}
for d in ["muse_gaiadr4brightflux", "muse_gaiadr4lmcbright"]:
    for kind, base in [("code", "code"), ("work", "work"), ("skydex", "skydex")]:
        p = f"{ROOT}/{base}/{d}"
        sib[f"{base}/{d}"] = sorted(os.listdir(p)) if os.path.isdir(p) else "ABSENT"
summ["sibling_folders"] = sib

with open(f"{W}/stepzero_summary.json", "w") as fh:
    json.dump(summ, fh, indent=1, default=str)
print(json.dumps(summ, indent=1, default=str))
