---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1043-cosmic-ray-sharp-pixel-rate
name: "Roman program 1043 L2: sharp single-pixel excess (cosmic-ray-like) rate by date, filter and detector"
batch_count: 54
short_description: "Sharp single-pixel (cosmic-ray-like) rate census in program 1043 L2 data, by date, filter and detector"
claim: 'Sharp single-pixel excess census in 216 Roman L2 detector-exposures of program 1043 main pointing (3 dates 2026-09-20/2026-10-23/2026-11-15 x filters F062/F158 x 9 odd detectors x 4 within-epoch repeats), using the frozen PR923 detector with static-seed exclusion from the 4 repeats (seed in >=3 of 4 per date-filter-detector). Net (real minus inverted) rates per (date,filter) cell: e0 2026-09-20 f062 0.0691 +- 0.0017; e0 2026-09-20 f158 0.0546 +- 0.0015; e1 2026-10-23 f062 0.0437 +- 0.0015; e1 2026-10-23 f158 0.0344 +- 0.0014; e2 2026-11-15 f062 0.0505 +- 0.0015; e2 2026-11-15 f158 0.0372 +- 0.0013 kept events per 10^6 pixel-seconds. Planted single-pixel recovery is 11/40 at sig 12, 37/40 at sig 20 and 39/40 at sig 40; pairs, triples and Moffat PSF plantings recover 0/40 at sig 20 and 40 (PSF arm).'
claim_type: measurement
status: candidate
kind: cosmic-ray-sharp-pixel-rate-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-1043-cosmic-ray-sharp-pixel-rate/fig_perdetector.png
    label: "Net (real minus inverted) kept sharp single-pixel events per 10^6 pixel-seconds by WFI detector (the 9 odd detectors searched), program 1043, pooled over the 6 (date,filter) cells (24 detector-exposures per detector). Errors are Poisson sqrt(N_real+N_inv)."
  - src: findings/assets/roman-1043-cosmic-ray-sharp-pixel-rate/fig_percell.png
    label: "Net sharp-event rate per (date,filter) cell (36 detector-exposures each): blue F062, orange F158, both 66.41 s. Errors are Poisson sqrt(N_real+N_inv), propagated to the rate."
  - src: findings/assets/roman-1043-cosmic-ray-sharp-pixel-rate/fig_sigbins.png
    label: "Kept clean clusters by peak significance bin per cell (36 detector-exposures per cell): real vs inverted control, log counts. The sig>=12 census is dominated by the lowest bin in every cell."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1043-cosmic-ray-sharp-pixel-rate/fig_perdetector.png
  figure_caption: "Per-detector net sharp-event rates for program 1043 (9 odd detectors, pooled over the searched cells). Per-(date,filter) rates and the frozen pooling decision are the headline grouping in the text; per-detector scatter is reported, not smoothed."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1043 main overlap pointing (centre RA 294.32, Dec +46.39, inside the 1087 Kepler-tile footprint); epochs 2026-09-20, 2026-10-23, 2026-11-15 (rolls 277, 251, 228 deg); this census searches F062 and F158 only
- Companion to roman-commissioning-cosmic-ray-sharp-pixel-rate (PR923; programs 1049 and 1084 only, F158 60 s and 294 s; program 1043 does not occur there) and to the sibling 1087, 1007 and 1055 companion censuses (none is program 1043)
- Same frozen detector-pixel definition as PR923 (sig>=12 sharp single-pixel cuts, inverted control, DQ read afterwards); static-seed exclusion adapted to within-epoch repeats (seed in >=3 of 4 per date-filter-detector, detector coordinates), as frozen in the attached rules
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1043, public products via STScI MAST; L2 calibrated detector images fetched by this pipeline from the public bucket (ASDF reads with full-file fallback, parsed and deleted; no calibrated file retained)"
reproduce:
  command: "sh findings/code/roman-1043-cosmic-ray-sharp-pixel-rate/run_all.sh"
  files:
  - path: findings/code/roman-1043-cosmic-ray-sharp-pixel-rate/run_all.sh
    label: "Gated pipeline in order (load gate, inventory, pilot/planted, census, analysis, catalogue-row test, figures, entry build)"
  - path: findings/code/roman-1043-cosmic-ray-sharp-pixel-rate/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-1043-cosmic-ray-sharp-pixel-rate/fetchlib.py
    label: "Per-detector-exposure load gate and L2 fetch for program 1043 (ASDF read with full-file fallback, deleted after parse)"
  - path: findings/code/roman-1043-cosmic-ray-sharp-pixel-rate/detect_fast.py
    label: "Frozen PR923 sharp-pixel detector (sig>=12 cuts, inverted control, seed pixels), mirrored verbatim"
  - path: findings/code/roman-1043-cosmic-ray-sharp-pixel-rate/01_inventory.py
    label: "Frozen selection verification against the public key index (no pixel read)"
  - path: findings/code/roman-1043-cosmic-ray-sharp-pixel-rate/02_pilot_planted.py
    label: "Pilot timing and planted single/pair/triple plus Moffat PSF recovery on the pilot frame at sig 12/20/40"
  - path: findings/code/roman-1043-cosmic-ray-sharp-pixel-rate/03_census.py
    label: "Census over the 24 frozen exposures x 9 detectors: per-detector-exposure cluster/seed tables (resumable, gated per fetch)"
  - path: findings/code/roman-1043-cosmic-ray-sharp-pixel-rate/04_analyze.py
    label: "Static unions (HOT/WARM, static-DNU and persistent-seed, >=3 of 4 within epoch), clean counts, net rates, DQ recovery, frozen pooling decision"
  - path: findings/code/roman-1043-cosmic-ray-sharp-pixel-rate/05_catrows.py
    label: "Catalogue-row test on repeat _0001 of each (date,filter) cell (rows within 2/5 px of a kept event, shifted control)"
  - path: findings/code/roman-1043-cosmic-ray-sharp-pixel-rate/06_figures.py
    label: "Per-detector, per-cell and significance-bin figures"
  - path: findings/code/roman-1043-cosmic-ray-sharp-pixel-rate/07_make_entry.py
    label: "This entry and the tables bundle, numbers read from the measured tables"
  - path: findings/assets/roman-1043-cosmic-ray-sharp-pixel-rate/fig_perdetector.png
    label: "Net sharp-event rates per detector (9 odd detectors)"
  - path: findings/assets/roman-1043-cosmic-ray-sharp-pixel-rate/fig_percell.png
    label: "Net sharp-event rates per (date,filter) cell"
  - path: findings/assets/roman-1043-cosmic-ray-sharp-pixel-rate/fig_sigbins.png
    label: "Kept clusters by peak significance, real vs inverted, per cell"
  - path: findings/assets/roman-1043-cosmic-ray-sharp-pixel-rate/tables_bundle.txt
    label: "Frozen rules, inventory, pilot timing, static-union sizes, pooling decision, per-detector-exposure counts, rates, DQ recovery, significance bins, planted and catalogue-row tables"
  data_inputs: "Public Level-2 calibrated detector images of Roman program 1043 (F062 and F158, 66.41188 s effective exposure time each; 4 repeats per visit, 3 dates) and Level-4 catalogues (x_psf/y_psf columns only, repeat _0001 of each searched cell) via the anonymous public bucket. Frozen rules dated 2026-12-14 in the bundle; detector definition mirrored from PR923."
summary_rows:
- label: "Cells (36 detector-exposures each): kept sharp events"
  value: "e0f062 3642/914; e0f158 2859/703; e1f062 2557/833; e1f158 2147/790; e2f062 2662/669; e2f158 2118/651"
  dim: "real/inverted kept per cell; net rates in the claim and bundle tables"
- label: "Catalogue rows with a kept event within 2 px (repeat _0001, 9 detectors per cell)"
  value: "e0f062 1.20%; e0f158 1.37%; e1f062 1.17%; e1f158 0.71%; e2f062 1.20%; e2f158 0.64%"
  dim: "shifted (+50,+50 px) controls: e0f062 0.0193%; e0f158 0.0081%; e1f062 0.0082%; e1f158 0.0086%; e2f062 0.0062%; e2f158 0.0015%"
- label: "Planted single-pixel recovery (pilot frame)"
  value: "sig 12: 11/40; sig 20: 37/40; sig 40: 39/40"
  dim: "pairs, triples and Moffat PSF (FWHM 1.7 px) plantings rejected as sharp (see Limitations)"
---

# Cosmic-ray-like sharp-pixel rates in program 1043 (F062/F158 L2 data)

Measurement only. No sky source is claimed. This entry is the program
1043 companion to PR923 (`roman-commissioning-cosmic-ray-sharp-pixel-rate`,
programs 1049 and 1084, F158): the same frozen detector-pixel definition
applied to the 1043 main pointing only, in F062 and F158, on three dates,
with static-seed exclusion built from the 4 within-epoch repeats of each
visit. Program 1043 does not occur in PR923; no detector-exposure here
appears there or in the sibling 1087/1007/1055 companion censuses.

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any 1043 L2 pixel was
counted for this task (bundle). The detector is PR923 verbatim: in L2 SCI
a local-maximum pixel at least 12 sigma above both its 8-neighbour median
and its 128-pixel block median, with neighbour-maximum ratio at most
0.35, 3x3-sum ratio at most 1.90 and 5x5-sum ratio at most 2.40; clusters
are 8-connected kept pixels of size 1-6. DQ bits play no part in selecting
peaks; they are read afterwards. The inverted control runs the identical
mirrored cuts on the same frames.

Static-seed exclusion is adapted to within-epoch repeats: per
(date, filter, detector), over the 4 exposures _0001.._0004 of that
epoch-filter visit, a pixel is removed from searched area if HOT/WARM in
the cell union, DO_NOT_USE in at least 3 of 4, or a significance seed
(local maximum, excN/ERR >= 10) in at least 3 of 4, in detector
coordinates. Per-exposure DO_NOT_USE without static repetition stays
searchable (PR923 amendment A1 rationale). The frozen subsample is:
dates 2026-09-20, 2026-10-23, 2026-11-15 x filters F062/F158 (both
66.41188 s) x detectors wfi01, 03, 05, 07, 09, 11, 13, 15, 17 x repeats
_0001.._0004: 24 exposures, 216 detector-exposures, 54
(date,filter,detector) cells. Rates are per 10^6 pixel-seconds; net rates
subtract inverted counts with Poisson error sqrt(N_real + N_inv). The
frozen pooling rule (bundle pooling_decision.txt) does not pool dates
within a filter if any pairwise date net-rate difference has |z| >= 3.0;
filters are never pooled as a headline. A pilot detector-exposure
(2026-09-20 F062 _0001 wfi01) was the planted-test frame; its unplanted
census count enters the census once and its planted counts enter no rate.

## Measured

- **e0 2026-09-20 f062 (66.41 s): 3642 real kept, 914 inverted kept, net 2728, net rate 0.0691 +- 0.0017 per 10^6 pixel-s (raw 0.0923), JUMP_DET on 68.3% of real kept**
- **e0 2026-09-20 f158 (66.41 s): 2859 real kept, 703 inverted kept, net 2156, net rate 0.0546 +- 0.0015 per 10^6 pixel-s (raw 0.0725), JUMP_DET on 66.2% of real kept**
- **e1 2026-10-23 f062 (66.41 s): 2557 real kept, 833 inverted kept, net 1724, net rate 0.0437 +- 0.0015 per 10^6 pixel-s (raw 0.0648), JUMP_DET on 46.8% of real kept**
- **e1 2026-10-23 f158 (66.41 s): 2147 real kept, 790 inverted kept, net 1357, net rate 0.0344 +- 0.0014 per 10^6 pixel-s (raw 0.0544), JUMP_DET on 50.9% of real kept**
- **e2 2026-11-15 f062 (66.41 s): 2662 real kept, 669 inverted kept, net 1993, net rate 0.0505 +- 0.0015 per 10^6 pixel-s (raw 0.0675), JUMP_DET on 43.9% of real kept**
- **e2 2026-11-15 f158 (66.41 s): 2118 real kept, 651 inverted kept, net 1467, net rate 0.0372 +- 0.0013 per 10^6 pixel-s (raw 0.0537), JUMP_DET on 50.5% of real kept**
- **Pooling decision (frozen rule):** f062 2026-09-20 vs 2026-10-23: z=11.27
f062 2026-09-20 vs 2026-11-15: z=8.28
f062 2026-10-23 vs 2026-11-15: z=3.28
f062 max_pairwise_z=11.27 decision=DO_NOT_POOL_dates_headline_per_date
f158 2026-09-20 vs 2026-10-23: z=9.91
f158 2026-09-20 vs 2026-11-15: z=8.66
f158 2026-10-23 vs 2026-11-15: z=1.46
f158 max_pairwise_z=9.91 decision=DO_NOT_POOL_dates_headline_per_date
- **Contamination check:** No cell has net <= 0.
- **By significance (real minus inverted):** e0 f062 nets [2177, 426, 118, 7]; e0 f158 nets [1698, 164, 194, 100]; e1 f062 nets [1741, -16, -8, 7]; e1 f158 nets [1476, -98, -14, -7]; e2 f062 nets [1900, 47, 25, 21]; e2 f158 nets [1545, -67, -11, 0] in sig bins 12-20, 20-40, 40-100, >100. (Figure; bundle tables.)
- **Per detector (9 odd detectors, pooled over the 6 cells):** net rates range from detector 09 (0.0368 +- 0.0016) to detector 01 (0.0790 +- 0.0021) per 10^6 pixel-s (figure and bundle). No detector-independent single number is claimed.
- **Catalogue-row test (repeat _0001 of each cell):** e0 f062: 560 of 46683 rows (1.20%) within 2 px, 1010 (2.16%) within 5 px; shifted (+50,+50 px) control 9 rows (0.019%) within 2 px; e0 f158: 847 of 61970 rows (1.37%) within 2 px, 1270 (2.05%) within 5 px; shifted (+50,+50 px) control 5 rows (0.008%) within 2 px; e1 f062: 569 of 48801 rows (1.17%) within 2 px, 616 (1.26%) within 5 px; shifted (+50,+50 px) control 4 rows (0.008%) within 2 px; e1 f158: 492 of 69599 rows (0.71%) within 2 px, 539 (0.77%) within 5 px; shifted (+50,+50 px) control 6 rows (0.009%) within 2 px; e2 f062: 579 of 48077 rows (1.20%) within 2 px, 615 (1.28%) within 5 px; shifted (+50,+50 px) control 3 rows (0.006%) within 2 px; e2 f158: 440 of 68850 rows (0.64%) within 2 px, 477 (0.69%) within 5 px; shifted (+50,+50 px) control 1 rows (0.001%) within 2 px. Kept events on or beside catalogue rows bound how much of the kept population is associated with faint-star cores rather than isolated hits (see Limitations).
- **Planted recovery (pilot frame):** single-pixel 11/40 at sig 12, 37/40 at sig 20, 39/40 at sig 40; horizontal pairs and L triples 0/40 at every sig; Moffat PSF-like plantings (FWHM 1.7 px) recovered as sharp 0/40 at sig 20 and 0/40 at sig 40. The headline rate is therefore the rate of single-pixel-dominated sharp events above sig 12, near-complete only above about sig 20, as in PR923.

## Inferred

At the PR923 frozen threshold the searched 1043 configurations (F062 and
F158, 66.41 s, three dates, nine detectors) carry net sharp single-pixel
residual rates of the order quoted per cell above, subject to the
contamination statement. Compare PR923 measured elsewhere (1049 F158
60 s net 0.0357, 1084 F158 294 s net 0.0056 per 10^6 pixel-s; quoted for
scale only, not pooled). As in PR923 these are residual slope excesses
after ramp fitting in the searched configurations, not the incident
cosmic-ray flux.

## Confidence and limits

- **Not the incident cosmic-ray rate.** The pipeline jump step removes
  most hit charge before L2 slope products exist; this census counts
  sig>=12 sharp residuals only.
- **Contamination stated plainly.** The 1043 main pointing lies in the
  Kepler field inside the 1087 footprint; PR923 rejected the crowded
  1018 pilot as a headline field because faint PSF-like sources
  dominated. Static-seed exclusion over 4 within-epoch repeats and the
  inverted control mitigate but do not eliminate faint star-core
  contamination, and rolls differ per epoch (277/251/228 deg) so
  sky-fixed cores move in detector coordinates between epochs (the
  exclusion is within-epoch by design). Read every per-cell rate with
  its catalogue-row fraction and inverted count beside it; any cell
  with net <= 0 is an upper bound, not a rate (see Measured).
- **Morphology:** equal-brightness multi-pixel tracks and PSF-like
  sources recover ~0 in plantings by construction; the rate is a lower
  bound for all cosmic-ray morphologies.
- **Subsample scope.** Only 3 dates, 2 of 8 filters and 9 of 18
  detectors were searched (frozen systematic subsample). No
  full-program 1043 rate is claimed.
- **Per-detector heterogeneity** beyond Poisson errors is reported per
  detector, not smoothed.
- The latent-image (persistence) test for single-date sky sources does
  not apply: no sky source is claimed. Known-object and Skydex position
  checks are likewise not applicable to a detector census.

## Attachments

run_all.sh lists every step in order. detect_fast.py is the PR923 frozen
detector with its inverted control. The census fetches each L2
detector-exposure by ASDF read (full-file fallback where needed, parsed
and deleted), gated per fetch on 1-min load, and saves
per-detector-exposure cluster/seed tables (rebuilt by run_all.sh, not
attached). tables_bundle.txt bundles the frozen rules, inventory,
selected exposures, pilot timing, static-union sizes, pooling decision,
per-detector-exposure counts, rates, DQ recovery, significance bins,
planted results and the catalogue-row test.
