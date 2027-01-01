import os, sys
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
"""Gaia DR4 box + NSS two-body-orbit (RULES + Amendment A2 mechanics).
Canary: vari_rrlyrae TOP3 -> gaia_source lookup, plus NSS TOP5 worldwide.
Two-step query: (1) gaia_source box ids (no mag cut), (2) NSS rows with
source_id IN chunks via POST, joined locally. Exit 2 if canary fails."""
sys.path.insert(0, "code/muse_1007nss")
from common import tap, Logger, W, pm_propagate
import numpy as np, pandas as pd
os.makedirs(W, exist_ok=True)
L = Logger(f"{W}/gaia_queries.log")
BOX = (293.55, 295.30, 45.80, 46.90)
df, base = tap("SELECT TOP 3 source_id FROM gaiadr4.vari_rrlyrae", L)
csid = int(df.source_id.iloc[0])
df2, _ = tap(f"SELECT source_id, phot_g_mean_mag FROM gaiadr4.gaia_source WHERE source_id = {csid}", L)
canary = len(df) > 0 and len(df2) > 0
L(f"canary vari_rrlyrae rows={len(df)} source {csid} in gaia_source rows={len(df2)} ok={canary}")
nss5, _ = tap("SELECT TOP 5 source_id, solution_id, solution_type FROM gaiadr4.nss_two_body_orbit", L)
L(f"canary nss_two_body_orbit TOP5 rows={len(nss5)} ok={len(nss5)>0}")
if not (canary and len(nss5) > 0):
    L("CANARY FAILED - Gaia/NSS NOT CHECKED"); sys.exit(2)

# (1) gaia box G<18 (Amendment A3); sibling-cache fallback if TAP fails
qw = (f"SELECT source_id, ra, dec, ref_epoch, pmra, pmdec, phot_g_mean_mag, phot_bp_mean_mag, "
      f"phot_rp_mean_mag, bp_rp, ruwe, phot_variable_flag FROM gaiadr4.gaia_source "
      f"WHERE ra BETWEEN {BOX[0]} AND {BOX[1]} AND dec BETWEEN {BOX[2]} AND {BOX[3]} AND phot_g_mean_mag < 18.0")
open(f"{W}/gaia_box_query.adql.txt","w").write(qw+"\n")
try:
    gall, _ = tap(qw, L, timeout=600)
    gall["source_id"] = pd.to_numeric(gall.source_id, errors="coerce").astype("int64")
    L(f"gaia box G<18 (fresh TAP) rows={len(gall)}")
except Exception as e:
    SIBF = "work/muse_1007brightflux/gaia_box.csv"
    L(f"gaia box TAP failed ({e!r:.160}); falling back to sibling cache {SIBF} (read-only, A3)")
    gall = pd.read_csv(SIBF, low_memory=False)
    gall["source_id"] = pd.to_numeric(gall.source_id, errors="coerce").astype("int64")
    for c in ("phot_bp_mean_mag","phot_rp_mean_mag"):
        if c not in gall: gall[c] = np.nan
g18 = gall.copy()
if "ra_p" not in g18.columns:
    g18 = pm_propagate(g18)
g18.to_csv(f"{W}/gaia_box.csv", index=False)
L(f"gaia box G<18 rows={len(g18)} (saved gaia_box.csv)")

# (2) NSS rows for those ids, chunked IN via POST, joined locally
NCOLS = ["solution_id","source_id","solution_type","subtype","significance","gof","flags",
         "period","period_error","t_periastron","eccentricity","eccentricity_error","inclination",
         "semi_major_axis","semi_amplitude_primary","semi_amplitude_primary_error",
         "semi_amplitude_secondary","center_of_mass_velocity","mass_function",
         "rv_n_obs_primary","rv_n_good_obs_primary","rv_n_good_obs_secondary","astrometric_n_good_obs_al"]
nsel = ", ".join(f"{c} AS n_{c}" for c in NCOLS)
ids = gall.source_id.astype("int64").tolist()
parts = []
for i in range(0, len(ids), 2000):
    chunk = ids[i:i+2000]
    q = f"SELECT {nsel} FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ({','.join(str(x) for x in chunk)})"
    open(f"{W}/nss_box_query_chunk{i//2000}.adql.txt","w").write(q+"\n")
    part, _ = tap(q, L, timeout=600)
    L(f"nss chunk {i//2000}: {len(part)} rows")
    if len(part): parts.append(part)
nss_raw = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=[f"n_{c}" for c in NCOLS])
nss_raw["n_source_id"] = pd.to_numeric(nss_raw.n_source_id, errors="coerce").astype("int64")
nss_raw["n_solution_id"] = pd.to_numeric(nss_raw.n_solution_id, errors="coerce").astype("int64")
gcols = gall.rename(columns={"source_id":"g_source_id","ra":"g_ra","dec":"g_dec","ref_epoch":"g_ref_epoch",
                             "pmra":"g_pmra","pmdec":"g_pmdec","phot_g_mean_mag":"g_mag",
                             "phot_bp_mean_mag":"g_bp","phot_rp_mean_mag":"g_rp","bp_rp":"g_bp_rp",
                             "ruwe":"g_ruwe","phot_variable_flag":"g_varflag"})
nss = nss_raw.merge(gcols, left_on="n_source_id", right_on="g_source_id", how="inner")
L(f"nss join rows={len(nss)} systems={nss.n_source_id.nunique()} (local join, A2)")
nss.to_csv(f"{W}/nss_orbits.csv", index=False)

# primary system per source_id (RULES Disposition + A1)
nss["n_is_orbital"] = nss.n_solution_type.astype(str).str.contains("Orbital").astype(int)
prim = (nss.sort_values(["n_source_id","n_is_orbital","n_solution_id"], ascending=[True,False,True])
            .drop_duplicates("n_source_id", keep="first").copy())
counts = nss.groupby("n_source_id").size().rename("n_solutions")
prim = prim.merge(counts, left_on="n_source_id", right_index=True)
prim = prim.rename(columns={"g_ra":"ra","g_dec":"dec","g_pmra":"pmra","g_pmdec":"pmdec","g_ref_epoch":"ref_epoch"})
prim = pm_propagate(prim)
prim.to_csv(f"{W}/nss_systems.csv", index=False)
L(f"primary systems={len(prim)}; solution_type counts:\n{nss.n_solution_type.value_counts(dropna=False).to_string()}")
print("done", len(nss), len(prim), len(g18))
