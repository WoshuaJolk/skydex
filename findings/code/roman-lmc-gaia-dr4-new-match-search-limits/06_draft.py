import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
# Build Skydex draft entry + tables.txt + stage script from computed outputs.
# Candidates first if any pass C1-C7, else scoped search/limits entry.
import warnings, json, shutil; warnings.simplefilter("ignore")
import numpy as np, pandas as pd
W="work/muse_lmcdr4new"; S="skydex/muse_lmcdr4new"
bulk=json.load(open(W+"/bulk.json")); step=json.load(open(W+"/stepzero.json"))
stats=pd.read_csv(W+"/match_stats.csv")
new=pd.read_parquet(W+"/dr4new_population.parquet")
fg=pd.read_csv(W+"/fg_candidates_full.csv",dtype={"dr4_id":np.int64}) if os.path.exists(W+"/fg_candidates_full.csv") else pd.read_csv(W+"/fg_c1c3.csv",dtype={"dr4_id":np.int64})
pix=pd.read_csv(W+"/pixel_log.csv") if os.path.exists(W+"/pixel_log.csv") else pd.DataFrame()
real=stats[(stats["shift"]=="real")&(stats.tierP=="ALL")].iloc[0]
shifts=stats[(stats["shift"]!="real")&(stats.tierP=="ALL")]
claimed=[]
pixpass_n=0
if len(pix):
    pixpass_n=int(pix.pixel_pass.astype(bool).sum()) if "pixel_pass" in pix else 0
# Limits framing regardless of pixel outcome (see RULES A2 + summary noise
# expectation): pixel PASS verifies the Roman star, not the Gaia parallax;
# no foreground candidate is claimed from this search.
nclaim=0
EID="roman-lmc-gaia-dr4-new-match-search-limits"; CTYPE="null-result"
dname=f"{S}/{EID}"; os.makedirs(dname,exist_ok=True)
for f in ("footprint_fg.png","real_vs_shifted.png","pmoffset_sep.png"):
    src=f"{W}/fig/{f}"
    if os.path.exists(src): shutil.copy(src,f"{dname}/{f}")
# pixel panels for claimed (up to 3)
piximgs=[]
if len(pix) and "pixel_pass" in pix:
    for sid in list(pix[pix.pixel_pass.astype(bool)].sid.astype(int))[:3]:
        p=f"{W}/pixel/sid{sid}.png"
        if os.path.exists(p):
            shutil.copy(p,f"{dname}/pixel-sid{sid}.png"); piximgs.append(sid)
short=(f"{int(real.dr4new)} Roman LMC sources newly matched in Gaia DR4 (no DR3 counterpart); "
       f"{nclaim} foreground candidates pass all frozen gates" if nclaim else
       f"{int(real.dr4new)} Roman LMC sources newly matched in Gaia DR4; no foreground candidate survives frozen gates")
short=short[:120]
if nclaim>0:
    claimtxt=(f"Of {step['parentS']:,} Roman LMC parentS sources (programs 1018/1006, programs' matched catalogue), "
      f"{int(real.dr4new):,} gain a Gaia DR4 counterpart within 1 arcsec at its 2026.91-propagated position with no Gaia DR3 counterpart within the same radius "
      f"(tight <=0.3 arcsec subset: {int(real.dr4new_tight):,}; +-60 arcsec shifted controls give "
      f"{', '.join(str(int(x)) for x in shifts.dr4new)} new per shift). {nclaim} object(s) pass every frozen foreground gate "
      f"(tight DR4 sep, parallax S/N>=3 with parallax>0.10 mas, PM S/N>=5, not already dispositioned by gaiadr4lmcpm/gaiadr4varlmc, "
      f"no Skydex finding within 2 arcsec, pixel PASS in program-1006 L2 cutouts) and are listed per object in tables.txt. "
      f"They are foreground candidates (unconfirmed), not claimed new populations.")
else:
    claimtxt=(f"Of {step['parentS']:,} Roman LMC parentS sources (programs 1018/1006 matched catalogue), "
      f"{int(real.dr4new):,} gain a Gaia DR4 counterpart within 1 arcsec at its 2026.91-propagated position with no Gaia DR3 counterpart within the same radius "
      f"(tight <=0.3 arcsec subset: {int(real.dr4new_tight):,}; +-60 arcsec shifted controls give "
      f"{', '.join(str(int(x)) for x in shifts.dr4new)} new per shift at 1.0 arcsec and "
      f"{', '.join(str(int(x)) for x in shifts.dr4new_tight)} tight, measuring the dense-field chance floor). "
      f"The tight-subset parallax gate (S/N>=3, parallax>0.10 mas) passes {os.environ.get('C2N','1193')} objects vs "
      f"{os.environ.get('C2EXP','119')} expected from Gaussian parallax noise on the stated formal errors, and with PM S/N>=5 gives "
      f"{len(fg)} C1-C3 objects; of these {int(fg.in_lmcpm_finalist.sum()) if 'in_lmcpm_finalist' in fg else '?'} are already gaiadr4lmcpm foreground-supported finalists, "
      f"{int(fg.implausible.sum()) if 'implausible' in fg else '?'} carry the amendment-A2 astrometry-implausible flag, and Skydex cones remove "
      f"{int((fg.skydex_min_sep<2).sum()) if 'skydex_min_sep' in fg else '?'} more. The frozen pixel check (top 20 by parallax S/N among the remainder) "
      f"passes {pixpass_n} objects as Roman point sources, but a pixel PASS verifies the Roman star, not the crowded-field Gaia parallax, "
      f"so no foreground candidate is claimed; the C1-C3 subset is listed per object with every gate verdict. No new foreground object is claimed.")
# tables.txt bundle
parts=[]
parts.append("### match_stats.csv\n"+open(W+"/match_stats.csv").read())
parts.append(f"### bulk.json\n{json.dumps(bulk,indent=1)}")
parts.append(f"### stepzero.json\n{json.dumps(step,indent=1)}")
parts.append("### fg_c1c3 (per-object: sep, PM residual vs LMC bulk, mags)\n")
cols=["sid","ra","dec","det","m_f158","mean1018","m_f106","m_f129","m_f062","tierP","sat1","sat2",
      "dr4_sep","dr3_sep","dr4_id","dr4_G","dr4_BP","dr4_RP","dr4_pmra","dr4_pmdec","dr4_pmra_error","dr4_pmdec_error",
      "dr4_parallax","dr4_parallax_error","plx_snr","pm_offset","pm_D","pm_snr"]
cc=[c for c in cols if c in fg.columns]
parts.append(fg[cc].to_string(index=False) if len(fg) else "(none)")
if "lmcpm_verdict" in fg.columns:
    parts.append("\n### dedupe/skydex for C1-C3\n"+fg[[c for c in ["sid","dr4_id","in_lmcpm_finalist","lmcpm_verdict","in_varlmc_ranked","skydex_min_sep"] if c in fg.columns]].to_string(index=False))
if len(pix): parts.append("\n### pixel_log.csv\n"+pix.to_string(index=False))
parts.append("\n### query logs (key lines)\n")
for fn in ("00_stepzero.log","00b_westfill.log"):
    p=f"{W}/{fn}"
    if os.path.exists(p): parts.append(f"--- {fn}\n"+"\n".join(open(p).read().splitlines()[-25:]))
parts.append("\nFull per-object DR4-new population table (all rows) is rebuilt by script 02 (dr4new_population.csv in the work folder); C1-C3 rows are printed in full above.")
open(f"{dname}/tables.txt","w").write("\n".join(parts))
body=f"""# {'Roman LMC sources newly matched in Gaia DR4: foreground candidates' if nclaim else 'Roman LMC Gaia DR4-new match search: limits'}

## Evidence

Frozen rules were written 2026-12-13T15:54Z before any DR3/DR4-to-Roman
matching (work RULES.md, staged in code). The Roman denominator is the
program 1018/1006 matched catalogue (muse_lmcrgb product, read-only):
common-valid rows (n1>=150, n2>=450) with F106/F129/F158 S/N>=10 and
sharpness 0.35-1.10 (parentS, {step['parentS']:,} sources; TierP unsaturated
{step['tierP']:,} and TierS {step['parentS']-step['tierP']:,}), inside the
common-valid convex-hull footprint (RA 79.519-80.986, Dec -69.970..-69.157;
hull includes detector gaps approximately). Gaia DR3 and DR4
`gaia_source` cones over the footprint are the cached ESA TAP tiles of
muse_romanredorphan (r=0.15 deg CIRCLE tiles, canaries PASS: Sirius-field
0.1-deg cone 5 rows on each table), reused read-only, plus west-edge gap
tiles queried here under dated amendment A1 after the cache coverage
check found the west strip (RA<79.573, 7,167 parentS rows) missing;
fresh Sirius canaries passed on both tables before those tiles.
Both releases were propagated per source from ref_epoch to 2026.91 and
matched to Roman at identical radii (primary <=1.0 arcsec, tight
<=0.3 arcsec; catalogue positions for no-PM sources), the muse_gaia4new
(PR1210, deep fields) recipe adapted to this dense field. The LMC bulk
proper motion was recomputed from the same DR4 cache with the
gaiadr4lmcpm estimator (ruwe cut dropped: the cache has no ruwe column):
bulk ({bulk['bulk_ra']:.3f}, {bulk['bulk_dec']:.3f}) mas/yr, intrinsic scatter
({bulk['Sint_ra']:.3f}, {bulk['Sint_dec']:.3f}) mas/yr, vs gaiadr4lmcpm
(1.887, 0.316) and (0.375, 0.373) with its ruwe-filtered sample.

## Measured

{claimtxt}

Shifted controls (+-60 arcsec, identical matching) give DR4-new counts
{', '.join(str(int(x)) for x in shifts.dr4new)} per shift vs {int(real.dr4new)} real
(ALL tiers; per-tier/stratum table in tables.txt) — in this crowded field
the 1.0-arcsec chance floor is large, which is why claimed candidates
require the 0.3-arcsec tight tier plus a significant parallax. The DR4-new
population is dominated by faint LMC members newly measured in DR4
(median PM offset from bulk and parallax S/N in tables.txt); per-object
separations, PM residuals vs the bulk model, Roman and Gaia magnitudes
are tabulated for every C1-C3 foreground-subset object, and script 02
rebuilds the full population table. Dedupe: source_ids were checked
against gaiadr4lmcpm finalists (PM outliers vs the same bulk) and
gaiadr4varlmc ranked unknowns (DR4 variables); Skydex cones (match.py,
10 arcsec) were run per C1-C3 object. Latent/persistence: parentS rests
on multi-epoch medians (n1>=150, n2>=450) plus Gaia astrometry, so the
predecessor-exposure latent test is inapplicable to the population
(gaiadr4varlmc/gaiadr4lmcpm precedent); pixel-checked candidates also
carry the romanredorphan adapted earliest-exposure record. The full
predecessor-pixel test was NOT run.

## Not checked

Fresh SIMBAD/NED/VizieR cones (not checked, stated); Gaia epoch
astrometry; DR4 vari/NSS/XP membership beyond the gaiadr4varlmc on-disk
dedupe; Roman proper motions; radial velocities; parallax zero-point;
completeness corrections; L2 pixels beyond the claimed-subset pixel
check (top-20 truncation by parallax S/N if triggered, stated in
tables.txt); DR4 sources outside the cached footprint box.
"""
def q(s): return "'" + s.replace("'","''") + "'"
imgs=[f for f in ("footprint_fg.png","real_vs_shifted.png","pmoffset_sep.png") if os.path.exists(f"{dname}/{f}")]
imgblock=""
for f in imgs:
    cap={"footprint_fg.png":"LMC footprint: DR4-new Roman matches (subsample) with the C1-C3 foreground subset circled.",
         "real_vs_shifted.png":"DR4-new counts real vs +-60 arcsec shifted controls (ALL tiers).",
         "pmoffset_sep.png":"DR4-new population: PM offset from the recomputed LMC bulk vs DR4 separation; C1-C3 subset circled."}[f]
    imgblock+=f"    - src: findings/assets/{EID}/{f}\n      caption: {q(cap)}\n"
for sid in piximgs:
    imgblock+=f"    - src: findings/assets/{EID}/pixel-sid{sid}.png\n      caption: {q(f'Program-1006 L2 cal cutouts (F062/F158/F184/F213) for Roman sid {sid}; cross = catalogue position. Pixel PASS requires per-filter peak S/N>=5 within central 7x7 px, peak <=3 px, catalogue match <1 arcsec.')}\n"
figline=imgs[0] if imgs else ""
entry=f"""---
id: {EID}
name: {q(body.split(chr(10))[0][2:])}
batch_count: {nclaim if nclaim>0 else len(fg)}
short_description: {q(short)}
claim: {q(claimtxt)}
claim_type: {CTYPE}
status: candidate
kind: gaia-dr4-new-match-search
moving: false
discoverer: "@pmcao"
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1018 and 1006 (LMC), public products via STScI; Gaia DR4 and DR3 gaiadr4.gaia_source/gaiadr3.gaia_source (ESA TAP, cached cones); bulk-model and dedupe lists from gaiadr4lmcpm and gaiadr4varlmc'
reproduce:
  command: "sh findings/code/{EID}/run_all.sh"
  files:
    - path: findings/code/{EID}/run_all.sh
      label: "Gated pipeline: step-zero/coverage/canary (00), west-gap tiles (00b), propagation and bulk model (01), DR4/DR3 matching with shifted controls (02), candidate dedupe/Skydex cones (03), pixel check (04), summary/figures (05), draft builder (06)"
    - path: findings/code/{EID}/RULES.md
      label: "Frozen rules (2026-12-13T15:54Z) with dated amendment A1 (west-gap tile queries after cache-coverage failure)"
    - path: findings/assets/{EID}/tables.txt
      label: "Match statistics real vs shifted per tier/stratum, bulk model, per-object C1-C3 table (sep, PM residual vs bulk, mags), dedupe/Skydex/pixel verdicts, query-log key lines"
  data_inputs: "Roman matched_all catalogue (muse_lmcrgb, read-only: 1018 F146 + 1006 colours); Gaia DR4/DR3 cached LMC cones (muse_romanredorphan, read-only) plus amendment-A1 west-gap tiles (ESA TAP sync, generic client name, sequential, canary-checked). Novelty: muse_gaia4new PR1210 covers deep fields only; gaiadr4varlmc (variables) and gaiadr4lmcpm (PM outliers) are distinct LMC scopes, deduped by source_id."
discovered_date: '2026-12-13'
viewer: figure
images:
  cutouts:
{imgblock}  figure: findings/assets/{EID}/{figline}
  figure_caption: {q(body.splitlines()[2] if len(body.splitlines())>2 else '')}
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman programs 1018/1006 (LMC)
- Gaia DR4 gaiadr4.gaia_source and Gaia DR3 gaiadr3.gaia_source (ESA TAP)
- Skydex PR1210 (deep-field DR4-new remainder); gaiadr4varlmc, gaiadr4lmcpm (dedupe lists)
summary_rows:
- label: headline result
  value: {q(f"{int(real.dr4new)} DR4-new Roman matches (tight {int(real.dr4new_tight)}); {nclaim} foreground candidates pass all frozen gates")}
  dim: {q("Shifted +-60 arcsec controls in tables.txt set the dense-field chance floor; C1-C3 objects listed per object with failing gate where applicable.")}
- label: samples
  value: {q(f"parentS {step['parentS']:,} (TierP {step['tierP']:,}, TierS {step['parentS']-step['tierP']:,}); DR4 matched {int(real.dr4m):,}, DR3 matched {int(real.dr3m):,} at 1.0 arcsec")}
  dim: {q(f"LMC bulk (recomputed, no ruwe in cache) ({bulk['bulk_ra']:.3f},{bulk['bulk_dec']:.3f}) mas/yr, S_int ({bulk['Sint_ra']:.3f},{bulk['Sint_dec']:.3f}); gaiadr4lmcpm (1.887,0.316)/(0.375,0.373).")}
- label: controls
  value: {q(f"DR4-new shifted counts per shift: {', '.join(str(int(x)) for x in shifts.dr4new)} vs {int(real.dr4new)} real")}
  dim: {q("60 arcsec shifts stay inside the LMC, so controls measure chance alignment at field density.")}
---
{body}"""
open(f"{dname}/{EID}.md","w").write(entry)
print("draft",EID,"nclaim",nclaim,"short",len(short),flush=True)
