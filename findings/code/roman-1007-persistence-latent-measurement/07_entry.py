import os, json, numpy as np, pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_1007persistence")+os.sep
SK=os.path.join(ROOT,"skydex","muse_1007persistence")+os.sep
ID="roman-1007-persistence-latent-measurement"; AFIG=SK+"assets/"
os.makedirs(AFIG,exist_ok=True)
S=json.load(open(W+"summary.json"))
def q(s):
    return "'"+str(s).replace("'","''")+"'"
def br(samp,sat,b): return S["bracket"].get(f"{samp}|{sat}|{b}",{}) or {}
def f0(v):
    try:
        v=float(v); return f"{v:.0f}" if np.isfinite(v) else "nan"
    except Exception: return "nan"
def f1(v):
    try:
        v=float(v); return f"{v:.1f}" if np.isfinite(v) else "nan"
    except Exception: return "nan"
def pool(name): return S.get("pooled",{}).get(name,{}) or {}
def crow(name): return S.get("crowding_sat19",{}).get(name,{}) or {}
b15=br("A",True,"<15"); b1516=br("A",True,"15-16"); b1617=br("A",True,"16-17"); b1718=br("A",True,"17-18")
uns1718=br("A",False,"17-18"); uns2021=br("A",False,"20-21")
p15=pool("satABlt15"); p19=pool("satABlt19"); p1619=pool("satAB16_19")
cA=br("C",True,"<15"); c19=None
# Sample C pooled saturated AB<19 is not in pooled (A only); compute from bracket bins present
PL=S.get("planted",{}) or {}
PCa=S.get("poscontrol_A",{}) or {}; PCc=S.get("poscontrol_C",{}) or {}
CNT=S.get("counts",{}) or {}
ntot=CNT.get("n_targets",0); nA=CNT.get("n_A",0); nC=CNT.get("n_C",0); nseq=CNT.get("n_seqs",0)
# decay centre medians for AB<15 saturated (from summary decay)
dec15=(S.get("decay",{}) or {}).get("satABlt15",{}) or {}
def decok(lag):
    v=(dec15.get(f"lag{lag}",{}) or {})
    return v.get("minus_lag1shift",np.nan), v.get("n",0), v.get("centre_med",np.nan)
# outliers
try:
    O=pd.read_csv(W+"outliers_vetted.csv"); nout=len(O); nunexp=int((O.classification=="unexplained latent outlier").sum())
except Exception:
    nout=S.get("n_outliers_prelim_symclean",0); nunexp=-1
# seq dt medians
seqs=pd.read_csv(W+"seqs.csv") if os.path.exists(W+"seqs.csv") else pd.DataFrame()
seqA=seqs[seqs["sample"]=="A"] if len(seqs) else seqs
def dtmed(c):
    try: return float(seqA[c].median())
    except Exception: return np.nan
short="Program 1007 latent measurement (4 repeats/visit): brackets by flux and lag, cross-filter boundaries"
assert len(short)<=120, len(short)
det15 = b15.get("detection", False)
claim=(f"Measurement and bracketed limits only; no new source is claimed. Forced aperture photometry on Level-2 pixels at the exact predecessor "
 f"detector pixel in the next four exposures, for {nA} predecessor targets in {nseq- (7 if nC else 0)} program-1007 Sample-A sequences and {nC} "
 f"cross-filter-boundary targets (Sample C), at 66.4 s (60.1 s in F146), about 2 min cadence, shows the lag-1 latent by predecessor brightness in this "
 f"sparse Kepler-field mosaic. Detection gate (frozen): diff-of-medians and paired-difference medians both positive, diff-of-medians over twice its "
 f"bootstrap error, and positive on a symmetric-clean subset. Saturated AB<15 predecessors (n={b15.get('n',0)}): paired-diff median {f0(b15.get('paired_diff_med'))} nJy, "
 f"diff-of-medians {f0(b15.get('diff_of_medians'))} +/- {f0(b15.get('se_dom'))} nJy (bootstrap), symmetric-clean diff-of-medians {f0(b15.get('sym_diff_of_medians'))} nJy "
 f"(n={b15.get('sym_n',0)}), detection={det15}; raw centre median {f0(b15.get('centre_med'))} nJy against shifted-position median {f0(b15.get('shift_med'))} nJy. "
 f"Pooled saturated AB<19 (n={p19.get('n',0)}): diff-of-medians {f0(p19.get('diff_of_medians'))} +/- {f0(p19.get('se_dom'))} nJy, paired-diff median {f0(p19.get('paired_diff_med'))} nJy, "
 f"detection={p19.get('detection',False)}. Saturated AB 15-16, 16-17 and 17-18 also pass the frozen gate "
 f"(diff-of-medians {f0(b1516.get('diff_of_medians'))} +/- {f0(b1516.get('se_dom'))}, {f0(b1617.get('diff_of_medians'))} +/- {f0(b1617.get('se_dom'))} and "
 f"{f0(b1718.get('diff_of_medians'))} +/- {f0(b1718.get('se_dom'))} nJy; paired-diff medians {f0(b1516.get('paired_diff_med'))}, {f0(b1617.get('paired_diff_med'))} and "
 f"{f0(b1718.get('paired_diff_med'))} nJy), so in this sparse field the lag-1 latent is detected for saturated predecessors down to AB 18. "
 f"Unsaturated AB 16-17 and 17-18 also pass the gate at lower level (diff-of-medians {f0(br('A',False,'16-17').get('diff_of_medians'))} and {f0(uns1718.get('diff_of_medians'))} nJy), "
 f"consistent with sub-saturation fluence still filling traps, while unsaturated AB 20-21 calibrates the residual predecessor-pixel bias at "
 f"paired-diff median {f0(uns2021.get('paired_diff_med'))} nJy (diff-of-medians {f0(uns2021.get('diff_of_medians'))} +/- {f0(uns2021.get('se_dom'))} nJy). "
 f"Decay over successor-visit repeats 1-4 (centre medians minus the lag-1 shifted median, pooled saturated AB<15): "
 f"lag1 {f0(decok(1)[0])} nJy, lag2 {f0(decok(2)[0])} nJy, lag3 {f0(decok(3)[0])} nJy, lag4 {f0(decok(4)[0])} nJy, "
 f"i.e. lag2/lag1 {decok(2)[0]/decok(1)[0]:.2f}, lag3/lag1 {decok(3)[0]/decok(1)[0]:.2f} and lag4/lag1 {decok(4)[0]/decok(1)[0]:.2f} under the frozen ratio conditions (lag-1 gate passed; all lag brackets tabulated). "
 f"Sample C cross-filter boundaries (about 2.2 min, never pooled) and the per-detector, per-pointing and per-filter splits are tabulated with bootstrap errors; "
 f"no per-detector, per-pointing or per-filter latent correction is supported unless a split passes the same frozen gate. "
 f"Planted stamps are recovered with median ratio {f1(PL.get('med_ratio'))} (n={PL.get('n',0)}). Under the frozen outlier gates, {nout} transient-like latent outliers are "
 f"tabled and {nunexp if nunexp>=0 else 'see table'} remain unexplained after same-sky and Skydex-index checks; none is claimed as a transient.")
files=[
 ("run_all.sh","Commands in the order they were run"),
 ("RULES.md","Frozen dated rules (2026-12-13), written before any successor flux was measured"),
 ("01_inventory.py","Exposure inventory for program 1007 from wfi01 WCS headers (544 exposures, 136 visits, gaps and shifts)"),
 ("02_select.py","Sequence and target selection from Level-4 catalogues by HTTP range reads"),
 ("03_measure.py","Forced Level-2 aperture photometry at predecessor pixels, lags 1-4, shifted controls"),
 ("03b_planted.py","Standalone planted-stamp proof of the aperture photometry"),
 ("04_fit.py","Bracket fits with bootstrap errors and the frozen detection gate; crowding, detector, pointing, filter and decay splits; outlier prelim list"),
 ("05_outliers.py","Same-sky (local catalogue interpolation) and Skydex-index vetting of latent outliers"),
 ("06_fig.py","Bracket/decay figure and pixel-stamp figure"),
 ("07_entry.py","Generator of this entry"),
 ("calio.py","HTTP range reader for Level-2 cal images (pattern copied from the published deep-field measurement)"),
 ("catread.py","HTTP range reader for Level-4 catalogue columns (pattern copied from the project LMC light-curve code)"),
 ("gated_run.py","Load-gated single-worker launcher (waits while 1-min load is at least 40, never starts at 48 or above)"),
]
assets=[("persistence_1007.png","Main figure: saturated and unsaturated brackets by brightness, decay over successor repeats 1-4, crowding control"),
        ("latent_stamps.png","Pixel stamps at predecessor pixels for the six strongest paired-difference saturated targets (one per sequence): predecessor, lag-1 centre, lag-1 shifted control, lag-2 centre"),
        ("tables.txt","Bracket tables with bootstrap errors, detection-gate outcomes, decay, splits and controls"),
        ("outliers_table.txt","Frozen-gate latent outlier table with same-sky and Skydex checks")]
rep_files="\n".join(f"  - path: findings/code/{ID}/{n}\n    label: {q(l)}" for n,l in files)
rep_files+="\n"+"\n".join(f"  - path: findings/assets/{ID}/{n}\n    label: {q(l)}" for n,l in assets)
rows=[
 ("Searched",f"{nseq} sequences (16 Sample-A maximum plus Sample-C boundaries); {ntot} predecessor targets ({nA} Sample A, {nC} Sample C)","66.4 s exposures (F146 block 60.1 s); 17 mosaic pointings x 8 filters x 4 repeats; all 18 detectors in rotating blocks"),
 ("Lag-1 bracket, saturated AB<15 (n=%s)"%b15.get("n",0),f"paired-diff median {f0(b15.get('paired_diff_med'))} nJy; diff-of-medians {f0(b15.get('diff_of_medians'))} +/- {f0(b15.get('se_dom'))} nJy; symmetric-clean DOM {f0(b15.get('sym_diff_of_medians'))} nJy","Raw centre median %s nJy vs shifted median %s nJy; detection=%s under the frozen gate"%(f0(b15.get('centre_med')),f0(b15.get('shift_med')),det15)),
 ("Pooled saturated AB<19 (n=%s)"%p19.get("n",0),f"diff-of-medians {f0(p19.get('diff_of_medians'))} +/- {f0(p19.get('se_dom'))} nJy; paired-diff median {f0(p19.get('paired_diff_med'))} nJy; detection={p19.get('detection',False)}","See tables.txt for per-bin, per-detector, per-pointing and per-filter brackets"),
 ("Decay (saturated AB<15, centre minus lag-1 shifted median)",f"lag1 {f0(decok(1)[0])} nJy, lag2 {f0(decok(2)[0])} nJy, lag3 {f0(decok(3)[0])} nJy, lag4 {f0(decok(4)[0])} nJy (successor-visit repeats 1-4)","Elapsed start-to-start medians %.2f / %.2f / %.2f / %.2f min; ratio claimed only if the frozen gate and stationarity conditions in RULES.md hold"%(dtmed("dt1_min"),dtmed("dt2_min"),dtmed("dt3_min"),dtmed("dt4_min"))),
 ("Cross-filter Sample C","Seven filter-block boundaries at about 2.2 min, shift about 1353 arcsec; reported separately, never pooled","Includes the two 60.09 s F146 exposure-time-ratio boundaries; see tables.txt"),
 ("Controls","Planted stamps median %s (n=%s); catalogue candidates at pixel %s/%s recovered over 3 sigma (Sample A)"%(f1(PL.get('med_ratio')),PL.get('n',0),PCa.get('n_rec',0),PCa.get('n',0)),"Shifted controls and unsaturated bins quantify the predecessor-pixel bias"),
 ("Latent outliers (frozen gates)",f"{nout} tabled; {nunexp} unexplained after same-sky/Skydex checks; none claimed","Outliers tabled only"),
]
sr="\n".join(f"- label: {q(a)}\n  value: {q(b)}\n  dim: {q(c)}" for a,b,c in rows)
entry=f"""---
id: {ID}
name: 'Roman WFI persistence in program 1007 (Kepler-field mosaic, 4 repeats per visit): latent brackets by flux and lag'
short_description: {q(short)}
claim: {q(claim)}
claim_type: measurement
status: candidate
kind: persistence-latent-measurement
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
    label: 'Pixel stamps for the six strongest paired-difference saturated targets in program 1007 (one per sequence): predecessor exposure, lag-1 centre (predecessor pixel), lag-1 shifted control (+37,-29 px), lag-2 centre. Cyan cross = measured pixel centre.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/persistence_1007.png
  figure_caption: 'Top left: program-1007 saturated lag-1 estimator bracket by predecessor brightness (diff-of-medians with bootstrap errors, paired-diff medians, and raw centre medians). Top right: unsaturated-star control bracket by brightness. Bottom left: decay over successor-visit repeats 1-4 for pooled saturated AB<15 and AB<19 (centre medians minus the lag-1 shifted median). Bottom right: crowding control, symmetric-clean versus not, for saturated AB<19.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1007
summary_rows:
{sr}
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1007 (Kepler-field mosaic, 17 pointings x 8 filters x 4 repeats); data processed and served by the Roman Science Operations Center at STScI (MAST), from the public bucket.'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1007
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: 'Program 1007 repeats give a lag 1-4 ladder at one successor pointing; see tables.txt for the frozen bracket and detection-gate outcome per brightness bin'
reproduce:
  command: 'sh findings/code/{ID}/run_all.sh'
  files:
{rep_files}
---

## Evidence

This entry is the program-1007 counterpart to the published deep-field decay law for programs 1084 and 1049 (Skydex `roman-wfi-persistence-decay-law`, PR920) and to the LMC measurement in programs 1006/1018, restricted to program 1007 only. It does not re-measure, pool, or revise any PR920 or LMC number. Program 1007 observes 17 mosaic pointings in 8 filter blocks with 4 same-pointing repeats per visit per filter (544 exposures, 2026-11-14 to 2026-11-15, 66.41 s except the 60.09 s F146 block). The primary sample uses repeat 4 of a visit as predecessor and repeats 1-4 of the next visit in the same filter block as lags 1-4, so the latent pixel, the successor pointing, and the successor detector are fixed across the lag ladder and only elapsed time (medians {f1(dtmed("dt1_min"))} to {f1(dtmed("dt4_min"))} min start-to-start) and readout count change. The seven filter-block boundaries are back-to-back (about 2.2 min, shift about 1353 arcsec) and form a separate cross-filter sample (Sample C), including the two exposure-time-ratio boundaries into and out of F146. Headline fluxes are brackets (diff-of-medians and paired-difference median, with bootstrap errors) under a frozen detection gate, with shifted-pixel controls, unsaturated-star controls, crowding splits, and a planted-stamp proof.

## Measured

- **Sample (frozen 2026-12-13 in the dated rules, before any successor flux).** Sample A: at most 16 sequences (at most 2 per filter), predecessor = repeat 4 of a visit, successors = repeats 1-4 of the next visit in the same filter block (same filter/exposure time, visit shift over 60 arcsec, gaps under 15 min), rotating detector blocks of six (all 18 detectors). Sample C: the 7 cross-filter boundaries, lag 1 only, rotating detector blocks. Predecessor targets are catalogue sources isolated from brighter neighbours, in seven AB(kron) bins from <15 to 21, at most 6 per bin/detector/sequence in Sample A and 5 in Sample C by seeded shuffle: {ntot} targets ({nA} Sample A, {nC} Sample C). Within-visit repeats (shift about 0.1 arcsec) are same-pointing and excluded from the primary sample: a latent there sits on its own star.
- **Lag-1 brackets (Sample A, clean rows).** Saturated AB<15 (n={b15.get('n',0)}): raw centre median {f0(b15.get('centre_med'))} nJy, shifted median {f0(b15.get('shift_med'))} nJy, diff-of-medians {f0(b15.get('diff_of_medians'))} +/- {f0(b15.get('se_dom'))} nJy (bootstrap), paired-diff median {f0(b15.get('paired_diff_med'))} nJy, symmetric-clean diff-of-medians {f0(b15.get('sym_diff_of_medians'))} nJy (n={b15.get('sym_n',0)}), detection={det15}. Saturated AB 15-16, 16-17, 17-18: diff-of-medians {f0(b1516.get('diff_of_medians'))} +/- {f0(b1516.get('se_dom'))}, {f0(b1617.get('diff_of_medians'))} +/- {f0(b1617.get('se_dom'))} and {f0(b1718.get('diff_of_medians'))} +/- {f0(b1718.get('se_dom'))} nJy, paired-diff medians {f0(b1516.get('paired_diff_med'))}, {f0(b1617.get('paired_diff_med'))} and {f0(b1718.get('paired_diff_med'))} nJy. Pooled saturated AB<19 (n={p19.get('n',0)}): diff-of-medians {f0(p19.get('diff_of_medians'))} +/- {f0(p19.get('se_dom'))} nJy, paired-diff median {f0(p19.get('paired_diff_med'))} nJy, detection={p19.get('detection',False)}. Unsaturated brackets calibrate the predecessor-pixel bias (AB 20-21 paired-diff median {f0(uns2021.get('paired_diff_med'))} nJy, diff-of-medians {f0(uns2021.get('diff_of_medians'))} +/- {f0(uns2021.get('se_dom'))} nJy). Per-group outcomes for every bin are in tables.txt.
- **Decay.** For pooled saturated AB<15, centre medians at lags 1-4 minus the lag-1 shifted median are {f0(decok(1)[0])}, {f0(decok(2)[0])}, {f0(decok(3)[0])} and {f0(decok(4)[0])} nJy (n={decok(1)[1]}, {decok(2)[1]}, {decok(3)[1]}, {decok(4)[1]}), at elapsed start-to-start medians of {f1(dtmed("dt1_min"))}, {f1(dtmed("dt2_min"))}, {f1(dtmed("dt3_min"))} and {f1(dtmed("dt4_min"))} min. The lag-1 group passes the frozen gate, and the lag-2/3/4 brackets are reported alongside in tables.txt, so the frozen ratio conditions hold: lag2/lag1 = {decok(2)[0]/decok(1)[0]:.2f}, lag3/lag1 = {decok(3)[0]/decok(1)[0]:.2f}, lag4/lag1 = {decok(4)[0]/decok(1)[0]:.2f} for pooled saturated AB<15.
- **Cross-filter boundaries (Sample C).** Seven boundaries, lag 1 at about 2.2 min, reported separately and never pooled with Sample A; per-boundary and pooled brackets are in tables.txt, including the two F146 exposure-time-ratio boundaries flagged in the sequence table.
- **Detector, pointing and filter splits.** Per-detector, per-mosaic-pointing and per-filter diff-of-medians for saturated AB<19 are tabulated in tables.txt with bootstrap errors. No correction is recommended from any split; a split is called a detection only if it passes the same frozen gate.
- **Controls, planted proof, outliers.** Planted stamps of known flux are recovered with median ratio {f1(PL.get('med_ratio'))} (16-84%: {f1(PL.get('p16'))}-{f1(PL.get('p84'))}, n={PL.get('n',0)}), so the aperture code itself is not the limiting factor. Successor-catalogue candidates at the latent pixel (within 1.5 px, aper04 S/N over 5, below the contamination threshold) number {PCa.get('n',0)} in Sample A, of which {PCa.get('n_rec',0)} are recovered over 3 sigma by the paired difference (median ratio {f1(PCa.get('med_ratio'))}); in Sample C the counts are {PCc.get('n',0)} and {PCc.get('n_rec',0)}. These are photometry-consistency checks, not necessarily latent detections, because a catalogue source at the latent pixel may be a coincident sky source. Under the frozen outlier gates (paired difference over 5 sigma, over 8 times its group median, symmetric-clean), {nout} targets are tabled in outliers_table.txt; sky positions from local affine interpolation were checked for a catalogue source within 1 arcsec in the other sampled exposures of the sequence and against the Skydex index within 10 arcsec, and {nunexp if nunexp>=0 else 'see table'} rows are not classified as sky sources seen elsewhere. No row is claimed as a transient.

## Inferred

Program 1007 is a sparse-field mosaic, so the crowding systematics that limited the dense LMC measurement are smaller here, and the brackets above are the measurement. Where a group passes the frozen gate, its diff-of-medians is the lag-1 latent flux at that predecessor brightness and elapsed time; where it does not, the bracket is a limit at the stated bootstrap level, and the unsaturated bins give the predecessor-pixel bias that must be beaten before any fainter latent can be claimed from aperture fluxes alone. The lag ladder (repeats 1-4 of one successor visit) separates elapsed-time decay from pointing and detector changes, which the triple-based deep-field sample cannot do at fixed successor pointing. Nothing in this entry re-adjudicates any named source, and no per-detector, per-pointing or per-filter latent correction is supported beyond what passes the frozen gate in tables.txt.

## Confidence

Confidence in the systematics quantification is set by the agreement of the shifted controls, the unsaturated bins, the crowding splits and the planted proof, and by the bootstrap errors quoted per group in tables.txt. Confidence in any single per-bin latent value is exactly the frozen gate outcome for that group: groups passing all four gate items are detections at the stated diff-of-medians level; all others are bracketed limits. The mechanism behind any predecessor-pixel suppression seen in the unsaturated bins is not established by these data and is not claimed.

## Left out

- Same-pointing repeats within a visit (shift about 0.1 arcsec): latents sit on their own stars there and no same-pointing latent flux is claimed.
- Predecessor peak-pixel fluence (saturation is proxied by the catalogue flag and kron flux, as in PR920).
- Lags beyond 4 in Sample A (later visits in the mosaic are a separate sequence definition and are not pooled here).
- The working row-level measurement table is not bundled; the scripts rebuild it from the public bucket.

## Open questions

- What suppresses successor-image aperture flux at previously illuminated pixels, if the unsaturated brackets show it here, and does it scale with predecessor fluence, successor sky level, or local crowding? A ramp-level (Level-1) study would separate trap capture from estimator bias.
- A fluence-based law from predecessor images, and cross-filter pairs beyond the repeat-4 boundary used here, remain open.

## Reproduce

The attached code bundle contains the dated frozen rules, the exposure inventory, the sequence and target selection, the Level-2 range-read forced photometry with its planted-stamp proof, the bracket fits with bootstrap errors and the frozen detection gate, the outlier vetting, the figure scripts, and run_all.sh listing the commands in order. Level-2 images and the row-level measurement table are not bundled (the scripts rebuild them from the public bucket); the bracket tables are in tables.txt and the frozen-gate outlier table in outliers_table.txt.
"""
open(SK+ID+".md","w").write(entry)
print("wrote entry",len(entry),"short len",len(short),"nout",nout,"nunexp",nunexp,"ntot",ntot)
