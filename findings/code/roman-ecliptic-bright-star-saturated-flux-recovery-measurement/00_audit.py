"""00 audit (bookkeeping only): exposure/subfield inventory for programs
1020/1083, Gaia DR4 (fallback DR3) bright-star queries per subfield with a
positive control, Skydex dedup check, and one L4 catalogue schema audit.
No flux statistic is computed here. See RULES.md (frozen 2026-12-13)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, io, json, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd
from common import gaia_tap, remote_size, read_remote_parquet_columns

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticbrightflux")
os.makedirs(W, exist_ok=True)
today = datetime.date.today().isoformat()

# ---- exposures + subfields -------------------------------------------------
v = pd.read_csv(os.path.join(ROOT, "work/transients/followup/CT1_third_roman_visits.csv"))
v = v[v.prog.astype(str).isin(["1020", "1083"])].copy().sort_values(["prog", "start"]).reset_index(drop=True)
# cluster pointings within 0.05 deg per program (repeat visits agree to ~1e-6)
subfields = []  # (prog, sid, ra_c, dec_c)
assign = {}
for prog, d in v.groupby("prog"):
    pts = d[["ra_ref", "dec_ref"]].drop_duplicates().values
    # greedy cluster on first-exposure pointing values
    cents = []
    for ra, dec in pts:
        hit = None
        for i, (cra, cdec) in enumerate(cents):
            sep = np.hypot((ra - cra) * np.cos(np.radians(dec)), dec - cdec)
            if sep < 0.05:
                hit = i; break
        if hit is None:
            cents.append((ra, dec)); hit = len(cents) - 1
        assign[(prog, round(float(ra), 6), round(float(dec), 6))] = hit
    for i, (cra, cdec) in enumerate(cents):
        subfields.append(dict(prog=str(prog), subfield=i, ra_c=float(cra), dec_c=float(cdec)))
sf = pd.DataFrame(subfields)
def sid_of(r):
    cents = sf[sf.prog == str(r.prog)]
    sep = np.hypot((r.ra_ref - cents.ra_c.values) * np.cos(np.radians(r.dec_ref)),
                   r.dec_ref - cents.dec_c.values)
    return int(cents.subfield.values[int(np.argmin(sep))])
v["subfield"] = [sid_of(r) for r in v.itertuples()]
v.to_csv(os.path.join(W, "exposures.csv"), index=False)
sf.to_csv(os.path.join(W, "subfields.csv"), index=False)
print("exposures", len(v), "subfields\n", sf.to_string(), flush=True)

# ---- Skydex dedup (index on disk) ------------------------------------------
dedup = {}
idx_path = os.path.join(ROOT, "work/skydex_index/findings.csv")
if os.path.exists(idx_path):
    txt = open(idx_path, errors="ignore").read().lower()
    for kw in ("saturat", "brightflux", "bright-star", "wing"):
        dedup[kw] = txt.count(kw)
else:
    dedup["note"] = "findings.csv missing"
print("dedup keyword counts in skydex index:", dedup, flush=True)

# ---- Gaia queries -----------------------------------------------------------
# Positive control first: DR4 then DR3, cone at 1083 Orion subfield centre
# (83.8,-5.4), G<13 must return >0 rows (Orion bright stars).
def cone_q(table, ra, dec, rad_deg, gmax=13.0):
    return (f"SELECT source_id, ra, dec, ref_epoch, pmra, pmdec, parallax, bp_rp, "
            f"phot_g_mean_mag, phot_variable_flag FROM {table} "
            f"WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {rad_deg:.6f})) "
            f"AND phot_g_mean_mag < {gmax:.2f}")

log_lines = [f"# Gaia TAP log {today} (muse_eclipticbrightflux)"]
table = None; control_status = ""
for cand in ("gaiadr4.gaia_source", "gaiadr3.gaia_source"):
    q = cone_q(cand, 83.816, -5.387, 0.05)
    log_lines.append(f"# control query table={cand}\n{q}")
    try:
        t = gaia_tap(q, timeout=90)
        n = max(0, len([l for l in t.strip().split("\n")[1:] if l.strip()])) if t.strip() else 0
        log_lines.append(f"# control result: {n} rows; head: {t.strip().split(chr(10))[0] if t.strip() else 'EMPTY'}")
        if n > 0:
            table = cand; control_status = f"OK {n} rows in 0.05deg cone at 83.816,-5.387"
            break
        control_status = f"{cand}: returned 0 rows for control cone"
    except Exception as e:  # noqa
        control_status = f"{cand}: FAILED {e}"
        log_lines.append(f"# control FAILED: {e}")
print("Gaia table:", table, control_status, flush=True)
if table is None:
    raise SystemExit("No Gaia table answered the positive control; stopping (recorded, not a null result).")

frames = []
for r in sf.itertuples():
    q = cone_q(table, r.ra_c, r.dec_c, 0.50)
    log_lines.append(f"# prog={r.prog} subfield={r.subfield} centre=({r.ra_c:.6f},{r.dec_c:.6f}) r=0.50deg G<13\n{q}")
    try:
        t = gaia_tap(q, timeout=180)
        df = pd.read_csv(io.StringIO(t)) if t.strip() else pd.DataFrame()
        n = len(df)
        log_lines.append(f"# -> {n} rows")
        if n:
            df["prog"] = str(r.prog); df["subfield"] = int(r.subfield)
            frames.append(df)
    except Exception as e:  # noqa
        log_lines.append(f"# -> FAILED {e}")
        print("Gaia cone failed", r.prog, r.subfield, e, flush=True)
gaia = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
# a star may appear in two overlapping subfield cones: keep all (prog,subfield,source) rows;
# dedup exact duplicates only
if len(gaia):
    gaia = gaia.drop_duplicates(subset=["prog", "subfield", "source_id"]).reset_index(drop=True)
gaia.to_csv(os.path.join(W, "gaia_bright.csv"), index=False)
open(os.path.join(W, "gaia_query_log.txt"), "w").write("\n".join(log_lines) + "\n")
print("gaia rows (prog,subfield,source):", len(gaia),
      "unique sources:", gaia.source_id.nunique() if len(gaia) else 0, flush=True)

# ---- one L4 catalogue schema audit ------------------------------------------
ex0 = v.iloc[0]
key0 = f"roman/public/{ex0.prog}/L4/{ex0.exp}_wfi01_{ex0.filt}_cat.parquet"
audit = dict(date=today, n_exposures=int(len(v)),
             per_prog={str(p): int(len(d)) for p, d in v.groupby("prog")},
             per_prog_filt={str(p): d.filt.value_counts().to_dict() for p, d in v.groupby("prog")},
             n_subfields=int(len(sf)), subfields=sf.to_dict("records"),
             dedup_keyword_counts=dedup, gaia_table=table, gaia_control=control_status,
             gaia_rows=int(len(gaia)), gaia_unique_sources=int(gaia.source_id.nunique()) if len(gaia) else 0)
try:
    sz = remote_size(key0)
    cols = ["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err",
            "sharpness", "image_flags", "psf_flags", "nn_distance", "is_extended", "aper01_flux"]
    import pyarrow.parquet as pq
    from common import http_range, SparseFile
    f = SparseFile(key0, sz)
    pf = pq.ParquetFile(f)  # footer fetch via SparseFile on demand
    names = pf.schema_arrow.names
    audit["schema_sample_key"] = key0
    audit["schema_columns_present"] = [c for c in cols if c in names]
    audit["schema_columns_missing"] = [c for c in cols if c not in names]
    audit["schema_all_columns"] = names
    audit["schema_nrows"] = pf.metadata.num_rows
except Exception as e:  # noqa
    audit["schema_error"] = str(e)
json.dump(audit, open(os.path.join(W, "audit.json"), "w"), indent=1, default=str)
print(json.dumps({k: audit[k] for k in ("n_exposures", "gaia_table", "gaia_rows",
      "schema_columns_present", "schema_columns_missing", "schema_nrows") if k in audit}, indent=1))
print("DONE 00_audit")
