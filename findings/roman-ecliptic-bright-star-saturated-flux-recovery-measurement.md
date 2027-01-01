---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-ecliptic-bright-star-saturated-flux-recovery-measurement
name: "Saturated-flux recovery for bright G<13 Gaia stars in Roman ecliptic programs 1020 and 1083"
batch_count: 332
short_description: "Catalogue vs Gaia-predicted flux and wing recovery for saturated G<13 stars in Roman fields 1020/1083"
claim: "Measurement, not a candidate list. For Gaia DR4 stars brighter than G=13 in Roman commissioning programs 1020 and 1083 (the ecliptic fields; 366 exposures), the Level-4 catalogue flux is compared with the flux predicted from Gaia (G plus a per-filter quadratic colour term in BP-RP fitted on unsaturated controls in the same data). Pooled bright residual (measured minus predicted AB, positive = flux missing): 1020 [not measured]; 1083 [not measured]. Of 5447 bright star-filter combinations (1114 sources), categories are COLOUR-EXTRAPOLATED 629, FLUX-LOSS-OUTLIER 1383, INSUFFICIENT-EPOCHS 2810, INTERMEDIATE 434, RECOVERED 191. Capped Level-2 pixel vetting (wing fits on 18 of 30 subjects) gives median log10(wing/catalogue) +0.646 dex for the subjects and -0.056 dex for unsaturated pixel controls (n=89); planted-saturation pixel controls give -0.045 dex (n=89). 1383 bright star-filter rows pass the frozen outlier gate. No source is claimed: every subject is a catalogued Gaia star."
claim_type: measurement
status: candidate
kind: ecliptic-bright-star-saturated-flux-recovery-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/fig_resid_onset.png
    label: "Star-filter residual (measured minus Gaia-predicted AB) vs Gaia G, by filter. Left: unsaturated fit controls. Right: bright G<13 sample. Dashed: +/-0.10 mag; dotted: +/-0.20 mag."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/fig_cells.png
  figure_caption: "Pooled (program, filter) median bright residuals with MAD bars (+ = catalogue flux missing relative to the Gaia prediction); faint points are the per-(program, subfield, filter) cell medians, tabulated in full in the bundle."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI programs 1020 and 1083 (ecliptic fields), all 366 exposures in the release visit index
- Gaia DR4 (gaiadr4.gaia_source), bright sample phot_g_mean_mag < 13.0 (2964 unique sources in the clustered cones)
- Distinct from the sibling brightflux measurements in programs 1007 and 1026 (different fields; this entry covers 1020/1083 only)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1020 and 1083, public products via STScI MAST (Level-4 catalogues by column range reads; Level-2 cal pixels for the capped pixel vet)"
reproduce:
  command: "sh findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/run_all.sh"
  files:
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/run_all.sh
    label: "Gated pipeline in order (load gate, audit, Gaia pull, matching, prediction, summary, pixel vet, figures, entry build)"
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/common.py
    label: "Remote parquet column reads, Gaia TAP, proper-motion propagation"
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/calcut.py
    label: "L2 cal pixel cutouts by HTTP range requests (adapted from the project's remote-cutout helper)"
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/00_audit.py
    label: "Exposure/subfield inventory, Gaia DR4 canary, dedup check, schema audit"
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/00b_gaia_extra.py
    label: "Clustered Gaia DR4 cones (G<19) covering all subfields including the 503-failed cones of step 00"
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/01_match.py
    label: "Gaia-to-L4 matching per exposure/detector (1.5 arcsec, PM-propagated) plus displaced-position control matches"
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/02_predict.py
    label: "Per-filter colour-term fits on unsaturated controls, star-filter residuals, frozen categories, onset, controls, planted gate test, pixel subjects"
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/02b_control_clean.py
    label: "Clean-detection control evaluation (Amendment A3): identical gates on fit-quality detections only"
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/03_summary.py
    label: "Per-subfield/filter residual cells, pooled cells, subfield-parity split, summary numbers"
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/04_pixel.py
    label: "Capped Level-2 pixel vet: radial-profile wing fits for gated outliers and a subsample, with pixel controls/planted/scrambles in those cells"
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/05_figures.py
    label: "Residual onset vs Gaia G and per-cell residual figures"
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/06_entry.py
    label: "This entry and the tables bundle, numbers read from the measured tables"
  - path: findings/code/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/RULES.md
    label: "Frozen rules dated 2026-12-13 with Amendment A1 (same date, before any flux ratio)"
  - path: findings/assets/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/fig_resid_onset.png
    label: "Star-filter residual vs Gaia G by filter, fit controls (left) and bright G<13 sample (right); dashed lines at +/-0.10 mag, dotted at +/-0.20 mag"
  - path: findings/assets/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/fig_cells.png
    label: "Per-(program, subfield, filter) median bright residual with MAD bars"
  - path: findings/assets/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/tables_bundle.txt
    label: "Frozen rules with amendment, audit, Gaia query logs, fit results, onset, controls, planted test, per-cell tables, summary numbers"
  - path: findings/assets/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/outliers.csv
    label: "Bright star-filter rows passing the frozen outlier gate (Amendment A1.5)"
  data_inputs: "Public STScI bucket roman/public/1020 and 1083 Level-4 _cat.parquet (remote column reads) and Level-2 _cal.asdf (range-read cutouts for the pixel vet only), the release visit index in the project repository, and Gaia DR4 via the ESA TAP archive (queries logged in the bundle). Frozen rules and Amendment A1 dated 2026-12-13 in the bundle; A1 was written after bookkeeping counts only (Gaia source counts and seven HTTP-503 cone failures) and before any flux ratio existed."
summary_rows:
- label: "Bright sample"
  value: "2964 Gaia G<13 sources in the clustered cones; 5447 star-filter combinations with residuals or labelled exclusions"
  dim: "Matched within 1.5 arcsec after proper-motion propagation; no catalogue flag vetoes on bright rows; colour-extrapolated and insufficient-epoch rows labelled, not dropped from counts"
- label: "Colour-term calibration (unsaturated controls)"
  value: "f062: sigma 0.031 mag, n=1025, valid=True; f087: sigma 0.026 mag, n=733, valid=True; f106: sigma 0.030 mag, n=713, valid=True; f129: sigma 0.035 mag, n=700, valid=True; f146: sigma nan mag, n=1, valid=False; f158: sigma 0.049 mag, n=911, valid=True; f184: sigma 0.055 mag, n=1833, valid=True; f213: sigma 0.060 mag, n=2544, valid=True"
  dim: "Per-filter quadratic in BP-RP fitted on G 16.5-19 controls (S/N>50, isolated, saturated-bit clear); a filter needs >=100 fit stars and sigma <=0.06 mag to be calibrated"
- label: "Pooled bright residual"
  value: "1020 [not measured]; 1083 [not measured]"
  dim: "Positive residual = catalogue flux missing relative to prediction. Per-filter and per-cell values are in the bundle and figures"
- label: "Controls and planted test"
  value: "Identical gate on non-bright samples: fit_sample n=22248 loss=1551 excess=271; G13_15 n=15658 loss=1605 excess=13; G15_16.5 n=29553 loss=1553 excess=360. Clean-detection fit-sample control (Amendment A3, same gates on fit-quality detections only): f062 loss 141/1384 (0.102); f087 loss 99/913 (0.108); f106 loss 74/852 (0.087); f129 loss 78/840 (0.093); f158 loss 40/1040 (0.038); f184 loss 53/2088 (0.025); f213 loss 3/2723 (0.001) Planted +0.30 mag recovery (residual gates): f062 0.89; f087 0.98; f106 0.99; f129 0.98; f158 0.85; f184 0.67; f213 0.46"
  dim: "Onset by G bin (bundle): f062: G<13 +4.593 mag (out 0.27), G[13,15) -0.014 mag (out 0.00), G[15,16.5) -0.020 mag (out 0.00), G[16.5,19] -0.017 mag (out 0.00); f087: G<13 +4.190 mag (out 0.18), G[13,15) +0.001 mag (out 0.00), G[15,16.5) -0.001 mag (out 0.00), G[16.5,19] -0.005 mag (out 0.00); f106: G<13 +5.789 mag (out 0.32), G[13,15) +0.028 mag (out 0.00), G[15,16.5) +0.002 mag (out 0.00), G[16.5,19] -0.008 mag (out 0.00); f129: G<13 +5.358 mag (out 0.25), G[13,15) +0.018 mag (out 0.00), G[15,16.5) -0.000 mag (out 0.00), G[16.5,19] -0.006 mag (out 0.00); f146: G[16.5,19] +0.000 mag (out 0.00); f158: G<13 +5.481 mag (out 0.34), G[13,15) +0.066 mag (out 0.00), G[15,16.5) +0.007 mag (out 0.00), G[16.5,19] -0.016 mag (out 0.00); f184: G<13 +2.554 mag (out 0.21), G[13,15) +0.040 mag (out 0.00), G[15,16.5) +0.015 mag (out 0.00), G[16.5,19] +0.001 mag (out 0.00); f213: G<13 +2.536 mag (out 0.33), G[13,15) +0.026 mag (out 0.00), G[15,16.5) -0.011 mag (out 0.00), G[16.5,19] -0.023 mag (out 0.00)"
- label: "Pixel vet (capped, Level-2 wings)"
  value: "18/30 subject wing fits OK; subjects median log10(wing/catalogue) +0.646 dex; unsaturated pixel controls -0.056 dex (n=89); planted-core pixel controls -0.045 dex (n=89)"
  dim: "Radial-profile wing fit (annuli 3-15 px) in the subject cells only; pixel verdicts confirm or question the saturation reading and never move rows in or out of the outlier table"
- label: "Outlier gate"
  value: "1383 bright star-filter rows pass"
  dim: "Gate (Amendment A1.5): |resid| beyond max(0.20 mag, 5 sigma_filter), aper02 agreeing, replicated across subfields or detection halves"
---

# Saturated-flux recovery for bright Gaia stars in Roman ecliptic fields 1020/1083

Measurement only. No candidate is claimed. The question is whether the
Level-4 catalogue flux of stars bright enough to saturate Roman WFI cores
(Gaia G<13) still recovers their total flux, per subfield and filter, judged
against the flux predicted from Gaia itself, with unsaturated controls
setting the prediction's zero point and scatter, and with an independent
Level-2 pixel check (PSF-wing fits) on a capped subset.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any flux ratio existed for
this task; Amendment A1 (same date, bundle) replaced the original
full-sample pixel estimator with the catalogue-level primary measurement
plus the capped pixel vet, after bookkeeping showed 2,182 unique G<13
sources in the cones — too many for per-star pixel fits at one worker —
and before any residual was computed. Subfields are the distinct pointings
of programs 1020 and 1083 (55 dither-level
clusters). Gaia DR4 positions are propagated by proper motion to each
exposure epoch and matched to Level-4 rows within 1.5 arcsec, with no
catalogue-flag vetoes on bright rows. The prediction per filter is
G + a + b*(BP-RP) + c2*(BP-RP)^2 fitted on unsaturated controls
(G 16.5-19, S/N>50, neighbour beyond 3 arcsec, saturated bit clear) in the
same data; filters failing the frozen validity gate (at least 100 fit
stars, scatter at most 0.06 mag) are NOT_CALIBRATED and table no outliers.
Residuals are per star x filter medians over detections, with a secondary
aper02 residual and a replication requirement across subfields or
detection halves.

## Measured

Calibration by filter: f062: sigma 0.031 mag, n=1025, valid=True; f087: sigma 0.026 mag, n=733, valid=True; f106: sigma 0.030 mag, n=713, valid=True; f129: sigma 0.035 mag, n=700, valid=True; f146: sigma nan mag, n=1, valid=False; f158: sigma 0.049 mag, n=911, valid=True; f184: sigma 0.055 mag, n=1833, valid=True; f213: sigma 0.060 mag, n=2544, valid=True. Pooled bright residuals: 1020
[not measured]; 1083 [not measured]. The onset
curve (median residual and outlier fraction by Gaia G bin, per filter) is:
f062: G<13 +4.593 mag (out 0.27), G[13,15) -0.014 mag (out 0.00), G[15,16.5) -0.020 mag (out 0.00), G[16.5,19] -0.017 mag (out 0.00); f087: G<13 +4.190 mag (out 0.18), G[13,15) +0.001 mag (out 0.00), G[15,16.5) -0.001 mag (out 0.00), G[16.5,19] -0.005 mag (out 0.00); f106: G<13 +5.789 mag (out 0.32), G[13,15) +0.028 mag (out 0.00), G[15,16.5) +0.002 mag (out 0.00), G[16.5,19] -0.008 mag (out 0.00); f129: G<13 +5.358 mag (out 0.25), G[13,15) +0.018 mag (out 0.00), G[15,16.5) -0.000 mag (out 0.00), G[16.5,19] -0.006 mag (out 0.00); f146: G[16.5,19] +0.000 mag (out 0.00); f158: G<13 +5.481 mag (out 0.34), G[13,15) +0.066 mag (out 0.00), G[15,16.5) +0.007 mag (out 0.00), G[16.5,19] -0.016 mag (out 0.00); f184: G<13 +2.554 mag (out 0.21), G[13,15) +0.040 mag (out 0.00), G[15,16.5) +0.015 mag (out 0.00), G[16.5,19] +0.001 mag (out 0.00); f213: G<13 +2.536 mag (out 0.33), G[13,15) +0.026 mag (out 0.00), G[15,16.5) -0.011 mag (out 0.00), G[16.5,19] -0.023 mag (out 0.00). The identical frozen gate applied to non-bright samples
gives the false-outlier rates: fit_sample n=22248 loss=1551 excess=271; G13_15 n=15658 loss=1605 excess=13; G15_16.5 n=29553 loss=1553 excess=360. Clean-detection fit-sample control (Amendment A3, same gates on fit-quality detections only): f062 loss 141/1384 (0.102); f087 loss 99/913 (0.108); f106 loss 74/852 (0.087); f129 loss 78/840 (0.093); f158 loss 40/1040 (0.038); f184 loss 53/2088 (0.025); f213 loss 3/2723 (0.001) The planted test (adding known
magnitude offsets to fit-sample stars and re-running the gate) recovers a
+0.30 mag planted loss at fractions: f062 0.89; f087 0.98; f106 0.99; f129 0.98; f158 0.85; f184 0.67; f213 0.46 (residual gates only;
replication is a property of the real detections). The capped pixel vet
re-fits the subjects' wings in Level-2 pixels: 18 of 30
subject fits converge, median log10(wing/catalogue)
+0.646 dex, against -0.056 dex for unsaturated pixel
controls in the same cells (n=89) and -0.045 dex when the inner 6 px of those
controls are masked as planted saturation (n=89). Displaced
catalogue-position matches (shifted +60 arcsec) and the BP-RP scramble
refit are in the bundle; both are background-level controls; see the bundle
tables for their counts.

## Per subfield/filter cells

- 1020 sub0 f062: n_det=20 sources=20 med_resid=+5.3393 MADsig=2.2279 satbit=1.00 missing_pairs=43
- 1020 sub0 f087: n_det=19 sources=19 med_resid=+5.4039 MADsig=1.2893 satbit=1.00 missing_pairs=44
- 1020 sub0 f106: n_det=18 sources=18 med_resid=+4.4996 MADsig=0.6643 satbit=1.00 missing_pairs=44
- 1020 sub0 f129: n_det=15 sources=15 med_resid=+7.4346 MADsig=0.3471 satbit=1.00 missing_pairs=48
- 1020 sub0 f158: n_det=19 sources=19 med_resid=+5.6864 MADsig=1.6113 satbit=1.00 missing_pairs=43
- 1020 sub0 f184: n_det=17 sources=17 med_resid=+6.4142 MADsig=0.5544 satbit=1.00 missing_pairs=46
- 1020 sub0 f213: n_det=20 sources=20 med_resid=+2.3898 MADsig=1.9083 satbit=1.00 missing_pairs=43
- 1020 sub1 f062: n_det=12 sources=12 med_resid=+2.6765 MADsig=3.3091 satbit=1.00 missing_pairs=49
- 1020 sub1 f087: n_det=14 sources=14 med_resid=+5.2645 MADsig=3.3824 satbit=1.00 missing_pairs=47
- 1020 sub1 f106: n_det=11 sources=11 med_resid=+6.3617 MADsig=1.0534 satbit=1.00 missing_pairs=50
- 1020 sub1 f129: n_det=13 sources=13 med_resid=+2.7279 MADsig=0.9201 satbit=1.00 missing_pairs=48
- 1020 sub1 f158: n_det=11 sources=11 med_resid=+4.7311 MADsig=3.0392 satbit=1.00 missing_pairs=50
- 1020 sub1 f184: n_det=14 sources=14 med_resid=+2.6455 MADsig=2.9997 satbit=1.00 missing_pairs=47
- 1020 sub1 f213: n_det=15 sources=15 med_resid=+2.4767 MADsig=3.5706 satbit=1.00 missing_pairs=46
- 1020 sub2 f062: n_det=16 sources=16 med_resid=+7.8047 MADsig=0.3931 satbit=1.00 missing_pairs=49
- 1020 sub2 f087: n_det=24 sources=24 med_resid=+5.7283 MADsig=1.7566 satbit=1.00 missing_pairs=41
- 1020 sub2 f106: n_det=24 sources=24 med_resid=+3.3775 MADsig=2.2661 satbit=1.00 missing_pairs=41
- 1020 sub2 f129: n_det=24 sources=24 med_resid=+4.6995 MADsig=2.5683 satbit=1.00 missing_pairs=41
- 1020 sub2 f158: n_det=24 sources=24 med_resid=+3.3540 MADsig=1.8978 satbit=1.00 missing_pairs=41
- 1020 sub2 f184: n_det=24 sources=24 med_resid=+5.8881 MADsig=0.6199 satbit=1.00 missing_pairs=41
- 1020 sub2 f213: n_det=24 sources=24 med_resid=+1.2806 MADsig=1.7784 satbit=1.00 missing_pairs=41
- 1020 sub3 f062: n_det=18 sources=18 med_resid=+2.9551 MADsig=4.2082 satbit=1.00 missing_pairs=46
- 1020 sub3 f087: n_det=21 sources=21 med_resid=+1.0406 MADsig=1.8830 satbit=1.00 missing_pairs=43
- 1020 sub3 f106: n_det=23 sources=23 med_resid=+4.5017 MADsig=4.6014 satbit=1.00 missing_pairs=41
- 1020 sub3 f129: n_det=23 sources=23 med_resid=+4.5369 MADsig=3.4737 satbit=1.00 missing_pairs=41
- 1020 sub3 f158: n_det=22 sources=22 med_resid=+4.2252 MADsig=3.5186 satbit=1.00 missing_pairs=42
- 1020 sub3 f184: n_det=25 sources=25 med_resid=+2.1430 MADsig=3.1121 satbit=1.00 missing_pairs=39
- 1020 sub3 f213: n_det=25 sources=25 med_resid=+0.1228 MADsig=0.2887 satbit=1.00 missing_pairs=39
- 1020 sub4 f062: n_det=13 sources=13 med_resid=+3.1410 MADsig=4.7966 satbit=1.00 missing_pairs=31
- 1020 sub4 f087: n_det=13 sources=13 med_resid=+4.1972 MADsig=3.9212 satbit=1.00 missing_pairs=31
- 1020 sub4 f106: n_det=13 sources=13 med_resid=+6.8282 MADsig=0.6499 satbit=1.00 missing_pairs=31
- 1020 sub4 f129: n_det=14 sources=14 med_resid=+6.2286 MADsig=1.0779 satbit=1.00 missing_pairs=30
- 1020 sub4 f158: n_det=15 sources=15 med_resid=+6.2506 MADsig=1.1244 satbit=1.00 missing_pairs=29
- 1020 sub4 f184: n_det=15 sources=15 med_resid=+0.1011 MADsig=0.1259 satbit=1.00 missing_pairs=29
- 1020 sub4 f213: n_det=15 sources=15 med_resid=+2.6397 MADsig=3.8575 satbit=0.93 missing_pairs=29
- 1020 sub5 f062: n_det=13 sources=13 med_resid=+5.2591 MADsig=3.6304 satbit=1.00 missing_pairs=32
- 1020 sub5 f087: n_det=13 sources=13 med_resid=+6.3430 MADsig=0.7653 satbit=1.00 missing_pairs=32
- 1020 sub5 f106: n_det=14 sources=14 med_resid=+6.7308 MADsig=0.5546 satbit=1.00 missing_pairs=31
- 1020 sub5 f129: n_det=15 sources=15 med_resid=+6.4882 MADsig=1.0997 satbit=1.00 missing_pairs=30
- 1020 sub5 f158: n_det=15 sources=15 med_resid=+5.7656 MADsig=1.7586 satbit=1.00 missing_pairs=30
- 1020 sub5 f184: n_det=17 sources=17 med_resid=+1.8741 MADsig=2.7277 satbit=1.00 missing_pairs=28
- 1020 sub5 f213: n_det=17 sources=17 med_resid=+1.7984 MADsig=2.6170 satbit=1.00 missing_pairs=28
- 1020 sub6 f062: n_det=8 sources=8 med_resid=+1.9265 MADsig=3.0493 satbit=0.88 missing_pairs=34
- 1020 sub6 f087: n_det=8 sources=8 med_resid=+2.7603 MADsig=3.0356 satbit=1.00 missing_pairs=34
- 1020 sub6 f106: n_det=9 sources=9 med_resid=+4.2192 MADsig=4.7514 satbit=1.00 missing_pairs=32
- 1020 sub6 f129: n_det=10 sources=10 med_resid=+3.1373 MADsig=3.1885 satbit=1.00 missing_pairs=31
- 1020 sub6 f158: n_det=10 sources=10 med_resid=+4.8230 MADsig=3.7485 satbit=1.00 missing_pairs=32
- 1020 sub6 f184: n_det=13 sources=13 med_resid=+0.9897 MADsig=1.5103 satbit=0.92 missing_pairs=29
- 1020 sub6 f213: n_det=14 sources=14 med_resid=+3.1661 MADsig=4.5898 satbit=0.71 missing_pairs=28
- 1020 sub7 f062: n_det=6 sources=6 med_resid=+2.8420 MADsig=2.4180 satbit=1.00 missing_pairs=40
- 1020 sub7 f087: n_det=10 sources=10 med_resid=+5.7264 MADsig=5.5278 satbit=0.90 missing_pairs=36
- 1020 sub7 f106: n_det=9 sources=9 med_resid=+3.0741 MADsig=4.3175 satbit=0.89 missing_pairs=37
- 1020 sub7 f129: n_det=10 sources=10 med_resid=+5.4435 MADsig=3.3343 satbit=0.90 missing_pairs=36
- 1020 sub7 f158: n_det=13 sources=13 med_resid=+5.0277 MADsig=3.5214 satbit=0.92 missing_pairs=33
- 1020 sub7 f184: n_det=14 sources=14 med_resid=+0.6676 MADsig=1.0802 satbit=0.93 missing_pairs=32
- 1020 sub7 f213: n_det=14 sources=14 med_resid=+2.5048 MADsig=3.7038 satbit=1.00 missing_pairs=32
- 1020 sub8 f062: n_det=34 sources=21 med_resid=+2.6828 MADsig=4.0047 satbit=0.97 missing_pairs=83
- 1020 sub8 f087: n_det=43 sources=27 med_resid=+3.0298 MADsig=4.6364 satbit=1.00 missing_pairs=76
- 1020 sub8 f106: n_det=43 sources=25 med_resid=+3.3795 MADsig=4.9461 satbit=1.00 missing_pairs=76
- 1020 sub8 f129: n_det=48 sources=29 med_resid=+2.8436 MADsig=2.7862 satbit=1.00 missing_pairs=71
- 1020 sub8 f158: n_det=47 sources=27 med_resid=+2.7605 MADsig=3.9348 satbit=1.00 missing_pairs=72
- 1020 sub8 f184: n_det=54 sources=29 med_resid=+0.1035 MADsig=0.3502 satbit=0.98 missing_pairs=65
- 1020 sub8 f213: n_det=54 sources=29 med_resid=+0.3772 MADsig=0.6724 satbit=0.91 missing_pairs=65
- 1020 sub9 f062: n_det=24 sources=17 med_resid=+0.8447 MADsig=1.6016 satbit=1.00 missing_pairs=98
- 1020 sub9 f087: n_det=26 sources=15 med_resid=+0.9336 MADsig=1.5323 satbit=0.92 missing_pairs=96
- 1020 sub9 f106: n_det=24 sources=14 med_resid=+3.7507 MADsig=5.1336 satbit=0.96 missing_pairs=98
- 1020 sub9 f129: n_det=25 sources=15 med_resid=+6.0997 MADsig=2.7770 satbit=0.96 missing_pairs=97
- 1020 sub9 f158: n_det=32 sources=19 med_resid=+2.1096 MADsig=3.1111 satbit=0.97 missing_pairs=90
- 1020 sub9 f184: n_det=37 sources=21 med_resid=+1.4955 MADsig=2.1998 satbit=0.84 missing_pairs=85
- 1020 sub9 f213: n_det=36 sources=21 med_resid=+0.0453 MADsig=0.1537 satbit=0.89 missing_pairs=86
- 1020 sub10 f062: n_det=10 sources=10 med_resid=+0.7671 MADsig=1.3218 satbit=1.00 missing_pairs=30
- 1020 sub10 f087: n_det=13 sources=13 med_resid=+7.8726 MADsig=2.5152 satbit=0.85 missing_pairs=27
- 1020 sub10 f106: n_det=15 sources=15 med_resid=+7.3074 MADsig=2.9445 satbit=1.00 missing_pairs=25
- 1020 sub10 f129: n_det=14 sources=14 med_resid=+4.5519 MADsig=5.3460 satbit=1.00 missing_pairs=26
- 1020 sub10 f158: n_det=14 sources=14 med_resid=+3.1977 MADsig=4.6782 satbit=1.00 missing_pairs=26
- 1020 sub10 f184: n_det=17 sources=17 med_resid=+1.3231 MADsig=1.8983 satbit=1.00 missing_pairs=23
- 1020 sub10 f213: n_det=16 sources=16 med_resid=+2.1162 MADsig=1.2425 satbit=0.94 missing_pairs=24
- 1020 sub11 f062: n_det=10 sources=10 med_resid=+9.0380 MADsig=1.0021 satbit=1.00 missing_pairs=29
- 1020 sub11 f087: n_det=14 sources=14 med_resid=+5.8767 MADsig=5.3463 satbit=1.00 missing_pairs=25
- 1020 sub11 f106: n_det=16 sources=16 med_resid=+6.9942 MADsig=1.7404 satbit=1.00 missing_pairs=23
- 1020 sub11 f129: n_det=17 sources=17 med_resid=+6.8864 MADsig=1.9206 satbit=0.94 missing_pairs=22
- 1020 sub11 f158: n_det=16 sources=16 med_resid=+6.2703 MADsig=2.9896 satbit=1.00 missing_pairs=23
- 1020 sub11 f184: n_det=17 sources=17 med_resid=+2.2511 MADsig=3.3288 satbit=1.00 missing_pairs=22
- 1020 sub11 f213: n_det=18 sources=18 med_resid=+1.8853 MADsig=2.7182 satbit=0.89 missing_pairs=21
- 1020 sub12 f062: n_det=17 sources=17 med_resid=+9.4392 MADsig=1.1185 satbit=0.82 missing_pairs=88
- 1020 sub12 f087: n_det=21 sources=21 med_resid=+5.4883 MADsig=4.3564 satbit=0.95 missing_pairs=84
- 1020 sub12 f106: n_det=18 sources=18 med_resid=+7.1487 MADsig=2.6117 satbit=0.94 missing_pairs=87
- 1020 sub12 f129: n_det=23 sources=23 med_resid=+5.6066 MADsig=2.7677 satbit=0.96 missing_pairs=82
- 1020 sub12 f158: n_det=19 sources=19 med_resid=+7.1561 MADsig=1.7187 satbit=0.95 missing_pairs=86
- 1020 sub12 f184: n_det=29 sources=29 med_resid=+2.1379 MADsig=3.1776 satbit=0.97 missing_pairs=76
- 1020 sub12 f213: n_det=31 sources=31 med_resid=+1.5676 MADsig=2.3278 satbit=0.90 missing_pairs=74
- 1020 sub13 f062: n_det=19 sources=19 med_resid=+5.5895 MADsig=6.5321 satbit=0.89 missing_pairs=82
- 1020 sub13 f087: n_det=16 sources=16 med_resid=+6.7693 MADsig=4.1131 satbit=0.94 missing_pairs=85
- 1020 sub13 f106: n_det=21 sources=21 med_resid=+7.0098 MADsig=2.4114 satbit=0.95 missing_pairs=80
- 1020 sub13 f129: n_det=23 sources=23 med_resid=+6.4551 MADsig=3.4304 satbit=0.96 missing_pairs=78
- 1020 sub13 f158: n_det=21 sources=21 med_resid=+6.1048 MADsig=2.8107 satbit=0.95 missing_pairs=80
- 1020 sub13 f184: n_det=23 sources=23 med_resid=+3.5047 MADsig=5.0763 satbit=0.96 missing_pairs=78
- 1020 sub13 f213: n_det=24 sources=24 med_resid=+1.9261 MADsig=2.9077 satbit=0.96 missing_pairs=77
- 1020 sub14 f062: n_det=17 sources=17 med_resid=+0.7223 MADsig=1.2138 satbit=0.94 missing_pairs=50
- 1020 sub14 f087: n_det=20 sources=20 med_resid=+3.0351 MADsig=4.5971 satbit=0.95 missing_pairs=48
- 1020 sub14 f106: n_det=22 sources=22 med_resid=+3.0747 MADsig=4.6347 satbit=0.95 missing_pairs=46
- 1020 sub14 f129: n_det=18 sources=18 med_resid=+5.2720 MADsig=2.8985 satbit=0.94 missing_pairs=50
- 1020 sub14 f158: n_det=21 sources=21 med_resid=+2.8505 MADsig=3.7815 satbit=0.95 missing_pairs=47
- 1020 sub14 f184: n_det=24 sources=24 med_resid=+0.0866 MADsig=0.2311 satbit=1.00 missing_pairs=43
- 1020 sub14 f213: n_det=25 sources=25 med_resid=+0.7376 MADsig=1.3378 satbit=0.96 missing_pairs=43
- 1020 sub15 f062: n_det=13 sources=13 med_resid=+2.2961 MADsig=2.4663 satbit=1.00 missing_pairs=53
- 1020 sub15 f087: n_det=18 sources=18 med_resid=+1.9434 MADsig=3.0449 satbit=1.00 missing_pairs=49
- 1020 sub15 f106: n_det=17 sources=17 med_resid=+2.8543 MADsig=3.1899 satbit=1.00 missing_pairs=50
- 1020 sub15 f129: n_det=18 sources=18 med_resid=+2.5046 MADsig=3.7805 satbit=1.00 missing_pairs=49
- 1020 sub15 f158: n_det=20 sources=20 med_resid=+4.5033 MADsig=4.4909 satbit=0.95 missing_pairs=47
- 1020 sub15 f184: n_det=20 sources=20 med_resid=+0.0845 MADsig=0.1519 satbit=0.95 missing_pairs=46
- 1020 sub15 f213: n_det=23 sources=23 med_resid=+0.0762 MADsig=0.2126 satbit=0.96 missing_pairs=44
- 1020 sub16 f062: n_det=20 sources=20 med_resid=+0.8587 MADsig=1.4535 satbit=0.95 missing_pairs=46
- 1020 sub16 f087: n_det=20 sources=20 med_resid=+0.1609 MADsig=0.7366 satbit=1.00 missing_pairs=46
- 1020 sub16 f106: n_det=20 sources=20 med_resid=+2.8006 MADsig=4.1033 satbit=1.00 missing_pairs=46
- 1020 sub16 f129: n_det=18 sources=18 med_resid=+2.5237 MADsig=3.8478 satbit=0.94 missing_pairs=48
- 1020 sub16 f158: n_det=20 sources=20 med_resid=+6.7007 MADsig=2.6400 satbit=0.95 missing_pairs=46
- 1020 sub16 f184: n_det=21 sources=21 med_resid=+1.1443 MADsig=1.7858 satbit=0.95 missing_pairs=45
- 1020 sub16 f213: n_det=21 sources=21 med_resid=+1.4512 MADsig=2.1306 satbit=0.86 missing_pairs=45
- 1020 sub17 f062: n_det=17 sources=17 med_resid=+1.7640 MADsig=2.8987 satbit=0.82 missing_pairs=52
- 1020 sub17 f087: n_det=21 sources=21 med_resid=+0.5514 MADsig=1.2360 satbit=1.00 missing_pairs=48
- 1020 sub17 f106: n_det=21 sources=21 med_resid=+0.1493 MADsig=0.4850 satbit=0.86 missing_pairs=48
- 1020 sub17 f129: n_det=19 sources=19 med_resid=+3.0561 MADsig=4.7411 satbit=0.95 missing_pairs=50
- 1020 sub17 f158: n_det=20 sources=20 med_resid=+4.3980 MADsig=4.8430 satbit=0.95 missing_pairs=49
- 1020 sub17 f184: n_det=23 sources=23 med_resid=+2.0545 MADsig=3.0295 satbit=0.91 missing_pairs=46
- 1020 sub17 f213: n_det=23 sources=23 med_resid=+0.0350 MADsig=0.1196 satbit=0.91 missing_pairs=46
- 1020 sub18 f062: n_det=8 sources=8 med_resid=+8.0060 MADsig=1.8948 satbit=1.00 missing_pairs=86
- 1020 sub18 f087: n_det=19 sources=19 med_resid=+5.4769 MADsig=3.4483 satbit=1.00 missing_pairs=75
- 1020 sub18 f106: n_det=14 sources=14 med_resid=+7.0821 MADsig=1.6014 satbit=1.00 missing_pairs=79
- 1020 sub18 f129: n_det=17 sources=17 med_resid=+6.0616 MADsig=2.1610 satbit=1.00 missing_pairs=76
- 1020 sub18 f158: n_det=21 sources=21 med_resid=+4.8730 MADsig=3.1556 satbit=1.00 missing_pairs=72
- 1020 sub18 f184: n_det=25 sources=25 med_resid=+3.5239 MADsig=3.6933 satbit=1.00 missing_pairs=68
- 1020 sub18 f213: n_det=25 sources=25 med_resid=+5.2124 MADsig=2.1491 satbit=0.84 missing_pairs=68
- 1020 sub19 f062: n_det=6 sources=6 med_resid=+6.6636 MADsig=2.8882 satbit=0.67 missing_pairs=95
- 1020 sub19 f087: n_det=12 sources=12 med_resid=+4.3145 MADsig=5.8945 satbit=0.92 missing_pairs=89
- 1020 sub19 f106: n_det=13 sources=13 med_resid=+5.0311 MADsig=3.8973 satbit=1.00 missing_pairs=88
- 1020 sub19 f129: n_det=10 sources=10 med_resid=+6.2631 MADsig=1.2531 satbit=1.00 missing_pairs=91
- 1020 sub19 f158: n_det=12 sources=12 med_resid=+7.2270 MADsig=0.6636 satbit=0.83 missing_pairs=89
- 1020 sub19 f184: n_det=19 sources=19 med_resid=+2.1006 MADsig=3.1893 satbit=0.95 missing_pairs=82
- 1020 sub19 f213: n_det=20 sources=20 med_resid=+0.0366 MADsig=0.3143 satbit=0.90 missing_pairs=81
- 1020 sub20 f062: n_det=12 sources=12 med_resid=+6.1987 MADsig=5.1618 satbit=0.92 missing_pairs=81
- 1020 sub20 f087: n_det=16 sources=16 med_resid=+5.8703 MADsig=4.3048 satbit=1.00 missing_pairs=77
- 1020 sub20 f106: n_det=16 sources=16 med_resid=+6.4600 MADsig=2.7474 satbit=1.00 missing_pairs=77
- 1020 sub20 f129: n_det=15 sources=15 med_resid=+6.8559 MADsig=1.5518 satbit=1.00 missing_pairs=78
- 1020 sub20 f158: n_det=18 sources=18 med_resid=+7.0962 MADsig=1.5730 satbit=0.89 missing_pairs=75
- 1020 sub20 f184: n_det=24 sources=24 med_resid=+5.1381 MADsig=3.3905 satbit=0.88 missing_pairs=70
- 1020 sub20 f213: n_det=31 sources=31 med_resid=+1.7926 MADsig=2.7666 satbit=0.90 missing_pairs=62
- 1020 sub21 f062: n_det=13 sources=13 med_resid=+7.0157 MADsig=4.5025 satbit=0.77 missing_pairs=76
- 1020 sub21 f087: n_det=23 sources=23 med_resid=+3.2636 MADsig=4.7005 satbit=0.91 missing_pairs=67
- 1020 sub21 f106: n_det=19 sources=19 med_resid=+7.9255 MADsig=1.5794 satbit=0.84 missing_pairs=71
- 1020 sub21 f129: n_det=17 sources=17 med_resid=+7.2205 MADsig=1.9232 satbit=0.88 missing_pairs=72
- 1020 sub21 f158: n_det=17 sources=17 med_resid=+5.1027 MADsig=3.6525 satbit=0.94 missing_pairs=73
- 1020 sub21 f184: n_det=25 sources=25 med_resid=+1.1901 MADsig=2.0092 satbit=0.88 missing_pairs=65
- 1020 sub21 f213: n_det=31 sources=31 med_resid=+1.4890 MADsig=2.2310 satbit=0.87 missing_pairs=59
- 1020 sub22 f062: n_det=17 sources=17 med_resid=+3.5578 MADsig=5.2710 satbit=1.00 missing_pairs=64
- 1020 sub22 f087: n_det=21 sources=21 med_resid=+1.1653 MADsig=1.7748 satbit=1.00 missing_pairs=61
- 1020 sub22 f106: n_det=21 sources=21 med_resid=+6.2651 MADsig=3.2773 satbit=1.00 missing_pairs=60
- 1020 sub22 f129: n_det=19 sources=19 med_resid=+6.9536 MADsig=1.8082 satbit=1.00 missing_pairs=62
- 1020 sub22 f158: n_det=23 sources=23 med_resid=+5.4752 MADsig=3.1302 satbit=1.00 missing_pairs=58
- 1020 sub22 f184: n_det=33 sources=33 med_resid=+2.8164 MADsig=4.0072 satbit=1.00 missing_pairs=48
- 1020 sub22 f213: n_det=31 sources=31 med_resid=+1.7014 MADsig=2.4652 satbit=1.00 missing_pairs=50
- 1020 sub23 f062: n_det=9 sources=9 med_resid=+6.8549 MADsig=5.1367 satbit=1.00 missing_pairs=75
- 1020 sub23 f087: n_det=13 sources=13 med_resid=+6.0080 MADsig=3.1456 satbit=1.00 missing_pairs=71
- 1020 sub23 f106: n_det=15 sources=15 med_resid=+7.1716 MADsig=2.3949 satbit=1.00 missing_pairs=69
- 1020 sub23 f129: n_det=16 sources=16 med_resid=+6.0379 MADsig=3.0166 satbit=1.00 missing_pairs=68
- 1020 sub23 f158: n_det=17 sources=17 med_resid=+7.1598 MADsig=1.0335 satbit=1.00 missing_pairs=67
- 1020 sub23 f184: n_det=21 sources=21 med_resid=+3.2640 MADsig=3.5249 satbit=1.00 missing_pairs=63
- 1020 sub23 f213: n_det=24 sources=24 med_resid=+2.5519 MADsig=3.7505 satbit=0.96 missing_pairs=60
- 1020 sub24 f062: n_det=7 sources=7 med_resid=+7.7841 MADsig=1.7043 satbit=0.86 missing_pairs=87
- 1020 sub24 f087: n_det=19 sources=19 med_resid=+4.0303 MADsig=5.3023 satbit=0.95 missing_pairs=75
- 1020 sub24 f106: n_det=13 sources=13 med_resid=+7.5820 MADsig=1.5421 satbit=1.00 missing_pairs=81
- 1020 sub24 f129: n_det=15 sources=15 med_resid=+7.5487 MADsig=1.3630 satbit=1.00 missing_pairs=79
- 1020 sub24 f158: n_det=16 sources=16 med_resid=+5.8382 MADsig=2.8944 satbit=0.94 missing_pairs=78
- 1020 sub24 f184: n_det=21 sources=21 med_resid=+2.3617 MADsig=3.4901 satbit=0.90 missing_pairs=73
- 1020 sub24 f213: n_det=22 sources=22 med_resid=+1.8867 MADsig=2.9772 satbit=0.77 missing_pairs=72
- 1020 sub25 f062: n_det=11 sources=11 med_resid=+0.7415 MADsig=1.2842 satbit=1.00 missing_pairs=78
- 1020 sub25 f087: n_det=17 sources=17 med_resid=+7.4962 MADsig=2.1487 satbit=0.94 missing_pairs=72
- 1020 sub25 f106: n_det=23 sources=23 med_resid=+5.0642 MADsig=3.6042 satbit=0.96 missing_pairs=66
- 1020 sub25 f129: n_det=16 sources=16 med_resid=+6.6011 MADsig=2.5104 satbit=0.94 missing_pairs=72
- 1020 sub25 f158: n_det=24 sources=24 med_resid=+6.1496 MADsig=2.4722 satbit=0.96 missing_pairs=65
- 1020 sub25 f184: n_det=35 sources=35 med_resid=+0.6056 MADsig=1.7644 satbit=0.91 missing_pairs=54
- 1020 sub25 f213: n_det=33 sources=33 med_resid=+1.8884 MADsig=2.7862 satbit=0.91 missing_pairs=56
- 1020 sub26 f062: n_det=5 sources=5 med_resid=+2.4598 MADsig=3.1584 satbit=0.60 missing_pairs=80
- 1020 sub26 f087: n_det=9 sources=9 med_resid=+5.5582 MADsig=7.2309 satbit=0.89 missing_pairs=76
- 1020 sub26 f106: n_det=9 sources=9 med_resid=+7.4555 MADsig=1.8216 satbit=0.78 missing_pairs=76
- 1020 sub26 f129: n_det=10 sources=10 med_resid=+7.5040 MADsig=1.5253 satbit=0.80 missing_pairs=75
- 1020 sub26 f158: n_det=13 sources=13 med_resid=+3.5640 MADsig=2.8774 satbit=0.92 missing_pairs=72
- 1020 sub26 f184: n_det=20 sources=20 med_resid=+0.7710 MADsig=1.1850 satbit=0.95 missing_pairs=65
- 1020 sub26 f213: n_det=23 sources=23 med_resid=+0.1363 MADsig=0.5587 satbit=0.91 missing_pairs=62
- 1020 sub27 f062: n_det=13 sources=13 med_resid=+7.6141 MADsig=2.9793 satbit=0.85 missing_pairs=78
- 1020 sub27 f087: n_det=14 sources=14 med_resid=+5.1177 MADsig=3.1916 satbit=1.00 missing_pairs=77
- 1020 sub27 f106: n_det=16 sources=16 med_resid=+4.9586 MADsig=3.4733 satbit=1.00 missing_pairs=75
- 1020 sub27 f129: n_det=18 sources=18 med_resid=+6.2815 MADsig=2.8994 satbit=0.94 missing_pairs=73
- 1020 sub27 f158: n_det=24 sources=24 med_resid=+6.4004 MADsig=3.2333 satbit=0.96 missing_pairs=67
- 1020 sub27 f184: n_det=30 sources=30 med_resid=+2.7060 MADsig=4.0430 satbit=0.90 missing_pairs=61
- 1020 sub27 f213: n_det=28 sources=28 med_resid=+2.3512 MADsig=3.4373 satbit=0.86 missing_pairs=63
- 1020 sub28 f062: n_det=12 sources=12 med_resid=+1.1415 MADsig=1.7018 satbit=0.83 missing_pairs=53
- 1020 sub28 f087: n_det=17 sources=17 med_resid=+3.5657 MADsig=5.2709 satbit=0.88 missing_pairs=49
- 1020 sub28 f106: n_det=14 sources=14 med_resid=+3.0824 MADsig=4.6627 satbit=0.93 missing_pairs=52
- 1020 sub28 f129: n_det=11 sources=11 med_resid=+7.1683 MADsig=2.0551 satbit=0.91 missing_pairs=54
- 1020 sub28 f158: n_det=15 sources=15 med_resid=+4.0195 MADsig=4.0713 satbit=1.00 missing_pairs=51
- 1020 sub28 f184: n_det=22 sources=22 med_resid=+0.3225 MADsig=0.5752 satbit=0.91 missing_pairs=44
- 1020 sub28 f213: n_det=27 sources=27 med_resid=+0.7799 MADsig=1.3529 satbit=0.89 missing_pairs=39
- 1020 sub29 f062: n_det=9 sources=9 med_resid=+1.3937 MADsig=2.1786 satbit=0.67 missing_pairs=59
- 1020 sub29 f087: n_det=6 sources=6 med_resid=+2.2009 MADsig=2.9462 satbit=0.83 missing_pairs=62
- 1020 sub29 f106: n_det=8 sources=8 med_resid=+4.1667 MADsig=3.5242 satbit=0.88 missing_pairs=61
- 1020 sub29 f129: n_det=6 sources=6 med_resid=+5.0382 MADsig=4.0468 satbit=0.83 missing_pairs=62
- 1020 sub29 f158: n_det=10 sources=10 med_resid=+4.0610 MADsig=4.9832 satbit=0.90 missing_pairs=59
- 1020 sub29 f184: n_det=9 sources=9 med_resid=+0.0372 MADsig=0.2673 satbit=0.89 missing_pairs=59
- 1020 sub29 f213: n_det=18 sources=18 med_resid=+0.4175 MADsig=0.8317 satbit=0.83 missing_pairs=51
- 1020 sub30 f062: n_det=4 sources=4 med_resid=+7.3757 MADsig=2.6405 satbit=0.75 missing_pairs=64
- 1020 sub30 f087: n_det=9 sources=9 med_resid=+3.1841 MADsig=4.4074 satbit=1.00 missing_pairs=59
- 1020 sub30 f106: n_det=11 sources=11 med_resid=+4.0194 MADsig=4.3868 satbit=1.00 missing_pairs=57
- 1020 sub30 f129: n_det=7 sources=7 med_resid=+7.7509 MADsig=1.0821 satbit=1.00 missing_pairs=61
- 1020 sub30 f158: n_det=11 sources=11 med_resid=+6.7620 MADsig=2.2729 satbit=1.00 missing_pairs=57
- 1020 sub30 f184: n_det=13 sources=13 med_resid=+2.5438 MADsig=3.7382 satbit=1.00 missing_pairs=55
- 1020 sub30 f213: n_det=14 sources=14 med_resid=+5.5106 MADsig=3.1932 satbit=0.86 missing_pairs=54
- 1020 sub31 f062: n_det=8 sources=8 med_resid=+6.2381 MADsig=6.6761 satbit=1.00 missing_pairs=64
- 1020 sub31 f087: n_det=8 sources=8 med_resid=+7.8475 MADsig=3.1770 satbit=1.00 missing_pairs=64
- 1020 sub31 f106: n_det=8 sources=8 med_resid=+6.9159 MADsig=2.2934 satbit=1.00 missing_pairs=64
- 1020 sub31 f129: n_det=7 sources=7 med_resid=+8.0959 MADsig=1.1366 satbit=1.00 missing_pairs=65
- 1020 sub31 f158: n_det=12 sources=12 med_resid=+7.0673 MADsig=1.8312 satbit=1.00 missing_pairs=60
- 1020 sub31 f184: n_det=14 sources=14 med_resid=+3.5473 MADsig=5.1574 satbit=1.00 missing_pairs=58
- 1020 sub31 f213: n_det=14 sources=14 med_resid=+3.2841 MADsig=4.6999 satbit=0.93 missing_pairs=58
- 1020 sub32 f062: n_det=5 sources=5 med_resid=+9.1722 MADsig=1.8427 satbit=0.60 missing_pairs=65
- 1020 sub32 f087: n_det=12 sources=12 med_resid=+3.9652 MADsig=5.8026 satbit=0.92 missing_pairs=58
- 1020 sub32 f106: n_det=12 sources=12 med_resid=+7.3253 MADsig=1.4945 satbit=0.83 missing_pairs=58
- 1020 sub32 f129: n_det=12 sources=12 med_resid=+7.5350 MADsig=1.4945 satbit=0.83 missing_pairs=58
- 1020 sub32 f158: n_det=14 sources=14 med_resid=+6.0641 MADsig=3.3212 satbit=0.86 missing_pairs=56
- 1020 sub32 f184: n_det=17 sources=17 med_resid=+2.7983 MADsig=4.0913 satbit=0.88 missing_pairs=53
- 1020 sub32 f213: n_det=18 sources=18 med_resid=+2.0135 MADsig=3.0134 satbit=0.83 missing_pairs=52
- 1020 sub33 f062: n_det=8 sources=8 med_resid=+0.7727 MADsig=1.1710 satbit=0.88 missing_pairs=58
- 1020 sub33 f087: n_det=11 sources=11 med_resid=+0.1512 MADsig=0.3168 satbit=1.00 missing_pairs=55
- 1020 sub33 f106: n_det=11 sources=11 med_resid=+8.1750 MADsig=0.5146 satbit=0.82 missing_pairs=55
- 1020 sub33 f129: n_det=12 sources=12 med_resid=+7.1332 MADsig=4.0952 satbit=0.83 missing_pairs=54
- 1020 sub33 f158: n_det=10 sources=10 med_resid=+2.8547 MADsig=4.0466 satbit=1.00 missing_pairs=56
- 1020 sub33 f184: n_det=12 sources=12 med_resid=+0.8366 MADsig=1.2827 satbit=0.92 missing_pairs=54
- 1020 sub33 f213: n_det=13 sources=13 med_resid=+0.0049 MADsig=0.0577 satbit=1.00 missing_pairs=53
- 1020 sub34 f062: n_det=6 sources=6 med_resid=+4.5123 MADsig=2.9572 satbit=0.83 missing_pairs=60
- 1020 sub34 f087: n_det=12 sources=12 med_resid=+3.1126 MADsig=0.5539 satbit=1.00 missing_pairs=55
- 1020 sub34 f106: n_det=8 sources=8 med_resid=+8.2294 MADsig=0.7347 satbit=0.88 missing_pairs=59
- 1020 sub34 f129: n_det=10 sources=10 med_resid=+3.8875 MADsig=5.6385 satbit=1.00 missing_pairs=57
- 1020 sub34 f158: n_det=10 sources=10 med_resid=+3.4867 MADsig=3.2848 satbit=1.00 missing_pairs=57
- 1020 sub34 f184: n_det=13 sources=13 med_resid=+1.9966 MADsig=2.8393 satbit=0.92 missing_pairs=53
- 1020 sub34 f213: n_det=16 sources=16 med_resid=+1.0242 MADsig=1.4817 satbit=0.81 missing_pairs=51
- 1020 sub35 f062: n_det=9 sources=9 med_resid=+0.8051 MADsig=1.4082 satbit=0.78 missing_pairs=59
- 1020 sub35 f087: n_det=15 sources=15 med_resid=+6.9448 MADsig=3.4220 satbit=0.87 missing_pairs=54
- 1020 sub35 f106: n_det=15 sources=15 med_resid=+7.4542 MADsig=2.1942 satbit=0.80 missing_pairs=54
- 1020 sub35 f129: n_det=14 sources=14 med_resid=+7.4061 MADsig=2.1527 satbit=0.86 missing_pairs=55
- 1020 sub35 f158: n_det=14 sources=14 med_resid=+2.8292 MADsig=2.7370 satbit=1.00 missing_pairs=55
- 1020 sub35 f184: n_det=22 sources=22 med_resid=+0.9789 MADsig=1.6238 satbit=0.95 missing_pairs=46
- 1020 sub35 f213: n_det=23 sources=23 med_resid=+1.5135 MADsig=2.2547 satbit=0.83 missing_pairs=46
- 1020 sub36 f062: n_det=10 sources=10 med_resid=+6.5137 MADsig=4.0342 satbit=0.80 missing_pairs=54
- 1020 sub36 f087: n_det=16 sources=16 med_resid=+2.9974 MADsig=4.3911 satbit=0.94 missing_pairs=49
- 1020 sub36 f106: n_det=17 sources=17 med_resid=+7.2534 MADsig=3.5701 satbit=0.88 missing_pairs=48
- 1020 sub36 f129: n_det=17 sources=17 med_resid=+3.2944 MADsig=4.0879 satbit=0.94 missing_pairs=48
- 1020 sub36 f158: n_det=14 sources=14 med_resid=+6.0217 MADsig=2.8876 satbit=0.93 missing_pairs=51
- 1020 sub36 f184: n_det=20 sources=20 med_resid=+3.3860 MADsig=4.9335 satbit=0.90 missing_pairs=45
- 1020 sub36 f213: n_det=24 sources=24 med_resid=+2.7640 MADsig=4.1573 satbit=0.88 missing_pairs=41
- 1020 sub37 f062: n_det=16 sources=16 med_resid=+1.3921 MADsig=2.2337 satbit=0.75 missing_pairs=52
- 1020 sub37 f087: n_det=12 sources=12 med_resid=+0.1622 MADsig=0.2876 satbit=0.83 missing_pairs=56
- 1020 sub37 f106: n_det=13 sources=13 med_resid=+5.4223 MADsig=3.6308 satbit=0.92 missing_pairs=55
- 1020 sub37 f129: n_det=12 sources=12 med_resid=+5.6203 MADsig=4.3376 satbit=0.75 missing_pairs=56
- 1020 sub37 f158: n_det=15 sources=15 med_resid=+4.2583 MADsig=4.4913 satbit=0.87 missing_pairs=53
- 1020 sub37 f184: n_det=14 sources=14 med_resid=+0.0590 MADsig=0.0827 satbit=1.00 missing_pairs=54
- 1020 sub37 f213: n_det=21 sources=21 med_resid=+0.0534 MADsig=0.3860 satbit=0.86 missing_pairs=47
- 1083 sub0 f106: n_det=76 sources=40 med_resid=+7.0190 MADsig=2.3838 satbit=0.97 missing_pairs=228
- 1083 sub0 f158: n_det=76 sources=39 med_resid=+6.6105 MADsig=1.6692 satbit=1.00 missing_pairs=228
- 1083 sub1 f062: n_det=18 sources=18 med_resid=+2.9176 MADsig=3.7321 satbit=1.00 missing_pairs=53
- 1083 sub1 f106: n_det=14 sources=14 med_resid=+7.0244 MADsig=0.3360 satbit=1.00 missing_pairs=56
- 1083 sub1 f158: n_det=16 sources=16 med_resid=+5.9365 MADsig=1.7909 satbit=1.00 missing_pairs=55
- 1083 sub1 f213: n_det=19 sources=19 med_resid=+2.0673 MADsig=3.0074 satbit=1.00 missing_pairs=52
- 1083 sub2 f062: n_det=12 sources=12 med_resid=+2.3516 MADsig=3.5572 satbit=0.92 missing_pairs=70
- 1083 sub2 f106: n_det=14 sources=14 med_resid=+5.1502 MADsig=2.6930 satbit=1.00 missing_pairs=68
- 1083 sub2 f158: n_det=18 sources=18 med_resid=+5.8660 MADsig=1.3081 satbit=1.00 missing_pairs=64
- 1083 sub2 f213: n_det=24 sources=24 med_resid=+2.4452 MADsig=2.8072 satbit=1.00 missing_pairs=60
- 1083 sub3 f062: n_det=42 sources=42 med_resid=+5.3930 MADsig=1.3730 satbit=0.98 missing_pairs=94
- 1083 sub3 f106: n_det=43 sources=43 med_resid=+6.0427 MADsig=1.0544 satbit=1.00 missing_pairs=94
- 1083 sub3 f158: n_det=46 sources=46 med_resid=+5.4195 MADsig=1.2440 satbit=1.00 missing_pairs=91
- 1083 sub3 f213: n_det=51 sources=51 med_resid=+4.8863 MADsig=2.3812 satbit=0.90 missing_pairs=86
- 1083 sub4 f062: n_det=58 sources=58 med_resid=+5.1192 MADsig=1.4841 satbit=0.98 missing_pairs=106
- 1083 sub4 f106: n_det=65 sources=65 med_resid=+5.7347 MADsig=1.5256 satbit=1.00 missing_pairs=105
- 1083 sub4 f158: n_det=70 sources=70 med_resid=+5.8951 MADsig=1.2737 satbit=1.00 missing_pairs=100
- 1083 sub4 f213: n_det=76 sources=76 med_resid=+3.5863 MADsig=1.9615 satbit=1.00 missing_pairs=96
- 1083 sub5 f062: n_det=45 sources=45 med_resid=+5.2279 MADsig=1.4486 satbit=0.96 missing_pairs=97
- 1083 sub5 f106: n_det=44 sources=44 med_resid=+5.7742 MADsig=1.6923 satbit=1.00 missing_pairs=97
- 1083 sub5 f158: n_det=44 sources=44 med_resid=+5.5897 MADsig=1.0992 satbit=1.00 missing_pairs=97
- 1083 sub5 f213: n_det=51 sources=51 med_resid=+3.1974 MADsig=2.4148 satbit=0.98 missing_pairs=95
- 1083 sub6 f062: n_det=32 sources=32 med_resid=+5.7836 MADsig=1.3551 satbit=0.91 missing_pairs=131
- 1083 sub6 f106: n_det=36 sources=36 med_resid=+5.5107 MADsig=1.4553 satbit=1.00 missing_pairs=127
- 1083 sub6 f158: n_det=36 sources=36 med_resid=+5.0881 MADsig=1.4019 satbit=1.00 missing_pairs=127
- 1083 sub6 f213: n_det=46 sources=46 med_resid=+3.5998 MADsig=2.4930 satbit=0.98 missing_pairs=120
- 1083 sub7 f062: n_det=31 sources=31 med_resid=+3.3536 MADsig=4.8462 satbit=0.94 missing_pairs=106
- 1083 sub7 f106: n_det=31 sources=31 med_resid=+6.3861 MADsig=0.8251 satbit=1.00 missing_pairs=111
- 1083 sub7 f158: n_det=40 sources=40 med_resid=+6.2315 MADsig=1.1797 satbit=1.00 missing_pairs=103
- 1083 sub7 f213: n_det=49 sources=49 med_resid=+3.3095 MADsig=2.8985 satbit=1.00 missing_pairs=95
- 1083 sub8 f062: n_det=29 sources=29 med_resid=+5.0317 MADsig=3.8323 satbit=0.97 missing_pairs=101
- 1083 sub8 f106: n_det=48 sources=48 med_resid=+6.3109 MADsig=1.2511 satbit=1.00 missing_pairs=90
- 1083 sub8 f158: n_det=50 sources=50 med_resid=+6.1517 MADsig=1.0104 satbit=1.00 missing_pairs=88
- 1083 sub8 f213: n_det=55 sources=55 med_resid=+2.7628 MADsig=3.4528 satbit=0.98 missing_pairs=83
- 1083 sub9 f062: n_det=14 sources=14 med_resid=+2.8145 MADsig=4.0344 satbit=0.93 missing_pairs=64
- 1083 sub9 f106: n_det=20 sources=20 med_resid=+6.5326 MADsig=1.9881 satbit=0.95 missing_pairs=56
- 1083 sub9 f158: n_det=21 sources=21 med_resid=+6.3715 MADsig=1.5649 satbit=0.95 missing_pairs=56
- 1083 sub9 f213: n_det=27 sources=27 med_resid=+3.8992 MADsig=2.0525 satbit=0.89 missing_pairs=53
- 1083 sub10 f062: n_det=16 sources=16 med_resid=+3.8442 MADsig=4.0069 satbit=0.94 missing_pairs=59
- 1083 sub10 f106: n_det=17 sources=17 med_resid=+6.0277 MADsig=1.9717 satbit=1.00 missing_pairs=56
- 1083 sub10 f158: n_det=23 sources=23 med_resid=+4.9032 MADsig=2.8032 satbit=1.00 missing_pairs=51
- 1083 sub10 f213: n_det=29 sources=29 med_resid=+2.9890 MADsig=3.6655 satbit=1.00 missing_pairs=47
- 1083 sub11 f062: n_det=32 sources=32 med_resid=+5.4659 MADsig=0.7064 satbit=0.97 missing_pairs=109
- 1083 sub11 f106: n_det=39 sources=39 med_resid=+5.5235 MADsig=1.0595 satbit=1.00 missing_pairs=106
- 1083 sub11 f158: n_det=38 sources=38 med_resid=+5.1419 MADsig=1.0465 satbit=1.00 missing_pairs=108
- 1083 sub11 f213: n_det=43 sources=43 med_resid=+3.4146 MADsig=2.1641 satbit=0.98 missing_pairs=105
- 1083 sub12 f062: n_det=10 sources=10 med_resid=+3.5400 MADsig=4.3242 satbit=0.80 missing_pairs=85
- 1083 sub12 f106: n_det=16 sources=16 med_resid=+6.0519 MADsig=1.2082 satbit=1.00 missing_pairs=82
- 1083 sub12 f158: n_det=20 sources=20 med_resid=+5.6407 MADsig=1.9368 satbit=0.95 missing_pairs=78
- 1083 sub12 f213: n_det=19 sources=19 med_resid=+2.2351 MADsig=2.8770 satbit=0.95 missing_pairs=80
- 1083 sub13 f062: n_det=48 sources=48 med_resid=+4.7344 MADsig=2.5504 satbit=0.98 missing_pairs=136
- 1083 sub13 f106: n_det=52 sources=52 med_resid=+5.8242 MADsig=1.2451 satbit=1.00 missing_pairs=136
- 1083 sub13 f158: n_det=53 sources=53 med_resid=+5.5370 MADsig=1.1855 satbit=1.00 missing_pairs=133
- 1083 sub13 f213: n_det=62 sources=62 med_resid=+2.9451 MADsig=2.9437 satbit=1.00 missing_pairs=128
- 1083 sub14 f062: n_det=26 sources=26 med_resid=+3.7647 MADsig=5.0372 satbit=1.00 missing_pairs=129
- 1083 sub14 f106: n_det=32 sources=32 med_resid=+6.0986 MADsig=0.7953 satbit=1.00 missing_pairs=121
- 1083 sub14 f158: n_det=30 sources=30 med_resid=+5.6933 MADsig=1.0420 satbit=1.00 missing_pairs=123
- 1083 sub14 f213: n_det=39 sources=39 med_resid=+4.5484 MADsig=1.6057 satbit=1.00 missing_pairs=119
- 1083 sub15 f062: n_det=18 sources=18 med_resid=+3.6528 MADsig=4.0691 satbit=0.94 missing_pairs=88
- 1083 sub15 f106: n_det=24 sources=24 med_resid=+6.0584 MADsig=1.6254 satbit=1.00 missing_pairs=84
- 1083 sub15 f158: n_det=23 sources=23 med_resid=+5.6006 MADsig=1.5680 satbit=1.00 missing_pairs=87
- 1083 sub15 f213: n_det=31 sources=31 med_resid=+3.9837 MADsig=2.3492 satbit=1.00 missing_pairs=80
- 1083 sub16 f062: n_det=26 sources=26 med_resid=+5.7280 MADsig=4.2246 satbit=0.96 missing_pairs=83
- 1083 sub16 f106: n_det=35 sources=35 med_resid=+6.4660 MADsig=1.0711 satbit=1.00 missing_pairs=77
- 1083 sub16 f158: n_det=37 sources=37 med_resid=+6.3674 MADsig=1.0100 satbit=1.00 missing_pairs=74
- 1083 sub16 f213: n_det=43 sources=43 med_resid=+2.9801 MADsig=3.2414 satbit=1.00 missing_pairs=69

Cells whose bright stars have no catalogue row, no colour prediction, or no
calibrated filter contribute their missing-pair counts above and no residual;
they are not refit by borrowing templates across detectors.


## Rows passing the frozen outlier gate

source 624416746518413312 G=12.25 BP-RP=0.79 f106: resid=+2.191 mag (aper02 +4.950), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624416746518413312 G=12.25 BP-RP=0.79 f129: resid=+1.424 mag (aper02 +4.740), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624416746518413312 G=12.25 BP-RP=0.79 f158: resid=+3.416 mag (aper02 +4.074), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624416746518413312 G=12.25 BP-RP=0.79 f213: resid=+5.897 mag (aper02 +6.325), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 624416918317105792 G=6.88 BP-RP=1.13 f158: resid=+7.594 mag (aper02 +7.239), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624416918317105792 G=6.88 BP-RP=1.13 f184: resid=+6.738 mag (aper02 +6.748), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624416918317105792 G=6.88 BP-RP=1.13 f213: resid=+6.928 mag (aper02 +6.654), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624602804501550464 G=12.42 BP-RP=0.86 f129: resid=+4.731 mag (aper02 +7.315), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624602804501550464 G=12.42 BP-RP=0.86 f158: resid=+4.783 mag (aper02 +7.175), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624606682856564608 G=12.84 BP-RP=2.26 f213: resid=+2.717 mag (aper02 +3.244), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624674268461928960 G=11.92 BP-RP=0.86 f129: resid=+4.721 mag (aper02 +5.876), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624674268461928960 G=11.92 BP-RP=0.86 f213: resid=+2.648 mag (aper02 +4.360), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624679972178496256 G=7.99 BP-RP=0.47 f062: resid=+8.647 mag (aper02 +8.235), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624679972178496256 G=7.99 BP-RP=0.47 f087: resid=+8.894 mag (aper02 +8.402), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624679972178496256 G=7.99 BP-RP=0.47 f106: resid=+7.023 mag (aper02 +6.900), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624679972178496256 G=7.99 BP-RP=0.47 f129: resid=+6.720 mag (aper02 +6.471), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624679972178496256 G=7.99 BP-RP=0.47 f158: resid=+7.073 mag (aper02 +6.750), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624679972178496256 G=7.99 BP-RP=0.47 f184: resid=+5.918 mag (aper02 +6.027), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624679972178496256 G=7.99 BP-RP=0.47 f213: resid=+6.068 mag (aper02 +6.137), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624680285711487104 G=12.97 BP-RP=1.02 f106: resid=+5.464 mag (aper02 +9.586), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624680285711487104 G=12.97 BP-RP=1.02 f129: resid=+4.979 mag (aper02 +6.392), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624680285711487104 G=12.97 BP-RP=1.02 f158: resid=+4.793 mag (aper02 +8.432), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624680285711487104 G=12.97 BP-RP=1.02 f184: resid=+3.646 mag (aper02 +5.223), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 624680285711487104 G=12.97 BP-RP=1.02 f213: resid=+3.646 mag (aper02 +3.638), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 624690731071953024 G=12.70 BP-RP=1.19 f213: resid=+1.954 mag (aper02 +2.404), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624698943049455744 G=12.24 BP-RP=0.83 f129: resid=+5.196 mag (aper02 +7.037), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624698943049455744 G=12.24 BP-RP=0.83 f158: resid=+7.034 mag (aper02 +6.904), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 624703272376496128 G=12.99 BP-RP=0.75 f087: resid=+4.334 mag (aper02 +6.063), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 624703272376496128 G=12.99 BP-RP=0.75 f106: resid=+3.814 mag (aper02 +6.798), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 624703272376496128 G=12.99 BP-RP=0.75 f158: resid=+3.716 mag (aper02 +5.472), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 624703272376496128 G=12.99 BP-RP=0.75 f184: resid=+3.793 mag (aper02 +5.168), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 694028339502609536 G=12.94 BP-RP=0.79 f062: resid=+6.836 mag (aper02 +6.434), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694028339502609536 G=12.94 BP-RP=0.79 f087: resid=+5.901 mag (aper02 +5.250), n_det=3, subfields=2, saturated-bit fraction 0.67 — FLUX-LOSS-OUTLIER

source 694028339502609536 G=12.94 BP-RP=0.79 f106: resid=+4.959 mag (aper02 +4.114), n_det=3, subfields=2, saturated-bit fraction 0.67 — FLUX-LOSS-OUTLIER

source 694028339502609536 G=12.94 BP-RP=0.79 f129: resid=+6.732 mag (aper02 +6.153), n_det=3, subfields=2, saturated-bit fraction 0.67 — FLUX-LOSS-OUTLIER

source 694028339502609536 G=12.94 BP-RP=0.79 f158: resid=+5.061 mag (aper02 +3.609), n_det=3, subfields=2, saturated-bit fraction 0.67 — FLUX-LOSS-OUTLIER

source 694028339502609536 G=12.94 BP-RP=0.79 f184: resid=+3.111 mag (aper02 +2.706), n_det=3, subfields=2, saturated-bit fraction 0.67 — FLUX-LOSS-OUTLIER

source 694032084714006272 G=11.68 BP-RP=1.24 f129: resid=+8.055 mag (aper02 +7.729), n_det=3, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694032084714006272 G=11.68 BP-RP=1.24 f184: resid=+6.960 mag (aper02 +6.756), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694032084714006272 G=11.68 BP-RP=1.24 f213: resid=+2.733 mag (aper02 +5.508), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694032222152954368 G=12.57 BP-RP=1.25 f129: resid=+4.867 mag (aper02 +7.480), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694032222152954368 G=12.57 BP-RP=1.25 f158: resid=+5.191 mag (aper02 +7.237), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694032222152954368 G=12.57 BP-RP=1.25 f184: resid=+3.677 mag (aper02 +5.276), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694032325232167808 G=12.02 BP-RP=0.81 f062: resid=+2.893 mag (aper02 +7.757), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694032325232167808 G=12.02 BP-RP=0.81 f106: resid=+3.180 mag (aper02 +6.982), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694032325232167808 G=12.02 BP-RP=0.81 f184: resid=+1.155 mag (aper02 +3.349), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694032325232167808 G=12.02 BP-RP=0.81 f213: resid=+0.993 mag (aper02 +3.158), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694036860718047232 G=10.11 BP-RP=0.74 f062: resid=+5.627 mag (aper02 +8.518), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694036860718047232 G=10.11 BP-RP=0.74 f087: resid=+7.511 mag (aper02 +6.686), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694036860718047232 G=10.11 BP-RP=0.74 f106: resid=+7.099 mag (aper02 +6.427), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694036860718047232 G=10.11 BP-RP=0.74 f129: resid=+6.752 mag (aper02 +6.419), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694036860718047232 G=10.11 BP-RP=0.74 f158: resid=+6.737 mag (aper02 +6.336), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694036860718047232 G=10.11 BP-RP=0.74 f184: resid=+5.410 mag (aper02 +8.209), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694036860718047232 G=10.11 BP-RP=0.74 f213: resid=+6.847 mag (aper02 +6.777), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694039334618712320 G=11.77 BP-RP=0.83 f106: resid=+3.318 mag (aper02 +8.387), n_det=3, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694039334618712320 G=11.77 BP-RP=0.83 f129: resid=+2.875 mag (aper02 +5.754), n_det=3, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694039334618712320 G=11.77 BP-RP=0.83 f213: resid=+1.773 mag (aper02 +2.587), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694043904463914880 G=11.77 BP-RP=0.97 f106: resid=+4.774 mag (aper02 +4.851), n_det=3, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694043904463914880 G=11.77 BP-RP=0.97 f129: resid=+4.653 mag (aper02 +4.891), n_det=3, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694043904463914880 G=11.77 BP-RP=0.97 f158: resid=+3.694 mag (aper02 +6.036), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694043904463914880 G=11.77 BP-RP=0.97 f184: resid=+2.032 mag (aper02 +3.485), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694085754625219840 G=12.38 BP-RP=0.69 f062: resid=+1.511 mag (aper02 +7.845), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694085754625219840 G=12.38 BP-RP=0.69 f106: resid=+1.370 mag (aper02 +7.813), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694085754625219840 G=12.38 BP-RP=0.69 f158: resid=+1.433 mag (aper02 +6.717), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694085754625219840 G=12.38 BP-RP=0.69 f184: resid=+4.122 mag (aper02 +7.329), n_det=4, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 694090182735273600 G=11.94 BP-RP=0.84 f062: resid=+1.847 mag (aper02 +6.239), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694090182735273600 G=11.94 BP-RP=0.84 f087: resid=+6.061 mag (aper02 +5.881), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694090182735273600 G=11.94 BP-RP=0.84 f106: resid=+6.961 mag (aper02 +6.582), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694090182735273600 G=11.94 BP-RP=0.84 f129: resid=+7.054 mag (aper02 +6.704), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694090182735273600 G=11.94 BP-RP=0.84 f158: resid=+6.448 mag (aper02 +6.276), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694090182735273600 G=11.94 BP-RP=0.84 f184: resid=+4.587 mag (aper02 +4.767), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694090182735273600 G=11.94 BP-RP=0.84 f213: resid=+3.285 mag (aper02 +4.259), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694096028186985472 G=12.79 BP-RP=1.00 f062: resid=+4.813 mag (aper02 +7.738), n_det=3, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694096028186985472 G=12.79 BP-RP=1.00 f087: resid=+7.804 mag (aper02 +7.026), n_det=4, subfields=2, saturated-bit fraction 0.75 — FLUX-LOSS-OUTLIER

source 694096028186985472 G=12.79 BP-RP=1.00 f106: resid=+6.811 mag (aper02 +7.137), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694096028186985472 G=12.79 BP-RP=1.00 f129: resid=+5.709 mag (aper02 +5.875), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694096028186985472 G=12.79 BP-RP=1.00 f158: resid=+5.045 mag (aper02 +6.144), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694098360353378432 G=12.18 BP-RP=0.74 f062: resid=+2.786 mag (aper02 +7.218), n_det=3, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694098360353378432 G=12.18 BP-RP=0.74 f087: resid=+1.306 mag (aper02 +7.526), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694098360353378432 G=12.18 BP-RP=0.74 f129: resid=+1.493 mag (aper02 +9.351), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694099361081604096 G=12.71 BP-RP=1.30 f087: resid=+7.951 mag (aper02 +7.300), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694099361081604096 G=12.71 BP-RP=1.30 f106: resid=+3.878 mag (aper02 +7.171), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694099361081604096 G=12.71 BP-RP=1.30 f129: resid=+4.729 mag (aper02 +7.190), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694099361081604096 G=12.71 BP-RP=1.30 f158: resid=+7.460 mag (aper02 +7.100), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694103759128081280 G=9.54 BP-RP=1.87 f062: resid=+7.643 mag (aper02 +7.296), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694103759128081280 G=9.54 BP-RP=1.87 f087: resid=+7.289 mag (aper02 +7.019), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694103759128081280 G=9.54 BP-RP=1.87 f106: resid=+6.974 mag (aper02 +6.455), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694103759128081280 G=9.54 BP-RP=1.87 f129: resid=+6.934 mag (aper02 +6.562), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694103759128081280 G=9.54 BP-RP=1.87 f158: resid=+6.903 mag (aper02 +6.505), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694103759128081280 G=9.54 BP-RP=1.87 f184: resid=+6.110 mag (aper02 +5.919), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694103759128081280 G=9.54 BP-RP=1.87 f213: resid=+5.866 mag (aper02 +5.822), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694111593148416768 G=12.94 BP-RP=1.19 f106: resid=+0.213 mag (aper02 +6.054), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694111593148416768 G=12.94 BP-RP=1.19 f129: resid=+4.729 mag (aper02 +5.935), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694111593148416768 G=12.94 BP-RP=1.19 f158: resid=+4.889 mag (aper02 +6.764), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694111593148416768 G=12.94 BP-RP=1.19 f184: resid=+1.354 mag (aper02 +2.823), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694113551653507968 G=12.93 BP-RP=1.16 f213: resid=+2.213 mag (aper02 +3.154), n_det=3, subfields=2, saturated-bit fraction 0.67 — FLUX-LOSS-OUTLIER

source 694113792171678592 G=12.57 BP-RP=1.20 f087: resid=+1.173 mag (aper02 +8.555), n_det=3, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694114719884611328 G=12.59 BP-RP=0.94 f087: resid=+1.111 mag (aper02 +8.575), n_det=3, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694114719884611328 G=12.59 BP-RP=0.94 f129: resid=+1.765 mag (aper02 +6.443), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694114719884611328 G=12.59 BP-RP=0.94 f158: resid=+0.631 mag (aper02 +9.916), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694114719884611328 G=12.59 BP-RP=0.94 f184: resid=+2.390 mag (aper02 +3.846), n_det=4, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 694114719884611328 G=12.59 BP-RP=0.94 f213: resid=+2.334 mag (aper02 +2.436), n_det=3, subfields=2, saturated-bit fraction 0.67 — FLUX-LOSS-OUTLIER

source 694491611854814848 G=12.39 BP-RP=0.99 f158: resid=+1.624 mag (aper02 +7.585), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694491744997976832 G=12.41 BP-RP=0.75 f062: resid=+0.308 mag (aper02 +7.301), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694491744997976832 G=12.41 BP-RP=0.75 f087: resid=+1.604 mag (aper02 +7.284), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694491744997976832 G=12.41 BP-RP=0.75 f106: resid=+1.244 mag (aper02 +7.525), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694491744997976832 G=12.41 BP-RP=0.75 f129: resid=+0.890 mag (aper02 +8.837), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694491744997976832 G=12.41 BP-RP=0.75 f158: resid=+1.339 mag (aper02 +5.878), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 694491744997976832 G=12.41 BP-RP=0.75 f213: resid=+0.936 mag (aper02 +2.832), n_det=4, subfields=2, saturated-bit fraction 0.75 — FLUX-LOSS-OUTLIER

source 694491749293767040 G=12.13 BP-RP=0.71 f158: resid=+1.434 mag (aper02 +4.136), n_det=4, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388752253251658752 G=10.76 BP-RP=0.86 f106: resid=+7.577 mag (aper02 +7.178), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388752253251658752 G=10.76 BP-RP=0.86 f129: resid=+7.860 mag (aper02 +7.366), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388752253251658752 G=10.76 BP-RP=0.86 f158: resid=+7.632 mag (aper02 +7.299), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388752253251658752 G=10.76 BP-RP=0.86 f184: resid=+7.745 mag (aper02 +8.300), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388752631208782592 G=10.83 BP-RP=1.19 f062: resid=+8.275 mag (aper02 +8.141), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388752631208782592 G=10.83 BP-RP=1.19 f087: resid=+9.500 mag (aper02 +8.668), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388752631208782592 G=10.83 BP-RP=1.19 f106: resid=+8.491 mag (aper02 +8.108), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388752631208782592 G=10.83 BP-RP=1.19 f129: resid=+7.925 mag (aper02 +7.792), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388752631208782592 G=10.83 BP-RP=1.19 f158: resid=+7.818 mag (aper02 +7.841), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388752631208782592 G=10.83 BP-RP=1.19 f184: resid=+6.987 mag (aper02 +6.663), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388752631208782592 G=10.83 BP-RP=1.19 f213: resid=+6.609 mag (aper02 +6.719), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388758300565611264 G=12.61 BP-RP=1.23 f087: resid=+7.192 mag (aper02 +6.495), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388758300565611264 G=12.61 BP-RP=1.23 f106: resid=+7.652 mag (aper02 +7.057), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388758300565611264 G=12.61 BP-RP=1.23 f129: resid=+7.492 mag (aper02 +6.916), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388758300565611264 G=12.61 BP-RP=1.23 f158: resid=+6.567 mag (aper02 +6.475), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388758300565611264 G=12.61 BP-RP=1.23 f184: resid=+1.099 mag (aper02 +4.956), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388758300565611264 G=12.61 BP-RP=1.23 f213: resid=+1.118 mag (aper02 +2.535), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388781145495180032 G=12.44 BP-RP=0.97 f087: resid=+8.927 mag (aper02 +8.478), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 1388781145495180032 G=12.44 BP-RP=0.97 f106: resid=+5.002 mag (aper02 +6.982), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388781145495180032 G=12.44 BP-RP=0.97 f158: resid=+4.681 mag (aper02 +7.938), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388781145495180032 G=12.44 BP-RP=0.97 f184: resid=+3.935 mag (aper02 +4.702), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388783005217483136 G=12.03 BP-RP=1.16 f106: resid=+7.122 mag (aper02 +6.827), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388783005217483136 G=12.03 BP-RP=1.16 f184: resid=+4.332 mag (aper02 +3.595), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388783005217483136 G=12.03 BP-RP=1.16 f213: resid=+2.387 mag (aper02 +2.961), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388784895003101696 G=12.15 BP-RP=1.18 f106: resid=+4.875 mag (aper02 +6.955), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388784895003101696 G=12.15 BP-RP=1.18 f129: resid=+6.777 mag (aper02 +6.698), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388784895003101696 G=12.15 BP-RP=1.18 f158: resid=+5.244 mag (aper02 +6.775), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388784895003101696 G=12.15 BP-RP=1.18 f213: resid=+1.638 mag (aper02 +2.669), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388788193537989632 G=12.82 BP-RP=1.21 f106: resid=+3.255 mag (aper02 +6.562), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388788193537989632 G=12.82 BP-RP=1.21 f158: resid=+2.873 mag (aper02 +4.947), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1388788193537989632 G=12.82 BP-RP=1.21 f213: resid=+1.978 mag (aper02 +2.404), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1391659808671811456 G=12.43 BP-RP=0.85 f106: resid=+4.276 mag (aper02 +7.121), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1391659808671811456 G=12.43 BP-RP=0.85 f184: resid=+1.137 mag (aper02 +3.686), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1391659808671811456 G=12.43 BP-RP=0.85 f213: resid=+4.033 mag (aper02 +4.061), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 1391754916427713920 G=12.95 BP-RP=0.84 f129: resid=+4.833 mag (aper02 +6.079), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 1391755294384829440 G=11.27 BP-RP=0.82 f087: resid=+6.573 mag (aper02 +5.748), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1391755294384829440 G=11.27 BP-RP=0.82 f106: resid=+7.184 mag (aper02 +6.700), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1391755294384829440 G=11.27 BP-RP=0.82 f129: resid=+3.000 mag (aper02 +5.460), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1391755294384829440 G=11.27 BP-RP=0.82 f184: resid=+5.064 mag (aper02 +5.086), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1391761715362133888 G=12.36 BP-RP=0.79 f129: resid=+8.527 mag (aper02 +8.263), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1391761715362133888 G=12.36 BP-RP=0.79 f158: resid=+7.656 mag (aper02 +7.368), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1391761715362133888 G=12.36 BP-RP=0.79 f184: resid=+0.561 mag (aper02 +5.909), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1391769691115218816 G=12.37 BP-RP=0.81 f213: resid=+3.721 mag (aper02 +5.290), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 1391790410037438592 G=11.47 BP-RP=0.66 f106: resid=+0.560 mag (aper02 +4.859), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1391790410037438592 G=11.47 BP-RP=0.66 f129: resid=+5.124 mag (aper02 +6.608), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1391790410037438592 G=11.47 BP-RP=0.66 f213: resid=+1.735 mag (aper02 +2.737), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1702982329892836864 G=12.67 BP-RP=0.72 f106: resid=+5.162 mag (aper02 +7.848), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 1702982329892836864 G=12.67 BP-RP=0.72 f158: resid=+7.826 mag (aper02 +7.876), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 1702984357117397888 G=12.34 BP-RP=1.08 f106: resid=+2.661 mag (aper02 +8.240), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1702984357117397888 G=12.34 BP-RP=1.08 f158: resid=+1.990 mag (aper02 +6.239), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1702984357117397888 G=12.34 BP-RP=1.08 f184: resid=+1.442 mag (aper02 +4.302), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1702984357117397888 G=12.34 BP-RP=1.08 f213: resid=+1.960 mag (aper02 +2.661), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703031567397694720 G=12.22 BP-RP=0.84 f087: resid=+6.466 mag (aper02 +5.826), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703031567397694720 G=12.22 BP-RP=0.84 f106: resid=+7.802 mag (aper02 +7.475), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703031567397694720 G=12.22 BP-RP=0.84 f129: resid=+6.488 mag (aper02 +5.854), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703031567397694720 G=12.22 BP-RP=0.84 f158: resid=+6.921 mag (aper02 +6.798), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703031567397694720 G=12.22 BP-RP=0.84 f184: resid=+4.747 mag (aper02 +5.128), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703032843003809280 G=12.36 BP-RP=0.85 f087: resid=+0.449 mag (aper02 +6.226), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703032843003809280 G=12.36 BP-RP=0.85 f158: resid=+1.608 mag (aper02 +6.367), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703035381328651648 G=11.66 BP-RP=0.78 f106: resid=+7.599 mag (aper02 +7.339), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703035381328651648 G=11.66 BP-RP=0.78 f129: resid=+5.093 mag (aper02 +7.863), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703035381328651648 G=11.66 BP-RP=0.78 f158: resid=+8.453 mag (aper02 +8.222), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703035381328651648 G=11.66 BP-RP=0.78 f184: resid=+7.578 mag (aper02 +7.461), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703035381328651648 G=11.66 BP-RP=0.78 f213: resid=+7.242 mag (aper02 +6.991), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 1703035518767604992 G=11.91 BP-RP=0.69 f087: resid=+8.550 mag (aper02 +7.933), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703035518767604992 G=11.91 BP-RP=0.69 f158: resid=+7.763 mag (aper02 +7.334), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703038340561958784 G=12.89 BP-RP=1.05 f106: resid=+1.105 mag (aper02 +5.906), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703043219644818304 G=11.16 BP-RP=0.91 f106: resid=+6.141 mag (aper02 +5.766), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703043219644818304 G=11.16 BP-RP=0.91 f129: resid=+5.901 mag (aper02 +5.711), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703048614123719424 G=9.32 BP-RP=0.73 f062: resid=+7.132 mag (aper02 +6.462), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703048614123719424 G=9.32 BP-RP=0.73 f087: resid=+5.666 mag (aper02 +7.954), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703048614123719424 G=9.32 BP-RP=0.73 f106: resid=+8.250 mag (aper02 +7.792), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703048614123719424 G=9.32 BP-RP=0.73 f129: resid=+8.798 mag (aper02 +8.496), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703048614123719424 G=9.32 BP-RP=0.73 f158: resid=+8.473 mag (aper02 +8.178), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703048614123719424 G=9.32 BP-RP=0.73 f184: resid=+6.596 mag (aper02 +6.541), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703048614123719424 G=9.32 BP-RP=0.73 f213: resid=+6.606 mag (aper02 +6.542), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703084240876341376 G=12.56 BP-RP=1.07 f158: resid=+7.198 mag (aper02 +6.935), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703084240876341376 G=12.56 BP-RP=1.07 f184: resid=+4.622 mag (aper02 +4.964), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703085237308753024 G=11.98 BP-RP=1.20 f158: resid=+8.579 mag (aper02 +8.526), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703085237308753024 G=11.98 BP-RP=1.20 f213: resid=+1.498 mag (aper02 +4.521), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703088402700961920 G=12.74 BP-RP=0.72 f062: resid=+6.200 mag (aper02 +7.232), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 1703090395565800832 G=12.55 BP-RP=0.98 f106: resid=+5.414 mag (aper02 +8.635), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 1703090395565800832 G=12.55 BP-RP=0.98 f213: resid=+3.596 mag (aper02 +5.699), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 1703135887859381760 G=12.69 BP-RP=1.16 f213: resid=+0.650 mag (aper02 +2.952), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703136502038414976 G=11.69 BP-RP=0.77 f062: resid=+2.379 mag (aper02 +9.889), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703136502038414976 G=11.69 BP-RP=0.77 f106: resid=+4.230 mag (aper02 +5.994), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703136502038414976 G=11.69 BP-RP=0.77 f184: resid=+3.332 mag (aper02 +4.892), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703136502038414976 G=11.69 BP-RP=0.77 f213: resid=+1.463 mag (aper02 +9.354), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703137056090625792 G=11.49 BP-RP=1.04 f158: resid=+6.011 mag (aper02 +6.051), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 1703137056090625792 G=11.49 BP-RP=1.04 f184: resid=+4.552 mag (aper02 +4.580), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621220744067507840 G=12.75 BP-RP=0.79 f062: resid=+1.293 mag (aper02 +9.571), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621406969554555776 G=11.79 BP-RP=1.21 f106: resid=+5.966 mag (aper02 +5.726), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621406969554555776 G=11.79 BP-RP=1.21 f129: resid=+6.214 mag (aper02 +5.739), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621406969554555776 G=11.79 BP-RP=1.21 f158: resid=+6.279 mag (aper02 +6.005), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621406969554555776 G=11.79 BP-RP=1.21 f184: resid=+5.002 mag (aper02 +5.184), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621407592324763264 G=12.89 BP-RP=0.70 f062: resid=+4.715 mag (aper02 +6.950), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621407592324763264 G=12.89 BP-RP=0.70 f106: resid=+1.127 mag (aper02 +4.699), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621408966714301312 G=8.07 BP-RP=0.27 f087: resid=+7.576 mag (aper02 +7.407), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621408966714301312 G=8.07 BP-RP=0.27 f106: resid=+7.190 mag (aper02 +7.429), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621408966714301312 G=8.07 BP-RP=0.27 f129: resid=+7.218 mag (aper02 +6.807), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621408966714301312 G=8.07 BP-RP=0.27 f158: resid=+6.643 mag (aper02 +6.430), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621408966714301312 G=8.07 BP-RP=0.27 f213: resid=+4.881 mag (aper02 +5.081), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621411539399755392 G=10.30 BP-RP=0.81 f062: resid=+8.370 mag (aper02 +7.533), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621411539399755392 G=10.30 BP-RP=0.81 f087: resid=+7.525 mag (aper02 +6.908), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621411539399755392 G=10.30 BP-RP=0.81 f106: resid=+7.837 mag (aper02 +6.991), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621411539399755392 G=10.30 BP-RP=0.81 f129: resid=+7.086 mag (aper02 +6.657), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621411539399755392 G=10.30 BP-RP=0.81 f158: resid=+7.485 mag (aper02 +6.862), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621411539399755392 G=10.30 BP-RP=0.81 f184: resid=+6.584 mag (aper02 +6.092), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621411539399755392 G=10.30 BP-RP=0.81 f213: resid=+5.355 mag (aper02 +5.419), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621425592532818304 G=12.44 BP-RP=1.18 f062: resid=+9.321 mag (aper02 +8.711), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621425592532818304 G=12.44 BP-RP=1.18 f087: resid=+5.256 mag (aper02 +6.697), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621425592532818304 G=12.44 BP-RP=1.18 f129: resid=+5.800 mag (aper02 +5.870), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621425592532818304 G=12.44 BP-RP=1.18 f158: resid=+3.888 mag (aper02 +4.662), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621425592532818304 G=12.44 BP-RP=1.18 f184: resid=+6.119 mag (aper02 +5.887), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621425592532818304 G=12.44 BP-RP=1.18 f213: resid=+4.832 mag (aper02 +5.053), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621429578262401408 G=12.61 BP-RP=1.24 f062: resid=+0.563 mag (aper02 +8.571), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621431197465011584 G=12.31 BP-RP=1.06 f213: resid=+1.998 mag (aper02 +2.479), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621431227529840896 G=12.72 BP-RP=1.42 f106: resid=+3.034 mag (aper02 +11.099), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621431227529840896 G=12.72 BP-RP=1.42 f158: resid=+4.977 mag (aper02 +4.737), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621431227529840896 G=12.72 BP-RP=1.42 f184: resid=+1.239 mag (aper02 +3.932), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621432773718079872 G=12.02 BP-RP=0.89 f087: resid=+5.169 mag (aper02 +7.597), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621432773718079872 G=12.02 BP-RP=0.89 f213: resid=+1.031 mag (aper02 +3.480), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621433701431003648 G=11.79 BP-RP=0.90 f129: resid=+4.026 mag (aper02 +6.339), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621433701431003648 G=11.79 BP-RP=0.90 f158: resid=+3.785 mag (aper02 +5.826), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621433701431003648 G=11.79 BP-RP=0.90 f213: resid=+0.498 mag (aper02 +3.431), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621434560424461440 G=12.47 BP-RP=0.96 f158: resid=+1.363 mag (aper02 +5.954), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 2621456383153251456 G=12.81 BP-RP=0.84 f087: resid=+6.095 mag (aper02 +4.267), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 2621456383153251456 G=12.81 BP-RP=0.84 f129: resid=+5.746 mag (aper02 +4.289), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 2621456383153251456 G=12.81 BP-RP=0.84 f158: resid=+6.330 mag (aper02 +6.036), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 2621456383153251456 G=12.81 BP-RP=0.84 f213: resid=+2.882 mag (aper02 +4.694), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 2621482152957022208 G=12.63 BP-RP=0.84 f184: resid=+3.614 mag (aper02 +5.360), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 2621482938936081408 G=12.68 BP-RP=1.19 f062: resid=+1.393 mag (aper02 +7.747), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016949375634230144 G=10.78 BP-RP=0.77 f062: resid=+5.977 mag (aper02 +5.427), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016949375634230144 G=10.78 BP-RP=0.77 f106: resid=+5.114 mag (aper02 +7.026), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016949375634230144 G=10.78 BP-RP=0.77 f158: resid=+6.292 mag (aper02 +5.854), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016949375634230144 G=10.78 BP-RP=0.77 f213: resid=+1.817 mag (aper02 +3.917), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016952364932805888 G=10.79 BP-RP=0.60 f106: resid=+3.835 mag (aper02 +6.460), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016952364932805888 G=10.79 BP-RP=0.60 f158: resid=+4.638 mag (aper02 +5.288), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016952364932805888 G=10.79 BP-RP=0.60 f213: resid=+3.255 mag (aper02 +3.651), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016953911120986240 G=9.84 BP-RP=0.72 f062: resid=+7.439 mag (aper02 +6.839), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016953911120986240 G=9.84 BP-RP=0.72 f106: resid=+6.910 mag (aper02 +6.523), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016953911120986240 G=9.84 BP-RP=0.72 f158: resid=+6.963 mag (aper02 +6.551), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016953911120986240 G=9.84 BP-RP=0.72 f213: resid=+5.367 mag (aper02 +5.483), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016986239338948224 G=9.64 BP-RP=0.19 f106: resid=+6.689 mag (aper02 +6.356), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016986239338948224 G=9.64 BP-RP=0.19 f158: resid=+5.431 mag (aper02 +5.387), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016986239338948224 G=9.64 BP-RP=0.19 f213: resid=+3.776 mag (aper02 +4.057), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016986793390762240 G=12.98 BP-RP=1.49 f158: resid=+2.045 mag (aper02 +6.733), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016986896469838848 G=10.47 BP-RP=1.12 f062: resid=+5.859 mag (aper02 +5.545), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016986896469838848 G=10.47 BP-RP=1.12 f106: resid=+6.081 mag (aper02 +5.555), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016986896469838848 G=10.47 BP-RP=1.12 f158: resid=+6.524 mag (aper02 +6.248), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3016986896469838848 G=10.47 BP-RP=1.12 f213: resid=+4.629 mag (aper02 +4.776), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017142060752098688 G=8.33 BP-RP=-0.05 f106: resid=+6.863 mag (aper02 +6.518), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017142060752098688 G=8.33 BP-RP=-0.05 f158: resid=+6.257 mag (aper02 +6.013), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017142060752098688 G=8.33 BP-RP=-0.05 f213: resid=+5.468 mag (aper02 +5.309), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017159622876498048 G=11.42 BP-RP=0.72 f106: resid=+5.159 mag (aper02 +4.666), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017159622876498048 G=11.42 BP-RP=0.72 f213: resid=+0.786 mag (aper02 +4.403), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017159794677502464 G=12.89 BP-RP=1.03 f106: resid=+1.045 mag (aper02 +7.794), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017159794677502464 G=12.89 BP-RP=1.03 f158: resid=+3.592 mag (aper02 +6.404), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017164222783340672 G=11.82 BP-RP=2.38 f213: resid=+5.302 mag (aper02 +5.493), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017170029579128064 G=12.93 BP-RP=2.41 f213: resid=+4.408 mag (aper02 +4.454), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017172713937378304 G=12.79 BP-RP=2.19 f062: resid=+2.891 mag (aper02 +4.991), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017172713937378304 G=12.79 BP-RP=2.19 f106: resid=+5.724 mag (aper02 +5.277), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017172713937378304 G=12.79 BP-RP=2.19 f158: resid=+6.481 mag (aper02 +6.130), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017172713937378304 G=12.79 BP-RP=2.19 f213: resid=+4.914 mag (aper02 +4.861), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017172851375602048 G=12.87 BP-RP=1.54 f106: resid=+4.307 mag (aper02 +5.276), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017173916527493632 G=11.67 BP-RP=0.84 f213: resid=+1.425 mag (aper02 +4.064), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017173916529941888 G=12.87 BP-RP=1.05 f106: resid=+6.079 mag (aper02 +5.736), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017173916529941888 G=12.87 BP-RP=1.05 f158: resid=+4.688 mag (aper02 +4.944), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017174741161205760 G=12.21 BP-RP=1.46 f062: resid=+3.454 mag (aper02 +6.232), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017174741161205760 G=12.21 BP-RP=1.46 f106: resid=+6.563 mag (aper02 +5.822), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017174741161205760 G=12.21 BP-RP=1.46 f158: resid=+6.761 mag (aper02 +6.172), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017174741161205760 G=12.21 BP-RP=1.46 f213: resid=+2.547 mag (aper02 +4.124), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017180337500633216 G=11.93 BP-RP=0.98 f106: resid=+3.497 mag (aper02 +15.902), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017180337500633216 G=11.93 BP-RP=0.98 f213: resid=+1.817 mag (aper02 +3.042), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017183399815320576 G=12.75 BP-RP=1.23 f062: resid=+0.226 mag (aper02 +8.496), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017183605973742976 G=9.41 BP-RP=0.11 f106: resid=+6.853 mag (aper02 +6.602), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017183605973742976 G=9.41 BP-RP=0.11 f158: resid=+6.728 mag (aper02 +6.564), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017183605973742976 G=9.41 BP-RP=0.11 f213: resid=+4.121 mag (aper02 +4.398), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017184121369813248 G=11.99 BP-RP=0.95 f106: resid=+4.098 mag (aper02 +6.442), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017184121369813248 G=11.99 BP-RP=0.95 f213: resid=+0.563 mag (aper02 +3.479), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017184636765899392 G=10.37 BP-RP=0.70 f062: resid=+8.595 mag (aper02 +7.603), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017184636765899392 G=10.37 BP-RP=0.70 f106: resid=+7.228 mag (aper02 +6.895), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017184636765899392 G=10.37 BP-RP=0.70 f158: resid=+6.587 mag (aper02 +6.292), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017184636765899392 G=10.37 BP-RP=0.70 f213: resid=+5.876 mag (aper02 +5.754), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017185461399602688 G=8.88 BP-RP=0.60 f213: resid=+5.406 mag (aper02 +5.614), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017187896645415936 G=11.62 BP-RP=0.85 f062: resid=+4.498 mag (aper02 +5.658), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017187896645415936 G=11.62 BP-RP=0.85 f106: resid=+6.333 mag (aper02 +5.639), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017187896645415936 G=11.62 BP-RP=0.85 f158: resid=+4.557 mag (aper02 +4.969), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017188347617639040 G=8.76 BP-RP=-0.08 f106: resid=+6.273 mag (aper02 +5.920), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017188347617639040 G=8.76 BP-RP=-0.08 f158: resid=+6.092 mag (aper02 +5.754), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017188622495553792 G=9.31 BP-RP=-0.02 f106: resid=+6.305 mag (aper02 +5.965), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017188622495553792 G=9.31 BP-RP=-0.02 f213: resid=+1.432 mag (aper02 +5.520), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017188966092933120 G=11.39 BP-RP=0.67 f213: resid=+0.415 mag (aper02 +3.329), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017190477921396096 G=9.79 BP-RP=0.11 f213: resid=+2.180 mag (aper02 +3.170), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017190477921606400 G=7.24 BP-RP=-0.23 f213: resid=+5.188 mag (aper02 +5.469), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017190821518793984 G=7.45 BP-RP=-0.16 f213: resid=+5.092 mag (aper02 +5.343), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017191641854553856 G=12.19 BP-RP=1.29 f213: resid=+3.367 mag (aper02 +4.539), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017191749231706752 G=9.64 BP-RP=0.56 f106: resid=+7.421 mag (aper02 +6.966), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017191779298914816 G=12.12 BP-RP=0.90 f158: resid=+3.261 mag (aper02 +4.461), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017191783588975744 G=11.28 BP-RP=0.89 f106: resid=+3.044 mag (aper02 +6.053), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017191783588975744 G=11.28 BP-RP=0.89 f158: resid=+4.086 mag (aper02 +5.287), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017196147278170240 G=8.59 BP-RP=0.38 f213: resid=+6.823 mag (aper02 +6.543), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017200541026788608 G=11.55 BP-RP=1.02 f106: resid=+3.809 mag (aper02 +6.950), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017200541026788608 G=11.55 BP-RP=1.02 f158: resid=+6.422 mag (aper02 +6.259), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017200541026788608 G=11.55 BP-RP=1.02 f213: resid=+4.246 mag (aper02 +4.270), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017227242841340288 G=11.89 BP-RP=1.70 f106: resid=+7.003 mag (aper02 +6.243), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017227242841340288 G=11.89 BP-RP=1.70 f158: resid=+6.411 mag (aper02 +6.185), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017227242841340288 G=11.89 BP-RP=1.70 f213: resid=+5.195 mag (aper02 +5.097), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017227448999770752 G=12.69 BP-RP=1.82 f158: resid=+6.301 mag (aper02 +5.772), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017227448999770752 G=12.69 BP-RP=1.82 f213: resid=+2.610 mag (aper02 +4.322), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017237653842191616 G=11.07 BP-RP=0.88 f213: resid=+3.906 mag (aper02 +4.283), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017237993141611776 G=12.23 BP-RP=1.14 f062: resid=+4.610 mag (aper02 +6.959), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3017237993141611776 G=12.23 BP-RP=1.14 f158: resid=+3.095 mag (aper02 +5.370), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017237993141611776 G=12.23 BP-RP=1.14 f213: resid=+1.907 mag (aper02 +3.048), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017238783415594112 G=8.47 BP-RP=-0.13 f106: resid=+6.687 mag (aper02 +6.265), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017238783415594112 G=8.47 BP-RP=-0.13 f158: resid=+7.147 mag (aper02 +6.535), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017238783415594112 G=8.47 BP-RP=-0.13 f213: resid=+5.132 mag (aper02 +5.344), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017243632436515584 G=10.50 BP-RP=0.30 f106: resid=+6.253 mag (aper02 +5.558), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017243632436515584 G=10.50 BP-RP=0.30 f158: resid=+2.685 mag (aper02 +6.586), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017244216552060672 G=12.73 BP-RP=1.27 f158: resid=+2.206 mag (aper02 +7.479), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017244422710493952 G=9.28 BP-RP=0.14 f106: resid=+6.694 mag (aper02 +6.205), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017244422710493952 G=9.28 BP-RP=0.14 f158: resid=+6.087 mag (aper02 +6.047), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017244422710493952 G=9.28 BP-RP=0.14 f213: resid=+2.965 mag (aper02 +3.950), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017246651795678720 G=12.61 BP-RP=1.56 f062: resid=+1.436 mag (aper02 +8.090), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017246651795678720 G=12.61 BP-RP=1.56 f106: resid=+5.796 mag (aper02 +5.220), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017246651795678720 G=12.61 BP-RP=1.56 f158: resid=+5.991 mag (aper02 +5.448), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017247618166246784 G=11.13 BP-RP=1.19 f062: resid=+7.743 mag (aper02 +7.495), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017247618166246784 G=11.13 BP-RP=1.19 f106: resid=+6.857 mag (aper02 +6.399), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017247618166246784 G=11.13 BP-RP=1.19 f158: resid=+6.874 mag (aper02 +6.550), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017247618166246784 G=11.13 BP-RP=1.19 f213: resid=+5.477 mag (aper02 +5.459), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017250019053914368 G=11.14 BP-RP=1.06 f062: resid=+4.186 mag (aper02 +5.760), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017250019053914368 G=11.14 BP-RP=1.06 f106: resid=+6.804 mag (aper02 +6.208), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017250019053914368 G=11.14 BP-RP=1.06 f158: resid=+6.899 mag (aper02 +6.376), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017250019053914368 G=11.14 BP-RP=1.06 f213: resid=+5.406 mag (aper02 +5.237), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017250126429614720 G=12.54 BP-RP=1.30 f062: resid=+1.334 mag (aper02 +7.008), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017250126429614720 G=12.54 BP-RP=1.30 f106: resid=+2.629 mag (aper02 +6.314), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017250847981552896 G=12.30 BP-RP=1.82 f106: resid=+5.807 mag (aper02 +5.405), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017250847981552896 G=12.30 BP-RP=1.82 f158: resid=+6.197 mag (aper02 +5.831), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017250847981552896 G=12.30 BP-RP=1.82 f213: resid=+4.770 mag (aper02 +4.705), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017251947493281536 G=12.54 BP-RP=1.58 f062: resid=+4.757 mag (aper02 +4.257), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017251947493281536 G=12.54 BP-RP=1.58 f106: resid=+6.174 mag (aper02 +5.656), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017251947493281536 G=12.54 BP-RP=1.58 f158: resid=+5.770 mag (aper02 +5.597), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017251947493281536 G=12.54 BP-RP=1.58 f213: resid=+1.283 mag (aper02 +3.793), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017256208100752384 G=8.84 BP-RP=1.25 f062: resid=+7.745 mag (aper02 +7.085), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017256208100752384 G=8.84 BP-RP=1.25 f106: resid=+6.148 mag (aper02 +5.784), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017256208100752384 G=8.84 BP-RP=1.25 f158: resid=+6.593 mag (aper02 +6.340), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017256208100752384 G=8.84 BP-RP=1.25 f213: resid=+5.493 mag (aper02 +5.629), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017257376331857536 G=10.81 BP-RP=1.21 f062: resid=+4.495 mag (aper02 +6.199), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017257376331857536 G=10.81 BP-RP=1.21 f106: resid=+6.339 mag (aper02 +5.772), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017257376331857536 G=10.81 BP-RP=1.21 f158: resid=+6.708 mag (aper02 +6.250), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017257376331857536 G=10.81 BP-RP=1.21 f213: resid=+4.416 mag (aper02 +5.084), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017260709226477056 G=11.16 BP-RP=1.03 f062: resid=+5.783 mag (aper02 +5.366), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017260709226477056 G=11.16 BP-RP=1.03 f106: resid=+6.532 mag (aper02 +5.852), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017260709226477056 G=11.16 BP-RP=1.03 f158: resid=+5.553 mag (aper02 +5.472), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017260709226477056 G=11.16 BP-RP=1.03 f213: resid=+5.110 mag (aper02 +5.002), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017260709226477952 G=10.09 BP-RP=0.79 f062: resid=+3.138 mag (aper02 +9.746), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017260709226477952 G=10.09 BP-RP=0.79 f106: resid=+6.662 mag (aper02 +6.279), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017260709226477952 G=10.09 BP-RP=0.79 f158: resid=+6.133 mag (aper02 +6.046), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017260709226477952 G=10.09 BP-RP=0.79 f213: resid=+4.162 mag (aper02 +4.936), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017261293342035968 G=8.69 BP-RP=0.63 f062: resid=+7.398 mag (aper02 +6.836), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017261293342035968 G=8.69 BP-RP=0.63 f106: resid=+6.922 mag (aper02 +6.582), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017261293342035968 G=8.69 BP-RP=0.63 f158: resid=+6.305 mag (aper02 +6.251), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017261293342035968 G=8.69 BP-RP=0.63 f213: resid=+5.975 mag (aper02 +5.912), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017262221052015232 G=12.73 BP-RP=1.58 f158: resid=+5.407 mag (aper02 +5.128), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017262221052015232 G=12.73 BP-RP=1.58 f213: resid=+3.321 mag (aper02 +3.638), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017262221054962944 G=12.98 BP-RP=1.59 f158: resid=+5.582 mag (aper02 +5.373), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017262221054962944 G=12.98 BP-RP=1.59 f213: resid=+3.092 mag (aper02 +3.408), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017265377852811776 G=12.59 BP-RP=1.60 f062: resid=+5.584 mag (aper02 +4.692), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017265377852811776 G=12.59 BP-RP=1.60 f158: resid=+4.870 mag (aper02 +4.835), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017265377852811776 G=12.59 BP-RP=1.60 f213: resid=+3.182 mag (aper02 +3.603), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017265515291765760 G=9.99 BP-RP=1.17 f062: resid=+6.729 mag (aper02 +6.182), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017265515291765760 G=9.99 BP-RP=1.17 f106: resid=+6.764 mag (aper02 +6.339), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017265515291765760 G=9.99 BP-RP=1.17 f158: resid=+6.187 mag (aper02 +6.088), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017265515291765760 G=9.99 BP-RP=1.17 f213: resid=+5.060 mag (aper02 +5.583), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017265760107995904 G=12.86 BP-RP=1.88 f062: resid=+4.820 mag (aper02 +4.545), n_det=3, subfields=3, saturated-bit fraction 0.67 — FLUX-LOSS-OUTLIER

source 3017265760107995904 G=12.86 BP-RP=1.88 f106: resid=+5.361 mag (aper02 +6.631), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017265760107995904 G=12.86 BP-RP=1.88 f158: resid=+4.747 mag (aper02 +4.718), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017265760107995904 G=12.86 BP-RP=1.88 f213: resid=+2.285 mag (aper02 +3.672), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017266168126793984 G=12.89 BP-RP=1.93 f062: resid=+4.858 mag (aper02 +4.260), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017266168126793984 G=12.89 BP-RP=1.93 f106: resid=+5.045 mag (aper02 +4.581), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017266168126793984 G=12.89 BP-RP=1.93 f158: resid=+5.335 mag (aper02 +4.976), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017266168126793984 G=12.89 BP-RP=1.93 f213: resid=+3.316 mag (aper02 +3.985), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017266206784582144 G=12.76 BP-RP=1.52 f062: resid=+6.627 mag (aper02 +5.928), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3017266206784582144 G=12.76 BP-RP=1.52 f158: resid=+5.005 mag (aper02 +4.672), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017267306296233216 G=12.67 BP-RP=1.63 f158: resid=+5.818 mag (aper02 +5.427), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017267306296233216 G=12.67 BP-RP=1.63 f213: resid=+3.117 mag (aper02 +4.596), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017267478094926720 G=11.73 BP-RP=1.58 f062: resid=+4.770 mag (aper02 +4.821), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017267478094926720 G=11.73 BP-RP=1.58 f106: resid=+6.656 mag (aper02 +5.979), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017267478094926720 G=11.73 BP-RP=1.58 f158: resid=+5.176 mag (aper02 +6.129), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017267478094926720 G=11.73 BP-RP=1.58 f213: resid=+3.938 mag (aper02 +5.109), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017269947698014336 G=11.93 BP-RP=1.35 f062: resid=+5.501 mag (aper02 +4.958), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017269947698014336 G=11.93 BP-RP=1.35 f158: resid=+5.793 mag (aper02 +5.654), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017269947698014336 G=11.93 BP-RP=1.35 f213: resid=+5.609 mag (aper02 +5.629), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017270020715558144 G=10.73 BP-RP=0.68 f062: resid=+5.960 mag (aper02 +5.489), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017270020715558144 G=10.73 BP-RP=0.68 f106: resid=+6.988 mag (aper02 +6.278), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017270020715558144 G=10.73 BP-RP=0.68 f158: resid=+6.673 mag (aper02 +5.999), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017270020715558144 G=10.73 BP-RP=0.68 f213: resid=+3.793 mag (aper02 +5.380), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017270669252519680 G=12.22 BP-RP=1.70 f062: resid=+5.517 mag (aper02 +4.721), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017270669252519680 G=12.22 BP-RP=1.70 f106: resid=+5.648 mag (aper02 +5.161), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017270669252519680 G=12.22 BP-RP=1.70 f158: resid=+6.524 mag (aper02 +5.909), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017270669252519680 G=12.22 BP-RP=1.70 f213: resid=+6.073 mag (aper02 +5.741), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017271429476435712 G=12.97 BP-RP=2.47 f062: resid=+1.751 mag (aper02 +4.725), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3017271429476435712 G=12.97 BP-RP=2.47 f213: resid=+4.259 mag (aper02 +4.333), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017273692911065856 G=12.05 BP-RP=1.74 f213: resid=+3.592 mag (aper02 +4.672), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017275724443736320 G=12.67 BP-RP=2.43 f213: resid=+5.438 mag (aper02 +5.255), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017276720895733504 G=12.30 BP-RP=2.13 f106: resid=+6.572 mag (aper02 +6.137), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017276720895733504 G=12.30 BP-RP=2.13 f158: resid=+6.218 mag (aper02 +5.751), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017276720895733504 G=12.30 BP-RP=2.13 f213: resid=+5.599 mag (aper02 +5.732), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017276858315104256 G=12.89 BP-RP=2.15 f106: resid=+4.866 mag (aper02 +4.782), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017276858315104256 G=12.89 BP-RP=2.15 f213: resid=+4.859 mag (aper02 +5.036), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017286925718459520 G=12.54 BP-RP=1.06 f213: resid=+1.090 mag (aper02 +3.078), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017291736081784832 G=11.23 BP-RP=0.56 f106: resid=+5.338 mag (aper02 +5.354), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017291736081784832 G=11.23 BP-RP=0.56 f158: resid=+4.333 mag (aper02 +4.985), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017291736081784832 G=11.23 BP-RP=0.56 f213: resid=+1.231 mag (aper02 +3.456), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017302452011303808 G=11.52 BP-RP=1.53 f106: resid=+6.856 mag (aper02 +6.384), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017302452011303808 G=11.52 BP-RP=1.53 f158: resid=+6.086 mag (aper02 +5.768), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017325649146578304 G=9.87 BP-RP=0.29 f106: resid=+6.767 mag (aper02 +6.511), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017325649146578304 G=9.87 BP-RP=0.29 f158: resid=+6.115 mag (aper02 +5.777), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017325649146578304 G=9.87 BP-RP=0.29 f213: resid=+4.310 mag (aper02 +4.381), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017328329222740608 G=12.29 BP-RP=1.16 f106: resid=+7.020 mag (aper02 +6.150), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017328329222740608 G=12.29 BP-RP=1.16 f158: resid=+5.810 mag (aper02 +5.458), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017328329222740608 G=12.29 BP-RP=1.16 f213: resid=+1.416 mag (aper02 +1.731), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017330837463994240 G=12.88 BP-RP=0.97 f106: resid=+2.624 mag (aper02 +6.265), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017331073673368832 G=11.86 BP-RP=2.39 f062: resid=+1.865 mag (aper02 +7.488), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017331073673368832 G=11.86 BP-RP=2.39 f213: resid=+4.884 mag (aper02 +5.180), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017331692148659072 G=12.01 BP-RP=1.13 f213: resid=+1.693 mag (aper02 +3.776), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017331765180004608 G=10.62 BP-RP=0.70 f213: resid=+3.271 mag (aper02 +3.412), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017332344983687552 G=12.27 BP-RP=1.78 f213: resid=+4.447 mag (aper02 +4.668), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017334544006942976 G=12.15 BP-RP=2.74 f213: resid=+4.520 mag (aper02 +4.692), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017339083801172608 G=9.06 BP-RP=1.23 f158: resid=+7.372 mag (aper02 +7.181), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017339083801172608 G=9.06 BP-RP=1.23 f213: resid=+6.189 mag (aper02 +6.355), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017340522601417344 G=11.65 BP-RP=2.18 f062: resid=+4.612 mag (aper02 +7.847), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017340522601417344 G=11.65 BP-RP=2.18 f106: resid=+7.417 mag (aper02 +6.712), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017340522601417344 G=11.65 BP-RP=2.18 f213: resid=+5.528 mag (aper02 +6.002), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017346295038911104 G=12.45 BP-RP=1.22 f062: resid=+6.059 mag (aper02 +5.613), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017346295038911104 G=12.45 BP-RP=1.22 f106: resid=+6.707 mag (aper02 +6.337), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017346295038911104 G=12.45 BP-RP=1.22 f158: resid=+6.081 mag (aper02 +5.638), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017346295038911104 G=12.45 BP-RP=1.22 f213: resid=+6.640 mag (aper02 +6.329), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017346952181227776 G=9.82 BP-RP=0.68 f062: resid=+6.188 mag (aper02 +5.673), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017346952181227776 G=9.82 BP-RP=0.68 f106: resid=+6.802 mag (aper02 +6.185), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017346952181227776 G=9.82 BP-RP=0.68 f158: resid=+5.740 mag (aper02 +5.947), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017346952181227776 G=9.82 BP-RP=0.68 f213: resid=+4.306 mag (aper02 +4.471), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017346952181228416 G=11.91 BP-RP=1.38 f062: resid=+6.212 mag (aper02 +5.867), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017346952181228416 G=11.91 BP-RP=1.38 f106: resid=+6.018 mag (aper02 +5.895), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017346952181228416 G=11.91 BP-RP=1.38 f158: resid=+5.461 mag (aper02 +5.209), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017346952181228416 G=11.91 BP-RP=1.38 f213: resid=+5.344 mag (aper02 +5.408), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017347673735214592 G=11.05 BP-RP=1.08 f062: resid=+5.542 mag (aper02 +5.058), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017347673735214592 G=11.05 BP-RP=1.08 f106: resid=+5.516 mag (aper02 +5.305), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017347673735214592 G=11.05 BP-RP=1.08 f158: resid=+4.146 mag (aper02 +4.087), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017347673735214592 G=11.05 BP-RP=1.08 f213: resid=+2.963 mag (aper02 +3.209), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017347914245946624 G=12.04 BP-RP=1.35 f106: resid=+5.414 mag (aper02 +5.018), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017347914245946624 G=12.04 BP-RP=1.35 f158: resid=+5.265 mag (aper02 +4.774), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017347914245946624 G=12.04 BP-RP=1.35 f213: resid=+3.684 mag (aper02 +3.737), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017347914253414016 G=11.65 BP-RP=1.32 f106: resid=+5.448 mag (aper02 +5.109), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017347914253414016 G=11.65 BP-RP=1.32 f158: resid=+5.437 mag (aper02 +5.126), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017347914253414016 G=11.65 BP-RP=1.32 f213: resid=+3.571 mag (aper02 +3.806), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017350590003942144 G=11.42 BP-RP=0.97 f062: resid=+5.318 mag (aper02 +4.844), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017350590003942144 G=11.42 BP-RP=0.97 f106: resid=+5.789 mag (aper02 +5.357), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017350590003942144 G=11.42 BP-RP=0.97 f158: resid=+2.773 mag (aper02 +4.927), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017350590003942144 G=11.42 BP-RP=0.97 f213: resid=+2.630 mag (aper02 +3.151), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017350594307100032 G=12.01 BP-RP=0.97 f062: resid=+4.572 mag (aper02 +4.183), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017350594307100032 G=12.01 BP-RP=0.97 f106: resid=+5.767 mag (aper02 +5.029), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017350594307100032 G=12.01 BP-RP=0.97 f158: resid=+2.176 mag (aper02 +4.329), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017351281508369920 G=10.27 BP-RP=1.19 f062: resid=+7.032 mag (aper02 +6.633), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017351281508369920 G=10.27 BP-RP=1.19 f106: resid=+6.385 mag (aper02 +5.993), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017351281508369920 G=10.27 BP-RP=1.19 f158: resid=+6.451 mag (aper02 +6.149), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017351281508369920 G=10.27 BP-RP=1.19 f213: resid=+3.823 mag (aper02 +5.241), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017354992360111616 G=9.19 BP-RP=-0.03 f106: resid=+6.720 mag (aper02 +5.920), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017354992360111616 G=9.19 BP-RP=-0.03 f158: resid=+5.986 mag (aper02 +5.623), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017354992360111616 G=9.19 BP-RP=-0.03 f213: resid=+2.914 mag (aper02 +4.503), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017357878581178368 G=10.65 BP-RP=0.37 f158: resid=+3.044 mag (aper02 +6.317), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017358978089804672 G=12.04 BP-RP=1.31 f062: resid=+4.956 mag (aper02 +4.776), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017358978089804672 G=12.04 BP-RP=1.31 f106: resid=+5.710 mag (aper02 +5.033), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017358978089804672 G=12.04 BP-RP=1.31 f158: resid=+5.690 mag (aper02 +5.229), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017358978089804672 G=12.04 BP-RP=1.31 f213: resid=+3.061 mag (aper02 +3.528), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017359768363768832 G=12.88 BP-RP=1.93 f062: resid=+5.605 mag (aper02 +4.900), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017359768363768832 G=12.88 BP-RP=1.93 f106: resid=+6.077 mag (aper02 +5.469), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017359768363768832 G=12.88 BP-RP=1.93 f158: resid=+5.513 mag (aper02 +5.199), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017359768363768832 G=12.88 BP-RP=1.93 f213: resid=+1.850 mag (aper02 +3.194), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017359905802385152 G=9.51 BP-RP=0.05 f106: resid=+5.679 mag (aper02 +5.353), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017359905802385152 G=9.51 BP-RP=0.05 f158: resid=+5.164 mag (aper02 +4.841), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017359905802385152 G=9.51 BP-RP=0.05 f213: resid=+0.734 mag (aper02 +2.685), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360348171372672 G=8.35 BP-RP=0.30 f158: resid=+6.252 mag (aper02 +5.880), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360348171372672 G=8.35 BP-RP=0.30 f213: resid=+4.576 mag (aper02 +4.956), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360554330360320 G=12.17 BP-RP=1.57 f062: resid=+5.691 mag (aper02 +4.894), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360554330360320 G=12.17 BP-RP=1.57 f106: resid=+5.887 mag (aper02 +5.308), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360554330360320 G=12.17 BP-RP=1.57 f158: resid=+4.630 mag (aper02 +4.580), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360554330360320 G=12.17 BP-RP=1.57 f213: resid=+4.299 mag (aper02 +4.996), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3017360554330362752 G=12.83 BP-RP=1.95 f062: resid=+4.971 mag (aper02 +4.406), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360554330362752 G=12.83 BP-RP=1.95 f106: resid=+5.795 mag (aper02 +5.047), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360554330362752 G=12.83 BP-RP=1.95 f158: resid=+4.546 mag (aper02 +4.675), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360554330362752 G=12.83 BP-RP=1.95 f213: resid=+3.233 mag (aper02 +4.475), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360661716621696 G=11.44 BP-RP=1.36 f062: resid=+6.027 mag (aper02 +5.433), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360661716621696 G=11.44 BP-RP=1.36 f106: resid=+6.240 mag (aper02 +5.919), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360661716621696 G=11.44 BP-RP=1.36 f158: resid=+5.374 mag (aper02 +5.221), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360661716621696 G=11.44 BP-RP=1.36 f213: resid=+3.261 mag (aper02 +3.880), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360799155290368 G=8.28 BP-RP=0.14 f106: resid=+6.368 mag (aper02 +5.867), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360799155290368 G=8.28 BP-RP=0.14 f158: resid=+5.301 mag (aper02 +4.922), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360799155290368 G=8.28 BP-RP=0.14 f213: resid=+4.567 mag (aper02 +4.500), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360833515044480 G=6.33 BP-RP=-0.12 f106: resid=+7.311 mag (aper02 +7.112), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360833515044480 G=6.33 BP-RP=-0.12 f158: resid=+6.044 mag (aper02 +6.051), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360833515044480 G=6.33 BP-RP=-0.12 f213: resid=+4.734 mag (aper02 +4.583), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360936614026240 G=5.05 BP-RP=-0.03 f158: resid=+6.846 mag (aper02 +6.956), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017360936614026240 G=5.05 BP-RP=-0.03 f213: resid=+5.913 mag (aper02 +5.975), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017361108392950016 G=12.65 BP-RP=1.66 f062: resid=+5.125 mag (aper02 +4.412), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017361108392950016 G=12.65 BP-RP=1.66 f106: resid=+4.846 mag (aper02 +4.469), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017361108392950016 G=12.65 BP-RP=1.66 f158: resid=+4.710 mag (aper02 +4.849), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017361108393637120 G=11.80 BP-RP=1.65 f062: resid=+5.480 mag (aper02 +4.695), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017361108393637120 G=11.80 BP-RP=1.65 f106: resid=+4.917 mag (aper02 +4.604), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017361108393637120 G=11.80 BP-RP=1.65 f158: resid=+5.107 mag (aper02 +4.669), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017361108393637120 G=11.80 BP-RP=1.65 f213: resid=+4.474 mag (aper02 +4.188), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017361933025590016 G=9.00 BP-RP=-0.03 f106: resid=+5.883 mag (aper02 +5.581), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017361933025590016 G=9.00 BP-RP=-0.03 f158: resid=+5.496 mag (aper02 +5.056), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017361933025590016 G=9.00 BP-RP=-0.03 f213: resid=+3.606 mag (aper02 +4.033), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363238695654016 G=10.91 BP-RP=1.20 f062: resid=+5.821 mag (aper02 +5.223), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363238695654016 G=10.91 BP-RP=1.20 f106: resid=+5.651 mag (aper02 +5.665), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363238695654016 G=10.91 BP-RP=1.20 f158: resid=+5.461 mag (aper02 +5.291), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363238695654016 G=10.91 BP-RP=1.20 f213: resid=+4.960 mag (aper02 +5.007), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363685373806848 G=10.10 BP-RP=0.30 f106: resid=+6.246 mag (aper02 +5.499), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363685373806848 G=10.10 BP-RP=0.30 f158: resid=+6.590 mag (aper02 +6.076), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363685373806848 G=10.10 BP-RP=0.30 f213: resid=+5.532 mag (aper02 +6.093), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363921584733312 G=12.93 BP-RP=1.90 f062: resid=+4.358 mag (aper02 +3.930), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363921584733312 G=12.93 BP-RP=1.90 f106: resid=+5.379 mag (aper02 +4.646), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363921584733312 G=12.93 BP-RP=1.90 f158: resid=+3.612 mag (aper02 +4.084), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363921584733312 G=12.93 BP-RP=1.90 f213: resid=+2.250 mag (aper02 +3.211), n_det=3, subfields=3, saturated-bit fraction 0.67 — FLUX-LOSS-OUTLIER

source 3017363955944478976 G=12.94 BP-RP=2.04 f062: resid=+3.719 mag (aper02 +3.649), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363955944478976 G=12.94 BP-RP=2.04 f106: resid=+4.555 mag (aper02 +4.424), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363955944478976 G=12.94 BP-RP=2.04 f158: resid=+2.734 mag (aper02 +4.193), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363955944598016 G=11.97 BP-RP=1.87 f062: resid=+1.440 mag (aper02 +3.809), n_det=4, subfields=4, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363955944598016 G=11.97 BP-RP=1.87 f106: resid=+5.025 mag (aper02 +4.532), n_det=4, subfields=4, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363955944598016 G=11.97 BP-RP=1.87 f158: resid=+4.728 mag (aper02 +4.456), n_det=4, subfields=4, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363955944598016 G=11.97 BP-RP=1.87 f213: resid=+3.324 mag (aper02 +3.366), n_det=4, subfields=4, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363994611276032 G=12.98 BP-RP=1.88 f062: resid=+4.021 mag (aper02 +4.494), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363994611276032 G=12.98 BP-RP=1.88 f106: resid=+3.497 mag (aper02 +5.103), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363994611276032 G=12.98 BP-RP=1.88 f158: resid=+5.081 mag (aper02 +4.567), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363994611276032 G=12.98 BP-RP=1.88 f213: resid=+5.019 mag (aper02 +5.324), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3017363994611283840 G=11.54 BP-RP=1.89 f062: resid=+5.497 mag (aper02 +4.995), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363994611283840 G=11.54 BP-RP=1.89 f106: resid=+2.671 mag (aper02 +5.102), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363994611283840 G=11.54 BP-RP=1.89 f158: resid=+4.658 mag (aper02 +4.529), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017363994611283840 G=11.54 BP-RP=1.89 f213: resid=+5.456 mag (aper02 +5.572), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3017364028971010432 G=12.18 BP-RP=1.38 f062: resid=+2.668 mag (aper02 +4.406), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364028971010432 G=12.18 BP-RP=1.38 f106: resid=+4.836 mag (aper02 +5.270), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364028971010432 G=12.18 BP-RP=1.38 f158: resid=+4.356 mag (aper02 +3.867), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364028971010432 G=12.18 BP-RP=1.38 f213: resid=+3.916 mag (aper02 +4.138), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364059023817600 G=12.45 BP-RP=1.59 f062: resid=+4.740 mag (aper02 +4.094), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364059023817600 G=12.45 BP-RP=1.59 f106: resid=+4.595 mag (aper02 +4.070), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364059023817600 G=12.45 BP-RP=1.59 f158: resid=+3.917 mag (aper02 +3.799), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364059023817600 G=12.45 BP-RP=1.59 f213: resid=+1.522 mag (aper02 +2.702), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364063330465152 G=6.60 BP-RP=0.29 f106: resid=+7.056 mag (aper02 +6.733), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364063330465152 G=6.60 BP-RP=0.29 f158: resid=+6.416 mag (aper02 +6.100), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364063330465152 G=6.60 BP-RP=0.29 f213: resid=+4.646 mag (aper02 +4.742), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364063330467072 G=12.90 BP-RP=3.29 f062: resid=+2.889 mag (aper02 +4.039), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364063330467072 G=12.90 BP-RP=3.29 f213: resid=+3.096 mag (aper02 +3.530), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364063330718080 G=4.98 BP-RP=0.14 f158: resid=+7.579 mag (aper02 +7.448), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364063330718080 G=4.98 BP-RP=0.14 f213: resid=+5.935 mag (aper02 +6.307), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364063331140224 G=9.98 BP-RP=0.51 f062: resid=+5.738 mag (aper02 +5.366), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364063331140224 G=9.98 BP-RP=0.51 f106: resid=+5.169 mag (aper02 +4.795), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364063331140224 G=9.98 BP-RP=0.51 f158: resid=+4.426 mag (aper02 +4.343), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364063331140224 G=9.98 BP-RP=0.51 f213: resid=+1.795 mag (aper02 +5.866), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364127743288320 G=12.30 BP-RP=2.20 f062: resid=+5.268 mag (aper02 +4.292), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364127743288320 G=12.30 BP-RP=2.20 f106: resid=+4.927 mag (aper02 +4.561), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364127743288320 G=12.30 BP-RP=2.20 f158: resid=+4.725 mag (aper02 +4.499), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364127743288320 G=12.30 BP-RP=2.20 f213: resid=+3.569 mag (aper02 +4.023), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364127743288704 G=9.71 BP-RP=1.39 f062: resid=+5.999 mag (aper02 +5.501), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364127743288704 G=9.71 BP-RP=1.39 f106: resid=+5.974 mag (aper02 +5.496), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364127743288704 G=9.71 BP-RP=1.39 f158: resid=+5.809 mag (aper02 +5.645), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364127743288704 G=9.71 BP-RP=1.39 f213: resid=+4.663 mag (aper02 +4.575), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364127743299328 G=11.46 BP-RP=1.83 f062: resid=+5.109 mag (aper02 +4.757), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364127743299328 G=11.46 BP-RP=1.83 f106: resid=+5.752 mag (aper02 +5.393), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364127743299328 G=11.46 BP-RP=1.83 f158: resid=+4.866 mag (aper02 +4.765), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364127743299328 G=11.46 BP-RP=1.83 f213: resid=+3.991 mag (aper02 +4.231), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364132049943680 G=7.83 BP-RP=0.59 f062: resid=+7.266 mag (aper02 +6.770), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364132049943680 G=7.83 BP-RP=0.59 f106: resid=+6.984 mag (aper02 +6.625), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364132049943680 G=7.83 BP-RP=0.59 f158: resid=+6.304 mag (aper02 +5.875), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364132049943680 G=7.83 BP-RP=0.59 f213: resid=+4.855 mag (aper02 +4.663), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364132050194688 G=6.64 BP-RP=0.22 f106: resid=+6.980 mag (aper02 +7.236), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364132050194688 G=6.64 BP-RP=0.22 f158: resid=+6.086 mag (aper02 +5.876), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364132050194688 G=6.64 BP-RP=0.22 f213: resid=+4.691 mag (aper02 +4.698), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364162103039104 G=12.36 BP-RP=1.85 f062: resid=+5.098 mag (aper02 +4.520), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364162103039104 G=12.36 BP-RP=1.85 f106: resid=+4.517 mag (aper02 +4.127), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364162103039104 G=12.36 BP-RP=1.85 f158: resid=+4.504 mag (aper02 +4.337), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364162103039104 G=12.36 BP-RP=1.85 f213: resid=+3.693 mag (aper02 +3.980), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364368261463936 G=12.15 BP-RP=2.03 f062: resid=+2.500 mag (aper02 +4.566), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364368261463936 G=12.15 BP-RP=2.03 f106: resid=+5.179 mag (aper02 +5.001), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364368261463936 G=12.15 BP-RP=2.03 f158: resid=+4.987 mag (aper02 +4.965), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364368261463936 G=12.15 BP-RP=2.03 f213: resid=+4.266 mag (aper02 +4.369), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364372568073472 G=10.35 BP-RP=0.64 f062: resid=+5.779 mag (aper02 +5.428), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364372568073472 G=10.35 BP-RP=0.64 f106: resid=+5.945 mag (aper02 +5.421), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364372568073472 G=10.35 BP-RP=0.64 f158: resid=+4.906 mag (aper02 +4.864), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364372568073472 G=10.35 BP-RP=0.64 f213: resid=+3.497 mag (aper02 +3.924), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364613106426496 G=11.09 BP-RP=1.61 f062: resid=+6.416 mag (aper02 +5.702), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364613106426496 G=11.09 BP-RP=1.61 f106: resid=+6.355 mag (aper02 +5.952), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364613106426496 G=11.09 BP-RP=1.61 f158: resid=+5.844 mag (aper02 +5.897), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364613106426496 G=11.09 BP-RP=1.61 f213: resid=+5.389 mag (aper02 +5.687), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364647449498624 G=12.94 BP-RP=1.76 f106: resid=+4.757 mag (aper02 +4.360), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364647449498624 G=12.94 BP-RP=1.76 f158: resid=+4.793 mag (aper02 +4.499), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017364647449498624 G=12.94 BP-RP=1.76 f213: resid=+5.411 mag (aper02 +5.691), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3017365643879095040 G=9.47 BP-RP=0.73 f062: resid=+6.211 mag (aper02 +5.718), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365643879095040 G=9.47 BP-RP=0.73 f106: resid=+6.269 mag (aper02 +5.918), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365643879095040 G=9.47 BP-RP=0.73 f158: resid=+5.210 mag (aper02 +5.151), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365643879095040 G=9.47 BP-RP=0.73 f213: resid=+4.503 mag (aper02 +4.351), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365880089961728 G=12.12 BP-RP=1.19 f062: resid=+4.802 mag (aper02 +5.610), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365880089961728 G=12.12 BP-RP=1.19 f106: resid=+4.654 mag (aper02 +4.712), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365880089961728 G=12.12 BP-RP=1.19 f158: resid=+4.730 mag (aper02 +4.543), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365880089961728 G=12.12 BP-RP=1.19 f213: resid=+2.151 mag (aper02 +2.419), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365880089976064 G=12.67 BP-RP=1.43 f062: resid=+5.091 mag (aper02 +4.669), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365880089976064 G=12.67 BP-RP=1.43 f106: resid=+5.192 mag (aper02 +4.894), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365880089976064 G=12.67 BP-RP=1.43 f158: resid=+5.711 mag (aper02 +4.924), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365880089976064 G=12.67 BP-RP=1.43 f213: resid=+2.051 mag (aper02 +2.459), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365884415211904 G=11.74 BP-RP=2.16 f062: resid=+3.043 mag (aper02 +5.136), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365884415211904 G=11.74 BP-RP=2.16 f106: resid=+5.549 mag (aper02 +5.245), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365884415211904 G=11.74 BP-RP=2.16 f158: resid=+5.401 mag (aper02 +5.071), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365884415211904 G=11.74 BP-RP=2.16 f213: resid=+3.260 mag (aper02 +4.136), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365884415212160 G=12.39 BP-RP=2.47 f062: resid=+4.550 mag (aper02 +4.372), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017365884415212160 G=12.39 BP-RP=2.47 f213: resid=+2.445 mag (aper02 +2.591), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017367151399567872 G=12.08 BP-RP=1.93 f062: resid=+5.652 mag (aper02 +5.069), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017367151399567872 G=12.08 BP-RP=1.93 f106: resid=+5.593 mag (aper02 +5.346), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017367151399567872 G=12.08 BP-RP=1.93 f158: resid=+5.386 mag (aper02 +5.438), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017367151399567872 G=12.08 BP-RP=1.93 f213: resid=+4.641 mag (aper02 +4.652), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017367391918532992 G=12.94 BP-RP=2.07 f062: resid=+6.326 mag (aper02 +5.716), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3017367391918532992 G=12.94 BP-RP=2.07 f106: resid=+5.341 mag (aper02 +4.848), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017367391918532992 G=12.94 BP-RP=2.07 f158: resid=+5.031 mag (aper02 +5.010), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017367391918532992 G=12.94 BP-RP=2.07 f213: resid=+3.418 mag (aper02 +3.679), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017367494996951424 G=12.52 BP-RP=1.48 f062: resid=+5.193 mag (aper02 +4.570), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017367494996951424 G=12.52 BP-RP=1.48 f106: resid=+5.506 mag (aper02 +5.156), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017367494996951424 G=12.52 BP-RP=1.48 f158: resid=+5.265 mag (aper02 +4.854), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017369114210885632 G=12.76 BP-RP=1.63 f062: resid=+3.036 mag (aper02 +5.352), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017369114210885632 G=12.76 BP-RP=1.63 f158: resid=+5.694 mag (aper02 +5.646), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017369114210885632 G=12.76 BP-RP=1.63 f213: resid=+2.691 mag (aper02 +9.555), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017372206587342208 G=12.19 BP-RP=1.31 f106: resid=+4.020 mag (aper02 +5.816), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017372206587342208 G=12.19 BP-RP=1.31 f158: resid=+5.345 mag (aper02 +4.941), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017372206587342208 G=12.19 BP-RP=1.31 f213: resid=+3.050 mag (aper02 +3.925), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017373164352048384 G=12.10 BP-RP=2.39 f213: resid=+3.769 mag (aper02 +4.726), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017373443537920640 G=11.27 BP-RP=0.89 f062: resid=+5.726 mag (aper02 +5.106), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017373443537920640 G=11.27 BP-RP=0.89 f106: resid=+5.293 mag (aper02 +5.069), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017373443537920640 G=11.27 BP-RP=0.89 f158: resid=+5.174 mag (aper02 +4.955), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017373443537920640 G=11.27 BP-RP=0.89 f213: resid=+3.159 mag (aper02 +5.062), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017373645390119040 G=11.64 BP-RP=0.86 f062: resid=+5.370 mag (aper02 +4.991), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017373645390119040 G=11.64 BP-RP=0.86 f106: resid=+5.400 mag (aper02 +4.672), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017373645390119040 G=11.64 BP-RP=0.86 f158: resid=+5.105 mag (aper02 +4.846), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017373645390119040 G=11.64 BP-RP=0.86 f213: resid=+2.608 mag (aper02 +4.435), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017373718415827840 G=9.89 BP-RP=0.07 f106: resid=+5.567 mag (aper02 +5.719), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017373718415827840 G=9.89 BP-RP=0.07 f158: resid=+5.128 mag (aper02 +5.333), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017375951818502656 G=12.25 BP-RP=1.60 f062: resid=+2.589 mag (aper02 +5.665), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017375951818502656 G=12.25 BP-RP=1.60 f106: resid=+5.341 mag (aper02 +4.892), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017375951818502656 G=12.25 BP-RP=1.60 f158: resid=+4.887 mag (aper02 +4.994), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017375951818502656 G=12.25 BP-RP=1.60 f213: resid=+2.182 mag (aper02 +3.519), n_det=3, subfields=3, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017376325447976576 G=12.29 BP-RP=1.04 f213: resid=+0.890 mag (aper02 +5.804), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017377463628976512 G=11.55 BP-RP=0.73 f106: resid=+4.987 mag (aper02 +6.631), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017377463628976512 G=11.55 BP-RP=0.73 f158: resid=+5.816 mag (aper02 +5.681), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017377463628976512 G=11.55 BP-RP=0.73 f213: resid=+1.442 mag (aper02 +2.554), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017384438655849344 G=13.00 BP-RP=2.12 f213: resid=+4.136 mag (aper02 +3.721), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017384541735070976 G=12.54 BP-RP=2.25 f158: resid=+6.640 mag (aper02 +6.275), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017385572527199616 G=11.13 BP-RP=1.24 f106: resid=+6.922 mag (aper02 +6.323), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017385572527199616 G=11.13 BP-RP=1.24 f158: resid=+4.610 mag (aper02 +5.137), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017387870320888064 G=9.56 BP-RP=0.17 f158: resid=+6.087 mag (aper02 +5.962), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017389214659436032 G=12.80 BP-RP=1.55 f158: resid=+6.953 mag (aper02 +6.583), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017395708648362368 G=9.15 BP-RP=0.37 f106: resid=+6.803 mag (aper02 +6.348), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017395708648362368 G=9.15 BP-RP=0.37 f213: resid=+5.861 mag (aper02 +5.846), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017396189684696704 G=11.27 BP-RP=0.70 f106: resid=+5.809 mag (aper02 +6.502), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017396189684696704 G=11.27 BP-RP=0.70 f158: resid=+5.229 mag (aper02 +6.494), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017396189684696704 G=11.27 BP-RP=0.70 f213: resid=+3.881 mag (aper02 +4.108), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017400037975399040 G=9.26 BP-RP=0.65 f062: resid=+7.832 mag (aper02 +7.397), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017400037975399040 G=9.26 BP-RP=0.65 f106: resid=+6.941 mag (aper02 +6.512), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017400037975399040 G=9.26 BP-RP=0.65 f158: resid=+6.431 mag (aper02 +6.466), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017400037975399040 G=9.26 BP-RP=0.65 f213: resid=+5.581 mag (aper02 +5.766), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017402443160168960 G=10.98 BP-RP=0.83 f106: resid=+6.861 mag (aper02 +6.272), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017402443160168960 G=10.98 BP-RP=0.83 f158: resid=+6.968 mag (aper02 +6.436), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017402443160168960 G=10.98 BP-RP=0.83 f213: resid=+2.363 mag (aper02 +3.234), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3017402614955763200 G=12.75 BP-RP=1.83 f106: resid=+4.671 mag (aper02 +6.566), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3017402614955763200 G=12.75 BP-RP=1.83 f158: resid=+5.264 mag (aper02 +7.272), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3017407940715202816 G=12.39 BP-RP=1.06 f213: resid=+0.862 mag (aper02 +3.663), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209384766858098048 G=12.96 BP-RP=3.32 f213: resid=+4.785 mag (aper02 +5.003), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209385076095715328 G=11.93 BP-RP=1.06 f062: resid=+4.172 mag (aper02 +5.619), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209385076095715328 G=11.93 BP-RP=1.06 f213: resid=+0.563 mag (aper02 +2.991), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209388713932891648 G=12.55 BP-RP=1.72 f213: resid=+4.027 mag (aper02 +4.297), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209388782652459008 G=12.55 BP-RP=1.71 f062: resid=+3.271 mag (aper02 +6.457), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209388782652459008 G=12.55 BP-RP=1.71 f158: resid=+5.174 mag (aper02 +6.792), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209388782652459008 G=12.55 BP-RP=1.71 f213: resid=+4.214 mag (aper02 +4.465), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209389061826966016 G=12.08 BP-RP=1.08 f106: resid=+5.663 mag (aper02 +5.671), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209389061826966016 G=12.08 BP-RP=1.08 f158: resid=+5.069 mag (aper02 +4.906), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209409024833339520 G=11.46 BP-RP=0.96 f213: resid=+1.366 mag (aper02 +3.188), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209414483734702976 G=10.55 BP-RP=0.61 f106: resid=+6.667 mag (aper02 +6.133), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209414483734702976 G=10.55 BP-RP=0.61 f158: resid=+5.021 mag (aper02 +5.117), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209414483734702976 G=10.55 BP-RP=0.61 f213: resid=+3.162 mag (aper02 +4.837), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209415656262958976 G=10.63 BP-RP=0.57 f062: resid=+6.894 mag (aper02 +6.153), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209415656262958976 G=10.63 BP-RP=0.57 f106: resid=+7.103 mag (aper02 +6.287), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209415656262958976 G=10.63 BP-RP=0.57 f213: resid=+0.819 mag (aper02 +8.343), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209418748639269248 G=11.41 BP-RP=0.84 f213: resid=+1.063 mag (aper02 +5.178), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209419916870340992 G=10.76 BP-RP=0.83 f062: resid=+8.558 mag (aper02 +7.699), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209419916870340992 G=10.76 BP-RP=0.83 f106: resid=+7.083 mag (aper02 +6.468), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209419916870340992 G=10.76 BP-RP=0.83 f158: resid=+7.033 mag (aper02 +6.524), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209420947662499712 G=11.97 BP-RP=1.21 f106: resid=+4.845 mag (aper02 +4.652), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209420947662499712 G=11.97 BP-RP=1.21 f213: resid=+3.111 mag (aper02 +3.560), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209422386474525824 G=11.87 BP-RP=0.89 f062: resid=+4.698 mag (aper02 +8.895), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209422386474525824 G=11.87 BP-RP=0.89 f158: resid=+5.999 mag (aper02 +5.618), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209422386474525824 G=11.87 BP-RP=0.89 f213: resid=+1.215 mag (aper02 +3.533), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209422390772009856 G=11.99 BP-RP=0.91 f062: resid=+4.097 mag (aper02 +8.370), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209422390772009856 G=11.99 BP-RP=0.91 f158: resid=+5.895 mag (aper02 +5.514), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209422390772009856 G=11.99 BP-RP=0.91 f213: resid=+1.114 mag (aper02 +3.432), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209424108758593536 G=12.77 BP-RP=1.96 f062: resid=+5.872 mag (aper02 +5.356), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209424108758593536 G=12.77 BP-RP=1.96 f106: resid=+6.385 mag (aper02 +5.925), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209424108758593536 G=12.77 BP-RP=1.96 f158: resid=+6.451 mag (aper02 +6.042), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209424108758593536 G=12.77 BP-RP=1.96 f213: resid=+3.437 mag (aper02 +5.039), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209424624154666624 G=12.79 BP-RP=1.20 f062: resid=+5.157 mag (aper02 +4.657), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209424624154666624 G=12.79 BP-RP=1.20 f106: resid=+6.014 mag (aper02 +5.909), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209424624154666624 G=12.79 BP-RP=1.20 f158: resid=+5.834 mag (aper02 +5.318), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209424795953358720 G=10.74 BP-RP=0.87 f062: resid=+6.322 mag (aper02 +5.988), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209424795953358720 G=10.74 BP-RP=0.87 f106: resid=+6.682 mag (aper02 +6.393), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209424795953358720 G=10.74 BP-RP=0.87 f158: resid=+6.864 mag (aper02 +6.366), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209424795953358720 G=10.74 BP-RP=0.87 f213: resid=+5.302 mag (aper02 +5.338), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209426067263492864 G=11.39 BP-RP=1.31 f106: resid=+7.086 mag (aper02 +6.526), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209426067263492864 G=11.39 BP-RP=1.31 f158: resid=+6.533 mag (aper02 +6.310), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209426067263492864 G=11.39 BP-RP=1.31 f213: resid=+3.970 mag (aper02 +4.704), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209427647811446272 G=11.52 BP-RP=0.77 f106: resid=+2.844 mag (aper02 +5.638), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209430190432056832 G=11.62 BP-RP=1.28 f062: resid=+5.516 mag (aper02 +5.411), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209430190432056832 G=11.62 BP-RP=1.28 f213: resid=+3.837 mag (aper02 +5.038), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209433862627139712 G=12.62 BP-RP=2.22 f158: resid=+5.760 mag (aper02 +5.627), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209433862627139712 G=12.62 BP-RP=2.22 f213: resid=+5.148 mag (aper02 +4.974), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209434107443261312 G=11.69 BP-RP=1.48 f158: resid=+6.323 mag (aper02 +6.158), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209434107443261312 G=11.69 BP-RP=1.48 f213: resid=+5.192 mag (aper02 +5.128), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209435241313686400 G=10.58 BP-RP=0.48 f062: resid=+4.627 mag (aper02 +5.856), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209435241313686400 G=10.58 BP-RP=0.48 f106: resid=+3.910 mag (aper02 +5.886), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209435241313686400 G=10.58 BP-RP=0.48 f213: resid=+1.306 mag (aper02 +3.258), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209439673719874304 G=12.96 BP-RP=1.48 f158: resid=+2.652 mag (aper02 +4.620), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209439673719874304 G=12.96 BP-RP=1.48 f213: resid=+2.173 mag (aper02 +2.629), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209446884967976576 G=11.95 BP-RP=0.80 f158: resid=+4.237 mag (aper02 +7.119), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209446884967976576 G=11.95 BP-RP=0.80 f213: resid=+0.555 mag (aper02 +4.235), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209447748259347968 G=11.21 BP-RP=2.63 f213: resid=+5.348 mag (aper02 +5.454), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209492759515639808 G=9.99 BP-RP=0.39 f062: resid=+4.295 mag (aper02 +6.965), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209492759515639808 G=9.99 BP-RP=0.39 f106: resid=+6.813 mag (aper02 +6.360), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209492759515639808 G=9.99 BP-RP=0.39 f158: resid=+6.293 mag (aper02 +5.813), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209492759515639808 G=9.99 BP-RP=0.39 f213: resid=+3.872 mag (aper02 +5.087), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209519074780594432 G=10.30 BP-RP=1.09 f062: resid=+6.066 mag (aper02 +5.592), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209519074780594432 G=10.30 BP-RP=1.09 f106: resid=+6.164 mag (aper02 +6.110), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209519074780594432 G=10.30 BP-RP=1.09 f158: resid=+5.587 mag (aper02 +5.598), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209519074780594432 G=10.30 BP-RP=1.09 f213: resid=+5.197 mag (aper02 +5.342), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209519319595376512 G=10.95 BP-RP=0.63 f062: resid=+5.966 mag (aper02 +5.649), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209519319595376512 G=10.95 BP-RP=0.63 f106: resid=+5.425 mag (aper02 +4.958), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209519319595376512 G=10.95 BP-RP=0.63 f158: resid=+5.957 mag (aper02 +5.616), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209521037582290304 G=12.65 BP-RP=2.67 f062: resid=+5.940 mag (aper02 +5.851), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3209521037582290304 G=12.65 BP-RP=2.67 f213: resid=+4.211 mag (aper02 +4.143), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209521071939826048 G=11.90 BP-RP=1.72 f062: resid=+5.526 mag (aper02 +4.954), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209521071939826048 G=11.90 BP-RP=1.72 f158: resid=+4.831 mag (aper02 +4.321), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209521071939826048 G=11.90 BP-RP=1.72 f213: resid=+3.976 mag (aper02 +3.680), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209521071942874752 G=10.92 BP-RP=1.76 f062: resid=+6.105 mag (aper02 +5.674), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209521071942874752 G=10.92 BP-RP=1.76 f106: resid=+3.398 mag (aper02 +5.529), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209521071942874752 G=10.92 BP-RP=1.76 f158: resid=+5.663 mag (aper02 +5.361), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209521071942874752 G=10.92 BP-RP=1.76 f213: resid=+4.998 mag (aper02 +4.683), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209524748433972992 G=10.48 BP-RP=0.65 f062: resid=+6.936 mag (aper02 +6.259), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209524748433972992 G=10.48 BP-RP=0.65 f106: resid=+6.576 mag (aper02 +6.114), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209524748433972992 G=10.48 BP-RP=0.65 f158: resid=+7.256 mag (aper02 +6.838), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209524748433972992 G=10.48 BP-RP=0.65 f213: resid=+2.862 mag (aper02 +6.060), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209525126391156864 G=12.97 BP-RP=2.42 f062: resid=+4.909 mag (aper02 +6.042), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3209525126391156864 G=12.97 BP-RP=2.42 f213: resid=+3.857 mag (aper02 +4.529), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209527291055512064 G=10.53 BP-RP=1.49 f062: resid=+6.547 mag (aper02 +5.896), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209527291055512064 G=10.53 BP-RP=1.49 f106: resid=+6.374 mag (aper02 +6.079), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209527291055512064 G=10.53 BP-RP=1.49 f158: resid=+5.891 mag (aper02 +5.733), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209527291055512064 G=10.53 BP-RP=1.49 f213: resid=+5.460 mag (aper02 +5.703), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209527462853356544 G=12.32 BP-RP=2.41 f062: resid=+2.724 mag (aper02 +4.828), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209527462853356544 G=12.32 BP-RP=2.41 f213: resid=+3.683 mag (aper02 +4.291), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528081326372736 G=12.87 BP-RP=1.78 f062: resid=+5.201 mag (aper02 +4.529), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528081326372736 G=12.87 BP-RP=1.78 f106: resid=+5.368 mag (aper02 +5.054), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528081326372736 G=12.87 BP-RP=1.78 f158: resid=+4.642 mag (aper02 +4.434), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528081326372736 G=12.87 BP-RP=1.78 f213: resid=+3.780 mag (aper02 +3.802), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528081326372864 G=12.12 BP-RP=1.79 f062: resid=+5.656 mag (aper02 +4.719), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528081326372864 G=12.12 BP-RP=1.79 f106: resid=+5.856 mag (aper02 +5.297), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528081326372864 G=12.12 BP-RP=1.79 f158: resid=+5.226 mag (aper02 +5.215), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528081326372864 G=12.12 BP-RP=1.79 f213: resid=+4.767 mag (aper02 +4.496), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528493648298240 G=9.71 BP-RP=0.96 f062: resid=+6.664 mag (aper02 +6.340), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528493648298240 G=9.71 BP-RP=0.96 f106: resid=+6.772 mag (aper02 +6.363), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528493648298240 G=9.71 BP-RP=0.96 f158: resid=+4.904 mag (aper02 +6.005), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528493648298240 G=9.71 BP-RP=0.96 f213: resid=+5.180 mag (aper02 +5.495), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528905962364544 G=11.67 BP-RP=1.17 f062: resid=+5.926 mag (aper02 +5.229), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528905962364544 G=11.67 BP-RP=1.17 f106: resid=+5.790 mag (aper02 +5.362), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528905962364544 G=11.67 BP-RP=1.17 f158: resid=+5.433 mag (aper02 +5.441), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209528905962364544 G=11.67 BP-RP=1.17 f213: resid=+3.192 mag (aper02 +4.437), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209530898827185792 G=12.84 BP-RP=1.33 f062: resid=+2.888 mag (aper02 +4.916), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209530898827185792 G=12.84 BP-RP=1.33 f158: resid=+4.917 mag (aper02 +4.709), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209532135777678208 G=10.31 BP-RP=0.83 f106: resid=+7.047 mag (aper02 +6.500), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209532135777678208 G=10.31 BP-RP=0.83 f158: resid=+6.997 mag (aper02 +6.533), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209532135777678208 G=10.31 BP-RP=0.83 f213: resid=+5.960 mag (aper02 +5.991), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209532135777678336 G=10.86 BP-RP=0.60 f062: resid=+8.255 mag (aper02 +7.411), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209532135777678336 G=10.86 BP-RP=0.60 f106: resid=+6.964 mag (aper02 +6.311), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209532135777678336 G=10.86 BP-RP=0.60 f158: resid=+5.728 mag (aper02 +5.524), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209534399221611648 G=12.94 BP-RP=1.53 f106: resid=+4.357 mag (aper02 +5.596), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209534399221611648 G=12.94 BP-RP=1.53 f158: resid=+5.856 mag (aper02 +5.464), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209534399221611648 G=12.94 BP-RP=1.53 f213: resid=+2.258 mag (aper02 +3.285), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209536636903447936 G=11.48 BP-RP=0.74 f213: resid=+2.110 mag (aper02 +2.534), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209541687784992384 G=11.22 BP-RP=1.11 f106: resid=+7.053 mag (aper02 +6.696), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209541687784992384 G=11.22 BP-RP=1.11 f158: resid=+6.006 mag (aper02 +5.872), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209541687784992384 G=11.22 BP-RP=1.11 f213: resid=+3.572 mag (aper02 +4.673), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209544264765346048 G=12.05 BP-RP=1.45 f106: resid=+2.784 mag (aper02 +4.787), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209544264765346048 G=12.05 BP-RP=1.45 f158: resid=+5.768 mag (aper02 +5.472), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209544264765346048 G=12.05 BP-RP=1.45 f213: resid=+0.845 mag (aper02 +4.188), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209545085102536192 G=10.23 BP-RP=0.37 f106: resid=+7.452 mag (aper02 +6.991), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209545085102536192 G=10.23 BP-RP=0.37 f158: resid=+7.056 mag (aper02 +6.726), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209545085102536192 G=10.23 BP-RP=0.37 f213: resid=+3.317 mag (aper02 +4.450), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209548452354779648 G=12.70 BP-RP=0.96 f158: resid=+4.454 mag (aper02 +7.502), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209548452354779648 G=12.70 BP-RP=0.96 f213: resid=+1.095 mag (aper02 +2.744), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209558180459440896 G=12.00 BP-RP=1.23 f158: resid=+5.712 mag (aper02 +5.387), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209558180459440896 G=12.00 BP-RP=1.23 f213: resid=+2.679 mag (aper02 +3.557), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209558695855512704 G=10.38 BP-RP=0.58 f062: resid=+5.994 mag (aper02 +5.516), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209558695855512704 G=10.38 BP-RP=0.58 f106: resid=+6.627 mag (aper02 +6.179), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209558695855512704 G=10.38 BP-RP=0.58 f158: resid=+6.049 mag (aper02 +5.745), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209558695855512704 G=10.38 BP-RP=0.58 f213: resid=+2.537 mag (aper02 +4.723), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209559486129352576 G=12.41 BP-RP=1.12 f062: resid=+3.226 mag (aper02 +7.419), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209559584909834752 G=9.09 BP-RP=-0.05 f106: resid=+6.376 mag (aper02 +6.053), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209559584909834752 G=9.09 BP-RP=-0.05 f158: resid=+5.266 mag (aper02 +6.716), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209559584909834752 G=9.09 BP-RP=-0.05 f213: resid=+4.375 mag (aper02 +4.536), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209562990822796928 G=12.92 BP-RP=1.12 f158: resid=+1.384 mag (aper02 +7.084), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209572405390979840 G=9.39 BP-RP=0.74 f062: resid=+7.322 mag (aper02 +6.834), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209572405390979840 G=9.39 BP-RP=0.74 f106: resid=+7.052 mag (aper02 +6.246), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209572405390979840 G=9.39 BP-RP=0.74 f158: resid=+6.488 mag (aper02 +6.171), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209572405390979840 G=9.39 BP-RP=0.74 f213: resid=+5.553 mag (aper02 +5.407), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209572852067565568 G=11.87 BP-RP=1.51 f158: resid=+6.211 mag (aper02 +5.797), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209573775484007040 G=12.54 BP-RP=1.23 f158: resid=+4.619 mag (aper02 +4.793), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209575703928770304 G=12.73 BP-RP=1.86 f062: resid=+1.260 mag (aper02 +5.517), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209575703928770304 G=12.73 BP-RP=1.86 f106: resid=+2.851 mag (aper02 +6.874), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209575703928770304 G=12.73 BP-RP=1.86 f158: resid=+6.507 mag (aper02 +5.979), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209575703928770304 G=12.73 BP-RP=1.86 f213: resid=+5.318 mag (aper02 +5.413), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209576769077759744 G=12.94 BP-RP=1.72 f062: resid=+5.082 mag (aper02 +8.033), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3209576769077759744 G=12.94 BP-RP=1.72 f158: resid=+4.208 mag (aper02 +4.734), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209576940876434176 G=8.85 BP-RP=0.15 f106: resid=+6.668 mag (aper02 +6.274), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209576940876434176 G=8.85 BP-RP=0.15 f158: resid=+6.798 mag (aper02 +6.403), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209576940876434176 G=8.85 BP-RP=0.15 f213: resid=+6.503 mag (aper02 +6.446), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209579341762702464 G=12.99 BP-RP=1.60 f158: resid=+4.471 mag (aper02 +5.715), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209579341762702464 G=12.99 BP-RP=1.60 f213: resid=+1.607 mag (aper02 +2.790), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209579724015206528 G=9.65 BP-RP=0.49 f062: resid=+8.525 mag (aper02 +7.551), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209579724015206528 G=9.65 BP-RP=0.49 f106: resid=+6.688 mag (aper02 +6.330), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209579724015206528 G=9.65 BP-RP=0.49 f158: resid=+6.344 mag (aper02 +6.195), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209579724015206528 G=9.65 BP-RP=0.49 f213: resid=+6.310 mag (aper02 +6.154), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209579724015207424 G=10.62 BP-RP=0.61 f106: resid=+6.598 mag (aper02 +6.125), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209579724015207424 G=10.62 BP-RP=0.61 f158: resid=+6.301 mag (aper02 +6.171), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209579724015207424 G=10.62 BP-RP=0.61 f213: resid=+2.930 mag (aper02 +3.827), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209579724016130048 G=11.01 BP-RP=0.59 f062: resid=+6.795 mag (aper02 +6.212), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209579724016130048 G=11.01 BP-RP=0.59 f106: resid=+6.228 mag (aper02 +5.724), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209579724016130048 G=11.01 BP-RP=0.59 f158: resid=+6.263 mag (aper02 +5.814), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209579724016130048 G=11.01 BP-RP=0.59 f213: resid=+2.506 mag (aper02 +3.404), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209580101972304256 G=9.92 BP-RP=0.32 f106: resid=+6.991 mag (aper02 +6.810), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209580101972304256 G=9.92 BP-RP=0.32 f158: resid=+6.990 mag (aper02 +6.442), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209580101972304256 G=9.92 BP-RP=0.32 f213: resid=+3.764 mag (aper02 +4.953), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209580308130729984 G=12.22 BP-RP=1.46 f106: resid=+6.081 mag (aper02 +5.476), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209580308130729984 G=12.22 BP-RP=1.46 f158: resid=+5.212 mag (aper02 +6.002), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209580308130729984 G=12.22 BP-RP=1.46 f213: resid=+3.857 mag (aper02 +4.101), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209591337606920832 G=12.36 BP-RP=0.87 f213: resid=+6.687 mag (aper02 +6.784), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 3209596040594534272 G=12.89 BP-RP=1.33 f062: resid=+4.925 mag (aper02 +6.808), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3209598548853143680 G=12.65 BP-RP=1.31 f062: resid=+0.223 mag (aper02 +8.594), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209598587511657216 G=12.53 BP-RP=1.45 f213: resid=+2.050 mag (aper02 +2.433), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209600030620656512 G=6.80 BP-RP=0.23 f213: resid=+5.739 mag (aper02 +5.523), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209600030623537152 G=11.59 BP-RP=0.74 f062: resid=+4.485 mag (aper02 +4.186), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209600030623537152 G=11.59 BP-RP=0.74 f106: resid=+4.236 mag (aper02 +3.971), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209600030623537152 G=11.59 BP-RP=0.74 f158: resid=+3.690 mag (aper02 +3.508), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209600030623537152 G=11.59 BP-RP=0.74 f213: resid=+2.701 mag (aper02 +2.542), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209600614736206592 G=12.49 BP-RP=1.18 f158: resid=+7.023 mag (aper02 +6.561), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209600614736206592 G=12.49 BP-RP=1.18 f213: resid=+2.422 mag (aper02 +5.015), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209601301930981120 G=12.87 BP-RP=0.93 f106: resid=+3.331 mag (aper02 +5.082), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209601301930981120 G=12.87 BP-RP=0.93 f158: resid=+3.776 mag (aper02 +4.192), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209604390008665216 G=11.55 BP-RP=1.06 f213: resid=+5.351 mag (aper02 +5.454), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209606073635844224 G=12.95 BP-RP=1.46 f158: resid=+6.233 mag (aper02 +5.925), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209617549788459392 G=12.61 BP-RP=0.79 f158: resid=+0.762 mag (aper02 +4.571), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209627243533356288 G=8.98 BP-RP=-0.03 f106: resid=+6.898 mag (aper02 +6.558), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209627243533356288 G=8.98 BP-RP=-0.03 f158: resid=+6.658 mag (aper02 +6.384), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209627243533356288 G=8.98 BP-RP=-0.03 f213: resid=+3.972 mag (aper02 +4.409), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209629610056625920 G=12.67 BP-RP=0.98 f062: resid=+4.062 mag (aper02 +6.667), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3209629610056625920 G=12.67 BP-RP=0.98 f213: resid=+2.102 mag (aper02 +6.391), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 3209630365970869376 G=11.90 BP-RP=0.85 f106: resid=+5.135 mag (aper02 +4.531), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209631985177275776 G=9.49 BP-RP=0.73 f062: resid=+7.634 mag (aper02 +7.011), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209631985177275776 G=9.49 BP-RP=0.73 f106: resid=+7.054 mag (aper02 +6.503), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209631985177275776 G=9.49 BP-RP=0.73 f158: resid=+6.481 mag (aper02 +5.979), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209631985177275776 G=9.49 BP-RP=0.73 f213: resid=+4.808 mag (aper02 +5.799), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209644041151398272 G=12.37 BP-RP=1.54 f213: resid=+2.202 mag (aper02 +2.938), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209644212945429248 G=11.82 BP-RP=1.20 f158: resid=+4.648 mag (aper02 +5.960), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209644212945429248 G=11.82 BP-RP=1.20 f213: resid=+5.330 mag (aper02 +5.295), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209644423399394048 G=9.29 BP-RP=-0.08 f106: resid=+5.770 mag (aper02 +5.131), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209644423399394048 G=9.29 BP-RP=-0.08 f158: resid=+4.535 mag (aper02 +4.791), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209644423399394048 G=9.29 BP-RP=-0.08 f213: resid=+3.365 mag (aper02 +3.311), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209644423402548608 G=7.63 BP-RP=-0.08 f158: resid=+6.411 mag (aper02 +6.425), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209644423402548608 G=7.63 BP-RP=-0.08 f213: resid=+3.954 mag (aper02 +6.018), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209654937482366208 G=8.13 BP-RP=-0.14 f106: resid=+6.519 mag (aper02 +6.359), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209654937482366208 G=8.13 BP-RP=-0.14 f158: resid=+6.230 mag (aper02 +6.156), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3209654937482366208 G=8.13 BP-RP=-0.14 f213: resid=+5.615 mag (aper02 +5.428), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876181394497859584 G=12.68 BP-RP=0.97 f062: resid=+5.707 mag (aper02 +5.012), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876181394497859584 G=12.68 BP-RP=0.97 f087: resid=+6.562 mag (aper02 +5.936), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876181394497859584 G=12.68 BP-RP=0.97 f106: resid=+6.629 mag (aper02 +6.019), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876181394497859584 G=12.68 BP-RP=0.97 f129: resid=+4.667 mag (aper02 +5.813), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876181394497859584 G=12.68 BP-RP=0.97 f158: resid=+3.222 mag (aper02 +3.813), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876181394497859584 G=12.68 BP-RP=0.97 f213: resid=+1.016 mag (aper02 +2.774), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876182494009487872 G=11.71 BP-RP=0.54 f062: resid=+8.094 mag (aper02 +7.078), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876182494009487872 G=11.71 BP-RP=0.54 f087: resid=+7.031 mag (aper02 +6.370), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876182494009487872 G=11.71 BP-RP=0.54 f106: resid=+6.963 mag (aper02 +6.291), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876182494009487872 G=11.71 BP-RP=0.54 f129: resid=+6.072 mag (aper02 +5.876), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876182494009487872 G=11.71 BP-RP=0.54 f158: resid=+5.678 mag (aper02 +5.158), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876182494009487872 G=11.71 BP-RP=0.54 f184: resid=+0.877 mag (aper02 +2.884), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876182494009487872 G=11.71 BP-RP=0.54 f213: resid=+1.058 mag (aper02 +2.879), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876349271884338944 G=11.03 BP-RP=0.69 f106: resid=+7.415 mag (aper02 +6.912), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876367894862535296 G=9.13 BP-RP=1.71 f062: resid=+6.531 mag (aper02 +6.060), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876367894862535296 G=9.13 BP-RP=1.71 f087: resid=+7.115 mag (aper02 +6.702), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876367894862535296 G=9.13 BP-RP=1.71 f106: resid=+6.806 mag (aper02 +6.493), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876367894862535296 G=9.13 BP-RP=1.71 f129: resid=+6.835 mag (aper02 +6.536), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876367894862535296 G=9.13 BP-RP=1.71 f158: resid=+7.022 mag (aper02 +6.662), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876367894862535296 G=9.13 BP-RP=1.71 f184: resid=+6.111 mag (aper02 +5.913), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876367894862535296 G=9.13 BP-RP=1.71 f213: resid=+5.734 mag (aper02 +6.066), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876368925654685952 G=12.54 BP-RP=0.86 f158: resid=+0.769 mag (aper02 +6.342), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876372503362913920 G=11.22 BP-RP=1.39 f106: resid=+6.672 mag (aper02 +6.585), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876372503362913920 G=11.22 BP-RP=1.39 f129: resid=+7.062 mag (aper02 +6.485), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876372503362913920 G=11.22 BP-RP=1.39 f158: resid=+6.601 mag (aper02 +6.341), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876372503362913920 G=11.22 BP-RP=1.39 f184: resid=+5.108 mag (aper02 +5.237), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876372503362913920 G=11.22 BP-RP=1.39 f213: resid=+5.606 mag (aper02 +5.761), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876375488364726784 G=11.69 BP-RP=0.79 f062: resid=+1.533 mag (aper02 +5.087), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876375488364726784 G=11.69 BP-RP=0.79 f087: resid=+2.915 mag (aper02 +4.943), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876375488364726784 G=11.69 BP-RP=0.79 f184: resid=+0.970 mag (aper02 +3.024), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876375488364726784 G=11.69 BP-RP=0.79 f213: resid=+1.095 mag (aper02 +2.122), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876389953814579968 G=11.26 BP-RP=1.18 f106: resid=+5.091 mag (aper02 +5.996), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876389953814579968 G=11.26 BP-RP=1.18 f129: resid=+6.459 mag (aper02 +6.396), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876389953814579968 G=11.26 BP-RP=1.18 f158: resid=+6.937 mag (aper02 +6.567), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876389953814579968 G=11.26 BP-RP=1.18 f184: resid=+5.419 mag (aper02 +5.267), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876389953814579968 G=11.26 BP-RP=1.18 f213: resid=+3.443 mag (aper02 +3.844), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876395455668132864 G=9.20 BP-RP=1.11 f062: resid=+6.841 mag (aper02 +6.432), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876395455668132864 G=9.20 BP-RP=1.11 f087: resid=+6.941 mag (aper02 +6.432), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876395455668132864 G=9.20 BP-RP=1.11 f106: resid=+7.033 mag (aper02 +6.592), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876395455668132864 G=9.20 BP-RP=1.11 f129: resid=+7.014 mag (aper02 +6.591), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876395455668132864 G=9.20 BP-RP=1.11 f158: resid=+6.777 mag (aper02 +6.638), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876395455668132864 G=9.20 BP-RP=1.11 f184: resid=+6.030 mag (aper02 +5.871), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876395455668132864 G=9.20 BP-RP=1.11 f213: resid=+4.156 mag (aper02 +7.040), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876399918138702464 G=9.01 BP-RP=1.23 f087: resid=+6.529 mag (aper02 +6.127), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876399918138702464 G=9.01 BP-RP=1.23 f106: resid=+6.785 mag (aper02 +6.351), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876399918138702464 G=9.01 BP-RP=1.23 f129: resid=+6.916 mag (aper02 +6.612), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876399918138702464 G=9.01 BP-RP=1.23 f158: resid=+6.553 mag (aper02 +6.483), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876399918138702464 G=9.01 BP-RP=1.23 f184: resid=+5.979 mag (aper02 +5.915), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876399918138702464 G=9.01 BP-RP=1.23 f213: resid=+5.853 mag (aper02 +6.062), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876399952498440064 G=11.17 BP-RP=0.76 f087: resid=+4.889 mag (aper02 +4.821), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876399952498440064 G=11.17 BP-RP=0.76 f129: resid=+5.692 mag (aper02 +5.399), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876399952498440064 G=11.17 BP-RP=0.76 f158: resid=+6.144 mag (aper02 +6.137), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 3876399952498440064 G=11.17 BP-RP=0.76 f213: resid=+2.165 mag (aper02 +3.975), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413834471582940416 G=10.65 BP-RP=1.80 f062: resid=+3.950 mag (aper02 +6.008), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413834471582940416 G=10.65 BP-RP=1.80 f087: resid=+6.635 mag (aper02 +6.057), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413834471582940416 G=10.65 BP-RP=1.80 f129: resid=+5.051 mag (aper02 +6.087), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413834471582940416 G=10.65 BP-RP=1.80 f158: resid=+5.490 mag (aper02 +5.359), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413834471582940416 G=10.65 BP-RP=1.80 f184: resid=+5.667 mag (aper02 +5.669), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413834471582940416 G=10.65 BP-RP=1.80 f213: resid=+6.048 mag (aper02 +5.976), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413881338266198784 G=12.66 BP-RP=1.16 f062: resid=+4.023 mag (aper02 +7.715), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413881338266198784 G=12.66 BP-RP=1.16 f106: resid=+4.698 mag (aper02 +4.353), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413881338266198784 G=12.66 BP-RP=1.16 f158: resid=+2.454 mag (aper02 +3.412), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413881338266198784 G=12.66 BP-RP=1.16 f184: resid=+4.322 mag (aper02 +4.289), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413881338266198784 G=12.66 BP-RP=1.16 f213: resid=+1.397 mag (aper02 +2.488), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413882192963317120 G=12.31 BP-RP=0.95 f087: resid=+4.326 mag (aper02 +6.907), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413882192963317120 G=12.31 BP-RP=0.95 f106: resid=+3.696 mag (aper02 +4.711), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413882192963317120 G=12.31 BP-RP=0.95 f129: resid=+4.920 mag (aper02 +6.305), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413882192963317120 G=12.31 BP-RP=0.95 f158: resid=+4.716 mag (aper02 +5.411), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413882192963317120 G=12.31 BP-RP=0.95 f184: resid=+3.255 mag (aper02 +4.623), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413882192963317120 G=12.31 BP-RP=0.95 f213: resid=+2.150 mag (aper02 +2.593), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413889825121472512 G=11.77 BP-RP=0.77 f062: resid=+1.670 mag (aper02 +3.903), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413889825121472512 G=11.77 BP-RP=0.77 f087: resid=+6.002 mag (aper02 +5.279), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413889825121472512 G=11.77 BP-RP=0.77 f106: resid=+5.573 mag (aper02 +5.402), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413889825121472512 G=11.77 BP-RP=0.77 f129: resid=+6.563 mag (aper02 +6.365), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413889825121472512 G=11.77 BP-RP=0.77 f158: resid=+4.807 mag (aper02 +5.191), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413889825121472512 G=11.77 BP-RP=0.77 f184: resid=+4.266 mag (aper02 +5.155), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413889825121472512 G=11.77 BP-RP=0.77 f213: resid=+2.591 mag (aper02 +3.991), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413897178105410688 G=12.86 BP-RP=1.16 f087: resid=+2.624 mag (aper02 +4.872), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413897178105410688 G=12.86 BP-RP=1.16 f106: resid=+4.361 mag (aper02 +4.286), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413897178105410688 G=12.86 BP-RP=1.16 f129: resid=+5.010 mag (aper02 +8.632), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413897178105410688 G=12.86 BP-RP=1.16 f158: resid=+3.747 mag (aper02 +5.854), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413897178105410688 G=12.86 BP-RP=1.16 f184: resid=+3.054 mag (aper02 +5.523), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413897178105410688 G=12.86 BP-RP=1.16 f213: resid=+1.672 mag (aper02 +1.851), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413900953380462208 G=11.05 BP-RP=1.13 f087: resid=+2.432 mag (aper02 +5.584), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413900953380462208 G=11.05 BP-RP=1.13 f106: resid=+5.192 mag (aper02 +6.063), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413900953380462208 G=11.05 BP-RP=1.13 f129: resid=+6.845 mag (aper02 +6.905), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413900953380462208 G=11.05 BP-RP=1.13 f158: resid=+4.236 mag (aper02 +4.316), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413900953380462208 G=11.05 BP-RP=1.13 f213: resid=+3.349 mag (aper02 +3.655), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413901095115680384 G=10.99 BP-RP=1.30 f062: resid=+2.178 mag (aper02 +4.980), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413901095115680384 G=10.99 BP-RP=1.30 f087: resid=+5.281 mag (aper02 +6.202), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413901095115680384 G=10.99 BP-RP=1.30 f106: resid=+7.132 mag (aper02 +6.444), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413901095115680384 G=10.99 BP-RP=1.30 f158: resid=+5.384 mag (aper02 +5.337), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413901095115680384 G=10.99 BP-RP=1.30 f184: resid=+6.232 mag (aper02 +6.194), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413901095115680384 G=10.99 BP-RP=1.30 f213: resid=+5.391 mag (aper02 +5.218), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413906072981478528 G=12.82 BP-RP=0.97 f062: resid=+4.095 mag (aper02 +7.278), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413906072981478528 G=12.82 BP-RP=0.97 f087: resid=+2.974 mag (aper02 +6.563), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413906072981478528 G=12.82 BP-RP=0.97 f158: resid=+3.577 mag (aper02 +5.277), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413906072981478528 G=12.82 BP-RP=0.97 f184: resid=+3.046 mag (aper02 +4.940), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413910333589035136 G=12.31 BP-RP=1.25 f062: resid=+5.107 mag (aper02 +5.231), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413910333589035136 G=12.31 BP-RP=1.25 f129: resid=+4.883 mag (aper02 +7.308), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413910333589035136 G=12.31 BP-RP=1.25 f184: resid=+4.913 mag (aper02 +5.014), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413910333589035136 G=12.31 BP-RP=1.25 f213: resid=+1.213 mag (aper02 +3.167), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413911128159299072 G=9.28 BP-RP=1.34 f062: resid=+5.978 mag (aper02 +5.609), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413911128159299072 G=9.28 BP-RP=1.34 f087: resid=+7.242 mag (aper02 +6.784), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4413911128159299072 G=9.28 BP-RP=1.34 f213: resid=+5.527 mag (aper02 +5.692), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426676320720902656 G=10.47 BP-RP=1.14 f062: resid=+6.889 mag (aper02 +6.773), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426676320720902656 G=10.47 BP-RP=1.14 f106: resid=+5.235 mag (aper02 +5.911), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426676320720902656 G=10.47 BP-RP=1.14 f129: resid=+3.717 mag (aper02 +5.176), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426676320720902656 G=10.47 BP-RP=1.14 f158: resid=+5.824 mag (aper02 +5.621), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426676320720902656 G=10.47 BP-RP=1.14 f184: resid=+6.503 mag (aper02 +6.340), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426676320720902656 G=10.47 BP-RP=1.14 f213: resid=+5.543 mag (aper02 +5.622), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426703911590740352 G=9.13 BP-RP=1.37 f158: resid=+6.842 mag (aper02 +6.599), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426703911590740352 G=9.13 BP-RP=1.37 f184: resid=+6.216 mag (aper02 +5.943), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426703911590740352 G=9.13 BP-RP=1.37 f213: resid=+6.720 mag (aper02 +6.690), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426715834419956736 G=11.72 BP-RP=0.88 f087: resid=+6.983 mag (aper02 +6.383), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426715834419956736 G=11.72 BP-RP=0.88 f106: resid=+7.003 mag (aper02 +6.444), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426715834419956736 G=11.72 BP-RP=0.88 f129: resid=+4.881 mag (aper02 +4.580), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426715834419956736 G=11.72 BP-RP=0.88 f158: resid=+5.086 mag (aper02 +4.925), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426715834419956736 G=11.72 BP-RP=0.88 f184: resid=+4.738 mag (aper02 +4.479), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426715834419957120 G=11.63 BP-RP=0.87 f087: resid=+6.561 mag (aper02 +6.450), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426715834419957120 G=11.63 BP-RP=0.87 f106: resid=+7.178 mag (aper02 +6.909), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426715834419957120 G=11.63 BP-RP=0.87 f129: resid=+4.980 mag (aper02 +4.508), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426715834419957120 G=11.63 BP-RP=0.87 f158: resid=+5.639 mag (aper02 +5.199), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426715834419957120 G=11.63 BP-RP=0.87 f184: resid=+6.108 mag (aper02 +6.222), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426715834419957120 G=11.63 BP-RP=0.87 f213: resid=+1.519 mag (aper02 +5.303), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426716452896838144 G=12.91 BP-RP=1.09 f062: resid=+4.062 mag (aper02 +7.610), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426716452896838144 G=12.91 BP-RP=1.09 f087: resid=+0.796 mag (aper02 +4.950), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426716452896838144 G=12.91 BP-RP=1.09 f106: resid=+0.221 mag (aper02 +4.792), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426716452896838144 G=12.91 BP-RP=1.09 f129: resid=+5.294 mag (aper02 +5.026), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426716452896838144 G=12.91 BP-RP=1.09 f158: resid=+1.321 mag (aper02 +3.480), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426716452896838144 G=12.91 BP-RP=1.09 f184: resid=+2.882 mag (aper02 +3.945), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426721400697580288 G=10.99 BP-RP=1.16 f062: resid=+5.587 mag (aper02 +6.596), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426721400697580288 G=10.99 BP-RP=1.16 f087: resid=+4.027 mag (aper02 +5.963), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426721400697580288 G=10.99 BP-RP=1.16 f106: resid=+7.451 mag (aper02 +6.986), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426721400697580288 G=10.99 BP-RP=1.16 f129: resid=+5.508 mag (aper02 +5.161), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426721400697580288 G=10.99 BP-RP=1.16 f158: resid=+5.872 mag (aper02 +5.657), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426721400697580288 G=10.99 BP-RP=1.16 f184: resid=+5.020 mag (aper02 +4.610), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426721400697580288 G=10.99 BP-RP=1.16 f213: resid=+3.377 mag (aper02 +6.333), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426724012037775872 G=12.62 BP-RP=1.19 f062: resid=+4.048 mag (aper02 +6.579), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426724012037775872 G=12.62 BP-RP=1.19 f087: resid=+4.274 mag (aper02 +5.679), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426724012037775872 G=12.62 BP-RP=1.19 f106: resid=+3.341 mag (aper02 +4.353), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426724012037775872 G=12.62 BP-RP=1.19 f129: resid=+4.671 mag (aper02 +7.406), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426724012037775872 G=12.62 BP-RP=1.19 f184: resid=+3.016 mag (aper02 +4.808), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426729402219162240 G=12.89 BP-RP=1.18 f062: resid=+3.955 mag (aper02 +8.828), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426729402219162240 G=12.89 BP-RP=1.18 f087: resid=+3.222 mag (aper02 +5.437), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426729402219162240 G=12.89 BP-RP=1.18 f106: resid=+3.452 mag (aper02 +4.332), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426729402219162240 G=12.89 BP-RP=1.18 f158: resid=+2.394 mag (aper02 +6.852), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426729402219162240 G=12.89 BP-RP=1.18 f213: resid=+1.332 mag (aper02 +2.434), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426734968496777984 G=12.72 BP-RP=0.98 f062: resid=+6.490 mag (aper02 +5.988), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426734968496777984 G=12.72 BP-RP=0.98 f087: resid=+6.392 mag (aper02 +5.791), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426734968496777984 G=12.72 BP-RP=0.98 f106: resid=+4.806 mag (aper02 +4.670), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426734968496777984 G=12.72 BP-RP=0.98 f129: resid=+6.931 mag (aper02 +6.532), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426734968496777984 G=12.72 BP-RP=0.98 f158: resid=+6.014 mag (aper02 +5.931), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426734968496777984 G=12.72 BP-RP=0.98 f184: resid=+4.224 mag (aper02 +4.505), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426734968496777984 G=12.72 BP-RP=0.98 f213: resid=+1.926 mag (aper02 +1.013), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426736690781262208 G=12.92 BP-RP=0.78 f062: resid=+4.949 mag (aper02 +6.151), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426736690781262208 G=12.92 BP-RP=0.78 f129: resid=+3.325 mag (aper02 +5.779), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426736690781262208 G=12.92 BP-RP=0.78 f158: resid=+0.274 mag (aper02 +4.908), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426736690781262208 G=12.92 BP-RP=0.78 f184: resid=+2.848 mag (aper02 +2.734), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426739572701720704 G=12.78 BP-RP=0.79 f106: resid=+2.098 mag (aper02 +5.773), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426739572701720704 G=12.78 BP-RP=0.79 f129: resid=+2.863 mag (aper02 +5.262), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426739572701720704 G=12.78 BP-RP=0.79 f158: resid=+1.919 mag (aper02 +4.701), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426739572701720704 G=12.78 BP-RP=0.79 f184: resid=+2.560 mag (aper02 +4.317), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426746620745671680 G=12.53 BP-RP=1.28 f087: resid=+6.865 mag (aper02 +6.417), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426746620745671680 G=12.53 BP-RP=1.28 f129: resid=+4.901 mag (aper02 +5.768), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426746620745671680 G=12.53 BP-RP=1.28 f184: resid=+4.219 mag (aper02 +4.674), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426746792544365696 G=11.82 BP-RP=0.74 f106: resid=+2.873 mag (aper02 +5.145), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426746792544365696 G=11.82 BP-RP=0.74 f129: resid=+4.589 mag (aper02 +5.304), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426746792544365696 G=11.82 BP-RP=0.74 f158: resid=+2.931 mag (aper02 +5.214), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426746792544365696 G=11.82 BP-RP=0.74 f184: resid=+3.737 mag (aper02 +4.642), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426746792544365696 G=11.82 BP-RP=0.74 f213: resid=+1.697 mag (aper02 +3.188), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426747338003016576 G=12.93 BP-RP=1.41 f062: resid=+4.057 mag (aper02 +7.174), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426747338003016576 G=12.93 BP-RP=1.41 f087: resid=+3.154 mag (aper02 +5.391), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426747338003016576 G=12.93 BP-RP=1.41 f158: resid=+2.380 mag (aper02 +4.796), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426747338003016576 G=12.93 BP-RP=1.41 f184: resid=+3.048 mag (aper02 +5.927), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426747960775805824 G=11.49 BP-RP=0.79 f087: resid=+6.081 mag (aper02 +5.579), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426747960775805824 G=11.49 BP-RP=0.79 f129: resid=+3.941 mag (aper02 +3.714), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426747960775805824 G=11.49 BP-RP=0.79 f213: resid=+2.528 mag (aper02 +2.741), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426909588984549248 G=12.55 BP-RP=1.10 f106: resid=+2.255 mag (aper02 +5.224), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426909588984549248 G=12.55 BP-RP=1.10 f129: resid=+3.619 mag (aper02 +3.515), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426909588984549248 G=12.55 BP-RP=1.10 f158: resid=+3.220 mag (aper02 +4.063), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426909588984549248 G=12.55 BP-RP=1.10 f184: resid=+4.259 mag (aper02 +5.045), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426910340600601344 G=12.67 BP-RP=1.18 f106: resid=+4.084 mag (aper02 +5.456), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426910340600601344 G=12.67 BP-RP=1.18 f129: resid=+4.071 mag (aper02 +3.978), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426910340600601344 G=12.67 BP-RP=1.18 f158: resid=+4.052 mag (aper02 +4.741), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426910340600601344 G=12.67 BP-RP=1.18 f184: resid=+5.890 mag (aper02 +5.921), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426932949309476224 G=12.22 BP-RP=0.88 f062: resid=+8.346 mag (aper02 +7.988), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426932949309476224 G=12.22 BP-RP=0.88 f106: resid=+5.673 mag (aper02 +5.480), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426932949309476224 G=12.22 BP-RP=0.88 f129: resid=+2.323 mag (aper02 +3.839), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426932949309476224 G=12.22 BP-RP=0.88 f158: resid=+3.428 mag (aper02 +3.253), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426932949309476224 G=12.22 BP-RP=0.88 f184: resid=+4.089 mag (aper02 +5.095), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426935599306542848 G=12.67 BP-RP=0.83 f158: resid=+0.501 mag (aper02 +3.150), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 4426935599306542848 G=12.67 BP-RP=0.83 f184: resid=+3.259 mag (aper02 +5.579), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6335437023456837888 G=12.15 BP-RP=0.97 f062: resid=+1.974 mag (aper02 +4.762), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6335437023456837888 G=12.15 BP-RP=0.97 f129: resid=+4.808 mag (aper02 +9.839), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6335437023456837888 G=12.15 BP-RP=0.97 f184: resid=+4.299 mag (aper02 +5.202), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6335437023456837888 G=12.15 BP-RP=0.97 f213: resid=+1.192 mag (aper02 +3.247), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6336193697911301888 G=12.90 BP-RP=0.85 f062: resid=+6.122 mag (aper02 +5.795), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6336193697911301888 G=12.90 BP-RP=0.85 f087: resid=+4.238 mag (aper02 +5.811), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6336193697911301888 G=12.90 BP-RP=0.85 f184: resid=+3.903 mag (aper02 +4.472), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6336193697911301888 G=12.90 BP-RP=0.85 f213: resid=+0.860 mag (aper02 +0.180), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6560950229864789504 G=12.09 BP-RP=0.80 f184: resid=+2.082 mag (aper02 +6.162), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6560950229864789504 G=12.09 BP-RP=0.80 f213: resid=+5.689 mag (aper02 +5.283), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6560954078155416960 G=10.59 BP-RP=1.11 f062: resid=+8.068 mag (aper02 +7.523), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6560954078155416960 G=10.59 BP-RP=1.11 f106: resid=+7.545 mag (aper02 +7.197), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6560954078155416960 G=10.59 BP-RP=1.11 f158: resid=+7.796 mag (aper02 +7.140), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6560958819799404416 G=12.93 BP-RP=0.86 f087: resid=+0.432 mag (aper02 +8.967), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6560962187053745664 G=11.50 BP-RP=1.45 f106: resid=+5.344 mag (aper02 +6.370), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6560962187053745664 G=11.50 BP-RP=1.45 f158: resid=+6.596 mag (aper02 +6.371), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6560962187053745664 G=11.50 BP-RP=1.45 f213: resid=+5.275 mag (aper02 +6.105), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6560995447280547840 G=12.31 BP-RP=0.78 f158: resid=+2.552 mag (aper02 +5.664), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6560995447280547840 G=12.31 BP-RP=0.78 f184: resid=+0.763 mag (aper02 +3.413), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6560997577584309120 G=11.68 BP-RP=0.55 f062: resid=+3.280 mag (aper02 +6.645), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6560997577584309120 G=11.68 BP-RP=0.55 f106: resid=+4.601 mag (aper02 +9.998), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6561000188924423936 G=11.05 BP-RP=0.74 f213: resid=+1.653 mag (aper02 +4.987), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6561000704320507904 G=12.99 BP-RP=0.84 f062: resid=+9.578 mag (aper02 +9.037), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6561000704320507904 G=12.99 BP-RP=0.84 f087: resid=+4.681 mag (aper02 +8.106), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6561000704320507904 G=12.99 BP-RP=0.84 f106: resid=+5.510 mag (aper02 +7.408), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6561000704320507904 G=12.99 BP-RP=0.84 f158: resid=+4.509 mag (aper02 +6.954), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6561000704320507904 G=12.99 BP-RP=0.84 f213: resid=+3.827 mag (aper02 +5.903), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6561000841759458304 G=11.31 BP-RP=1.31 f213: resid=+7.704 mag (aper02 +7.564), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6561002383650858752 G=11.45 BP-RP=0.92 f129: resid=+8.413 mag (aper02 +8.056), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6561002383650858752 G=11.45 BP-RP=0.92 f158: resid=+6.135 mag (aper02 +7.327), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6561002383650858752 G=11.45 BP-RP=0.92 f184: resid=+4.224 mag (aper02 +5.899), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6561011836875721728 G=12.68 BP-RP=0.95 f062: resid=+5.333 mag (aper02 +7.904), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6561011836875721728 G=12.68 BP-RP=0.95 f184: resid=+4.210 mag (aper02 +6.103), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6561011836875721728 G=12.68 BP-RP=0.95 f213: resid=+3.992 mag (aper02 +6.330), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6561013932819762048 G=12.26 BP-RP=0.74 f184: resid=+4.734 mag (aper02 +5.376), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6561013932819762048 G=12.26 BP-RP=0.74 f213: resid=+7.861 mag (aper02 +7.789), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6565868036138018304 G=10.88 BP-RP=1.01 f158: resid=+5.624 mag (aper02 +7.760), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565868036138018304 G=10.88 BP-RP=1.01 f184: resid=+6.876 mag (aper02 +6.759), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565868036138018304 G=10.88 BP-RP=1.01 f213: resid=+3.943 mag (aper02 +6.127), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565874805006565888 G=12.57 BP-RP=0.89 f213: resid=+3.582 mag (aper02 +5.591), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6565880921040377984 G=8.03 BP-RP=0.31 f087: resid=+9.099 mag (aper02 +8.338), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565880921040377984 G=8.03 BP-RP=0.31 f106: resid=+7.818 mag (aper02 +7.525), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565880921040377984 G=8.03 BP-RP=0.31 f129: resid=+7.595 mag (aper02 +7.522), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565880921040377984 G=8.03 BP-RP=0.31 f158: resid=+7.880 mag (aper02 +7.439), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565883532380046720 G=9.98 BP-RP=1.17 f087: resid=+7.756 mag (aper02 +7.656), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565883532380046720 G=9.98 BP-RP=1.17 f106: resid=+7.962 mag (aper02 +7.139), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565883532380046720 G=9.98 BP-RP=1.17 f129: resid=+7.902 mag (aper02 +7.404), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565883532380046720 G=9.98 BP-RP=1.17 f158: resid=+7.639 mag (aper02 +7.488), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565889201736955136 G=11.22 BP-RP=0.72 f062: resid=+3.007 mag (aper02 +7.675), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565889201736955136 G=11.22 BP-RP=0.72 f087: resid=+5.926 mag (aper02 +8.479), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565889201736955136 G=11.22 BP-RP=0.72 f213: resid=+1.518 mag (aper02 +8.270), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565909096026395008 G=11.66 BP-RP=0.70 f087: resid=+1.628 mag (aper02 +8.141), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565909096026395008 G=11.66 BP-RP=0.70 f213: resid=+1.649 mag (aper02 +5.234), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565909096026395136 G=11.78 BP-RP=0.70 f087: resid=+4.829 mag (aper02 +8.282), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565909096026395136 G=11.78 BP-RP=0.70 f213: resid=+1.519 mag (aper02 +5.104), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565911604286321664 G=12.16 BP-RP=0.63 f184: resid=+8.131 mag (aper02 +7.994), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6565931906595398016 G=13.00 BP-RP=1.24 f087: resid=+1.565 mag (aper02 +6.746), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565949468718087168 G=10.59 BP-RP=1.32 f129: resid=+6.179 mag (aper02 +7.105), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6565949468718087168 G=10.59 BP-RP=1.32 f184: resid=+7.020 mag (aper02 +7.107), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6584819390353252736 G=12.93 BP-RP=0.95 f158: resid=+1.933 mag (aper02 +5.160), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6584821829894649856 G=12.99 BP-RP=0.71 f129: resid=+0.892 mag (aper02 +4.520), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6584824338155580800 G=12.22 BP-RP=0.85 f129: resid=+7.266 mag (aper02 +9.431), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6584825059710087296 G=9.63 BP-RP=0.65 f087: resid=+7.770 mag (aper02 +7.008), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6584825059710087296 G=9.63 BP-RP=0.65 f106: resid=+7.918 mag (aper02 +7.188), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6584825059710087296 G=9.63 BP-RP=0.65 f129: resid=+7.441 mag (aper02 +6.967), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6585569600880963712 G=12.98 BP-RP=1.02 f106: resid=+5.458 mag (aper02 +7.335), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6585569600880963712 G=12.98 BP-RP=1.02 f184: resid=+3.959 mag (aper02 +7.409), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6585570459874434176 G=10.73 BP-RP=1.20 f087: resid=+7.830 mag (aper02 +7.142), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6585570459874434176 G=10.73 BP-RP=1.20 f106: resid=+7.716 mag (aper02 +7.097), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6585570459874434176 G=10.73 BP-RP=1.20 f129: resid=+7.134 mag (aper02 +6.647), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6585570459874434176 G=10.73 BP-RP=1.20 f158: resid=+7.466 mag (aper02 +7.398), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6585570459874434176 G=10.73 BP-RP=1.20 f184: resid=+7.635 mag (aper02 +7.573), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6585570459874434176 G=10.73 BP-RP=1.20 f213: resid=+7.519 mag (aper02 +7.379), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6585572796337362432 G=11.16 BP-RP=0.67 f213: resid=+4.182 mag (aper02 +8.614), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6585575648194999168 G=12.77 BP-RP=0.69 f129: resid=+4.301 mag (aper02 +10.637), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6585579359046755712 G=12.22 BP-RP=1.19 f106: resid=+2.056 mag (aper02 +8.131), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6585579496485710208 G=11.17 BP-RP=1.05 f129: resid=+8.135 mag (aper02 +7.606), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6585579496485710208 G=11.17 BP-RP=1.05 f184: resid=+5.964 mag (aper02 +6.394), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6585579496485710208 G=11.17 BP-RP=1.05 f213: resid=+4.161 mag (aper02 +6.670), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6585952608885472384 G=10.82 BP-RP=0.88 f129: resid=+8.243 mag (aper02 +7.727), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6585952608885472384 G=10.82 BP-RP=0.88 f158: resid=+4.613 mag (aper02 +6.626), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6590642884970102144 G=10.71 BP-RP=0.63 f106: resid=+7.115 mag (aper02 +6.641), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6590642884970102144 G=10.71 BP-RP=0.63 f213: resid=+2.738 mag (aper02 +5.072), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6590647111217923712 G=12.83 BP-RP=1.15 f213: resid=+7.491 mag (aper02 +7.653), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6591374128921946752 G=10.49 BP-RP=0.71 f158: resid=+8.098 mag (aper02 +7.986), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6591374128921946752 G=10.49 BP-RP=0.71 f213: resid=+4.811 mag (aper02 +4.649), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6591376912060756608 G=12.15 BP-RP=1.10 f184: resid=+1.131 mag (aper02 +5.552), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6591376912060756608 G=12.15 BP-RP=1.10 f213: resid=+2.880 mag (aper02 +3.160), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6591390686019336576 G=12.06 BP-RP=1.20 f213: resid=+4.540 mag (aper02 +5.418), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6591395672477925504 G=9.16 BP-RP=0.45 f106: resid=+8.238 mag (aper02 +7.584), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6591395672477925504 G=9.16 BP-RP=0.45 f158: resid=+6.550 mag (aper02 +6.681), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6591395672477925504 G=9.16 BP-RP=0.45 f213: resid=+5.716 mag (aper02 +6.321), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6785616838085580800 G=12.76 BP-RP=1.62 f062: resid=+7.129 mag (aper02 +6.931), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6785616838085580800 G=12.76 BP-RP=1.62 f158: resid=+4.432 mag (aper02 +5.675), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6785616838085580800 G=12.76 BP-RP=1.62 f213: resid=+4.992 mag (aper02 +5.382), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6785645807641107712 G=12.96 BP-RP=1.19 f062: resid=+10.139 mag (aper02 +9.533), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6785645807641107712 G=12.96 BP-RP=1.19 f213: resid=+7.388 mag (aper02 +7.290), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6786372928424547584 G=6.43 BP-RP=-0.13 f106: resid=+8.363 mag (aper02 +7.900), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6786372928424547584 G=6.43 BP-RP=-0.13 f158: resid=+7.736 mag (aper02 +7.498), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6786372928424547584 G=6.43 BP-RP=-0.13 f213: resid=+7.557 mag (aper02 +7.541), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6786376531900937216 G=11.91 BP-RP=1.20 f106: resid=+5.097 mag (aper02 +10.377), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6786383957900469504 G=12.89 BP-RP=0.87 f062: resid=+4.226 mag (aper02 +7.999), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6786383957900469504 G=12.89 BP-RP=0.87 f106: resid=+5.843 mag (aper02 +8.190), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6786383957900469504 G=12.89 BP-RP=0.87 f129: resid=+5.480 mag (aper02 +8.764), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6786391723201383296 G=12.62 BP-RP=0.81 f087: resid=+5.060 mag (aper02 +10.053), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6786391723201383296 G=12.62 BP-RP=0.81 f184: resid=+3.385 mag (aper02 +5.161), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6786391757561121920 G=8.08 BP-RP=1.18 f213: resid=+6.930 mag (aper02 +6.784), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797378455705004032 G=10.71 BP-RP=0.95 f106: resid=+6.999 mag (aper02 +6.524), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797378455705004032 G=10.71 BP-RP=0.95 f129: resid=+7.079 mag (aper02 +6.366), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797378455705004032 G=10.71 BP-RP=0.95 f184: resid=+5.535 mag (aper02 +5.507), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797378455705004032 G=10.71 BP-RP=0.95 f213: resid=+7.056 mag (aper02 +7.104), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797382613233123712 G=11.94 BP-RP=1.36 f106: resid=+9.041 mag (aper02 +8.547), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797382613233123712 G=11.94 BP-RP=1.36 f213: resid=+5.281 mag (aper02 +5.496), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797383128629197952 G=11.27 BP-RP=1.20 f062: resid=+9.761 mag (aper02 +9.171), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797391031369010944 G=12.91 BP-RP=0.83 f062: resid=+9.770 mag (aper02 +9.253), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6797391031369010944 G=12.91 BP-RP=0.83 f087: resid=+7.922 mag (aper02 +7.713), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6797391031369010944 G=12.91 BP-RP=0.83 f106: resid=+8.394 mag (aper02 +7.858), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6797391031369010944 G=12.91 BP-RP=0.83 f129: resid=+8.461 mag (aper02 +7.874), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6797391031369010944 G=12.91 BP-RP=0.83 f158: resid=+8.423 mag (aper02 +8.287), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6797391031369010944 G=12.91 BP-RP=0.83 f184: resid=+7.392 mag (aper02 +7.451), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6797397353560932480 G=12.64 BP-RP=0.60 f129: resid=+0.999 mag (aper02 +5.148), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797401373648206464 G=11.21 BP-RP=0.55 f129: resid=+3.791 mag (aper02 +4.944), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797405565538402944 G=11.70 BP-RP=1.70 f106: resid=+7.142 mag (aper02 +6.511), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797405565538402944 G=11.70 BP-RP=1.70 f129: resid=+7.216 mag (aper02 +6.475), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797405565538402944 G=11.70 BP-RP=1.70 f158: resid=+6.910 mag (aper02 +6.692), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797406454594292480 G=11.85 BP-RP=1.50 f129: resid=+1.861 mag (aper02 +5.199), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797409379469377408 G=9.15 BP-RP=1.14 f062: resid=+9.478 mag (aper02 +8.860), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797409379469377408 G=9.15 BP-RP=1.14 f087: resid=+7.628 mag (aper02 +6.834), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797409379469377408 G=9.15 BP-RP=1.14 f106: resid=+7.194 mag (aper02 +6.773), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797409379469377408 G=9.15 BP-RP=1.14 f129: resid=+7.255 mag (aper02 +6.888), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797409379469377408 G=9.15 BP-RP=1.14 f158: resid=+6.840 mag (aper02 +6.750), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797409379469377408 G=9.15 BP-RP=1.14 f184: resid=+6.775 mag (aper02 +6.592), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797409379469377408 G=9.15 BP-RP=1.14 f213: resid=+7.175 mag (aper02 +7.126), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797422711047905408 G=12.10 BP-RP=1.11 f106: resid=+6.992 mag (aper02 +6.413), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797422711047905408 G=12.10 BP-RP=1.11 f129: resid=+7.598 mag (aper02 +6.850), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797422711047905408 G=12.10 BP-RP=1.11 f158: resid=+7.250 mag (aper02 +7.193), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797422711047905408 G=12.10 BP-RP=1.11 f184: resid=+5.381 mag (aper02 +5.332), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797422711047905408 G=12.10 BP-RP=1.11 f213: resid=+4.449 mag (aper02 +3.910), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797424733974444032 G=12.42 BP-RP=0.87 f213: resid=+4.131 mag (aper02 +5.617), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6797427070436649984 G=12.75 BP-RP=1.61 f062: resid=+9.617 mag (aper02 +8.952), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6797427070436649984 G=12.75 BP-RP=1.61 f184: resid=+2.076 mag (aper02 +4.751), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797427070436649984 G=12.75 BP-RP=1.61 f213: resid=+4.624 mag (aper02 +5.412), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797439135002889472 G=11.52 BP-RP=0.78 f129: resid=+6.254 mag (aper02 +13.967), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797439135002889472 G=11.52 BP-RP=0.78 f184: resid=+6.387 mag (aper02 +6.402), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797439135002889472 G=11.52 BP-RP=0.78 f213: resid=+4.372 mag (aper02 +5.478), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797448068534802560 G=12.39 BP-RP=0.73 f087: resid=+3.959 mag (aper02 +7.752), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797448068534802560 G=12.39 BP-RP=0.73 f129: resid=+4.423 mag (aper02 +7.141), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797448068534802560 G=12.39 BP-RP=0.73 f158: resid=+1.999 mag (aper02 +4.464), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797452359204749568 G=11.86 BP-RP=0.77 f087: resid=+3.064 mag (aper02 +6.880), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797452359204749568 G=11.86 BP-RP=0.77 f213: resid=+1.133 mag (aper02 +3.225), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797453050696903680 G=11.55 BP-RP=0.85 f213: resid=+0.775 mag (aper02 +4.029), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797455387159073536 G=11.71 BP-RP=0.63 f106: resid=+6.116 mag (aper02 +6.702), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797455387159073536 G=11.71 BP-RP=0.63 f129: resid=+6.792 mag (aper02 +6.619), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797455387159073536 G=11.71 BP-RP=0.63 f158: resid=+5.233 mag (aper02 +5.929), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797455387159073536 G=11.71 BP-RP=0.63 f184: resid=+5.912 mag (aper02 +6.016), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797457135208381056 G=12.14 BP-RP=1.35 f184: resid=+3.445 mag (aper02 +5.028), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797457135208381056 G=12.14 BP-RP=1.35 f213: resid=+1.588 mag (aper02 +3.935), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797463594838532608 G=12.41 BP-RP=1.42 f158: resid=+5.047 mag (aper02 +6.154), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797463594838532608 G=12.41 BP-RP=1.42 f184: resid=+4.548 mag (aper02 +5.010), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797463594838532608 G=12.41 BP-RP=1.42 f213: resid=+7.332 mag (aper02 +7.362), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797465248404037760 G=12.25 BP-RP=0.54 f087: resid=+2.794 mag (aper02 +6.192), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6797465248404037760 G=12.25 BP-RP=0.54 f129: resid=+0.838 mag (aper02 +12.916), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815136977240773120 G=9.39 BP-RP=1.31 f087: resid=+9.676 mag (aper02 +8.982), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815136977240773120 G=9.39 BP-RP=1.31 f106: resid=+8.212 mag (aper02 +7.763), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815136977240773120 G=9.39 BP-RP=1.31 f129: resid=+8.358 mag (aper02 +7.977), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815136977240773120 G=9.39 BP-RP=1.31 f158: resid=+7.288 mag (aper02 +6.939), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815136977240773120 G=9.39 BP-RP=1.31 f184: resid=+7.597 mag (aper02 +7.545), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815136977240773120 G=9.39 BP-RP=1.31 f213: resid=+6.686 mag (aper02 +6.429), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815181434446442880 G=8.46 BP-RP=1.51 f087: resid=+9.426 mag (aper02 +9.418), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815181434446442880 G=8.46 BP-RP=1.51 f106: resid=+9.405 mag (aper02 +8.788), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815181434446442880 G=8.46 BP-RP=1.51 f129: resid=+7.705 mag (aper02 +7.415), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815181434446442880 G=8.46 BP-RP=1.51 f158: resid=+7.953 mag (aper02 +7.548), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815181434446442880 G=8.46 BP-RP=1.51 f184: resid=+7.516 mag (aper02 +7.264), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815181434446442880 G=8.46 BP-RP=1.51 f213: resid=+7.135 mag (aper02 +7.270), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815185866852577920 G=11.74 BP-RP=0.90 f184: resid=+1.585 mag (aper02 +5.524), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815189234106764288 G=12.39 BP-RP=0.80 f184: resid=+0.403 mag (aper02 +5.511), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815192674377193856 G=12.09 BP-RP=0.77 f184: resid=+1.512 mag (aper02 +3.943), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815193464650602496 G=11.63 BP-RP=0.90 f184: resid=+3.781 mag (aper02 +5.953), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815198339437605120 G=12.31 BP-RP=0.74 f087: resid=+3.175 mag (aper02 +6.641), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815198339437605120 G=12.31 BP-RP=0.74 f129: resid=+3.072 mag (aper02 +7.743), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6815198339437605120 G=12.31 BP-RP=0.74 f184: resid=+5.038 mag (aper02 +5.947), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6815198549891920896 G=12.80 BP-RP=0.79 f062: resid=+5.477 mag (aper02 +9.854), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6815198549891920896 G=12.80 BP-RP=0.79 f087: resid=+6.176 mag (aper02 +8.431), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6815198549891920896 G=12.80 BP-RP=0.79 f129: resid=+5.141 mag (aper02 +6.943), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6815198549891920896 G=12.80 BP-RP=0.79 f158: resid=+4.605 mag (aper02 +7.454), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6815219268814160256 G=11.65 BP-RP=0.86 f213: resid=+0.792 mag (aper02 +6.370), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829382799645877888 G=11.10 BP-RP=0.67 f062: resid=+4.225 mag (aper02 +6.931), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829382799645877888 G=11.10 BP-RP=0.67 f087: resid=+6.231 mag (aper02 +6.860), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829382799645877888 G=11.10 BP-RP=0.67 f106: resid=+6.582 mag (aper02 +6.218), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829382799645877888 G=11.10 BP-RP=0.67 f129: resid=+6.734 mag (aper02 +6.312), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829382799645877888 G=11.10 BP-RP=0.67 f184: resid=+3.553 mag (aper02 +5.489), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829382799645877888 G=11.10 BP-RP=0.67 f213: resid=+2.635 mag (aper02 +3.664), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829396642324874368 G=12.42 BP-RP=0.87 f213: resid=+6.951 mag (aper02 +6.977), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6829475364781003392 G=9.65 BP-RP=0.80 f062: resid=+9.183 mag (aper02 +8.518), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829475364781003392 G=9.65 BP-RP=0.80 f087: resid=+8.762 mag (aper02 +7.956), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829475364781003392 G=9.65 BP-RP=0.80 f106: resid=+8.504 mag (aper02 +7.874), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829475364781003392 G=9.65 BP-RP=0.80 f129: resid=+7.859 mag (aper02 +7.414), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829475364781003392 G=9.65 BP-RP=0.80 f158: resid=+7.072 mag (aper02 +7.137), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829475364781003392 G=9.65 BP-RP=0.80 f184: resid=+7.228 mag (aper02 +7.223), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829475364781003392 G=9.65 BP-RP=0.80 f213: resid=+6.355 mag (aper02 +6.065), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829571846926289024 G=12.63 BP-RP=0.82 f106: resid=+4.558 mag (aper02 +7.640), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829571980069747456 G=11.14 BP-RP=0.80 f106: resid=+4.543 mag (aper02 +7.570), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829571980069747456 G=11.14 BP-RP=0.80 f213: resid=+2.670 mag (aper02 +4.804), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829573835495711872 G=12.09 BP-RP=1.31 f213: resid=+4.906 mag (aper02 +6.449), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829582670243884800 G=12.91 BP-RP=1.56 f213: resid=+1.650 mag (aper02 +5.519), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829588099082553088 G=12.76 BP-RP=0.64 f087: resid=+8.932 mag (aper02 +8.747), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6829588099082553088 G=12.76 BP-RP=0.64 f158: resid=+8.344 mag (aper02 +8.293), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6829588477039671168 G=11.06 BP-RP=1.19 f158: resid=+7.678 mag (aper02 +7.217), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829588477039671168 G=11.06 BP-RP=1.19 f184: resid=+7.177 mag (aper02 +7.147), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829588477039671168 G=11.06 BP-RP=1.19 f213: resid=+4.512 mag (aper02 +5.884), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829588816341637888 G=12.24 BP-RP=0.74 f129: resid=+6.979 mag (aper02 +6.704), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829588816341637888 G=12.24 BP-RP=0.74 f158: resid=+4.474 mag (aper02 +4.550), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829588816341637888 G=12.24 BP-RP=0.74 f213: resid=+1.052 mag (aper02 +3.868), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829595074109516544 G=12.30 BP-RP=0.73 f106: resid=+5.284 mag (aper02 +12.480), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829595074109516544 G=12.30 BP-RP=0.73 f158: resid=+3.629 mag (aper02 +6.692), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6829595074109516544 G=12.30 BP-RP=0.73 f184: resid=+3.498 mag (aper02 +5.735), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6835808173799685504 G=11.51 BP-RP=1.17 f184: resid=+4.613 mag (aper02 +4.473), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835812365687773952 G=11.84 BP-RP=0.99 f087: resid=+4.527 mag (aper02 +7.007), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835812365687773952 G=11.84 BP-RP=0.99 f106: resid=+5.485 mag (aper02 +7.875), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835812365687773952 G=11.84 BP-RP=0.99 f129: resid=+4.334 mag (aper02 +6.604), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835812365687773952 G=11.84 BP-RP=0.99 f184: resid=+4.201 mag (aper02 +4.706), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835812365687773952 G=11.84 BP-RP=0.99 f213: resid=+3.447 mag (aper02 +3.926), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835824357236470144 G=10.20 BP-RP=1.86 f062: resid=+4.380 mag (aper02 +7.506), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835824357236470144 G=10.20 BP-RP=1.86 f087: resid=+8.014 mag (aper02 +7.382), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835824357236470144 G=10.20 BP-RP=1.86 f106: resid=+7.930 mag (aper02 +7.500), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835824357236470144 G=10.20 BP-RP=1.86 f129: resid=+7.498 mag (aper02 +7.206), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835824357236470144 G=10.20 BP-RP=1.86 f158: resid=+7.313 mag (aper02 +7.098), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835824357236470144 G=10.20 BP-RP=1.86 f184: resid=+6.807 mag (aper02 +6.564), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835825559827429504 G=10.42 BP-RP=0.65 f129: resid=+8.361 mag (aper02 +7.776), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835825559827429504 G=10.42 BP-RP=0.65 f184: resid=+5.692 mag (aper02 +5.282), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835825559827429504 G=10.42 BP-RP=0.65 f213: resid=+5.940 mag (aper02 +5.895), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835870051393211392 G=11.56 BP-RP=0.79 f106: resid=+7.488 mag (aper02 +6.822), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835870051393211392 G=11.56 BP-RP=0.79 f129: resid=+6.741 mag (aper02 +6.294), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835870051393211392 G=11.56 BP-RP=0.79 f158: resid=+5.409 mag (aper02 +6.133), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835870051393211392 G=11.56 BP-RP=0.79 f213: resid=+2.369 mag (aper02 +3.456), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835870708524923648 G=11.34 BP-RP=0.96 f062: resid=+5.298 mag (aper02 +6.582), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835870708524923648 G=11.34 BP-RP=0.96 f213: resid=+2.496 mag (aper02 +3.748), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835875450167455744 G=10.38 BP-RP=0.77 f106: resid=+7.083 mag (aper02 +6.694), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835875450167455744 G=10.38 BP-RP=0.77 f129: resid=+7.041 mag (aper02 +6.217), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835875450167455744 G=10.38 BP-RP=0.77 f184: resid=+6.332 mag (aper02 +6.399), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835875450167455744 G=10.38 BP-RP=0.77 f213: resid=+6.482 mag (aper02 +6.260), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835884310684242688 G=11.63 BP-RP=0.84 f184: resid=+1.951 mag (aper02 +3.841), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835884310684242688 G=11.63 BP-RP=0.84 f213: resid=+3.452 mag (aper02 +5.758), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835884727296856448 G=12.07 BP-RP=0.75 f184: resid=+1.236 mag (aper02 +3.841), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835884727296856448 G=12.07 BP-RP=0.75 f213: resid=+0.856 mag (aper02 +3.891), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835894279304185984 G=12.95 BP-RP=1.02 f129: resid=+2.460 mag (aper02 +7.366), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835894279304185984 G=12.95 BP-RP=1.02 f158: resid=+3.590 mag (aper02 +6.207), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6835894279304185984 G=12.95 BP-RP=1.02 f213: resid=+0.700 mag (aper02 +4.433), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6836189150283798144 G=11.62 BP-RP=1.64 f158: resid=+7.009 mag (aper02 +6.783), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6836189150283798144 G=11.62 BP-RP=1.64 f184: resid=+6.495 mag (aper02 +6.533), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6836258011494645632 G=8.32 BP-RP=0.60 f062: resid=+9.927 mag (aper02 +9.282), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6836258011494645632 G=8.32 BP-RP=0.60 f087: resid=+8.292 mag (aper02 +7.489), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6836258011494645632 G=8.32 BP-RP=0.60 f106: resid=+8.940 mag (aper02 +8.361), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6836258011494645632 G=8.32 BP-RP=0.60 f129: resid=+7.236 mag (aper02 +7.044), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6836258011494645632 G=8.32 BP-RP=0.60 f158: resid=+7.407 mag (aper02 +7.200), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6836258011494645632 G=8.32 BP-RP=0.60 f184: resid=+6.871 mag (aper02 +6.943), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6892042489844298880 G=12.70 BP-RP=0.87 f184: resid=+3.730 mag (aper02 +6.019), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6895022200715284608 G=8.47 BP-RP=1.20 f106: resid=+7.977 mag (aper02 +7.409), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895022200715284608 G=8.47 BP-RP=1.20 f129: resid=+7.683 mag (aper02 +7.249), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895022200715284608 G=8.47 BP-RP=1.20 f184: resid=+7.518 mag (aper02 +7.410), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895023953061950848 G=11.53 BP-RP=0.97 f213: resid=+4.085 mag (aper02 +4.378), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895037830101010944 G=12.98 BP-RP=0.85 f158: resid=+0.732 mag (aper02 +5.870), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895037834396277248 G=11.12 BP-RP=2.11 f062: resid=+7.205 mag (aper02 +6.624), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895037834396277248 G=11.12 BP-RP=2.11 f087: resid=+8.575 mag (aper02 +8.089), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895037834396277248 G=11.12 BP-RP=2.11 f158: resid=+7.677 mag (aper02 +7.381), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895037834396277248 G=11.12 BP-RP=2.11 f213: resid=+4.318 mag (aper02 +5.365), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895038796468871552 G=11.98 BP-RP=1.11 f213: resid=+5.715 mag (aper02 +5.929), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6895041540952770048 G=9.11 BP-RP=0.75 f062: resid=+9.350 mag (aper02 +8.656), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895041540952770048 G=9.11 BP-RP=0.75 f087: resid=+8.116 mag (aper02 +7.287), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895041540952770048 G=9.11 BP-RP=0.75 f106: resid=+7.233 mag (aper02 +6.666), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895041540952770048 G=9.11 BP-RP=0.75 f129: resid=+7.221 mag (aper02 +6.847), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895041540952770048 G=9.11 BP-RP=0.75 f158: resid=+7.199 mag (aper02 +6.920), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895041540952770048 G=9.11 BP-RP=0.75 f213: resid=+5.209 mag (aper02 +5.187), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895042812263071872 G=12.58 BP-RP=1.32 f213: resid=+1.528 mag (aper02 +6.021), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895044289731821568 G=12.94 BP-RP=1.26 f062: resid=+9.901 mag (aper02 +9.328), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

source 6895051196039253248 G=11.99 BP-RP=0.82 f184: resid=+0.840 mag (aper02 +5.003), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895053949113648384 G=10.81 BP-RP=0.73 f106: resid=+5.687 mag (aper02 +6.447), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895064218380091776 G=8.75 BP-RP=0.77 f106: resid=+7.743 mag (aper02 +7.346), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895064218380091776 G=8.75 BP-RP=0.77 f129: resid=+7.361 mag (aper02 +7.042), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895064218380091776 G=8.75 BP-RP=0.77 f158: resid=+8.024 mag (aper02 +7.581), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6895064218380091776 G=8.75 BP-RP=0.77 f184: resid=+7.141 mag (aper02 +6.870), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909314752364438016 G=10.81 BP-RP=1.38 f184: resid=+5.944 mag (aper02 +5.905), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909314752364438016 G=10.81 BP-RP=1.38 f213: resid=+5.339 mag (aper02 +5.588), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909319008676253568 G=12.66 BP-RP=0.72 f158: resid=+4.373 mag (aper02 +6.791), n_det=2, subfields=2, saturated-bit fraction 0.50 — FLUX-LOSS-OUTLIER

source 6909322032333226368 G=12.87 BP-RP=1.08 f087: resid=+2.835 mag (aper02 +6.554), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909322032333226368 G=12.87 BP-RP=1.08 f106: resid=+4.789 mag (aper02 +4.779), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909322032333226368 G=12.87 BP-RP=1.08 f129: resid=+4.832 mag (aper02 +4.765), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909322032333226368 G=12.87 BP-RP=1.08 f158: resid=+7.015 mag (aper02 +6.861), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909429891849384320 G=10.73 BP-RP=0.79 f184: resid=+5.073 mag (aper02 +5.856), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909429891849384320 G=10.73 BP-RP=0.79 f213: resid=+3.681 mag (aper02 +5.629), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909431163158545152 G=8.07 BP-RP=1.23 f087: resid=+8.885 mag (aper02 +8.126), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909431163158545152 G=8.07 BP-RP=1.23 f106: resid=+8.684 mag (aper02 +8.199), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909431163158545152 G=8.07 BP-RP=1.23 f213: resid=+6.191 mag (aper02 +6.305), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909512454003317888 G=9.86 BP-RP=0.95 f062: resid=+6.983 mag (aper02 +6.344), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909512454003317888 G=9.86 BP-RP=0.95 f087: resid=+7.774 mag (aper02 +7.153), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909512454003317888 G=9.86 BP-RP=0.95 f158: resid=+5.841 mag (aper02 +7.115), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909512454003317888 G=9.86 BP-RP=0.95 f184: resid=+4.583 mag (aper02 +5.862), n_det=2, subfields=2, saturated-bit fraction 1.00 — FLUX-LOSS-OUTLIER

source 6909513587874684672 G=12.03 BP-RP=0.66 f213: resid=+5.198 mag (aper02 +7.604), n_det=2, subfields=2, saturated-bit fraction 0.00 — FLUX-LOSS-OUTLIER

## Limits and not checked

The prediction is only as good as the quadratic colour term: very red or
very blue bright stars outside the fit colour range are labelled
COLOUR-EXTRAPOLATED and excluded from residuals, not extrapolated. A flux
deficit at the Roman epoch cannot be separated from intrinsic variability
of a bright star by this measurement alone; the saturation signature
(saturated-bit fraction per cell, aper02 agreement, replication across
subfields/epochs, and the pixel vet) is what is reported, and no
variability claim is made. Positions use linear proper-motion propagation
(parallax term omitted, at most about 0.1 arcsec here, inside the match
radius). The pixel vet is radial and capped by Amendment A1.8; cells without
three usable pixel controls are NOT_MEASURED there. Seven G<13 cones failed
with HTTP 503 in the first Gaia pull; the clustered second pull (bundle log)
covers those subfields, and any residual gap is stated in the bundle rather
than silently dropped. No latent-image test applies: no source is claimed,
and every subject is a known Gaia star measured in many exposures.
