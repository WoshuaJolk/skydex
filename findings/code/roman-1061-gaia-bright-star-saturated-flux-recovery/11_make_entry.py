import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import json, glob
import numpy as np, pandas as pd
W="work/muse_1061brightflux"; RES=f"{W}/results"
EID="roman-1061-gaia-bright-star-saturated-flux-recovery"
SKD=os.path.join("skydex/muse_1061brightflux",EID); os.makedirs(SKD,exist_ok=True)
def load(n):
    p=os.path.join(RES,n); return pd.read_csv(p,dtype={"source_id":str}) if os.path.exists(p) else pd.DataFrame()
colour=json.load(open(f"{RES}/colour_law_fits.json"))
law=json.load(open(f"{RES}/law_fits.json"))
planted=json.load(open(f"{RES}/planted_test.json"))
gaia=json.load(open(f"{RES}/gaia_counts.json"))
repeat=json.load(open(f"{RES}/repeatability.json"))
R=load("l2_with_ratios.csv"); U=load("unknown_table.csv"); NM=load("near_misses.csv")
ctrl=load("controls_validation.csv"); binned=load("law_binned.csv"); perd=load("per_detector.csv")
nan_core=load("stamp_nan_core.csv"); pdisp=load("dispositions.csv")
shifted=load("l2_shifted_controls.csv")
# tables.txt bundle
parts=[]
for name,df in [("colour_law_fits.csv",None),("law_fits.json",None),("law_binned.csv",binned),("per_detector.csv",perd),
                ("controls_validation.csv",ctrl),("unknown_table.csv",U),("near_misses.csv",NM),
                ("stamp_nan_core.csv",nan_core),("stamp_peak_offsets.csv",load("stamp_peak_offsets.csv"))]:
    parts.append(f"### {name}")
    if name.endswith(".json"):
        parts.append(open(os.path.join(RES,name)).read())
    elif df is not None and len(df):
        parts.append(df.to_csv(index=False).strip())
    parts.append("")
open(os.path.join(SKD,"tables.txt"),"w").write("\n".join(parts))
def fmt(x,d=3):
    try: return f"{float(x):.{d}f}"
    except Exception: return str(x)
# unknown per-filter details
udetails=[]
for _,r in U.iterrows():
    sub=R[(R.source_id==str(r.source_id))&(R.tag=="rep")]
    cells=[]
    for _,s in sub.sort_values("filt").iterrows():
        nc=nan_core[(nan_core.source_id==str(r.source_id))&(nan_core.filt==str(s.filt))&(nan_core.tag=="rep")]
        ncv=float(nc.nan_r733.iloc[0]) if len(nc) else np.nan
        cells.append(f"{s.filt}: R={s.R_rec:.3f}, dm_resid={s.dm_resid:+.2f}, DQ_sat_r7={int(s.dq_sat_r733)}, NaNcore={ncv:.2f}")
    udetails.append(f"- **Gaia DR4 {r.source_id}** (G={r.G:.2f}, BP-RP={r.bp_rp:.2f}; ICRS {r.ra_p:.5f} {r.dec_p:.5f}): " + "; ".join(cells) +
                    f". SIMBAD 5 arcsec: {r.simbad}; Gaia vari_summary: {r.gaia_vari_summary}; Skydex 5 arcsec: {r.skydex}.")
nmdetails=[]
for _,r in NM.iterrows():
    nmdetails.append(f"- Gaia DR4 {r.source_id} (G={r.G:.2f}): gates passed {int(r.n_gates_pass)}/6 (+centre gate: {bool(r.centre_ok)}), max |dm_resid|={r.max_abs_dm_resid:.2f} mag, SIMBAD: {r.simbad}, vari_summary: {str(r.gaia_vari_summary)[:60]}")
lawrows=[]
for f in ("F062","F106","F146","F158","F213"):
    L=law.get(f,{})
    lawrows.append(f"| {f} | {L.get('n','-')} | {fmt(L.get('p'),3)} | {fmt(L.get('q'),3)} | {fmt(L.get('med_Rrec'),3)} | {fmt(L.get('robust_sigma'),3)} |")
colourrows=[]
for f in ("F062","F106","F146","F158","F213"):
    L=colour.get(f,{})
    colourrows.append(f"| {f} | {L.get('n_kept','-')} | {fmt(L.get('a'),3)} | {fmt(L.get('b'),3)} | {fmt(L.get('c'),3)} | {fmt(L.get('rms_kept'),3)} | {fmt(L.get('colour_min'),2)} to {fmt(L.get('colour_max'),2)} |")
ctrlrows=[]
for _,r in ctrl.iterrows():
    ctrlrows.append(f"| {r.filt} | {int(r.n)} | {fmt(r.med_R30,3)} | {fmt(r.robust_sigma_R30,3)} | {int(r.n_sat)} |")
shiftmed=shifted.groupby("filt").F_r30.median().round(0).to_dict() if len(shifted) else {}
try:
    from astropy.time import Time
    mjd=float(Time("2026-10-26T22:00:00",format="isot",scale="utc").mjd)
except Exception:
    mjd=61054.917
entry=f"""---
id: {EID}
name: Gaia-bright-star saturated-flux recovery in Roman program 1061
batch_count: 4
short_description: Recovery law for saturated bright stars in 1061 (5 filters) plus 4 frozen-gate outlier candidates
claim: 'In Roman program 1061 (Abell 3128 field, 108 imaging exposures in F062/F106/F146/F158/F213 on 2026-10-26/27), aperture photometry on the public L2 cal images recovers only a fraction of the Gaia-predicted flux for saturated stars: within the frozen aperture (circle to r=85 px plus the column bleed rectangle), the median recovered/predicted ratio for DQ-saturated bright stars is 0.16 (F062), 0.19 (F106), 0.20 (F146), 0.23 (F158) and 0.48 (F213), while unsaturated controls of G 15.5-19 recover 1.01-1.08 in the same apertures, validating the Gaia-based prediction. Growth curves plateau by r=65-85 px and a half=400 px test on the brightest star finds no additional flux beyond r=85 px, so most of the saturated excess charge is absent from the delivered L2 pixel arrays (saturated cores are also frequently NaN). The per-filter recovery law (dm = p + q*(mag_pred - median)) and per-detector splits are tabulated; catalogue PSF fluxes of saturated stars recover essentially nothing (median ratio about 0.001-0.04 in the bright bins). Four bright stars pass every frozen outlier gate against this law and are listed as UNKNOWN candidates, not identifications; one further frozen-gate survivor was demoted by a dated centre-validity amendment (aperture centred 84 px from the source peak in all filters).'
claim_type: new discovery
status: candidate
kind: saturated-flux-recovery-measurement
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-14'
viewer: figure
images:
  figure: findings/assets/{EID}/fig2_recovery_law.png
  figure_caption: 'Recovered/predicted flux versus Gaia-predicted Roman magnitude per filter for program 1061, with the fitted recovery law; unsaturated controls (predicted mag 15-19, off this scale) recover 1.01-1.08'
  cutouts:
  - src: findings/assets/{EID}/fig1_growth.png
    label: 'Median aperture growth curves for saturated program-1061 bright stars per filter, normalised by the Gaia-predicted flux'
  - src: findings/assets/{EID}/fig2_recovery_law.png
    label: 'Recovered/predicted flux versus Gaia-predicted Roman magnitude per filter, with the fitted law'
  - src: findings/assets/{EID}/fig5_stamps.png
    label: 'L2 stamps (181x181 px): the brightest G<13 star in F158, and UNKNOWN candidate Gaia DR4 4735807210323698048 in F062 (faint) and F146 (saturated); cyan cross is the aperture centre'
  - src: findings/assets/{EID}/fig3_dm_resid.png
    label: 'Residuals from the per-filter recovery law versus Gaia-predicted magnitude'
  - src: findings/assets/{EID}/fig4_per_detector.png
    label: 'Per-detector median law residuals per filter (cell counts in the bundled tables)'
  cutout_label: Roman WFI L2 cal stamps, program 1061
coords:
  ra_deg: 52.679173
  dec_deg: -52.530556
  epoch_mjd: {mjd:.3f}
identifiers:
- Program 1061 field target (52.679173, -52.530556), Abell 3128 field
summary_rows:
- label: searched
  value: 41 Gaia DR4 G<13 stars in footprint
  dim: 108 imaging exposures, 5 filters, 18 detectors, 2026-10-26/27; 600 L2 aperture measurements (bright, mid, controls, one repeat set), 0 fetch failures
- label: recovery law (saturated B+M, median R)
  value: 0.16-0.48 by filter
  dim: 'F062 0.165, F106 0.197, F146 0.197, F158 0.230, F213 0.480; unsaturated controls 1.01-1.08'
- label: UNKNOWN candidates
  value: 4 stars
  dim: pass all frozen outlier gates plus the centre-validity amendment; no Gaia DR4 vari_summary row, no Skydex match within 5 arcsec (index of 2026-12-12), no SIMBAD object within 5 arcsec
- label: planted test
  value: PASS
  dim: clean planted star recovered within 2% at r=30 px; clipped-core planted star with column bleed correctly triggers the growth gate
reproduce:
  command: sh findings/code/{EID}/run_all.sh
  files:
  - path: findings/code/{EID}/tables.txt
    label: 'Bundled tables: colour-law fits, recovery-law fits, binned medians, per-detector splits, control validation, UNKNOWN and near-miss tables, NaN-core and centre-offset diagnostics'
  - path: findings/code/{EID}/RULES.md
    label: 'Frozen rules of 2026-12-13 with dated amendments (M subsample, B stamp size, catalogue bit1 finding, poly NaN fix, centre-validity gate)'
  - path: findings/code/{EID}/run_all.sh
    label: 'Gated sequential pipeline (1 worker, load gate <40, never >=48): audit, WCS timing, Gaia cone and catalogues, planted test, colour law and selection, L2 growth measurement, recovery law, gates and dispositions, figures and this entry'
  - path: findings/code/{EID}/00_audit.py
    label: 'Bucket audit of program 1061 L2/L3/L4 keys and exposure/filter counts'
  - path: findings/code/{EID}/03_wcs_all.py
    label: 'Exposure start times and pointings from _wcs.asdf headers for all 108 imaging exposures'
  - path: findings/code/{EID}/04_gaia_cats.py
    label: 'Gaia DR4 cone (cached), catalogue downloads, per-pointing polynomial sky-to-pixel fits and held-out validation, Gaia-catalogue matching, isolation and displaced-position control'
  - path: findings/code/{EID}/05_plantedtest.py
    label: 'Planted clean and saturated (clipped core plus column bleed) stars through the aperture-growth code'
  - path: findings/code/{EID}/06_law_select.py
    label: 'Gaia-to-Roman colour laws per filter fitted on unsaturated controls only; representative-exposure selection; M subsample seed 1061; control subsample capped at 160'
  - path: findings/code/{EID}/07_l2measure.py
    label: 'L2 range-read cutouts and aperture growth (circles, column/row bleed rectangles, union aperture, DQ counts) for bright, mid and control stars, F158 repeats and shifted-pixel controls; resumable from a partial table'
  - path: findings/code/{EID}/08_analysis.py
    label: 'Recovered/predicted ratios, per-filter recovery-law fits, binned medians, per-detector splits, control validation and F158 repeatability'
  - path: findings/code/{EID}/09_gates_disposition.py
    label: 'Frozen outlier gates; Gaia DR4 vari_summary, Skydex and SIMBAD dispositions for gate candidates and near-misses (canary-gated, failures recorded as NOT_CHECKED)'
  - path: findings/code/{EID}/10_figs_entry.py
    label: 'Figures: growth curves, recovery law, residuals, per-detector splits, example stamps'
  - path: findings/code/{EID}/11_make_entry.py
    label: 'This entry and the bundled tables file'
  - path: findings/code/{EID}/calcut.py
    label: 'HTTP range-read L2 cal cutouts (adapted from the muse_1026brightflux sibling code, provenance in file)'
  - path: findings/code/{EID}/growthlib.py
    label: 'Aperture growth with bleed-excluded annulus background and rectangle apertures (adapted from muse_1026brightflux/growthlib.py, provenance in file)'
credit:
  observed_by: 'NASA Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1061 (Abell 3128 field); data processed and served by the Roman Science Operations Center at STScI (MAST). Gaia DR4 via the ESA Gaia archive TAP service.'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1061, five imaging filters; Gaia DR4 gaiadr4.gaia_source
  release: First public commissioning release; bucket audit 2026-12-13
  usage_rules: Public, non-proprietary data served from the STScI public bucket. Cutouts are derived from the public L2 cal images by HTTP range reads; no full cal files are retained.
known_check:
  date: '2026-12-14'
  sources:
  - 'Gaia DR4 vari_summary by source_id for the 12 gate candidates/near-misses: canary (a vari_rrlyrae source found in vari_summary) OK; first per-star queries returned empty responses from the ESA TAP endpoint and are recorded NOT_CHECKED in the working log; a retry with a single IN-list query returned rows for 4735813051479237888 and 4735754635628632960 only (2 of 12), the other 10 recorded as no row'
  - 'Skydex index (commit a43b032da, 2026-12-12; refresh failed on the analysis host because the skydex_repo mirror is absent there, so the index is as of 2026-12-12): 0 of 12 candidate positions within 5 arcsec'
  - 'SIMBAD via the Harvard TAP mirror (canary cone on Sirius returned rows): 5 arcsec cones for the 12 candidates; matches are TYC/UCAC/HD names for known bright stars (the four UNKNOWN candidates have no SIMBAD object within 5 arcsec)'
  - 'Gaia DR4 cone canary for the sample cone: succeeded in one run (Sirius cone, 5 rows, ESA TAP) and failed with HTTP 503 in others (ESA TAP intermittent on 2026-12-13/14); the cone itself succeeded at ESA TAP (13,794 rows, G<20, r=1.3 deg) and is cached'
---

## Evidence

- **What was searched.** Program 1061 has 108 imaging exposures on disk (F062 36, F106/F146/F158/F213 18 each; 18 detectors each) in nine mosaic pointings visited in pairs, 2026-10-26T21:01 to 2026-10-27T03:48, exposure times 224.5 s (F062), 192.9 s (F106/F158/F213) and 151.8 s (F146), plus 18 grism exposures that this search does not use. Gaia DR4 sources with G<13 in the footprint: 41 (384 within the 1.3-degree cone; 41 with a catalogue match within 2 arcsec). Mid sample G 13-14.5 in footprint: 64 stars, of which a deterministic seed-1061 subsample of 40 was measured (dated amendment in RULES.md). Unsaturated controls: G 15.5-19, isolated, catalogue-matched; colour laws fitted on 173-289 kept controls per filter (below). Displaced-position control (+60 arcsec in Dec): 17 of 384 cone bright stars still match a catalogue row within 2 arcsec, against 41 of 41 footprint bright stars matched at the true position.
- **Rules first.** RULES.md was frozen on 2026-12-13 after the bucket/WCS audit and the Gaia cone count, before any L2 pixel flux, growth curve or ratio was computed. Amendments with dates and reasons are recorded in RULES.md: M subsample cap and uniform B stamp size (counts only); the catalogue image_flags bit1 finding (bit1=1 rows follow the colour relation at 0.03-0.29 mag RMS unclipped, bit1=0 rows scatter by ~1 mag in F062/F146, so bit1 is not used as a saturation cut - L2 DQ bit1 remains the pixel saturation definition); a polynomial NaN bug found and fixed before any L2 result was interpreted (first L2 attempt discarded, stamps deleted); and a centre-validity gate added after the survivor list was seen (see Candidates). The planted test (clean star recovered within 2% at r=30 px; clipped-core star with one-sided column bleed correctly failing r=30 recovery and triggering the growth gate) passed before science measurement.
- **Gaia-predicted flux.** Per filter, mag(Roman catalogue PSF flux) - G = a + b*(BP-RP) + c*(BP-RP)^2 fitted on controls only, two 3-sigma clipping iterations:

| filter | n kept | a | b | c | RMS (mag) | colour range kept |
|---|---|---|---|---|---|---|
{chr(10).join(colourrows)}

- **Measurement.** For each star and filter one representative exposure (earliest with the predicted pixel at least 95 px (bright) / 45 px (mid, controls) from the detector edge; 200 of 205 bright measurements meet the margin, 5 are max-margin fallbacks for one star). L2 cutouts by HTTP range reads; aperture growth in circles to r=85 px, column (|dx|<=3) and row (|dy|<=3) bleed rectangles to L=85 px, and their union; background from a bleed-excluded annulus (70-85 px for bright/mid, 25-38 px for controls). 600 measurements (bright 205, bright F158 repeats 40, mid 195, controls 160), zero fetch failures; 405 shifted-pixel (+-182 px in y) control measurements for bright stars. Polynomial sky-to-pixel transfer validation on held-out exposures: per-filter median error 0.26-0.82 px, 90th percentile <=1.22 px, all detectors.
- **Controls validate the prediction and the aperture.** Control L2 r=30 flux / predicted flux, median (robust sigma) per filter:

| filter | n | median R30 | robust sigma | of which DQ-saturated in r<=7.33 px |
|---|---|---|---|---|
{chr(10).join(ctrlrows)}

Shifted-pixel controls (+-182 px in y, same detector): median r=30 flux per filter {shiftmed} nJy, against bright-star fluxes of order 1e7 nJy, so the aperture false-flux floor is negligible. F158 repeat exposures (same pointing, 40 bright stars): median |difference| of dm between repeats 0.023 mag, robust sigma 0.034 mag.
- **The recovery law.** For DQ-saturated bright+mid measurements (not aperture-limited, colour inside the control range), dm = -2.5log10(F_rec/F_pred) fitted as p + q*(mag_pred - median mag_pred):

| filter | n saturated | p (mag) | q | median R_rec | robust sigma (mag) |
|---|---|---|---|---|---|
{chr(10).join(lawrows)}

Growth curves plateau by r=65-85 px (median F85/F65 = 1.005-1.009 per filter), and bleed rectangles contain less than the circle (median rectY85/circ85 = 0.17-0.44), so the deficit is not flux just outside the frozen aperture. A half=400 px stamp of the brightest star (G=7.63, F158) with a wing-corrected background gives R(380 px) = 0.12 against R(85 px) = 0.10: no substantial flux beyond r=85 px. Saturated core pixels are frequently NaN in the delivered _cal.asdf arrays (median NaN fraction within r<=7.33 px for bright stamps: F062 0.21, F106 0.26, F146 0.47, F158 0.23, F213 0.12; aperture sums treat NaN pixels as zero and the NaN-core table is bundled). The law therefore describes the flux present in the delivered L2 pixels inside the frozen aperture, not the total incident flux. Binned medians (bundled tables) show the transition: median ratio about 0.16-0.31 for predicted magnitudes 8-15 in F062/F106/F146, 0.16-0.37 then about 1.0 above magnitude 14 in F158, and 0.22-0.55 below magnitude 13 then about 1.0 above it in F213. Catalogue PSF fluxes of the same saturated stars are far worse (median catalogue/predicted about 0.001-0.04 in the bright bins). Per-detector median residuals are mostly within +-0.2 mag; detector 11 cells (n=4 per filter) sit at -0.27 to -0.69 mag in F106/F158/F213 with large scatter and are not interpreted (bundled per-detector table gives n for every cell).
- **Caveats on the law.** The linear-in-magnitude form is the frozen approximation; residuals are largest near the saturation transition (predicted mag about 13-15), where the ratio rises steeply to unity. The background annulus at 70-85 px contains PSF wings of the brightest stars (for the G=7.63 star the annulus median exceeds the far-field sky by about 1,190 nJy/px), which biases the largest-radius fluxes of the brightest few stars low by a few percent; the half=400 px check bounds the effect. Gaia BP/RP photometry of the brightest stars (G<10) may itself be less reliable; the law is stated against the Gaia-predicted flux as defined here, and the unsaturated-control validation (ratio 1.01-1.08 at G 15.5-19) bounds the prediction method where it can be checked directly. One bright star in the footprint has no usable colour in a filter (colour-extrapolation flags are in the bundled tables; 9 bright star-filter measurements are colour-extrapolated).

## Candidates

Four stars pass every frozen outlier gate (saturated in at least one filter, inside the control colour range, margin and validity, isolated with no G<15 neighbour within 9.5 arcsec, |dm_resid| >= 0.35 mag and >= 4 robust sigma in at least one filter, same-sign residual >= 0.20 mag in at least two filters, no Gaia DR4 vari_summary row, not flagged VARIABLE, no Skydex match within 5 arcsec) plus the centre-validity amendment (stamp peak within 15 px of centre in at least 3 filters). They are candidates for follow-up (possible eclipsing or otherwise variable stars caught faint in some filters, or unmodelled measurement effects), not identifications:

{chr(10).join(udetails)}

Near-misses (listed in the bundled tables, never promoted): 8 further gate candidates fail exactly the gates noted:

{chr(10).join(nmdetails)}

One additional frozen-gate survivor, Gaia DR4 4735671042680717056 (G=12.79), was demoted by the dated centre-validity amendment: its stamp peak lies 83-85 px from the aperture centre in all five filters (polynomial centre failure on wfi18), so its aperture fluxes do not measure the star. All other frozen-gate survivors have peak offsets <=8.9 px in at least four filters.

## What was not checked

- Gaia DR4 vari_summary: first per-star queries returned empty responses (recorded NOT_CHECKED); the retry IN-list query succeeded and is the result quoted above (canary OK). No other vari_* table was queried for these stars.
- Skydex: the index used is the 2026-12-12 index on the analysis host (commit a43b032da); refreshing it failed there because the skydex_repo mirror is absent on that host. Matches after 2026-12-12 are not excluded.
- SIMBAD was queried through the Harvard TAP mirror with a Sirius-cone canary (rows returned). No other known-object catalogue (VSX, TNS mirror, cool-star catalogues) was queried for the four candidates; their phot_variable_flag in gaiadr4.gaia_source is NON_VARIABLE, which is not a variability exclusion.
- Latent (persistence) images: this entry rests on bright-star measurements in multiple exposures and filters, not on a single-date faint-source claim, so the latent test for claimed faint sources does not apply directly; the F158 repeat measurements (median |dm difference| 0.023 mag) are the repeatability check. No predecessor-exposure latent measurement was made for the four candidates.
- The grism exposures of program 1061, the L3 coadds, and all other programs were not used (scope is 1061 imaging only, by design, to avoid duplication with the all-program bright-star search).
- Saturated charge beyond the half=400 px test on one star, and any flux in pixels the delivered _cal.asdf sets to NaN, cannot be recovered from these products; the law is a statement about delivered pixel flux inside the frozen aperture.
"""
open(os.path.join(SKD,EID+".md"),"w").write(entry)
print("entry written", os.path.join(SKD,EID+".md"), len(entry))
print("tables parts", len(parts))
