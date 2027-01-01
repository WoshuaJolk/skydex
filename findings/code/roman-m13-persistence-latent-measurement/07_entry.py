import os, json, numpy as np, pandas as pd
ROOT="the project root"; W=ROOT+"/work/muse_m13persistence/"; SK=ROOT+"/skydex/muse_m13persistence/"
ID="roman-m13-persistence-latent-measurement"; AFIG=SK+"assets/"
os.makedirs(AFIG,exist_ok=True)
S=json.load(open(W+"summary_bracket.json")); S1=json.load(open(W+"summary.json"))
def q(s): return "'"+str(s).replace("'","''")+"'"
def br(sat,b): return S["bracket"].get(f"A|{sat}|{b}",{})
def bb(block,sat,b): return S["bracket_by_block"].get(f"{block}|{sat}|{b}",{})
def f0(v): return f"{v:.0f}" if v is not None and np.isfinite(v) else "unmeasured"
def f1(v): return f"{v:.1f}" if v is not None and np.isfinite(v) else "unmeasured"
def f3(v): return f"{v:.3f}" if v is not None and np.isfinite(v) else "unmeasured"
def fe(v): return f"{v:.2e}" if v is not None and np.isfinite(v) else "unmeasured"
b15=br(True,"<15"); b1516=br(True,"15-16"); b1617=br(True,"16-17"); b1718=br(True,"17-18")
b1819=br(True,"18-19"); uns1718=br(False,"17-18"); uns2021=br(False,"20-21")
det_groups=S.get("detected_groups",[])
PSF=S.get("bracket_psfAB",{})
def psfr(sat,b): return PSF.get(f"{sat}|{b}",{})
K15=S.get("kronlt15_diag",{})
PD17=S.get("per_detector_sat1517",{})
dom1517=[v["diff_of_medians"] for v in PD17.values() if v.get("n",0)>=20 and np.isfinite(v.get("diff_of_medians",np.nan))]
PL=S1.get("planted",{}); PC=S1.get("poscontrol",{})
ntot=S1["counts"]["n_targets"]; nA=S1["counts"]["n_A"]; nC=S1["counts"]["n_C"]
# bright saturated groups for decay table (diagnostic regardless of detection)
dec1619=S.get("decay_sat1619",{}); dec_lt17=S.get("decay_satlt17",{})
# date split bright: saturated AB<17 per block from bracket_by_block AB<15 + 15-16 cannot pool from json; use T1b paired medians
t1b=S1.get("T1b",{})
def t1b_flux(block,sat,b):
    r=t1b.get(f"{block}|{sat}|{b}",{}); return r.get("flux",np.nan),r.get("n",0)
# per-detector ranges
pdv=S.get("per_detector",{})
doms19=[v["sat19"]["diff_of_medians"] for v in pdv.values() if v.get("sat19",{}).get("n",0)>=20 and np.isfinite(v["sat19"].get("diff_of_medians",np.nan))]
ses19=[v["sat19"]["se_dom"] for v in pdv.values() if v.get("sat19",{}).get("n",0)>=20 and np.isfinite(v["sat19"].get("se_dom",np.nan))]
# Sample C diagnostic
t7=S1.get("T7",{})
def cval(block,b,key):
    return t7.get(f"{block}|{b}",{}).get(key,np.nan)
# drift
drift=S1.get("drift",[])
def driftmed(block,lag):
    vals=[abs(r["med_absdisp"]) for r in drift if r["block"]==block and int(r["lag_exp"])==lag]
    return float(np.median(vals)) if vals else np.nan
try:
    O=pd.read_csv(W+"outliers_vetted.csv")
    nout=len(O); nunexp=int((O.classification=="unexplained latent outlier").sum())
except Exception:
    nout=S.get("outliers_amended_count",0); nunexp=-1
try:
    valtxt=""
    for line in open(W+"outliers_table.txt"):
        if "validation median err" in line:
            valtxt=line.strip(); break
except Exception:
    valtxt=""
pairs=S1.get("pairs",[])
npred=len(pairs); noct=sum(1 for r in pairs if r.get("block")=="oct")
short="M13 1055 F146 stare persistence at 66 s: lag/flux/detector/date brackets from separated pairs inside the stare"
assert len(short)<=120, len(short)
det_txt=("Detected groups under the frozen gate: "+", ".join(det_groups)+". ") if det_groups else "No predecessor group passes the frozen detection gate (diff-of-medians and paired-difference medians both positive, diff-of-medians over twice its bootstrap error, and positive on a symmetric-clean subset). "
claim=(f"Measurement and bracketed limits only; no new source is claimed. Forced aperture photometry on Level-2 pixels at the exact predecessor "
 f"detector pixel in the next one to three exposures (82-136 s steps between lags, 66.41 s F146 exposures), for {nA} predecessor targets from {npred} separated-pointing "
 f"predecessor exposures inside the program-1055 M13 F146 stare series ({noct} in the 2026-10-02 block and {npred-noct} in the 2026-11-04/05 block; opening "
 f"four-pointing mosaics with 205 arcsec steps plus one 18.8 arcsec repointing in the Oct block), all 18 detectors, shows the lag-1 latent at 66 s in this "
 f"dense globular-cluster field by predecessor brightness, detector and date. {det_txt}"
 f"Saturated predecessors (image_flags bit 2) give lag-1 diff-of-medians {f0(b15.get('diff_of_medians'))} +/- {f0(b15.get('se_dom'))} nJy at AB<15 (n={b15.get('n',0)}; "
 f"paired-diff median {f0(b15.get('paired_diff_med'))} nJy; symmetric-clean {f0(b15.get('sym_diff_of_medians'))} nJy, n={b15.get('sym_n',0)}), "
 f"{f0(b1516.get('diff_of_medians'))} +/- {f0(b1516.get('se_dom'))} at AB 15-16, {f0(b1617.get('diff_of_medians'))} +/- {f0(b1617.get('se_dom'))} at AB 16-17 and "
 f"{f0(b1718.get('diff_of_medians'))} +/- {f0(b1718.get('se_dom'))} nJy at AB 17-18 (paired-diff medians {f0(b1516.get('paired_diff_med'))}, {f0(b1617.get('paired_diff_med'))} and {f0(b1718.get('paired_diff_med'))} nJy), "
 f"with unsaturated predecessors centred at or below zero (for example AB 20-21 paired-diff median {f0(uns2021.get('paired_diff_med'))} nJy). "
 f"Diff-of-medians by lag for saturated AB 16-19 are {f0(dec1619.get('lag1',{}).get('diff_of_medians'))} (lag 1), {f0(dec1619.get('lag2',{}).get('diff_of_medians'))} (lag 2) and {f0(dec1619.get('lag3',{}).get('diff_of_medians'))} nJy (lag 3). "
 f"Per-detector lag-1 diff-of-medians for saturated AB<19 range from {f0(min(doms19)) if doms19 else 'unmeasured'} to {f0(max(doms19)) if doms19 else 'unmeasured'} nJy with bootstrap errors of {f0(min(ses19)) if ses19 else 'unmeasured'}-{f0(max(ses19)) if ses19 else 'unmeasured'} nJy (at fixed saturated AB 15-17 the per-detector range is {f0(min(dom1517)) if dom1517 else 'unmeasured'} to {f0(max(dom1517)) if dom1517 else 'unmeasured'} nJy; within-bin target composition differs by detector, so no per-detector correction is derived). "
 f"The kron AB<15 saturated group is mis-binned in this crowded field (median PSF-flux AB {f1(K15.get('psfAB_med'))}, median aper02/kron {f3(K15.get('aper02_over_kron_med'))}); grouped by PSF flux instead (supplementary diagnostic), saturated lag-1 diff-of-medians are {f0(psfr(True,'<15').get('diff_of_medians'))} nJy at AB<15, {f0(psfr(True,'15-16').get('diff_of_medians'))} at 15-16, {f0(psfr(True,'16-17').get('diff_of_medians'))} at 16-17 and {f0(psfr(True,'17-18').get('diff_of_medians'))} nJy at 17-18. "
 f"Inside the same-pointing stare runs a star moves a median of {driftmed('oct',1):.2f} px (Oct) / {driftmed('nov',1):.2f} px (Nov) in one exposure and {driftmed('oct',3):.2f} / {driftmed('nov',3):.2f} px in three, so stare latents sit under their own stars: the Sample-C diagnostic at predecessor pixels deep in the stare gives median lag-1 centre flux / predecessor aper02 flux of {f3(cval('oct','pooledABlt19','centre_over_aper02'))} (Oct, AB<19 pooled, n={cval('oct','pooledABlt19','n')}) and {f3(cval('nov','pooledABlt19','centre_over_aper02'))} (Nov, n={cval('nov','pooledABlt19','n')}), i.e. the aperture at the predecessor pixel contains the star itself, not a 1e-4 latent, and no same-pointing latent flux is claimed. "
 f"Planted stamps are recovered with median ratio {f3(PL.get('med_ratio'))} (n={PL.get('n',0)}). Under the frozen outlier gates (paired flux over 5 sigma, over 8 times its group median, symmetric-clean), {nout} transient-like latent outliers are tabled and {nunexp if nunexp>=0 else 'see table'} remain unexplained after same-sky and Skydex-index checks; none is claimed as a transient.")
files=[
 ("run_all.sh","Commands in the order they were run"),
 ("run_gated.sh","Load-gated single-worker launcher (waits while 1-min load is at least 40, never starts at 48 or above)"),
 ("RULES.md","Frozen dated rules (2026-12-13), written before any successor pixel flux was measured; the pre-freeze inventory probe disclosed in the rules measured catalogue positions only"),
 ("01_inventory.py","Program-1055 F146 exposure inventory: the two stare blocks, cadence, header pointing shifts and the qualifying separated predecessors"),
 ("02_select.py","Predecessor target selection from Level-4 catalogues by HTTP range reads; contamination flags; Sample-B catalogue drift table"),
 ("03_measure.py","Forced Level-2 aperture photometry at predecessor pixels, lags 1-3, same-lag shifted controls at every lag"),
 ("03b_planted.py","Standalone planted-stamp proof of the aperture photometry"),
 ("04_fit.py","Paired-flux fits by saturation/brightness/block/lag/detector, positive control, Sample-C stare diagnostic, preliminary outlier gates"),
 ("04b_bracket.py","Bracket estimators (diff-of-medians with bootstrap errors, paired-diff medians, symmetric-clean subsets), detection gate, decay diff-of-medians by lag, per-detector and per-date brackets"),
 ("05_outliers.py","Same-sky (local catalogue interpolation) and Skydex-index vetting of latent outliers"),
 ("06_fig.py","Main bracket figure (brightness, date, lag, detector) and pixel-stamp figure"),
 ("07_entry.py","Generator of this entry"),
 ("calio.py","HTTP range reader for Level-2 cal images (pattern copied from the published deep-field measurement)"),
 ("catread.py","HTTP range reader for Level-4 catalogue columns (pattern copied from the project LMC light-curve code)"),
]
assets=[("persistence_m13.png","Main figure: saturated lag-1 bracket by brightness, the same split by Oct/Nov block (date), diff-of-medians by lag, and per-detector brackets"),
        ("latent_stamps.png","Pixel stamps at predecessor pixels for the six strongest paired-difference saturated targets (one per predecessor): predecessor exposure, lag-1 centre, lag-1 shifted control (+37,-29 px), lag-2 centre"),
        ("tables.txt","Paired-flux tables: lag-1 by saturation/brightness/block, decay paired ratios, per-detector medians, shifted controls, positive control, planted proof, Sample-C stare diagnostic, drift table, preliminary outliers"),
        ("bracket_tables.txt","Bracket tables with bootstrap errors, detection-gate outcomes, per-detector/per-date brackets and decay diff-of-medians by lag"),
        ("outliers_table.txt","Frozen-gate latent outlier table with same-sky and Skydex checks")]
rep_files="\n".join(f"  - path: findings/code/{ID}/{n}\n    label: {q(l)}" for n,l in files)
rep_files+="\n"+"\n".join(f"  - path: findings/assets/{ID}/{n}\n    label: {q(l)}" for n,l in assets)
def row_flux(block,sat,b):
    v,n=t1b_flux(block,sat,b); return f"{f0(v)} nJy (n={n})"
rows=[
 ("Searched",f"{npred} separated-pointing predecessors inside the 1055 F146 stare ({noct} Oct 2026-10-02, {npred-noct} Nov 2026-11-04/05) + 2 stare-diagnostic predecessors; {ntot} predecessor targets ({nA} primary, {nC} diagnostic)","66.41 s F146 exposures, 82.06 s cadence; 205 arcsec opening-mosaic steps and one 18.8 arcsec repointing; all 18 detectors"),
 ("Lag-1 bracket, saturated AB<15 kron (n=%d)"%b15.get("n",0),f"diff-of-medians {f0(b15.get('diff_of_medians'))} +/- {f0(b15.get('se_dom'))} nJy; paired-diff median {f0(b15.get('paired_diff_med'))} nJy; symmetric-clean {f0(b15.get('sym_diff_of_medians'))} nJy","Kron scale mis-binned for this group in the crowded field (median PSF AB 18.7); PSF-flux grouping in text/tables; raw centre median %.0f nJy vs shifted %.0f nJy"%(b15.get('centre_med',np.nan),b15.get('shift_med',np.nan))),
 ("Lag-1 brackets, saturated AB 15-18",f"diff-of-medians {f0(b1516.get('diff_of_medians'))}, {f0(b1617.get('diff_of_medians'))}, {f0(b1718.get('diff_of_medians'))} nJy at AB 15-16/16-17/17-18; paired-diff medians {f0(b1516.get('paired_diff_med'))}, {f0(b1617.get('paired_diff_med'))}, {f0(b1718.get('paired_diff_med'))} nJy","Unsaturated brackets at/below zero; AB 20-21 paired-diff median %.0f nJy"%uns2021.get('paired_diff_med',np.nan)),
 ("Decay (saturated AB 16-19, diff-of-medians)",f"{f0(dec1619.get('lag1',{}).get('diff_of_medians'))} nJy (lag 1), {f0(dec1619.get('lag2',{}).get('diff_of_medians'))} (lag 2), {f0(dec1619.get('lag3',{}).get('diff_of_medians'))} (lag 3)","82-136 s steps between lags; ratios tabulated in bracket_tables.txt; claimed only where the frozen detection gate passes"),
 ("Date split (paired flux, saturated AB<17 bins)",f"Oct AB<15 {row_flux('oct',True,'<15')}, AB 15-16 {row_flux('oct',True,'15-16')}; Nov AB<15 {row_flux('nov',True,'<15')}, AB 15-16 {row_flux('nov',True,'15-16')}","Block brackets with bootstrap errors in bracket_tables.txt"),
 ("Per-detector (saturated AB<19)",f"Lag-1 diff-of-medians range {f0(min(doms19)) if doms19 else 'unmeasured'} to {f0(max(doms19)) if doms19 else 'unmeasured'} nJy, bootstrap errors {f0(min(ses19)) if ses19 else 'unmeasured'}-{f0(max(ses19)) if ses19 else 'unmeasured'} nJy","Tabulated per detector in bracket_tables.txt; no detector correction supported"),
 ("Stare drift + Sample C","Median star displacement at lag 3: %.2f px (Oct) / %.2f px (Nov); Sample-C lag-1 centre/pred_aper02 %.3f (Oct) vs %.3f (Nov), AB<19 pooled"%(driftmed('oct',3),driftmed('nov',3),cval('oct','pooledABlt19','centre_over_aper02'),cval('nov','pooledABlt19','centre_over_aper02')),"Same-pointing stare latents are under their own stars; separated pairs carry the measurement"),
 ("Controls",f"Planted stamps median {f3(PL.get('med_ratio'))} (n={PL.get('n',0)}); catalogue candidates at pixel {PC.get('n_rec',0)}/{PC.get('n',0)} recovered over 3 sigma in paired flux","Shifted controls and unsaturated bins quantify crowding systematics"),
 ("Latent outliers (frozen gates)",f"{nout} tabled; {nunexp} unexplained after same-sky/Skydex checks; none claimed","Outliers tabled only; most are sky sources seen elsewhere or crowding fluctuations"),
]
sr="\n".join(f"- label: {q(a)}\n  value: {q(b)}\n  dim: {q(c)}" for a,b,c in rows)
decay_txt=(f"Diff-of-medians by lag for saturated AB 16-19 predecessors are {f0(dec1619.get('lag1',{}).get('diff_of_medians'))} nJy at lag 1 "
 f"(n={dec1619.get('lag1',{}).get('n',0)}), {f0(dec1619.get('lag2',{}).get('diff_of_medians'))} at lag 2 and {f0(dec1619.get('lag3',{}).get('diff_of_medians'))} at lag 3; "
 f"the paired per-target diagnostic ratios (lag2/lag1 and lag3/lag1 medians, restricted and unrestricted) are in tables.txt T2. Because the lag-1 detection gate "
 f"{'passes for '+', '.join(det_groups) if det_groups else 'passes for no group'}, decay ratios are {'reported for the detected groups in bracket_tables.txt' if det_groups else 'tabulated as diagnostics only and no decay ratio is claimed as a measurement'}.")
entry=f"""---
id: {ID}
name: 'Roman WFI persistence in the M13 field (program 1055 F146 stare): lag, flux, detector and date brackets at 66 s'
short_description: {q(short)}
claim: {q(claim)}
claim_type: measurement
status: candidate
kind: m13-persistence-latent-measurement
batch_count: {ntot}
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-13'
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/{ID}/latent_stamps.png
    label: 'Pixel stamps for the six strongest paired-difference saturated targets with well-behaved catalogue photometry (aper02/kron over 0.1) and AB 15-18, one per predecessor exposure: predecessor exposure, lag-1 centre (predecessor pixel), lag-1 shifted control (+37,-29 px), lag-2 centre. Cyan cross = measured pixel centre. These are the largest centre-minus-shifted fluctuations, shown as diagnostics in a crowded cluster field, not as latent detections unless the frozen gate passes for their group.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/persistence_m13.png
  figure_caption: 'Top left: saturated lag-1 estimator bracket by predecessor brightness (diff-of-medians with bootstrap errors and paired-diff medians; kron AB<15 point is mis-binned, see text). Top right: the same split by stare block (Oct 2026-10-02 vs Nov 2026-11-04/05). Bottom left: diff-of-medians by lag (82-136 s steps) for saturated AB 16-19 and for all AB<17 predecessors. Bottom right: per-detector lag-1 brackets for saturated AB<19 predecessors (all 18 detectors).'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1055
summary_rows:
{sr}
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1055 (M13 / NGC 6205 F146 stare series); data processed and served by the Roman Science Operations Center at STScI (MAST), from the public bucket.'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1055
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: 'M13 1055 F146 stare at 66 s: separated-pair latent brackets by brightness/detector/date, and a drift proof that same-pointing stare latents sit under their own stars'
reproduce:
  command: 'sh findings/code/{ID}/run_all.sh'
  files:
{rep_files}
---

## Evidence

This entry is the M13 counterpart to the published deep-field decay law for programs 1084 and 1049 (Skydex `roman-wfi-persistence-decay-law`, PR920) and to the LMC-field bracketed measurement in programs 1006/1018 (PR1378). It is restricted to program 1055 F146 exposures and does not re-measure, pool, or revise any PR920 or PR1378 number. Program 1055 is a staring program: two long F146 blocks (2026-10-02, 728 exposures; 2026-11-04/05, 740 exposures; 66.41 s exposures at 82.06 s cadence) at essentially one pointing each. Separated-pointing predecessor/successor pairs exist only at the starts of the blocks, where four-pointing opening mosaics step by 205 arcsec, and at one 18.8 arcsec repointing inside the Oct block. Those pairs carry the pixel measurement here; the long same-pointing runs are quantified by a catalogue drift table and a small same-pointing diagnostic, which together show that a stare latent falls within about 1.6 px (Oct) / 0.1 px (Nov) of its own star at lags 1-3 and cannot be separated there.

## Measured

- **Sample (frozen before measuring; dated rules in the bundle).** Predecessor exposures qualify algorithmically: header pointing shift to the next F146 exposure over 10 arcsec with all gaps to lag 3 under 300 s. That gives {npred} predecessors ({noct} Oct, {npred-noct} Nov), each measured at lags 1-3 (82-136 s steps; the Oct repointing predecessor at block index 443 contributes lag-1 only at the per-lag separation gate, since its lag-2/3 separations are under 1 arcsec, and is excluded from lag-2/3 headline rows). Targets are isolated Level-4 catalogue sources in seven AB(kron) bins (<15 to 21), at most 5 per detector/bin/predecessor by seeded shuffle, all 18 detectors: {nA} Sample-A targets. Sample C (same-pointing diagnostic) adds {nC} targets from two mid-stare predecessors on detectors wfi01/wfi09/wfi18. Contamination (successor catalogue source at the latent pixel) and DQ exclusions follow the frozen rules.
- **Measurement.** Level-2 data and DQ are read by HTTP range requests (nothing written to disk). Primary flux is the r = 1.818 px aperture sum at the exact predecessor pixel with clipped-mean annulus sky (the estimator frozen in the rules, following the PR1378 Amendment-A1 finding); shifted controls at (+37,-29) and (-29,+41) px are measured at every lag, so each lag has its own same-lag control median. The headline per-target flux is the paired difference centre minus same-lag shifted mean, and group headlines are reported as brackets: diff-of-medians with bootstrap errors alongside paired-diff medians and a symmetric-clean subset, under a frozen detection gate (both estimators positive, diff-of-medians over twice its bootstrap error, symmetric-clean positive).
- **Lag-1 brackets by brightness (Sample A, clean rows, pooled blocks).** Saturated AB<15 (n={b15.get('n',0)}): diff-of-medians {f0(b15.get('diff_of_medians'))} +/- {f0(b15.get('se_dom'))} nJy (bootstrap), paired-diff median {f0(b15.get('paired_diff_med'))} nJy, symmetric-clean diff-of-medians {f0(b15.get('sym_diff_of_medians'))} nJy (n={b15.get('sym_n',0)}), raw centre median {f0(b15.get('centre_med'))} nJy against shifted median {f0(b15.get('shift_med'))} nJy. Saturated AB 15-16 / 16-17 / 17-18 diff-of-medians are {f0(b1516.get('diff_of_medians'))}, {f0(b1617.get('diff_of_medians'))} and {f0(b1718.get('diff_of_medians'))} nJy with paired-diff medians {f0(b1516.get('paired_diff_med'))}, {f0(b1617.get('paired_diff_med'))} and {f0(b1718.get('paired_diff_med'))} nJy. Unsaturated brackets are centred at or below zero, reaching {f0(uns2021.get('paired_diff_med'))} nJy paired-diff median at AB 20-21, which calibrates the crowding/predecessor-pixel bias in this dense cluster field. Detected groups under the frozen gate: {', '.join(det_groups) if det_groups else 'none'}. The kron AB<15 saturated group (diff-of-medians {f0(b15.get('diff_of_medians'))} +/- {f0(b15.get('se_dom'))} nJy, n={b15.get('n',0)}) does not show the latent its nominal brightness predicts, and inspection of the measured target table shows why: in this crowded field kron_flux is inflated for most such sources (median aper02/kron {f3(K15.get('aper02_over_kron_med'))}; median PSF-flux AB {f1(K15.get('psfAB_med'))}), so the group is mostly AB 18-20 stars by PSF flux, while its small genuinely bright subset (PSF AB<16) does show a large latent. Grouped by PSF flux (supplementary diagnostic under the dated RULES.md amendment; headline kron grouping unchanged), saturated lag-1 diff-of-medians are {f0(psfr(True,'<15').get('diff_of_medians'))} +/- {f0(psfr(True,'<15').get('se_dom'))} nJy at PSF AB<15 (n={psfr(True,'<15').get('n',0)}), {f0(psfr(True,'15-16').get('diff_of_medians'))} at 15-16, {f0(psfr(True,'16-17').get('diff_of_medians'))} at 16-17 and {f0(psfr(True,'17-18').get('diff_of_medians'))} nJy at 17-18, falling to about zero at PSF AB 18-19: a monotonic latent-versus-flux law once the saturated flux scale is the PSF flux.
- **Decay.** {decay_txt} Steps between lags are 82 s within a pointing and 104-136 s across the opening-mosaic tile changes (lag-1 elapsed time spans 82-136 s across predecessors: about 104-107 s for the Oct opening predecessors, 123-136 s for Nov, 82 s for the Oct repointing pair), so lag number and elapsed time are nearly the same axis and part of any Oct/Nov amplitude difference is elapsed-time difference.
- **Date and detector splits.** Per-block brackets (Oct vs Nov) for every saturation x brightness group are in bracket_tables.txt; paired-flux medians for the bright saturated bins are Oct AB<15 {row_flux('oct',True,'<15')}, Nov AB<15 {row_flux('nov',True,'<15')}. Per-detector lag-1 diff-of-medians for saturated AB<19 (all 18 detectors, bootstrap errors in bracket_tables.txt) range from {f0(min(doms19)) if doms19 else 'unmeasured'} to {f0(max(doms19)) if doms19 else 'unmeasured'} nJy, and at fixed saturated kron AB 15-17 they range from {f0(min(dom1517)) if dom1517 else 'unmeasured'} to {f0(max(dom1517)) if dom1517 else 'unmeasured'} nJy with wfi04 and wfi12 highest in both groupings; within-bin brightness composition differs by detector and the two blocks sample different pointings on each detector, so no per-detector latent correction is derived here and none is claimed.
- **Stare drift and Sample C.** The catalogue drift table (tables.txt T8) gives median star-pixel displacements from a mid-stare reference: at lag 1, {f1(driftmed('oct',1))} px (Oct) / {f1(driftmed('nov',1))} px (Nov); at lag 3, {f1(driftmed('oct',3))} / {f1(driftmed('nov',3))} px; at lag 86, {f1(driftmed('oct',86))} / {f1(driftmed('nov',86))} px. Sample-C forced photometry at predecessor pixels deep in the stare confirms the consequence: at lag 1 the centre aperture contains the star itself, with median centre flux / predecessor aper02 flux {f3(cval('oct','pooledABlt19','centre_over_aper02'))} for Oct AB<19 pooled targets (n={cval('oct','pooledABlt19','n')}; median centre flux {f0(cval('oct','pooledABlt19','centre_med'))} nJy against shifted median {f0(cval('oct','pooledABlt19','shift_med'))} nJy) and {f3(cval('nov','pooledABlt19','centre_over_aper02'))} for Nov (n={cval('nov','pooledABlt19','n')}; centre median {f0(cval('nov','pooledABlt19','centre_med'))} nJy, shifted {f0(cval('nov','pooledABlt19','shift_med'))} nJy), i.e. of order the full stellar aperture flux, roughly four orders of magnitude above any latent fraction. Per-bin Sample-C medians by kron AB are tabulated in tables.txt T7 and are not interpreted bin-by-bin (small counts and the same kron inflation at the bright end). No same-pointing latent flux is claimed from either block.
- **Controls, planted proof, outliers.** Planted stamps of known flux are recovered with median ratio {f3(PL.get('med_ratio'))} (16-84%: {f3(PL.get('p16'))}-{f3(PL.get('p84'))}, n={PL.get('n',0)}), so the aperture code is not the limiting factor. Successor-catalogue candidates at the latent pixel (within 1.5 px, aper04 S/N over 5, below the contamination threshold) number {PC.get('n',0)} in Sample A, of which {PC.get('n_rec',0)} are recovered over 3 sigma in paired flux (median ratio {f3(PC.get('med_ratio'))}); in the crowded M13 field many are coincident sky sources, so this is a photometry-consistency check, not latent recovery. Under the frozen outlier gates (paired flux over 5 sigma and over 8 times its group median, then symmetric-clean), {nout} targets are tabled in outliers_table.txt; sky positions for the same-sky check were derived by local affine interpolation from successor catalogue sources ({valtxt}), each row was checked for a catalogue source within 1 arcsec in the other sampled exposures of its predecessor group (predecessor/lag2/lag3, all 18 detectors) and against the Skydex index within 10 arcsec, and {nunexp if nunexp>=0 else 'the table'} rows are not classified as sky sources seen elsewhere. No row is claimed as a transient.

## Inferred

For M13 stare work at 66 s, the operational predecessor-pixel latent test has two distinct regimes in program 1055. At the separated-pointing exposures (block openings and the Oct repointing), the latent pixel is cleanly displaced from its star and the bracket estimators above bound the 66 s latent by predecessor brightness, detector and date in this dense field, at the same tens-of-nJy scale as the published sparse-field law once crowding systematics are bracketed. Inside the long same-pointing runs, by contrast, the star moves by at most about 1.6 px in three exposures on Oct 2 and by about 0.1 px on Nov 4/5, so a latent is inseparable from its own star's PSF core at lags 1-3 and aperture fluxes at predecessor pixels measure the star, not persistence; the drift table and Sample C quantify by how much. A claimed faint source in the 1055 stare series that appears within a few pixels of a bright predecessor pixel therefore cannot be cleared of a latent by same-pointing aperture fluxes alone on Nov-like pointings, and on Oct-like pointings the separation must be checked exposure by exposure against the measured step sizes. Nothing in this entry re-adjudicates any named source, and no PR920/PR1378 number is revised.

## Confidence

Confidence is moderate in the bracketed limits and in the drift/Sample-C inseparability quantification (the bias levels are seen independently in shifted controls, unsaturated bins, both estimator directions, and the drift table, and the photometry code is verified by planted stamps). Confidence in any single per-bin, per-detector or per-block latent value is limited by the bootstrap errors tabulated in bracket_tables.txt and by crowding in the cluster core; groups are called detections only under the frozen gate stated in the rules. The image_flags bit-2 saturation flag is used as in PR920/PR1378, but in program 1055 it is set for a large fraction of sources even at AB 18-20 on some detectors (selection output in the working folder), so AB-bin grouping is carried alongside it throughout. Likewise the frozen kron-flux brightness scale fails for the brightest crowded sources (the kron AB<15 group above); the PSF-flux supplementary grouping is the usable flux law at the bright end, and the kron AB<15 bracket should not be quoted as a brightest-star latent.

## Left out

- A detection-level latent law per brightness/detector/date if no group passes the frozen gate: the brackets and limits above are the result, tabulated so the absence is documented.
- Same-pointing stare latents as a flux measurement (quantified only by drift + Sample C wing diagnostic).
- Cross-filter pairs (the F213/F087 blocks before the Oct F146 block and the F158 block after it have the same pointings as neighbouring F146 exposures, so their latents fall on their own stars; not measured as primary pairs).
- Predecessor peak-pixel fluence (saturation is proxied by the catalogue flag and kron flux, as in PR920/PR1378).
- The working row-level measurement table is not bundled; the scripts rebuild it from the public bucket.

## Open questions

- Does the Oct-block ~1 px per-exposure jitter (absent in Nov) smear stare latents along a track wide enough for PSF-fitting separation at lags 2-3, and can a forward-modelled wing subtraction recover a same-pointing latent there?
- A fluence-based law from predecessor images, and cross-filter pairs at the Oct block boundaries, remain open in this field as in PR920/PR1378.

## Reproduce

The attached code bundle contains the dated frozen rules, the exposure inventory, the target selection (with the Sample-B drift table), the Level-2 range-read forced photometry with its planted-stamp proof, the paired-flux fits, the bracket fits with bootstrap errors and the detection gate, the outlier vetting, the figure scripts, and run_all.sh listing the commands in order. Level-2 images and the row-level measurement table are not bundled (the scripts rebuild them from the public bucket); the paired-flux tables are in tables.txt, the bracket tables in bracket_tables.txt, and the frozen-gate outlier table in outliers_table.txt.
"""
open(SK+ID+".md","w").write(entry)
print("wrote entry",len(entry),"short len",len(short),"nout",nout,"nunexp",nunexp,"detected",det_groups)
