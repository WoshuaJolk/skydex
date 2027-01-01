import os, json, numpy as np, pandas as pd
ROOT="the project root"; W=ROOT+"/work/muse_keppersistence/"; SK=ROOT+"/skydex/muse_keppersistence/"
ID="roman-wfi-persistence-kepler-tile-1087-measurement"; AFIG=SK+"assets/"
os.makedirs(AFIG,exist_ok=True)
S=json.load(open(W+"summary_bracket.json"))
def q(s):
    return "'"+str(s).replace("'","''")+"'"
def br(sat,b): return S["bracket"].get(f"{sat}|{b}",{})
def fmt(r):
    if not r or r.get("n",0)==0: return "no clean targets"
    return f"n={r['n']}, diff-of-medians {r['diff_of_medians']:.0f} {(("+/- %.0f nJy (bootstrap)")%r['se_dom']) if r.get("se_dom")==r.get("se_dom") else "nJy (bootstrap error undefined, n<10)"}, paired-diff median {r['paired_diff_med']:.0f} nJy, raw centre median {r['centre_med']:.0f} nJy, shifted median {r['shift_med']:.0f} nJy"
satlt19=S.get("satABlt19",{}); sat1619=S.get("satAB16_19",{}); satlt15=S.get("satABlt15",{})
detected=[k for k,v in S["bracket"].items() if v.get("detection")]
PL=S.get("planted",{}); PC=S.get("poscontrol",{})
ntot=S["counts"]["n_targets"]; nmeas=S["counts"]["n_measurements"]; nquads=S["counts"]["n_quads"]
dec=S.get("decay",{}).get("satABlt19",{}); dec1619=S.get("decay",{}).get("satAB16_19",{})
dtlo=S.get("dt1_lt5",{}); dthi=S.get("dt1_ge5",{})
try:
    O=pd.read_csv(W+"outliers_vetted.csv")
    nout=len(O); nunexp=int((O.classification=="unexplained latent outlier").sum()) if nout else 0
    # classification column may be absent if empty file with headers only handled above
    if nout and "classification" not in O.columns: nunexp=nout
except Exception:
    nout=S.get("n_outliers_amended",0); nunexp=-1
short="Kepler tile 1087 F146 28 s persistence measurement: bracketed lag-1 latents, decay, detector splits"
assert len(short)<=120, len(short)
det_txt = (", ".join(detected).replace("True|","saturated ").replace("False|","unsaturated ") if detected else "no predecessor group")
claim=(f"Measurement only; no new source is claimed. Forced aperture photometry on Level-2 pixels at the exact predecessor detector pixel in the next "
 f"one to three exposures, for {ntot} predecessor targets in {nquads} program-1087 quadruples (Kepler tile, F146 only, 28.46223 s exposures, "
 f"about 2 min cadence, pointing shifts over 60 arcsec per step), measures the short-exposure persistence regime not covered by the published "
 f"297 s and 60 s deep-field law (PR920) or the 66 s LMC measurement, neither of which is re-measured or pooled here. Under the frozen "
 f"detection gate (diff-of-medians and paired-difference medians both positive, diff-of-medians over twice its bootstrap error, and positive on a "
 f"symmetric-clean subset), detected lag-1 groups are: {det_txt}. "
 f"Pooled saturated AB<19 predecessors give {fmt(satlt19)}; saturated AB 16-19 give {fmt(sat1619)}; saturated AB<15 give {fmt(satlt15)}. "
 f"Saturated brackets by brightness are: AB<15 {fmt(br(True,'<15'))}; AB 15-16 {fmt(br(True,'15-16'))}; AB 16-17 {fmt(br(True,'16-17'))}; "
 f"AB 17-18 {fmt(br(True,'17-18'))}; AB 18-19 {fmt(br(True,'18-19'))}. Unsaturated predecessors are the control: "
 f"AB 17-18 {fmt(br(False,'17-18'))}; AB 20-21 {fmt(br(False,'20-21'))}. "
 f"Decay for pooled saturated AB<19 (centre median minus lag-1 shifted median by lag) is lag1 {dec.get('lag1_DOM',float('nan')):.0f} nJy, "
 f"lag2 {dec.get('lag2_DOM',float('nan')):.0f} nJy, lag3 {dec.get('lag3_DOM',float('nan')):.0f} nJy (paired lag2/lag1 median "
 f"{dec.get('paired2_all',float('nan')):.3f}, n={dec.get('n_paired2',0)}; restricted to lag-1 corrected flux over 30 nJy, "
 f"{dec.get('paired2_f1gt30',float('nan')):.3f}, n={dec.get('n_paired2_f1gt30',0)}), reported as a diagnostic unless the lag-1 gate passes for that group. "
 f"Elapsed-time split for saturated AB<19 at lag 1: dt1 under 5 min {fmt(dtlo)}; dt1 at least 5 min {fmt(dthi)}. "
 f"Planted stamps are recovered with median ratio {PL.get('med_ratio',float('nan')):.3f} (n={PL.get('n',0)}). Under the frozen outlier gates "
 f"(symmetric-clean), {nout} transient-like latent outliers are tabled and {nunexp} remain unexplained after same-sky and Skydex-index checks; "
 f"none is claimed as a transient, and no per-detector latent correction is supported unless the per-detector brackets in the tables support one.")
files=[
 ("run_all.sh","Commands in the order they were run"),
 ("run_gated.sh","Load-gated single-worker launcher (waits while 1-min load is at least 40, never starts at 48 or above)"),
 ("RULES.md","Frozen dated rules (2026-12-13), written before any successor flux was measured"),
 ("01_inventory.py","Exposure inventory for program 1087 (pointings, gaps, shifts; F146 only)"),
 ("02_select.py","Quadruple and target selection from Level-4 catalogues by HTTP range reads"),
 ("03_measure.py","Forced Level-2 aperture photometry at predecessor pixels, lags 1-3, shifted controls"),
 ("03b_planted.py","Standalone planted-stamp proof of the aperture photometry"),
 ("04_bracket.py","Bracket estimators, bootstrap errors, detection gate, decay, per-detector and elapsed-time splits, outlier prelim table"),
 ("05_outliers.py","Same-sky (local catalogue interpolation) and Skydex-index vetting of latent outliers"),
 ("06_fig.py","Main bracket figure and pixel-stamp figure"),
 ("07_entry.py","Generator of this entry"),
 ("calio.py","HTTP range reader for Level-2 cal images (pattern copied from the published deep-field and LMC measurements)"),
 ("catread.py","HTTP range reader for Level-4 catalogue columns (pattern copied from the project LMC light-curve code)"),
]
assets=[("persistence_kep1087.png","Main figure: saturated and unsaturated brackets by brightness, decay diagnostic by lag, per-detector brackets"),
        ("latent_stamps.png","Pixel stamps at predecessor pixels for the six strongest paired-difference saturated targets (one per quadruple)"),
        ("tables.txt","Measurement tables: brackets, decay, per-detector splits, controls, planted proof"),
        ("bracket_tables.txt","Same bracket tables as tables.txt (bundled under both names used by the scripts)"),
        ("outliers_table.txt","Frozen-gate latent outlier table with same-sky and Skydex checks")]
rep_files="\n".join(f"  - path: findings/code/{ID}/{n}\n    label: {q(l)}" for n,l in files)
rep_files+="\n"+"\n".join(f"  - path: findings/assets/{ID}/{n}\n    label: {q(l)}" for n,l in assets)
def row_dom(lab,r):
    if not r or r.get("n",0)==0: return (lab,"no clean targets","")
    return (lab,f"diff-of-medians {r['diff_of_medians']:.0f} +/- {r['se_dom']:.0f} nJy, paired-diff median {r['paired_diff_med']:.0f} nJy (n={r['n']})",f"raw centre median {r['centre_med']:.0f} nJy vs shifted median {r['shift_med']:.0f} nJy; detection gate: {r.get('detection')}")
rows=[
 ("Searched",f"{nquads} program-1087 quadruples, F146 only, {ntot} predecessor targets","28.46223 s exposures; shifts over 60 arcsec per step; all 18 detectors in rotating blocks including wfi06"),
 row_dom("Lag-1 pooled saturated AB<19",satlt19),
 row_dom("Lag-1 saturated AB<15",satlt15),
 row_dom("Lag-1 saturated AB 16-19",sat1619),
 ("Decay (saturated AB<19, diagnostic)",f"centre DOM lag1 {dec.get('lag1_DOM',float('nan')):.0f} nJy, lag2 {dec.get('lag2_DOM',float('nan')):.0f} nJy, lag3 {dec.get('lag3_DOM',float('nan')):.0f} nJy; paired lag2/lag1 {dec.get('paired2_all',float('nan')):.3f} (n={dec.get('n_paired2',0)})","Ratio claimed only where the lag-1 detection gate passes; see tables"),
 row_dom("Elapsed-time split dt1>=5min saturated AB<19",dthi),
 ("Controls",f"Planted stamps median {PL.get('med_ratio',float('nan')):.3f} (n={PL.get('n',0)}); catalogue candidates at pixel {PC.get('n_rec',0)}/{PC.get('n',0)} recovered over 3 sigma in corrected flux","Shifted controls and unsaturated bins are tabulated in tables.txt"),
 ("Latent outliers (frozen gates)",f"{nout} tabled; {nunexp} unexplained after same-sky/Skydex checks; none claimed","Outliers tabled only as measurements at latent pixels, not transient candidates"),
]
sr="\n".join(f"- label: {q(a)}\n  value: {q(b)}\n  dim: {q(c)}" for a,b,c in rows)
entry=f"""---
id: {ID}
name: 'Roman WFI persistence in the Kepler tile (program 1087, F146): a 28 s bracketed latent measurement'
short_description: {q(short)}
claim: {q(claim)}
claim_type: measurement
status: candidate
kind: kepler1087-persistence-latent-measurement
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
    label: 'Pixel stamps for the six strongest paired-difference saturated targets in program 1087 (one per quadruple): predecessor exposure, lag-1 centre (predecessor pixel), lag-1 shifted control (+37,-29 px), lag-2 centre. Cyan cross = measured pixel centre.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/persistence_kep1087.png
  figure_caption: 'Top left: saturated lag-1 estimator bracket by predecessor brightness in program 1087 (diff-of-medians with bootstrap errors, paired-diff medians, raw centre medians). Top right: saturated AB<19 centre-minus-shifted medians by lag. Bottom left: per-detector diff-of-medians for saturated AB<19 predecessors. Bottom right: unsaturated control brackets by brightness.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1087
summary_rows:
{sr}
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087 (Kepler tile, F146); data processed and served by the Roman Science Operations Center at STScI (MAST), from the public bucket.'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: 'Kepler tile 1087 at 28 s: lag-1 latent brackets by brightness and detector from forced photometry at predecessor pixels, with shifted-position controls'
reproduce:
  command: 'sh findings/code/{ID}/run_all.sh'
  files:
{rep_files}
---

## Evidence

This entry measures persistence in the 28.46223 s exposure regime of program 1087 (Kepler tile, F146 only), which neither the published deep-field decay law for programs 1084 and 1049 (297 s and 60 s, PR920, Skydex roman-wfi-persistence-decay-law) nor the 66 s LMC measurement (programs 1006/1018) covers. No target, exposure, or number from those entries is re-measured or pooled here. The method is the same forced Level-2 aperture photometry at the exact predecessor pixel, with the estimator lessons of the LMC entry applied from the start (clipped-mean annulus sky, per-target paired differences against shifted controls, and bracketed group estimators with a frozen detection gate), stated in the dated frozen rules before any successor flux was measured. The sparse Kepler field is the favourable case relative to the dense LMC bar: shifted controls and unsaturated bins show whether the bracket is clean here.

## Measured

- **Sample (frozen before measuring).** Sixteen quadruples of four consecutive program-1087 exposures (all F146, all 28.46223 s, gaps under 15 min and pointing shifts over 60 arcsec per step), taken at evenly spaced positions in the greedy non-overlapping qualifying list for date spread, in rotating detector blocks of six so all 18 detectors including wfi06 are sampled. Predecessor targets are isolated Level-4 catalogue sources in seven AB(kron) bins below 21, at most 10 per bin/detector/quadruple by seeded shuffle: {ntot} targets, {nmeas} forced measurements (centre at lags 1-3 plus two shifted controls at lag 1). Contamination (a bright successor catalogue source at the latent pixel) and DQ exclusions follow the frozen rules; flagged rows are kept in the working tables and excluded from fits.
- **Lag-1 brackets by brightness.** Saturated predecessors, AB<15: {fmt(br(True,'<15'))}. AB 15-16: {fmt(br(True,'15-16'))}. AB 16-17: {fmt(br(True,'16-17'))}. AB 17-18: {fmt(br(True,'17-18'))}. AB 18-19: {fmt(br(True,'18-19'))}. Pooled saturated AB<19: {fmt(satlt19)}. Pooled saturated AB 16-19: {fmt(sat1619)}. Unsaturated controls: AB 17-18 {fmt(br(False,'17-18'))}; AB 20-21 {fmt(br(False,'20-21'))}. Detected groups under the frozen gate (diff-of-medians and paired-diff median positive, diff-of-medians over twice its bootstrap error, symmetric-clean diff-of-medians positive): {det_txt}. Groups failing the gate are bracketed limits, not detections. Latent fractions implied by the diff-of-medians and the group median predecessor kron flux are tabulated in tables.txt.
- **Decay and elapsed time.** For pooled saturated AB<19 predecessors the centre-median-minus-lag-1-shifted-median values are lag1 {dec.get('lag1_DOM',float('nan')):.0f} nJy (n={dec.get('lag1_n',0)}), lag2 {dec.get('lag2_DOM',float('nan')):.0f} nJy (n={dec.get('lag2_n',0)}), lag3 {dec.get('lag3_DOM',float('nan')):.0f} nJy (n={dec.get('lag3_n',0)}), with paired per-target lag2/lag1 median {dec.get('paired2_all',float('nan')):.3f} (n={dec.get('n_paired2',0)}) and {dec.get('paired2_f1gt30',float('nan')):.3f} restricted to lag-1 corrected flux over 30 nJy (n={dec.get('n_paired2_f1gt30',0)}). Lag-count decay is interpreted jointly with the frozen elapsed-time split at lag 1 (dt1 under 5 min: {fmt(dtlo)}; dt1 at least 5 min: {fmt(dthi)}), the sampled quadruples all have dt1 under 5 min (1.3-2.7 min in quads.csv), so the frozen dt1 at-least-5-min split is empty in this sample and lag-count and elapsed time are confounded at lag 1 here; per-lag elapsed gaps are recorded in quads.csv (one quadruple has a 16.5 min lag-3 step). No decay ratio is claimed for a group whose lag-1 gate fails.
- **Per-detector brackets.** Per-detector lag-1 diff-of-medians for saturated AB<19 (and the AB 16-19 subrange) for all 18 detectors are tabulated in tables.txt with bootstrap errors and counts; detectors with no clean saturated targets in the sampled rotation say so. No per-detector correction is recommended in the claim unless those brackets jointly support one, and the figure shows the AB<19 per-detector brackets directly.
- **Controls, planted proof, outliers.** Planted stamps of known flux added to successor images are recovered with median ratio {PL.get('med_ratio',float('nan')):.3f} (16-84%: {PL.get('p16',float('nan')):.2f}-{PL.get('p84',float('nan')):.2f}, n={PL.get('n',0)}). Successor-catalogue candidates at the latent pixel within 1.5 px, aper04 S/N over 5 and below the contamination threshold, number {PC.get('n',0)}, of which {PC.get('n_rec',0)} are recovered over 3 sigma in corrected flux (median pixel/catalogue ratio {PC.get('med_ratio',float('nan')):.2f}); this is a photometry-consistency check. Under the frozen outlier gates (corrected flux over 5 sigma, over 8 times its saturation-by-brightness group median, DQ-clean and symmetric-clean), {nout} targets are tabled in outliers_table.txt; each was checked for a catalogue source within 1 arcsec in the other sampled exposures of its quadruple (same-sky check, sky positions by local catalogue affine interpolation) and against the Skydex index within 10 arcsec, and {nunexp} rows are not classified as sky sources seen elsewhere. No row is claimed as a transient and no new source is claimed from the outlier table.

## Inferred

At 28 s the predecessor fluence in unsaturated pixels is about a tenth of the 297 s deep-field exposures and about half of the 66 s LMC exposures, while saturated pixels reach the same full well regardless of exposure time; the saturated brackets and their implied fractions in tables.txt therefore test whether the latent tracks total flux or peak fluence in the saturated regime, within the bootstrap errors quoted. In this sparse field the shifted controls are the operative systematics check: to the extent they centre on zero (tabulated in tables.txt), a positive saturated bracket that passes the frozen gate can be used directly as the short-exposure latent, and a bracket centred on zero is a genuine short-exposure limit rather than a crowding artefact. The predecessor-pixel latent test required for single-visit sources in programs using 1087-class short F146 sequences should use the lag-1 bracket for the predecessor brightness class concerned, not the 297 s fraction scaled by exposure time alone.

## Confidence

Confidence in the bracket systematics is set by the shifted and unsaturated controls and by the bootstrap errors per group (both tabulated), and in the photometry code by the planted stamps. Confidence in any individual per-detector value is low where counts are small; the tables give n per detector so that this is visible. Saturation is proxied by the catalogue image flag and kron brightness, as in PR920; a peak-pixel fluence law is left out below.

## Left out

- A per-filter split: program 1087 is F146 only, so no filter dependence can be measured here (stated explicitly, not fitted).
- Predecessor peak-pixel fluence (saturation is proxied by flag and kron flux).
- Cross-filter predecessor/successor pairs (there are none in program 1087).
- Elapsed-time decay beyond the frozen dt1 split: in the sampled quadruples every dt1 is under 5 min, so that split is empty at lag 1 and any stronger elapsed-time law would need a dedicated long-gap sample.
- The working row-level measurement table is not bundled; the scripts rebuild it from the public bucket (Level-2 and Level-4 range reads).

## Open questions

- Does the saturated latent at 28 s match the PR920 60 s absolute level (fluence-capped) or scale down with exposure time (flux-proportional)? The AB<15 and AB 16-19 brackets here, with their fractions, are the discriminating numbers.
- A fluence-based law from predecessor images, and long-gap (10 min class) successors as a primary elapsed-time sample, remain open.

## Reproduce

The attached code bundle contains the dated frozen rules, the exposure inventory, the quadruple and target selection, the Level-2 range-read forced photometry with its planted-stamp proof, the bracket fits with bootstrap errors, the outlier vetting, the figure scripts, and run_all.sh listing the commands in order. Level-2 images and the row-level measurement table are not bundled; the scripts rebuild them from the public bucket. Tables are in tables.txt and bracket_tables.txt, and the frozen-gate outlier table is in outliers_table.txt.
"""
open(SK+ID+".md","w").write(entry)
print("wrote entry",len(entry),"short len",len(short),"nout",nout,"nunexp",nunexp,"detected",detected)
