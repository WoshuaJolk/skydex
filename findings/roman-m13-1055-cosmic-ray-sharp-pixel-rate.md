---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-m13-1055-cosmic-ray-sharp-pixel-rate
name: "Roman program 1055 (M13) F146 L2: sharp single-pixel excess (cosmic-ray-like) rate by date and detector"
batch_count: 36
short_description: "Sharp single-pixel (cosmic-ray-like) rate census in M13 (1055) F146 L2 staring data, by date and detector"
claim: 'Sharp single-pixel excess census in 216 Roman L2 detector-exposures of program 1055 (M13, F146, 66.41 s staring exposures, 6 consecutive exposures per date x 18 detectors x 2 visits), using the frozen PR923 detector definition with static-seed exclusion from the staring repeats (seed in >=3 of 6 exposures per date-detector). Net (real minus inverted) rates are 0.1863 +- 0.0014 (date 0, 2026-10-02) and 0.0125 +- 0.0005 (date 1, 2026-11-04) kept events per 10^6 pixel-seconds, quoted per date and not pooled; JUMP_DET recovery on kept real events is 8.6% (date 0) and 45.8% (date 1). Planted single-pixel recovery is 9/40 at sig 12, 37/40 at sig 20 and 39/40 at sig 40; equal-brightness pairs and triples recover 0/40 at all sig. The date-0 pooled rate is dominated by detector 2 (the cluster-core detector in visit 01: net rate 2.994 per 10^6 pixel-s on 0.5% JUMP-flagged events); excluding detector 2 the date-0 rate is 0.0212 +- 0.0007. M13 is a crowded cluster field: per-detector rates carry a stated crowding limit quantified by the catalogue-row test.'
claim_type: measurement
status: candidate
kind: cosmic-ray-sharp-pixel-rate-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-m13-1055-cosmic-ray-sharp-pixel-rate/fig_perdetector.png
    label: "Net (real minus inverted) kept sharp single-pixel events per 10^6 pixel-seconds by WFI detector, M13 program 1055 F146 staring (blue date 0, 2026-10-02; orange date 1, 2026-11-04). Errors are Poisson sqrt(N_real+N_inv). Each point pools the 6 consecutive exposures of its date."
  - src: findings/assets/roman-m13-1055-cosmic-ray-sharp-pixel-rate/fig_sigbins.png
    label: "Kept clean clusters by peak significance bin (108 detector-exposures per date): real vs inverted control, log counts. The sig>=12 census is dominated by the lowest bin in both dates."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-m13-1055-cosmic-ray-sharp-pixel-rate/fig_perdetector.png
  figure_caption: "Per-detector net sharp-event rates for M13 (program 1055, F146, 66.41 s). Rates are quoted per date; per-detector scatter is reported in the table and is not smoothed into a single number, and core detectors in this crowded field carry the crowding limit stated in the text."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1055 (M13 globular cluster), F146 staring visits 01 (2026-10-02) and 02 (2026-11-04)
- M13 companion to roman-commissioning-cosmic-ray-sharp-pixel-rate (PR923; programs 1049 and 1084 only, F158 60 s and 294 s; program 1055 does not occur there)
- Same frozen detector-pixel definition as PR923 (sig>=12 sharp single-pixel cuts, inverted control, DQ read afterwards); static-seed exclusion adapted to the 6-exposure staring repeats of this program as frozen in the attached rules
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1055 (M13), public products via STScI MAST; L2 calibrated detector images fetched by this pipeline from the public bucket (full-file fallback, parsed and deleted; no calibrated file retained)"
reproduce:
  command: "sh findings/code/roman-m13-1055-cosmic-ray-sharp-pixel-rate/run_all.sh"
  files:
  - path: findings/code/roman-m13-1055-cosmic-ray-sharp-pixel-rate/run_all.sh
    label: "Gated pipeline in order (load gate, inventory, pilot timing, planted test, census, analysis, catalogue-row test, figures, entry build)"
  - path: findings/code/roman-m13-1055-cosmic-ray-sharp-pixel-rate/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-m13-1055-cosmic-ray-sharp-pixel-rate/fetchlib.py
    label: "Per-detector-exposure load gate and L2 fetch (ASDF range read with full-file fallback, deleted after parse)"
  - path: findings/code/roman-m13-1055-cosmic-ray-sharp-pixel-rate/detect_fast.py
    label: "Frozen PR923 sharp-pixel detector (sig>=12 cuts, inverted control, seed pixels), mirrored verbatim"
  - path: findings/code/roman-m13-1055-cosmic-ray-sharp-pixel-rate/01_inventory.py
    label: "Public bucket L2 key inventory for program 1055 and the frozen staring-exposure selection"
  - path: findings/code/roman-m13-1055-cosmic-ray-sharp-pixel-rate/02_pilot_timing.py
    label: "Pilot timing on an excluded detector-exposure (calibration only, enters no rate)"
  - path: findings/code/roman-m13-1055-cosmic-ray-sharp-pixel-rate/03_planted.py
    label: "Planted single/pair/triple recovery on the pilot frame at sig 12/20/40"
  - path: findings/code/roman-m13-1055-cosmic-ray-sharp-pixel-rate/04_census.py
    label: "Census over the 12 frozen exposures x 18 detectors: per-detector-exposure cluster/seed tables (resumable, gated per fetch)"
  - path: findings/code/roman-m13-1055-cosmic-ray-sharp-pixel-rate/05_analyze.py
    label: "Static unions (HOT/WARM, static-DNU and persistent-seed, >=3 of 6 per date-detector), clean counts, net rates by date/detector/exposure, DQ recovery"
  - path: findings/code/roman-m13-1055-cosmic-ray-sharp-pixel-rate/06_catrows.py
    label: "Catalogue-row test on the first selected exposure per date (rows within 2/5 px of a kept event, shifted control)"
  - path: findings/code/roman-m13-1055-cosmic-ray-sharp-pixel-rate/07_figures.py
    label: "Per-detector net-rate figure and significance-bin figure"
  - path: findings/code/roman-m13-1055-cosmic-ray-sharp-pixel-rate/08_make_entry.py
    label: "This entry and the tables bundle, numbers read from the measured tables"
  - path: findings/assets/roman-m13-1055-cosmic-ray-sharp-pixel-rate/fig_perdetector.png
    label: "Net sharp-event rates per detector and date with Poisson errors"
  - path: findings/assets/roman-m13-1055-cosmic-ray-sharp-pixel-rate/fig_sigbins.png
    label: "Kept clusters by peak significance, real vs inverted, per date"
  - path: findings/assets/roman-m13-1055-cosmic-ray-sharp-pixel-rate/tables_bundle.txt
    label: "Frozen rules, selected exposures, static-union sizes, per-detector-exposure counts, rates, DQ recovery, significance bins, planted and catalogue-row tables"
  data_inputs: "Public Level-2 calibrated detector images of Roman program 1055 (F146 staring, effective exposure time 66.41188 s) and Level-4 catalogues (x_psf/y_psf columns only, first selected exposure per date) via the anonymous public bucket. Frozen rules dated 2026-12-13 in the bundle; detector definition mirrored from PR923 with the static-seed window adapted to 6 staring repeats (>=3 of 6) as frozen there."
summary_rows:
- label: "Date 0 (2026-10-02, 108 det-exp): kept sharp events"
  value: "23900 real, 1830 inverted, net 22070"
  dim: "net rate 0.1863 +- 0.0014 per 10^6 pixel-s; JUMP-flagged 8.6% of real kept"
- label: "Date 1 (2026-11-04, 108 det-exp): kept sharp events"
  value: "2385 real, 902 inverted, net 1483"
  dim: "net rate 0.0125 +- 0.0005 per 10^6 pixel-s; JUMP-flagged 45.8% of real kept"
- label: "Catalogue rows with a kept event within 2 px (first selected exposure per date)"
  value: "date 0: 0.23%; date 1: 0.13%"
  dim: "shifted (+50,+50 px) control: 0.094% and 0.002%"
- label: "Planted single-pixel recovery (pilot frame, excluded)"
  value: "sig 12: 9/40; sig 20: 37/40; sig 40: 39/40"
  dim: "equal-brightness pair and triple plantings: 0/40 at all sig (rejected by the sharpness cuts, see Limitations)"
---

# Cosmic-ray-like sharp-pixel rates in M13 (program 1055, F146 staring L2 data)

Measurement only. No sky source is claimed. This entry is the M13
(program 1055) companion to PR923 (`roman-commissioning-cosmic-ray-sharp-pixel-rate`,
programs 1049 and 1084, F158): the same frozen detector-pixel definition
applied to a third configuration — F146, 66.41 s staring exposures of the
dense M13 cluster field — with rates per date (two visits) and per
detector, and static-seed exclusion built from this program's rich
staring repeats. Program 1055 does not occur in PR923; no
detector-exposure here appears there.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1055 L2 pixel was
counted for this task (bundle). The detector is PR923's verbatim: in L2
SCI a local-maximum pixel at least 12 sigma above both its 8-neighbour
median and its 128-pixel block median, with neighbour-maximum ratio at
most 0.35, 3x3-sum ratio at most 1.90 and 5x5-sum ratio at most 2.40;
clusters are 8-connected kept pixels of size 1-6. DQ bits play no part in
selecting peaks; they are read afterwards for flag recovery. The inverted
(sign-flipped) control runs the identical mirrored cuts on the same
frames.

Static-seed exclusion is the adaptation this program affords: per
(date, detector), over 6 consecutive staring exposures, a pixel is
removed from searched area if it is HOT/WARM in the date union, carries
DO_NOT_USE in at least 3 of the 6 exposures, or is a significance seed
(local maximum, excN/ERR >= 10) in at least 3 of the 6 exposures. A
cluster is excluded if any of its pixels is so removed. Per-exposure
DO_NOT_USE without static repetition stays searchable (PR923 amendment
A1 rationale). Exposures were selected procedurally before counting:
sorted staring exposure ids (mosaic series excluded), indices 360-365 per
date — 6 consecutive exposures from visit 01 (2026-10-02) and 6 from
visit 02 (2026-11-04), all 18 detectors, 216 detector-exposures. A pilot
detector-exposure (date-0 index 0, wfi01) was used only for timing and as
the planted-test frame, and enters no rate. Rates are per 10^6
pixel-seconds (searched pixels x 66.41188 s); net rates subtract the
inverted counts with Poisson error sqrt(N_real + N_inv). Rates are quoted
per date, not pooled (PR923 precedent).

## Measured

- **Date 0 (2026-10-02; 108 detector-exposures):** 23900 real kept, 1830 inverted kept, net 22070; net rate 0.1863 +- 0.0014 per 10^6 pixel-s (raw 0.2017). JUMP_DET on 8.6% of real kept events (peak-pixel 8.6%), DO_NOT_USE on the peak pixel 0.0%.
- **Date 1 (2026-11-04; 108 detector-exposures):** 2385 real kept, 902 inverted kept, net 1483; net rate 0.0125 +- 0.0005 per 10^6 pixel-s (raw 0.0201). JUMP_DET on 45.8% of real kept events (peak-pixel 45.8%), DO_NOT_USE on the peak pixel 0.1%.
- **The date-0 pooled rate is one core detector.** Detector 2 on date 0 (the detector covering the cluster core in this visit) contributes 19774 of the 23900 real kept events and 19702 of the 22070 net, at 2.9940 +- 0.0214 per 10^6 pixel-s with only 0.5% JUMP-flagged. Excluding detector 2, date 0 is 4126 real, 1758 inverted, net 2368, rate 0.0212 +- 0.0007 per 10^6 pixel-s — the same order as date 1. The pooled date-0 number 0.1863 must not be quoted without this sentence: it is a crowded-core-detector population (faint star cores seeding in fewer than 3 of 6 exposures, or drifting between them), not a focal-plane cosmic-ray rate.
- **By significance (real minus inverted):** date 0 nets [7675, 8668, 5299, 428] in sig bins 12-20, 20-40, 40-100, >100; date 1 nets [1724, -176, -53, -12]. The date-0 high-significance bins are carried by the detector-2 core population above; date 1 nets are confined to the 12-20 bin.
- **Per detector:** net rates scatter beyond Poisson errors (figure and bundle). The largest net rate on date 0 is detector 02 (2.9940 +- 0.0214) and the smallest is detector 10 (-0.0059 +- 0.0042); on date 1 the largest is detector 01 (0.0286 +- 0.0026) and the smallest detector 10 (-0.0079 +- 0.0034). No detector-independent single number is claimed; the per-(date,detector) table is the primary product.
- **Catalogue-row test:** date 0: 692 of 305826 rows (0.23%) within 2 px, 1255 (0.41%) within 5 px; shifted (+50,+50 px) control 288 rows (0.094%) within 2 px; date 1: 319 of 254653 rows (0.13%) within 2 px, 341 (0.13%) within 5 px; shifted (+50,+50 px) control 4 rows (0.002%) within 2 px. Most kept events sit on or beside catalogue rows, as in PR923; in this crowded field that fraction also bounds how much of the kept population is associated with faint-star cores rather than isolated hits (see Limitations).
- **Planted recovery (pilot frame):** single-pixel 9/40 at sig 12, 37/40 at sig 20, 39/40 at sig 40; horizontal pairs and L triples 0/40 at every sig, rejected by the neighbour-maximum cut by construction. The headline rate is therefore the rate of single-pixel-dominated sharp events above sig 12, near-complete only above about sig 20, as in PR923.

## Inferred

At the PR923 frozen threshold, the F146 66.4 s staring configuration of
program 1055 carries a net sharp single-pixel residual rate of the order
quoted per date above (0.0212 +- 0.0007 per 10^6 pixel-s on
date 0 excluding the core detector 2, 0.0125 +- 0.0005
on date 1), with JUMP_DET flagging 45.8%
of kept events on date 1 (compare PR923: 70.9% in the 60 s 1049
configuration, 5.8% in the 294 s 1084 configuration). The date-0 detector-2
population is the crowded-field failure mode PR923 rejected in program 1018,
seen here confined to the one core detector; it is reported, not hidden in
the pooled date-0 mean. As in PR923 these are residual slope excesses
after ramp fitting in one exposure-time/read-pattern configuration, not
the incident cosmic-ray flux, and the two dates are quoted separately
rather than averaged into one M13 number.

## Confidence and limits

- **Crowded field (the main limit here).** M13 is a dense globular
  cluster; PR923 rejected the crowded 1018 pilot as a headline field
  because faint PSF-like sources dominated its candidate list. Here the
  static-seed exclusion over 6 consecutive staring exposures removes
  pixels that seed repeatedly (star cores and hot pixels at fixed
  detector coordinates within a visit), and the inverted control removes
  symmetric fluctuations, but faint cores that seed in fewer than 3 of 6
  exposures, or drift by a pixel between them, can still enter the kept
  sample. Per-detector rates — above all for the detectors covering the
  cluster core — must therefore be read as sharp-pixel rates in this
  field, with the catalogue-row fractions beside them, not as a clean
  incident cosmic-ray flux. No core/non-core split is claimed beyond the
  per-detector table.
- **Not the incident cosmic-ray rate.** The pipeline jump step removes
  most hit charge before L2 slope products exist (PR923 pilots carry
  10^5-class JUMP-flagged pixels per detector-exposure); this census
  counts sig>=12 sharp residuals only, in the searched configuration.
- **Morphology:** equal-brightness multi-pixel tracks recover 0/40 in
  plantings by construction; the rate is a lower bound for all
  cosmic-ray morphologies. No pair-window bound is measured per detector
  here (not done).
- **Per-detector heterogeneity** beyond Poisson errors is reported per
  detector, not smoothed. Static-union sizes per (date, detector) are in
  the bundle.
- Only 12 of the 1448 staring exposures were searched (6 consecutive per
  date, frozen mid-series); no full-release rate is claimed. Only F146
  at 66.41 s; no other filter, exposure time or resultant pattern.
- The latent-image (persistence) test for single-date sky sources does
  not apply: no sky source is claimed and static-seed exclusion was
  applied at detector-pixel level. Known-object and Skydex position
  checks are likewise not applicable to a detector census.
- Catalogue matching uses (x_psf, y_psf) only, Euclidean distance;
  aperture-footprint contamination beyond 5 px is not counted.

## Attachments

run_all.sh lists every step in order. detect_fast.py is PR923's frozen
detector with its inverted control. The census fetches each L2
detector-exposure by ASDF read (full-file fallback here, parsed and
deleted), gated per fetch on 1-min load, and saves per-detector-exposure
cluster/seed tables (rebuilt by run_all.sh, not attached). tables.txt
bundles the frozen rules, selected exposures, static-union sizes,
per-detector-exposure counts, per-(date,detector) rates, DQ recovery,
significance bins, planted results and the catalogue-row test.
