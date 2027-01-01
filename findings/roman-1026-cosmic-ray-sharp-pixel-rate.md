---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1026-cosmic-ray-sharp-pixel-rate
name: "Roman program 1026 L2: sharp single-pixel excess (cosmic-ray-like) rate in the single F146 exposure"
batch_count: 18
short_description: "Sharp single-pixel rate census in the single program 1026 F146 exposure, by detector"
claim: 'Sharp single-pixel excess census in the 18 Roman L2 detector-exposures of the single program 1026 exposure r0102601001001001001_0001 (2026-10-23, F146, 101.20 s, all 18 WFI detectors), using the frozen PR923 detector with a DQ-only searched-area exclusion (Tier A primary: HOT/WARM/DO_NOT_USE pixels in this one exposure excluded, because a single exposure allows no repeat-based empirical-static exclusion; Tier B HOT/WARM-only reported as an upper bound). Pooled Tier-A net (real minus inverted) rate 0.0237 +- 0.0013 kept events per 10^6 pixel-seconds (real 1110, inverted 397); per-detector Tier-A net rates range from 0.0048 (wfi14) to 0.0668. Planted single-pixel recovery is 13/40 at sig 12, 36/40 at sig 20 and 39/40 at sig 40; pairs, triples and Moffat PSF plantings recover 0/40 at sig 20 and 40 (PSF arm).'
claim_type: measurement
status: candidate
kind: cosmic-ray-sharp-pixel-rate-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-1026-cosmic-ray-sharp-pixel-rate/fig_perdetector.png
    label: "Tier-A net (real minus inverted) kept sharp single-pixel events per 10^6 pixel-seconds by WFI detector (all 18 detectors), program 1026 single F146 exposure. Errors are Poisson sqrt(N_real+N_inv). Dashed line is the pooled Tier-A reference average over the searched detectors."
  - src: findings/assets/roman-1026-cosmic-ray-sharp-pixel-rate/fig_sigbins.png
    label: "Kept clean clusters by peak significance bin, pooled over the 18 detectors: left Tier A (primary DQ-union exclusion), right Tier B (HOT/WARM only, labelled upper bound); real vs inverted control, log counts."
  - src: findings/assets/roman-1026-cosmic-ray-sharp-pixel-rate/fig_counts.png
    label: "Tier-A kept real vs inverted clusters per detector, program 1026 single exposure (18 detector-exposures)."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1026-cosmic-ray-sharp-pixel-rate/fig_perdetector.png
  figure_caption: "Per-detector Tier-A net sharp-event rates for the single program 1026 F146 exposure (all 18 detectors). The pooled Tier-A number is a reference average over the searched detectors only; per-detector scatter is reported, not smoothed."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1026, single exposure r0102601001001001001_0001 on 2026-10-23 (F146, 101.19905 s effective exposure time in L2 meta, visit centre RA 282.325 Dec +38.284); the program has exactly one exposure, audited in the bundle before counting
- Companion to roman-commissioning-cosmic-ray-sharp-pixel-rate (PR923; programs 1049 and 1084 only, F158 60 s and 294 s; program 1026 does not occur there) and to the sibling 1087, 1007, 1055 and 1043 companion censuses (none is program 1026)
- Same frozen detector-pixel definition as PR923 (sig>=12 sharp single-pixel cuts, inverted control, DQ read afterwards); static exclusion is DQ-only because a single exposure allows no seed-repeat statistic, frozen in the attached rules before counting
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1026, public products via STScI MAST; L2 calibrated detector images fetched by this pipeline from the public bucket (ASDF reads with full-file fallback, parsed and deleted; no calibrated file retained)"
reproduce:
  command: "sh findings/code/roman-1026-cosmic-ray-sharp-pixel-rate/run_all.sh"
  files:
  - path: findings/code/roman-1026-cosmic-ray-sharp-pixel-rate/run_all.sh
    label: "Gated pipeline in order (load gate, inventory audit, pilot/planted, census, analysis, catalogue-row test, figures, entry build)"
  - path: findings/code/roman-1026-cosmic-ray-sharp-pixel-rate/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/roman-1026-cosmic-ray-sharp-pixel-rate/fetchlib.py
    label: "Per-detector-exposure load gate and L2 fetch for program 1026 (ASDF read with full-file fallback, deleted after parse)"
  - path: findings/code/roman-1026-cosmic-ray-sharp-pixel-rate/detect_fast.py
    label: "Frozen PR923 sharp-pixel detector (sig>=12 cuts, inverted control, seed pixels), mirrored verbatim"
  - path: findings/code/roman-1026-cosmic-ray-sharp-pixel-rate/01_inventory.py
    label: "Single-exposure audit against the public key index and visit index (no pixel read)"
  - path: findings/code/roman-1026-cosmic-ray-sharp-pixel-rate/02_pilot_planted.py
    label: "Pilot timing and planted single/pair/triple plus Moffat PSF recovery on the pilot frame at sig 12/20/40"
  - path: findings/code/roman-1026-cosmic-ray-sharp-pixel-rate/03_census.py
    label: "Census over the single frozen exposure x 18 detectors: per-detector-exposure cluster/HOT-WARM/DNU tables (resumable, gated per fetch)"
  - path: findings/code/roman-1026-cosmic-ray-sharp-pixel-rate/04_analyze.py
    label: "DQ-only exclusions (Tier A primary HOT/WARM/DO_NOT_USE union; Tier B HOT/WARM sensitivity), clean counts, net rates, DQ recovery"
  - path: findings/code/roman-1026-cosmic-ray-sharp-pixel-rate/05_catrows.py
    label: "Catalogue-row test on the single exposure (all 18 detectors; rows within 2/5 px of a Tier-A kept event, shifted control)"
  - path: findings/code/roman-1026-cosmic-ray-sharp-pixel-rate/06_figures.py
    label: "Per-detector, significance-bin and count figures"
  - path: findings/code/roman-1026-cosmic-ray-sharp-pixel-rate/07_make_entry.py
    label: "This entry and the tables bundle, numbers read from the measured tables"
  - path: findings/assets/roman-1026-cosmic-ray-sharp-pixel-rate/fig_perdetector.png
    label: "Tier-A net sharp-event rates per detector (all 18 detectors)"
  - path: findings/assets/roman-1026-cosmic-ray-sharp-pixel-rate/fig_sigbins.png
    label: "Kept clusters by peak significance, real vs inverted: Tier A primary and Tier B sensitivity"
  - path: findings/assets/roman-1026-cosmic-ray-sharp-pixel-rate/fig_counts.png
    label: "Tier-A kept real vs inverted counts per detector"
  - path: findings/assets/roman-1026-cosmic-ray-sharp-pixel-rate/tables_bundle.txt
    label: "Frozen rules, inventory audit, pilot timing, DQ union sizes, summary numbers, per-detector-exposure counts, rates, planted and catalogue-row tables"
  data_inputs: "Public Level-2 calibrated detector images of Roman program 1026 (the single exposure r0102601001001001001_0001, F146, effective exposure time from L2 meta) and Level-4 catalogues (x_psf/y_psf columns only, all 18 detectors) via the anonymous public bucket. Frozen rules dated 2026-12-14 in the bundle; detector definition mirrored from PR923."
summary_rows:
- label: "Pooled kept sharp events (18 detector-exposures, single exposure)"
  value: "pooled Tier A 1110/397 real/inverted; Tier B 1597/132327"
  dim: "Tier A primary (DQ-union); Tier B HOT/WARM-only is an upper bound; per-detector rates in the claim and bundle tables"
- label: "Catalogue rows with a Tier-A kept event within 2 px (all 18 detectors)"
  value: "0.52%"
  dim: "shifted (+50,+50 px) control: 0.0025%"
- label: "Planted single-pixel recovery (pilot frame wfi01)"
  value: "sig 12: 13/40; sig 20: 36/40; sig 40: 39/40"
  dim: "pairs, triples and Moffat PSF (FWHM 1.7 px) plantings rejected as sharp (see Limitations)"
---

# Cosmic-ray-like sharp-pixel rates in program 1026 (single F146 exposure)

Measurement only. No sky source is claimed. This entry is the program
1026 companion to PR923 (`roman-commissioning-cosmic-ray-sharp-pixel-rate`,
programs 1049 and 1084, F158): the same frozen detector-pixel definition
applied to program 1026 only. Program 1026 has exactly one exposure in
the public release (audited from the key index and visit index before
counting, bundle inventory), so the census covers that whole exposure:
r0102601001001001001_0001, F146, 2026-10-23, all 18 detectors. No
detector-exposure here appears in PR923 or in the sibling
1087/1007/1055/1043 companion censuses.

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any 1026 L2 pixel was
counted for this task (bundle). The detector is PR923 verbatim: in L2 SCI
a local-maximum pixel at least 12 sigma above both its 8-neighbour median
and its 128-pixel block median, with neighbour-maximum ratio at most
0.35, 3x3-sum ratio at most 1.90 and 5x5-sum ratio at most 2.40; clusters
are 8-connected kept pixels of size 1-6. DQ bits play no part in selecting
peaks; they are read afterwards. The inverted control runs the identical
mirrored cuts on the same frames.

Because there is only one exposure, no repeat-based empirical-static
exclusion (seed in at least 3 of 4 repeats, as in PR923 and the sibling
censuses) exists. The searched-area exclusion is therefore DQ-only,
frozen before counting in two tiers reported together. Tier A
(primary): a cluster is excluded if any pixel carries DQ
HOT|WARM|DO_NOT_USE in this exposure. Tier B (sensitivity): exclude
HOT|WARM only; Tier-B nets are labelled upper bounds because PR923
amendment A1 showed static DO_NOT_USE bad pixels otherwise swamp the
inverted control. Tier A carries the opposite stated bias: genuine
jump pixels that acquired per-exposure DO_NOT_USE are also excluded, so
Tier-A rates are biased low, and Tier-A peak-DNU fractions are 0 by
construction. A pilot detector-exposure (wfi01) was the planted-test
frame; its unplanted census count enters the census once and its
planted counts enter no rate. Rates are per 10^6 pixel-seconds using
the effective exposure time from L2 meta; net rates subtract inverted
counts with Poisson error sqrt(N_real + N_inv).

## Measured

- **Tier A primary (DQ-union):** pooled real 1110, inverted 397, net 713, net rate 0.0237 +- 0.0013 per 10^6 pixel-s (raw 0.0369); JUMP_DET on any pixel of 79.5% of Tier-A real kept clusters (conditional on non-DNU pixels, see Limits), peak JUMP 883, peak DO_NOT_USE 0 (0 by construction), OUTLIER peak 0, PERSISTENCE peak 0.
- **Tier B sensitivity (HOT|WARM only, upper bound):** pooled real 1597, inverted 132327, net -130730, net rate -4.3167 +- 0.0121 per 10^6 pixel-s (raw 0.0527); JUMP_DET any-pixel 78.5% of Tier-B real kept.
- **Contamination check:** No detector has Tier-A net <= 0.
- **Per detector (Tier-A net; Tier-B net in the bundle tables):** range wfi14 0.0048 +- 0.0042 to wfi01 0.0668 +- 0.0074 per 10^6 pixel-s (figure 1). No detector-independent single number is claimed beyond the labelled pooled reference average.
- **wfi01: Tier-A net 111 (0.0668 +- 0.0074), Tier-B net -121 (upper bound)**
- **wfi02: Tier-A net 35 (0.0209 +- 0.0047), Tier-B net -7127 (upper bound)**
- **wfi03: Tier-A net 23 (0.0137 +- 0.0056), Tier-B net -5110 (upper bound)**
- **wfi04: Tier-A net 37 (0.0221 +- 0.0059), Tier-B net -449 (upper bound)**
- **wfi05: Tier-A net 23 (0.0137 +- 0.0044), Tier-B net -2274 (upper bound)**
- **wfi06: Tier-A net 29 (0.0173 +- 0.0052), Tier-B net -6181 (upper bound)**
- **wfi07: Tier-A net 32 (0.0195 +- 0.0046), Tier-B net -42573 (upper bound)**
- **wfi08: Tier-A net 21 (0.0125 +- 0.0041), Tier-B net -747 (upper bound)**
- **wfi09: Tier-A net 26 (0.0155 +- 0.0042), Tier-B net -10872 (upper bound)**
- **wfi10: Tier-A net 40 (0.0240 +- 0.0083), Tier-B net -221 (upper bound)**
- **wfi11: Tier-A net 35 (0.0209 +- 0.0049), Tier-B net -4576 (upper bound)**
- **wfi12: Tier-A net 72 (0.0428 +- 0.0058), Tier-B net -1322 (upper bound)**
- **wfi13: Tier-A net 46 (0.0275 +- 0.0060), Tier-B net -6156 (upper bound)**
- **wfi14: Tier-A net 8 (0.0048 +- 0.0042), Tier-B net -14264 (upper bound)**
- **wfi15: Tier-A net 25 (0.0149 +- 0.0046), Tier-B net -3084 (upper bound)**
- **wfi16: Tier-A net 35 (0.0208 +- 0.0048), Tier-B net -707 (upper bound)**
- **wfi17: Tier-A net 37 (0.0220 +- 0.0052), Tier-B net -3745 (upper bound)**
- **wfi18: Tier-A net 78 (0.0469 +- 0.0064), Tier-B net -21201 (upper bound)**
- **By significance (real minus inverted, pooled):** Tier A [760, -46, -5, 4] and Tier B [-64999, -62678, -3014, -39] in sig bins 12-20, 20-40, 40-100, >100 (figure 2; bundle tables).
- **Catalogue-row test (single exposure, all 18 detectors):** 830 of 160688 rows (0.52%) within 2 px, 897 (0.56%) within 5 px; shifted (+50,+50 px) control 4 rows (0.0025%) within 2 px and 43 (0.0268%) within 5 px. Kept events on or beside catalogue rows bound how much of the kept population is associated with faint-star cores rather than isolated hits (see Limitations).
- **Planted recovery (pilot frame wfi01):** single-pixel 13/40 at sig 12, 36/40 at sig 20, 39/40 at sig 40; horizontal pairs and L triples 0/40 at every sig; Moffat PSF-like plantings (FWHM 1.7 px) recovered as sharp 0/40 at sig 20 and 0/40 at sig 40. The headline rate is therefore the rate of single-pixel-dominated sharp events above sig 12, near-complete only above about sig 20, as in PR923.

Summary numbers file (bundle): Tier A (PRIMARY, DQ HOT|WARM|DO_NOT_USE single-exposure union): pooled detexp=18 N=1110 I=397 net=713 net_rate=0.0237 +- 0.0013 raw=0.0369 per 1e6 pix-s; jump_any=883/1110 jump_peak=883 dnu_peak=0 (0 by construction) outlier=0 persistence=0 inv_jump_any=321
Tier B (SENSITIVITY, HOT|WARM only, upper bound): pooled N=1597 I=132327 net=-130730 net_rate=-4.3167 +- 0.0121 raw=0.0527 per 1e6 pix-s; jump_any=1253 jump_peak=1253 dnu_peak=487 outlier=0 persistence=0 inv_jump_any=1454
pooled Tier-A net > 0; no detector has Tier-A net<=0
heterogeneity diagnostic: chi2(pooled Tier-A rate vs per-detector, 17 dof) = 104.5 p=1.31e-14 (descriptive only; no constancy claim possible with one exposure)
detector wfi01 TierA: N=132 I=21 net=111 net_rate=0.0668 +- 0.0074 raw=0.0795 jump_any=81/132 sig_real=[126;5;1;0] sig_inv=[18;2;1;0] exptime=101.19905
detector wfi02 TierA: N=49 I=14 net=35 net_rate=0.0209 +- 0.0047 raw=0.0292 jump_any=48/49 sig_real=[47;1;1;0] sig_inv=[9;5;0;0] exptime=101.19905
detector wfi03 TierA: N=56 I=33 net=23 net_rate=0.0137 +- 0.0056 raw=0.0334 jump_any=48/56 sig_real=[51;5;0;0] sig_inv=[24;9;0;0] exptime=101.19905
detector wfi04 TierA: N=68 I=31 net=37 net_rate=0.0221 +- 0.0059 raw=0.0406 jump_any=64/68 sig_real=[64;4;0;0] sig_inv=[21;8;2;0] exptime=101.19905
detector wfi05 TierA: N=39 I=16 net=23 net_rate=0.0137 +- 0.0044 raw=0.0233 jump_any=36/39 sig_real=[39;0;0;0] sig_inv=[12;2;2;0] exptime=101.19905
detector wfi06 TierA: N=53 I=24 net=29 net_rate=0.0173 +- 0.0052 raw=0.0317 jump_any=40/53 sig_real=[46;7;0;0] sig_inv=[14;9;1;0] exptime=101.19905
detector wfi07 TierA: N=44 I=12 net=32 net_rate=0.0195 +- 0.0046 raw=0.0269 jump_any=38/44 sig_real=[41;3;0;0] sig_inv=[8;4;0;0] exptime=101.19905
detector wfi08 TierA: N=34 I=13 net=21 net_rate=0.0125 +- 0.0041 raw=0.0202 jump_any=31/34 sig_real=[32;0;1;1] sig_inv=[9;4;0;0] exptime=101.19905
detector wfi09 TierA: N=38 I=12 net=26 net_rate=0.0155 +- 0.0042 raw=0.0227 jump_any=34/38 sig_real=[37;1;0;0] sig_inv=[9;2;1;0] exptime=101.19905
detector wfi10 TierA: N=116 I=76 net=40 net_rate=0.0240 +- 0.0083 raw=0.0696 jump_any=72/116 sig_real=[103;11;1;1] sig_inv=[53;21;2;0] exptime=101.19905
detector wfi11 TierA: N=51 I=16 net=35 net_rate=0.0209 +- 0.0049 raw=0.0304 jump_any=47/51 sig_real=[48;1;2;0] sig_inv=[14;2;0;0] exptime=101.19905
detector wfi12 TierA: N=83 I=11 net=72 net_rate=0.0428 +- 0.0058 raw=0.0493 jump_any=69/83 sig_real=[77;3;2;1] sig_inv=[9;2;0;0] exptime=101.19905
detector wfi13 TierA: N=73 I=27 net=46 net_rate=0.0275 +- 0.0060 raw=0.0437 jump_any=55/73 sig_real=[68;5;0;0] sig_inv=[20;7;0;0] exptime=101.19905
detector wfi14 TierA: N=29 I=21 net=8 net_rate=0.0048 +- 0.0042 raw=0.0173 jump_any=28/29 sig_real=[27;1;0;1] sig_inv=[15;5;1;0] exptime=101.19905
detector wfi15 TierA: N=43 I=18 net=25 net_rate=0.0149 +- 0.0046 raw=0.0256 jump_any=40/43 sig_real=[41;1;1;0] sig_inv=[10;7;1;0] exptime=101.19905
detector wfi16 TierA: N=50 I=15 net=35 net_rate=0.0208 +- 0.0048 raw=0.0297 jump_any=43/50 sig_real=[47;3;0;0] sig_inv=[12;2;1;0] exptime=101.19905
detector wfi17 TierA: N=56 I=19 net=37 net_rate=0.0220 +- 0.0052 raw=0.0333 jump_any=47/56 sig_real=[54;2;0;0] sig_inv=[15;4;0;0] exptime=101.19905
detector wfi18 TierA: N=96 I=18 net=78 net_rate=0.0469 +- 0.0064 raw=0.0577 jump_any=62/96 sig_real=[95;1;0;0] sig_inv=[11;5;2;0] exptime=101.19905

## Inferred

At the PR923 frozen threshold the single searched 1026 configuration
(F146, 101.20 s, one date, 18 detectors) carries a Tier-A net
sharp single-pixel residual rate of the order quoted above, subject to
the DQ-only limits below. Compare PR923 measured elsewhere (1049 F158
60 s net 0.0357, 1084 F158 294 s net 0.0056 per 10^6 pixel-s; quoted for
scale only, not pooled). As in PR923 these are residual slope excesses
after ramp fitting in the searched configuration, not the incident
cosmic-ray flux. No exposure-time scaling is claimed from one exposure.

## Confidence and limits

- **Not the incident cosmic-ray rate.** The pipeline jump step removes
  most hit charge before L2 slope products exist; this census counts
  sig>=12 sharp residuals only.
- **Single exposure, DQ-only static exclusion (the main limit).**
  With one exposure there is no detector-coordinate repeat statistic,
  so sky-fixed faint star cores cannot be removed by repetition and
  the inverted control does not bound real-only star-core
  contamination. Tier A substitutes the single-exposure
  HOT|WARM|DO_NOT_USE union for the PR923 static-DNU set: it biases
  rates low (genuine DO_NOT_USE-accompanied jump pixels are excluded;
  Tier-A jump fractions are conditional on non-DNU pixels) while Tier B
  shows the contamination-dominated opposite bound. Read every rate
  with its catalogue-row fraction beside it. PR923 rejected the crowded
  1018 pilot as a headline field for the same star-core reason; here
  the catalogue-row test is the available bound, not a removal.
- **Morphology:** equal-brightness multi-pixel tracks and PSF-like
  sources recover ~0 in plantings by construction; the rate is a lower
  bound for all cosmic-ray morphologies.
- **Scope.** One exposure, one filter (F146), one date, all 18
  detectors. No cross-filter, exposure-time or full-release rate is
  claimed, and no time-variability or constancy test is possible.
- **Per-detector heterogeneity** beyond Poisson errors is reported per
  detector, not smoothed (chi2 diagnostic in the bundle).
- The latent-image (persistence) test for single-date sky sources does
  not apply: no sky source is claimed. Known-object and Skydex position
  checks are likewise not applicable to a detector census.

## Attachments

run_all.sh lists every step in order. detect_fast.py is the PR923 frozen
detector with its inverted control. The census fetches each L2
detector-exposure by ASDF read (full-file fallback where needed, parsed
and deleted), gated per fetch on 1-min load, and saves
per-detector-exposure cluster/DQ tables (rebuilt by run_all.sh, not
attached). tables_bundle.txt bundles the frozen rules, inventory audit,
selected exposure, pilot timing, DQ union sizes, summary numbers,
per-detector-exposure counts, rates, DQ recovery, significance bins,
planted results and the catalogue-row test.
