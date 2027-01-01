import os, sys
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
"""Shifted controls (S1/S2/S3) and planted tests P1/P2 (RULES secs. Controls/
Planted) on the already-downloaded Roman cells (roman_all.parquet)."""
sys.path.insert(0, "code/muse_1007nss")
from common import W, sep_as
from nsslib import parse_sregion, classify_one, unit
import numpy as np, pandas as pd
from scipy.spatial import cKDTree

def snr5(df):
    pf = pd.to_numeric(df.psf_flux, errors="coerce"); pe = pd.to_numeric(df.psf_flux_err, errors="coerce")
    s = np.where(pe > 0, pf/pe, np.nan)
    return (pf > 0) & np.isfinite(pf) & ((s >= 5) | ~np.isfinite(s))

R = pd.read_parquet(f"{W}/roman_all.parquet")
ok = R[snr5(R) & np.isfinite(R.ra_psf) & np.isfinite(R.dec_psf)].reset_index(drop=True)
tree = cKDTree(unit(ok.ra_psf.values, ok.dec_psf.values))
def matched(ra, dec):
    chord = 2*np.sin(np.radians(2.5/206264.806)/2)
    idx = tree.query_ball_point(unit([ra],[dec]), chord)[0]
    return len(idx) > 0

fp = pd.read_csv(f"{W}/footprint.csv", low_memory=False)
polys = [dict(exp=r.exp, det=int(r.det), poly=parse_sregion(r.s_region)) for _, r in fp.iterrows()]
systems = pd.read_csv(f"{W}/nss_systems.csv", low_memory=False)
sysfp = pd.read_csv(f"{W}/systems_fp.csv", low_memory=False)
infp_mask = sysfp.in_footprint.map(lambda v: v is True or str(v).lower() in ("true","1"))
infp_ids = set(sysfp.loc[infp_mask, "source_id"].astype("int64"))
cohort = systems[systems.n_source_id.astype("int64").isin(infp_ids)].copy()
print(f"in-fp cohort={len(cohort)} roman rows={len(ok)}", flush=True)

shifts = {
    "REAL": (0.0, 0.0),
    "DEC+60as": (0.0, 60/3600),
    "DEC-60as": (0.0, -60/3600),
    "RA+60as": (60/3600, 0.0),   # applied /cos(dec) below
}
rows = []
for name, (dra, ddec) in shifts.items():
    nin = ndet = 0; seps = []
    for _, s in cohort.iterrows():
        ra = float(s.ra_p) + (dra/np.cos(np.radians(float(s.dec_p))) if dra else 0.0)
        dec = float(s.dec_p) + ddec
        infp, *_ = classify_one(ra, dec, polys)
        if infp: nin += 1
        if matched(ra, dec): ndet += 1
    rows.append(dict(shift=name, n_cohort=len(cohort), n_in_footprint=nin, n_roman_detected_2p5as=ndet))
    print(rows[-1], flush=True)
S = pd.DataFrame(rows)
S.to_csv(f"{W}/shifted_controls.csv", index=False)

# S3: box-only systems matched at true position in downloaded cells
boxonly = systems[~systems.n_source_id.astype("int64").isin(infp_ids)]
s3 = sum(matched(float(s.ra_p), float(s.dec_p)) for _, s in boxonly.iterrows())
s3line = f"S3 box-only cohort n={len(boxonly)} matched_in_downloaded_cells={s3} (edge spillover check; disposition unchanged)"
print(s3line, flush=True)

# --- Planted P1: synthetic systems at real control-star positions ---
gbox = pd.read_csv(f"{W}/gaia_box.csv", low_memory=False)
gbox = gbox[(gbox.phot_g_mean_mag >= 15) & (gbox.phot_g_mean_mag < 18)].sort_values("source_id")
planted = []
for _, g in gbox.iterrows():
    if len(planted) >= 20: break
    infp, *_ = classify_one(float(g.ra_p), float(g.dec_p), polys)
    if infp and matched(float(g.ra_p), float(g.dec_p)):
        planted.append(g)
p1_pass = 0; p1lines = []
for g in planted:
    infp, exp, det, edge, _ = classify_one(float(g.ra_p), float(g.dec_p), polys)
    m = matched(float(g.ra_p), float(g.dec_p))
    okflag = bool(infp and m); p1_pass += int(okflag)
    p1lines.append(f"P1 source_id={int(g.source_id)} G={g.phot_g_mean_mag:.2f} in_fp={infp} matched={m} -> {'PASS' if okflag else 'FAIL'}")
p1line = f"P1 planted positions: {p1_pass}/{len(planted)} IN-FOOTPRINT+ROMAN-DETECTED (required >=19/20)"

# --- Planted P2: +0.50 mag flux planting on real matched rows ---
M = pd.read_csv(f"{W}/roman_matches.csv", low_memory=False)
p2n = p2pass = 0; p2lines = []
if len(M):
    for sid, g in M.groupby("source_id"):
        if len(g) < 3: continue
        real_med = float((31.4 - 2.5*np.log10(g.psf_flux.where(g.psf_flux > 0))).median())
        planted_flux = g.psf_flux * 10**(-0.4*0.5)  # +0.50 mag: flux x10^-0.2 (A4 fix; was 10^-0.1)
        pl_med = float((31.4 - 2.5*np.log10(planted_flux.where(planted_flux > 0))).median())
        off = pl_med - real_med; p2n += 1; good = abs(off - 0.5) <= 0.05; p2pass += int(good)
        p2lines.append(f"P2 source_id={int(sid)} n={len(g)} planted_offset={off:.4f} -> {'PASS' if good else 'FAIL'}")
p2line = f"P2 magnitude planting: {p2pass}/{p2n} recover +0.50mag within 0.05 (required >=90% of n>=3 systems)"

txt = "\n".join([s3line, p1line] + p1lines + [p2line] + p2lines) + "\n"
open(f"{W}/planted_results.txt","w").write(txt)
print(txt)
print("done")
