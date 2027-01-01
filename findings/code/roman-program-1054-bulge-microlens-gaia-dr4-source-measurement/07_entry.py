import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import json, glob
import numpy as np, pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
W=os.path.join(ROOT,"work/muse_bulgemicrolensdr4"); CACHE=os.path.join(W,"gaia_cones")
SKY=os.path.join(ROOT,"skydex/muse_bulgemicrolensdr4")
ID="roman-program-1054-bulge-microlens-gaia-dr4-source-measurement"
OUT=os.path.join(SKY,ID); os.makedirs(os.path.join(OUT,"assets"),exist_ok=True); os.makedirs(os.path.join(OUT,"code"),exist_ok=True)
v=pd.read_csv(os.path.join(W,"verdicts_all.csv"),dtype={"source_id":str})
summ=json.load(open(os.path.join(W,"verdict_summary.json")))
ms=json.load(open(os.path.join(W,"match_summary.json"))) if os.path.exists(os.path.join(W,"match_summary.json")) else {}
A=v[v.tier=="A"]; B=v[v.tier=="B"]
def vc(sub): return {str(k):int(x) for k,x in sub.verdict.value_counts().items()}
anomA=A[A.verdict=="ANOMALY_CANDIDATE"]
def fmtrow(r):
    def f(c,d=3):
        x=r.get(c)
        return ("%.*f"%(d,float(x))) if pd.notna(x) else "nan"
    return ("group %s %s %s verdict=%s sid=%s sep_prop=%sas G=%s ref_F213=%s parallax=%s(+/- %s) pm=(%s,%s) ruwe=%s ipd=%s nss=%s bin=[%s] out=[%s] lens_inc=%s crowded=%s pred_max=%s obsE3E5=%s predE3E5=%s sig=%s nn_d=%s"%(
        int(r.group),r.rep_name,r.names,r.verdict,r.source_id if pd.notna(r.source_id) else "",f("sep_prop_as"),f("G",2),f("ref_F213",2),f("parallax"),f("parallax_error"),f("pmra",2),f("pmdec",2),f("ruwe",2),f("ipd_frac_multi_peak",1),r.nss_orbit,r.binary_reasons,r.outlier_reasons,r.lens_inconsistent,r.crowded,f("pred_dm_max"),f("obs_F213_E3E5"),f("pred_F213_E3E5"),f("sig213"),f("nn_d")))
# tables.txt
lines=[]
lines.append("### verdicts_TierA_headline_table")
for _,r in A.iterrows(): lines.append(fmtrow(r))
lines.append("\n### verdicts_TierB_master_table")
for _,r in B.iterrows(): lines.append(fmtrow(r))
lines.append("\n### anomaly_rows_all_tiers")
for _,r in v[v.verdict.str.startswith("ANOMALY")].iterrows(): lines.append("tier="+str(r.tier)+" "+fmtrow(r))
lines.append("\n### shifted_control_TierA")
shp=os.path.join(W,"shifted_control.csv")
if os.path.exists(shp): lines.append(open(shp).read())
lines.append("\n### planted_test"); lines.append(json.dumps(summ.get("planted",{}),indent=1))
lines.append("\n### summaries"); lines.append(json.dumps(summ,indent=1,default=str)); lines.append(json.dumps(ms,indent=1,default=str))
lines.append("\n### cone_cache_manifest (name,nrows)")
total=0
for p in sorted(glob.glob(os.path.join(CACHE,"g*.csv"))):
    try: n=sum(1 for _ in open(p))-1
    except Exception: n=-1
    total+=n; lines.append("%s,%d"%(os.path.basename(p),n))
lines.append("TOTAL_CONE_ROWS=%d"%total)
lines.append("\n### ADQL_queries_concatenated")
for p in sorted(glob.glob(os.path.join(CACHE,"*.adql.txt"))):
    lines.append("### "+os.path.basename(p)); lines.append(open(p).read().strip())
open(os.path.join(OUT,"code","tables.txt"),"w").write("\n".join(lines)+"\n")
# figs copy
import shutil
for fn in ["fig_obs_vs_pred.png","fig_verdicts_GF213.png"]:
    src=os.path.join(W,"figs",fn)
    if os.path.exists(src): shutil.copy(src,os.path.join(OUT,"assets",fn))
med=summ["ensemble_GminusF213_median"]
claim=("Frozen per-event characterization of known 2026 bulge microlensing events in Roman program 1054 against Gaia DR4. Sample (deduped by the on-disk bulge2 group column): 335 groups from 424 bulge2 rows (the 178 bulge known_alerts are a subset), of which Tier A (predicted Roman same-filter change >=0.10 mag) = %d groups and Tier B = %d. The 2019 Gaia alert event OGLE-2019-BLG-0140 (Gaia19axw) is NOT in the sample and is not re-claimed; its source was used only as a TAP must-return canary (by-id and cone both pass). Roman baseline photometry is the on-disk bulge2 known_recovery/known_pixel products (read-only reuse). Gaia DR4: per-group 5 arcsec cones on gaiadr4.gaia_source (368 cones incl. 33 Tier-A +60 arcsec Dec shifted controls), TAP_SCHEMA inventory before cones, candidates propagated ref_epoch->2026.75, PRIMARY = nearest propagated <=1.0 arcsec; NSS two-body/multiple-orbit presence queried by source_id for primaries. Tier A verdicts: %s. Tier B verdicts: %s. Ensemble median G-ref_F213 = %s mag (n=%s). Shifted Tier-A controls give %s PRIMARY matches (chance rate, see tables). Planted synthetic pipeline test: %s. ANOMALY_CANDIDATE (Tier A, uncrowded) rows are listed in Evidence; ANOMALY_CANDIDATE_CROWDED rows are segregated and never headline. No new object, lens mass, lens distance, or binary-orbit claim is made: every event is a known OGLE/KMT 2026 event."%(
 len(A),len(B),vc(A),vc(B),("%.3f"%med if med==med else "nan"),summ["ensemble_n"],ms.get("shifted_tierA_primary","?"),("PASS" if summ.get("planted",{}).get("pass_") else "FAIL")))
lensA=A[A.lens_inconsistent==True]
lens_lines=[]
for _,r in lensA.iterrows(): lens_lines.append("- "+fmtrow(r))
if not lens_lines: lens_lines=["- none"]
anom_lines=[]
for _,r in anomA.iterrows(): anom_lines.append("- "+fmtrow(r))
if not anom_lines: anom_lines=["- none"]
crowd_lines=[]
for _,r in A[A.verdict=="ANOMALY_CANDIDATE_CROWDED"].iterrows(): crowd_lines.append("- "+fmtrow(r))
if not crowd_lines: crowd_lines=["- none"]
entry=f"""---
id: {ID}
name: "Roman 1054 known bulge microlensing events x Gaia DR4: per-event source characterization and gated anomalies"
short_description: "335 known 2026 bulge microlens groups x Gaia DR4 sources: Tier-A verdicts, shifted controls, planted test"
claim: "{claim}"
claim_type: measurement
status: candidate
kind: bulge-microlens-gaia-dr4-source-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_obs_vs_pred.png
  figure_caption: "Tier A: Roman F213 E3->E5 observed dm versus the bulge2 single-star lens prediction for the same pair. Red X = frozen ROMAN_LENS_INCONSISTENT gate fired. Group numbers annotate points; groups without both obs and pred are in the verdict table."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1054 (bulge/bulge2 on-disk known-event products)
- Gaia DR4 gaiadr4.gaia_source, gaiadr4.nss_two_body_orbit, gaiadr4.nss_multiple_orbits via ESA TAP
summary_rows:
- label: "Sample (frozen)"
  value: "335 groups (Tier A pred>=0.10 mag: {len(A)}; Tier B: {len(B)})"
  dim: "bulge2 known_events 424 rows deduped by group; bulge known_alerts 178 all subset; Gaia19axw/OGLE-2019-BLG-0140 excluded (canary only)"
- label: "Tier A verdicts"
  value: "{str(vc(A))}"
  dim: "Hierarchy in RULES: NO-ROMAN-SOURCE > AMBIGUOUS-DR4 > NO-DR4 > ANOMALY_CANDIDATE_CROWDED > ANOMALY_CANDIDATE > CONSISTENT_SINGLE"
- label: "Tier B verdicts"
  value: "{str(vc(B))}"
  dim: "Baseline-only tier: same DR4/Roman flags, no lens-consistency headline (predicted change <0.10 mag)"
- label: "DR4 primaries"
  value: "{ms.get("n_primary","?")} of 335 groups; Tier A {ms.get("tierA_primary","?")}/{len(A)}"
  dim: "5 arcsec cones, propagated to 2026.75, PRIMARY <=1.0 arcsec; median sep {ms.get("median_sep_prop_primary","?")} arcsec"
- label: "Controls + planted test"
  value: "shifted(+60as Dec) Tier-A primaries={ms.get("shifted_tierA_primary","?")}/33; planted {("PASS" if summ.get("planted",{}).get("pass_") else "FAIL")}"
  dim: "Synthetic propagated source recovered and RUWE decoy flagged by the identical matcher/flag code (planted_test.json in tables.txt)"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1054; data processed and served by the Roman Science Operations Center at STScI (MAST). Gaia DR4 products served by ESA Gaia TAP (gea.esac.esa.int), queried read-only. Roman bulge2 known-event products are earlier bulge products in this repository, used read-only."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1054; Gaia DR4 (ESA TAP)
  release: Roman first public commissioning release; Gaia DR4 release 2026-12-02
viewer_data:
  export_pill: "Measurement: per-event DR4 characterization of known Roman bulge microlens sources; no lens-mass claim"
reproduce:
  command: "sh run_all.sh (attached code bundle) runs in order: 00_inventory.py, 01_sample.py, 02_cones.py, 03_match.py, 04_nss.py, 05_verdicts.py, 06_figs.py, 07_entry.py. Staged files: {ID}.md (this entry), assets fig_obs_vs_pred.png and fig_verdicts_GF213.png, code tables.txt, taplib.py, matchlib.py, 00_inventory.py 01_sample.py 02_cones.py 03_match.py 04_nss.py 05_verdicts.py 06_figs.py 07_entry.py, run_all.sh, and RULES.md (frozen 2026-12-13T21:44Z with Amendments A1 schema and A2 parallel-cones). Query caches: every TAP ADQL sent is concatenated in tables.txt (ADQL section) with a per-cone row-count manifest; the cone/NSS CSV caches themselves are regenerated deterministically by 00/02/04 into the work folder from those ADQL texts (same cones, same by-id batches). Read-only inputs not staged: work/bulge2/known_events.csv, work/bulge2/known_recovery.csv, work/bulge2/known_pixel.csv, work/bulge/known_alerts.csv."
  data_inputs: "On-disk bulge/bulge2 known-event products named in the command; Gaia DR4 TAP tables named in the claim, queried read-only 2026-12-13."
---

## Evidence

Novelty gate (on disk, in RULES.md): muse_bulgesn searched 1054 for single-cluster brightenings (0 passers); muse_bulgecross censused known-variable recovery (OGLE/VSX/VIVACE variables, not microlens events); muse_gaiadr4alert dispositioned DR4 science alerts including Gaia19axw = OGLE-2019-BLG-0140 as DISPOSITIONED-KNOWN - that 2019 alert event is excluded here and never re-claimed (used only as a must-return TAP canary, both by-id and cone PASS). The PFAC microlens search (PR850) is program 1084, a different field. This entry is the remaining join: known 2026 bulge microlens event x Roman baseline (bulge2 products) x DR4 source astrometry/photometry/binarity, with a frozen per-event verdict. Rules were frozen 2026-12-13T21:44Z before any DR4 matching; Amendment A1 (21:46Z) dropped gaia_source columns absent in DR4 (astrometric_excess_noise_sig, duplicated_source, non_single_star) and corrected the NSS table names, before cones. Amendment A2 made the identical cone queries 4-way parallel (TAP politeness cap).

## Measured

- **Tier A ANOMALY_CANDIDATE rows (uncrowded, headline-gated):**
{chr(10).join(anom_lines)}
- **Tier A ANOMALY_CANDIDATE_CROWDED rows (segregated, nn_d<0.5 arcsec, never headline):**
{chr(10).join(crowd_lines)}
- **ROMAN_LENS_INCONSISTENT Tier A rows (flag retained; verdict precedence NO-DR4/AMBIGUOUS may supersede the ANOMALY label):**
{chr(10).join(lens_lines)}
- **Flags.** DR4_BINARY = RUWE>1.4 or ipd_frac_multi_peak>=20 or NSS orbit row for the primary source_id. DR4_OUTLIER = parallax>0.5 mas at >5 sigma, or total PM>30 mas/yr, or |G-ref_F213-median|>1.0 mag (median computed over primaries, threshold frozen). ROMAN_LENS_INCONSISTENT (Tier A only) = F213 E3->E5 |obs-pred|>0.15 mag and >5*sig213 with pred>=0.10 mag. Full per-event rows (Tier A headline table + Tier B master) are in tables.txt; figures show obs-vs-pred and verdict/G-F213 planes.
- **Not checked / limits.** No pixel re-extraction (Roman baseline is the on-disk bulge2 catalogue/pixel products; pixel cross-check column in tables where present). No dense light-curve refit and no lens-mass/distance claim. NSS supp tables, vari tables, RV and XP tables were not queried (binarity flag = gaia_source RUWE/ipd + the two main NSS orbit tables by source_id only). SIMBAD/NED/TNS were not queried: every event is already a known OGLE/KMT event, so no new-object disposition arises. Latent/persistence test is not applicable to this multi-epoch catalogue-level baseline (no single-date claim is made). Live validator not run by this agent (offline only in staging proof).
"""
open(os.path.join(OUT,ID+".md"),"w").write(entry)
print("entry written",ID,"tables bytes",os.path.getsize(os.path.join(OUT,"code","tables.txt")))
