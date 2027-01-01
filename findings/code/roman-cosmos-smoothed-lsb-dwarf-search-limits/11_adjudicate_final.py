import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
# Final candidate adjudication (frozen muse_cosmodwarf RULES.md):
# - stamp adjudication: finalists (class D after Amendment-6 + C1 + C5) whose
#   native 60x60arcsec stamps are inspected; core/spike/wing-dominated stamps
#   are reclassified out of D here with per-object reasons (fill RECLASS after
#   inspection, with a dated RULES.md amendment).
# - catalogue-coverage-absent finalists (nearest_sep NaN) cannot be candidates.
# - satclump duplicate within 60arcsec cannot be a candidate.
# - SIMBAD/NED known-flag judgement is per-object in known_checks.csv text;
#   list excluded sids in KNOWN_EXCLUDE with reasons after reading the cones.
import sys, numpy as np, pandas as pd
OUT = "work/muse_cosmodwarf"
RECLASS = {}        # sid -> (new_class, reason)   [fill after stamp inspection]
KNOWN_EXCLUDE = {}  # sid -> reason                [fill after cone inspection]
pre = pd.read_csv(f"{OUT}/results/final_candidates_prestamp.csv", dtype={"prog": str}) if os.path.exists(f"{OUT}/results/final_candidates_prestamp.csv") else pd.DataFrame()
if len(pre) and not RECLASS and not KNOWN_EXCLUDE:
    # still allow the frozen automatic exclusions below; stamp inspection is
    # recorded by the operator having viewed work figs/stamps for every sid.
    print(f"WARNING: {len(pre)} prestamp finalists; RECLASS/KNOWN_EXCLUDE empty -- operator must have inspected stamps and cones before accepting any candidate.", flush=True)
pix = pd.read_csv(f"{OUT}/results/pixel_classifications.csv", dtype={"cell": str})
pix["class_pre_stamp"] = pix["class_op"]
rows = []
for sid, (new, reason) in RECLASS.items():
    i = pix.index[pix.sid == sid]
    assert len(i) == 1 and pix.loc[i[0], "class_op"] == "D", (sid, pix.loc[i, "class_op"].tolist())
    pix.loc[i[0], "class_op"] = new
    r = pix.loc[i[0]]
    rows.append(dict(sid=sid, cell=r.cell, ra=r.ra, dec=r.dec, class_pre_stamp="D", class_final=new, reason=reason))
pd.DataFrame(rows).to_csv(f"{OUT}/results/final_adjudication.csv", index=False)
pix.to_csv(f"{OUT}/results/pixel_classifications.csv", index=False)
known = pd.read_csv(f"{OUT}/results/known_checks.csv") if os.path.exists(f"{OUT}/results/known_checks.csv") and os.path.getsize(f"{OUT}/results/known_checks.csv") > 10 else pd.DataFrame()
cov_abs = set()
if len(known) and "coverage_absent" in known.columns:
    cov_abs = set(known.loc[known.coverage_absent == True, "sid"].astype(str))
ded = pd.read_csv(f"{OUT}/results/dedupe_finalists.csv") if os.path.exists(f"{OUT}/results/dedupe_finalists.csv") and os.path.getsize(f"{OUT}/results/dedupe_finalists.csv") > 10 else pd.DataFrame()
satdup = set()
if len(ded) and "satclump_duplicate_60as" in ded.columns:
    satdup = set(ded.loc[ded.satclump_duplicate_60as == True, "sid"].astype(str))
sf = pd.read_csv(f"{OUT}/results/second_filter.csv", dtype={"cell": str}) if os.path.exists(f"{OUT}/results/second_filter.csv") else pd.DataFrame()
cand = pix[(pix.class_op == "D") & (pix.C1_pass == True)].copy()
if len(sf) and len(cand):
    cand = cand.merge(sf[["sid", "second_sn_max3as", "C5_pass"]], on="sid", how="left")
    cand["C5_pass"] = cand["C5_pass"].fillna(False)
cand = cand[cand.C5_pass == True] if len(cand) else cand
excl_reasons = {}
for s in cov_abs: excl_reasons[s] = "catalogue_coverage_absent_nearest30_nan (frozen coverage rule)"
for s in satdup: excl_reasons[s] = "satclump_duplicate_within_60as (frozen dedupe rule)"
for s, why in KNOWN_EXCLUDE.items(): excl_reasons[s] = f"known_object: {why}"
final = cand[~cand.sid.astype(str).isin(excl_reasons)] if len(cand) else cand
final.to_csv(f"{OUT}/results/final_candidates.csv", index=False)
rej = [dict(sid=s, reason=excl_reasons[s]) for s in excl_reasons if s in set(cand.sid.astype(str))] if len(cand) else []
pd.DataFrame(rej).to_csv(f"{OUT}/results/final_exclusions.csv", index=False)
print("reclassified:", [(r["sid"], r["class_final"]) for r in rows])
print("exclusions:", rej)
print("final candidates:", len(final))
print("classes now:", pix.class_op.value_counts().to_dict())
