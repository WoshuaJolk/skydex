---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-commissioning-bulge-1054-static-defect-census
name: "Static-defect census in Roman bulge program 1054 (F146): empirical-static pixels vs DQ flags"
batch_count: 108
short_description: "Static-defect census for Roman bulge program 1054 F146: empirical-static pixels vs DQ flags"
claim: "Measurement, not a candidate list. Static-defect census in Roman bulge program 1054 (F146, 66.41188 s) only: pixels that are sharp-seeds (local maximum, excN/ERR and excB/ERR >=10, neighbour-max ratio <=0.35, sum3 ratio <=1.90, sum5 ratio <=2.40 at the peak) in at least 3 of 6 primary exposures of the same detector, counted across six different subfield pointings (one F146 _0002 exposure per subfield, 2026-09-29; 108 detector-exposures, all 18 detectors). Headline empirical-static count is 13071 pixels pooled over 18 detectors (43.45 per 10^6 pixels per detector); 0.974 of them carry a pipeline DQ HOT/WARM flag in at least one of the 6 exposures, and 0.009 of the 1472700 HOT/WARM-any-union pixels are empirical static. Per-detector and per-subfield counts, DQ recovery both ways, inverted and detector-shifted coincidence controls, a Level-4 catalogue-star control, and planted static/single/PSF injections are reported. In this crowded bulge field the sharp-seed plus cross-pointing repeat criteria are mandatory: same-pointing repeats would recount stars. This is the bulge-1054 counterpart of the hotpix census (PR1055 in the brief); no other program is pooled and no source is claimed."
claim_type: measurement
status: candidate
kind: static-defect-census-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-commissioning-bulge-1054-static-defect-census/fig_perdetector.png
    label: "Per-detector empirical-static pixel counts (sharp-seed in >=3 of 6 cross-subfield exposures) beside the DQ HOT/WARM-any union, the classic-seed static count without sharp cuts, and the detector-shifted coincidence control. All 18 detectors, F146 bulge program 1054 only."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-commissioning-bulge-1054-static-defect-census/fig_persubfield.png
  figure_caption: "Sharp clusters per subfield (one primary F146 exposure per subfield, 18 detectors pooled), split into clean clusters, clusters at an empirical-static peak pixel, and clusters excluded only by the DQ HOT/WARM union. Black ticks are the inverted-image clean counts."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1054 (bulge), F146 66.41188 s, subfields 0-5, 2026-09-29 exposures _0002
- Bulge-1054 counterpart of the hotpix static census (PR1055 in the task brief): this entry measures program 1054 only and pools no number with it
- Distinct from PR923 cosmic-ray sharp-pixel rate (1049/1084; rate headline there, static exclusion as a veto there), PR920 persistence (1084/1049 latents), and muse_bulgepersistence (1054 latent fluxes)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1054 (bulge survey), public products via the STScI public bucket; Level-2 calibrated images read by HTTP range requests, nothing retained"
reproduce:
  command: "sh findings/code/roman-commissioning-bulge-1054-static-defect-census/run_all.sh"
  files:
  - path: findings/code/roman-commissioning-bulge-1054-static-defect-census/run_all.sh
    label: "Gated pipeline in order (inventory, census, planted test, analysis, catalogue control, figures, entry build)"
  - path: findings/code/roman-commissioning-bulge-1054-static-defect-census/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker, nice -n 19, single-threaded env)"
  - path: findings/code/roman-commissioning-bulge-1054-static-defect-census/00_inventory.py
    label: "Bucket listing counts and wfi01 wcs verification of the frozen 6-exposure primary sample"
  - path: findings/code/roman-commissioning-bulge-1054-static-defect-census/01_census.py
    label: "Per-detector-exposure sharp clusters, sharp-seeds, classic seeds, inverted arm and DQ bit positions by range reads"
  - path: findings/code/roman-commissioning-bulge-1054-static-defect-census/02_planted.py
    label: "Planted static, single-exposure, PSF-static and pair injections on wfi01, recovered with the same detector"
  - path: findings/code/roman-commissioning-bulge-1054-static-defect-census/03_analyze.py
    label: "Empirical-static (>=3/6 sharp-seed) counts per detector/subfield, DQ recovery both ways, shifted and inverted controls, clean rates"
  - path: findings/code/roman-commissioning-bulge-1054-static-defect-census/04_catalogue.py
    label: "Level-4 catalogue-star control: bright isolated rows near sharp-seeds and near empirical-static pixels"
  - path: findings/code/roman-commissioning-bulge-1054-static-defect-census/05_figures.py
    label: "Per-detector and per-subfield figures"
  - path: findings/code/roman-commissioning-bulge-1054-static-defect-census/06_entry.py
    label: "This entry and the tables bundle, numbers read from the measured tables"
  - path: findings/code/roman-commissioning-bulge-1054-static-defect-census/detect_fast.py
    label: "Sharp-cluster / sharp-seed detector (PR923-mirror definitions, frozen in the rules)"
  - path: findings/code/roman-commissioning-bulge-1054-static-defect-census/calio.py
    label: "HTTP range reader for Level-2 _cal.asdf data/err/dq arrays"
  - path: findings/assets/roman-commissioning-bulge-1054-static-defect-census/fig_perdetector.png
    label: "Per-detector empirical-static counts vs DQ union, classic-seed static and shifted control"
  - path: findings/assets/roman-commissioning-bulge-1054-static-defect-census/fig_persubfield.png
    label: "Per-subfield sharp-cluster breakdown with inverted clean ticks"
  - path: findings/assets/roman-commissioning-bulge-1054-static-defect-census/tables_bundle.txt
    label: "Frozen rules, inventory, summary numbers, per-detector/subfield/detector-exposure tables, planted results, catalogue control, census log tail"
  data_inputs: "Public bucket roman/public/1054: L2 *_wcs.asdf headers for the 6 frozen primary exposures (verification only) and L2 *_cal.asdf data/err/dq by HTTP range reads (108 detector-exposures, no image retained); L4 *_cat.parquet for the same 6 exposures for the catalogue-star control only (downloaded, slimmed in memory, deleted). Frozen rules dated 2026-12-13 in the bundle; progress-muse.md and PLAN_BACKGROUND.md do not exist on this host (checked 2026-12-13), so dedup is by program/observable plus the Skydex program check in the bundle rules."
summary_rows:
- label: "Sample"
  value: "6 F146 exposures (one per subfield, _0002, 2026-09-29) x 18 detectors = 108 detector-exposures; empirical static 13071 pixels pooled"
  dim: "Sharp-seed in >=3 of 6 cross-subfield exposures per detector (headline); sensitivities >=2/>=4/6 of 6 in the bundle"
- label: "DQ recovery"
  value: "HOT/WARM any-of-6 given empirical static 0.974; empirical static given HOT/WARM-any 0.009 of 1472700 union pixels; HOT/WARM >=3/6 given static 0.974; static DO_NOT_USE given static 0.984"
  dim: "Per-detector fractions in the bundle per_detector table"
- label: "Per detector"
  value: "wfi01 1478; wfi02 380; wfi03 527; wfi04 2590; wfi05 713; wfi06 546; wfi07 1793; wfi08 502; wfi09 386; wfi10 875; wfi11 481; wfi12 118; wfi13 656; wfi14 566; wfi15 378; wfi16 460; wfi17 195; wfi18 427"
  dim: "Empirical-static pixels per detector (headline >=3/6)"
- label: "Controls"
  value: "classic-seed static >=3/6 pooled 282178; inverted empirical static 64657; detector-shifted coincidence 6; clean sharp clusters real 1857054 vs inverted 6238"
  dim: "Catalogue-star control: CATALOGUE CONTROL pooled: rows_cat=3020994 near_sharpseed=76 (0.0000) near_static=83 (0.00003)"
- label: "Planted"
  value: "A_static_sig12: sharp-seed hits per exposure [1;1;0;1;0;0], >=3/6 1/20; A_static_sig20: sharp-seed hits per exposure [3;1;4;3;1;3], >=3/6 3/20; A_static_sig40: sharp-seed hits per exposure [7;3;5;2;5;2], >=3/6 3/20; B_single_sig20: sharp-seed hits per exposure [3;0;4;1;1;3], >=3/6 2/20; C_psf_static_sig20: sharp-seed hits per exposure [8;1;1;5;4;2], >=3/6 3/20; E_static_sig100: sharp-seed hits per exposure [15;5;11;8;3;7], >=3/6 8/20; F_static_sig300: sharp-seed hits per exposure [18;14;17;14;13;13], >=3/6 19/20; D_pair_h_static_sig20: sharp-seed hits per exposure [1;1;4;3;1;3], >=3/6 3/20"
  dim: "wfi01 substrate, 20 positions per cell; recovery reported separately, not folded into headline counts"
---

# Static-defect census in Roman bulge program 1054 (F146)

Measurement only. No candidate is claimed. This entry counts detector
pixels that behave as static defects in the bulge field under a frozen
empirical definition, and measures how completely the pipeline DQ flags
recover them. It is the bulge-1054 counterpart of the hotpix census
(PR1055 in the task brief): the same sharp-seed plus repeat-static
wording, applied to program 1054 only, with no pooled number.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any primary-sample pixel
statistic was computed (bundle). Inputs are public Level-2 F146
calibrated images (data/err/dq read by HTTP range requests; no image
retained) for six exposures on 2026-09-29: one _0002 exposure per bulge
subfield (sf0 r0105402002001002006_0002, sf1 ...2005_0002, sf2 ...2004_0002,
sf3 ...2003_0002, sf4 ...2002_0002, sf5 ...2001_0002; F146, 66.41188 s),
all 18 detectors, 108 detector-exposures. The _0001 sequences and the
2026-09-15/16 dates are excluded by rule (trailed first exposures).

Crowding is the central complication, stated plainly. Within a subfield
the bulge F146 exposures are same-pointing staring repeats, so a star
falls on the same detector pixel in every same-subfield exposure and
within-subfield repetition cannot separate a defect from a star. The
headline definition therefore requires BOTH (1) a sharp-seed in each
counted exposure — a 3x3 local maximum with excN/ERR and excB/ERR at
least 10, neighbour-max ratio at most 0.35, sum3 ratio at most 1.90 and
sum5 ratio at most 2.40, the PR923 sharp morphology at seed significance
— and (2) repetition at the same detector pixel in at least 3 of the 6
exposures, which are six different subfield pointings separated by
about 0.8-1.0 degrees. A classic-seed count without the sharp cuts, an
inverted-image arm, a detector-shifted coincidence control, and a
Level-4 catalogue-star control are reported beside the headline so the
stellar contribution is bounded, not assumed away.

## Measured

- **Headline empirical-static pixels.** Pooled over 18 detectors:
  13071 pixels are sharp-seeds in >=3 of 6 cross-subfield
  exposures (43.45 per 10^6 pixels per
  detector). Sensitivities: >=2/6 27496 pooled,
  >=4/6 6173, 6/6 602. Per detector:
  wfi01: static 1478 (88.44 per 10^6 px), classic 21074, shifted 0, inv-static 2223, DQ hot/warm-any 210554, overlap 1437; wfi02: static 380 (22.74 per 10^6 px), classic 14424, shifted 0, inv-static 2625, DQ hot/warm-any 41677, overlap 371; wfi03: static 527 (31.53 per 10^6 px), classic 13627, shifted 1, inv-static 2359, DQ hot/warm-any 54718, overlap 521; wfi04: static 2590 (154.98 per 10^6 px), classic 20585, shifted 0, inv-static 508, DQ hot/warm-any 124326, overlap 2502; wfi05: static 713 (42.66 per 10^6 px), classic 14923, shifted 1, inv-static 875, DQ hot/warm-any 107148, overlap 693; wfi06: static 546 (32.67 per 10^6 px), classic 13604, shifted 0, inv-static 2767, DQ hot/warm-any 116315, overlap 521; wfi07: static 1793 (107.29 per 10^6 px), classic 19981, shifted 0, inv-static 18772, DQ hot/warm-any 147342, overlap 1777; wfi08: static 502 (30.04 per 10^6 px), classic 14111, shifted 0, inv-static 333, DQ hot/warm-any 44771, overlap 486; wfi09: static 386 (23.10 per 10^6 px), classic 13101, shifted 0, inv-static 3562, DQ hot/warm-any 25574, overlap 378; wfi10: static 875 (52.36 per 10^6 px), classic 17503, shifted 2, inv-static 269, DQ hot/warm-any 165575, overlap 870; wfi11: static 481 (28.78 per 10^6 px), classic 14844, shifted 0, inv-static 2007, DQ hot/warm-any 79302, overlap 462; wfi12: static 118 (7.06 per 10^6 px), classic 13126, shifted 0, inv-static 846, DQ hot/warm-any 34631, overlap 114; wfi13: static 656 (39.25 per 10^6 px), classic 18441, shifted 0, inv-static 4431, DQ hot/warm-any 94817, overlap 643; wfi14: static 566 (33.87 per 10^6 px), classic 16738, shifted 1, inv-static 6700, DQ hot/warm-any 46986, overlap 547; wfi15: static 378 (22.62 per 10^6 px), classic 14668, shifted 1, inv-static 1443, DQ hot/warm-any 35070, overlap 370; wfi16: static 460 (27.53 per 10^6 px), classic 16317, shifted 0, inv-static 399, DQ hot/warm-any 42236, overlap 452; wfi17: static 195 (11.67 per 10^6 px), classic 12900, shifted 0, inv-static 2164, DQ hot/warm-any 35347, overlap 182; wfi18: static 427 (25.55 per 10^6 px), classic 12211, shifted 0, inv-static 12374, DQ hot/warm-any 66311, overlap 411.
- **DQ recovery, both ways.** Of the empirical-static pixels,
  0.974 carry DQ HOT(2048) or WARM(4096) in
  at least one of the 6 exposures and the same fraction in at least 3 of
  6 (the flags are persistent: the HOT/WARM-any union has 1472700 pixels and
  the >=3/6 set 1471888); 0.984
  are static DO_NOT_USE (DQ&1 in >=3/6). Conversely, only
  0.009 of the HOT/WARM-any union pixels,
  and 0.006 of the static-DO_NOT_USE
  pixels, are empirical static. DQ flags are therefore highly complete
  for the empirical sharp-static population, but the flagged union is
  about two orders of magnitude larger: most flagged pixels do not pass
  the sharp-seed >=3/6 criteria (low-amplitude warm pixels, or pixels
  whose neighbours in crowded bulge images break the sharp morphology).
  Per-detector fractions are in the bundle.
- **Per subfield.** sf0 (r0105402002001002006_0002): raw sharp 150042, at empirical-static peak 10527, at DQ hot/warm-union peak 21026, jump-any 16276, clean 127531, inverted clean 160, sharp-seeds 178109, classic seeds 6993575; sf1 (r0105402002001002005_0002): raw sharp 347973, at empirical-static peak 7612, at DQ hot/warm-union peak 12230, jump-any 9632, clean 333173, inverted clean 964, sharp-seeds 365265, classic seeds 11191873; sf2 (r0105402002001002004_0002): raw sharp 368424, at empirical-static peak 7028, at DQ hot/warm-union peak 11137, jump-any 10046, clean 354532, inverted clean 1335, sharp-seeds 384527, classic seeds 11481601; sf3 (r0105402002001002003_0002): raw sharp 359308, at empirical-static peak 7120, at DQ hot/warm-union peak 11243, jump-any 9667, clean 345327, inverted clean 1232, sharp-seeds 375580, classic seeds 11312016; sf4 (r0105402002001002002_0002): raw sharp 368844, at empirical-static peak 6766, at DQ hot/warm-union peak 10634, jump-any 8583, clean 355527, inverted clean 1434, sharp-seeds 384436, classic seeds 11400202; sf5 (r0105402002001002001_0002): raw sharp 354697, at empirical-static peak 6986, at DQ hot/warm-union peak 11106, jump-any 9476, clean 340964, inverted clean 1113, sharp-seeds 370849, classic seeds 11134290. Pooled raw sharp clusters
  1949288, of which 46039 peak at an
  empirical-static pixel and 63680 carry a JUMP_DET
  flag on some cluster pixel in their own exposure. After excluding
  clusters touching empirical-static pixels, the HOT/WARM-any union, or
  static DO_NOT_USE, 1857054 clean sharp clusters remain
  against 6238 inverted; the clean net rate is
  15.713 +- 0.012 per
  10^6 pixel-seconds (labelled by the stated area definition). This clean
  count is NOT interpreted as a cosmic-ray rate: in this crowded field
  most clean sharp clusters are expected to be faint uncatalogued
  sources and sharp peaks of faint stars (classic-seed counts reach
  63513557 over the 108 detector-exposures), and the
  catalogue control bounds only the bright isolated-star contribution.
- **Controls.** Classic-seed static (>=3/6, no sharp cuts) pooled
  282178 pixels — the population the sharp cuts remove
  as repeat-PSF/star contamination in this crowded field (the
  catalogue-star control below shows bright stars are essentially never
  at sharp-seeds, so most classic-static pixels are repeat faint-source
  peaks, not detector defects). Inverted empirical static
  64657 pixels: negative sharp-static pixels
  (cold/low detector pixels repeating across pointings) are MORE
  numerous than positive ones, so the inverted arm is a different defect
  population, not a noise floor for positive defects, and no
  positive-minus-inverted headline is formed from it. Detector-shifted
  coincidence (exposure k rolled by k*(+137,-89) px, Amendment A1)
  sharp-seed >=3/6 pooled 6 pixels: the
  chance-coincidence level for cross-pointing repeats at bulge
  sharp-seed densities. Catalogue-star control: CATALOGUE CONTROL pooled: rows_cat=3020994 near_sharpseed=76 (0.0000) near_static=83 (0.00003) (bright
  isolated Level-4 rows are essentially never at sharp-seeds or at
  empirical-static pixels, bounding bright-star contamination of both).
- **Planted validation (wfi01, 20 positions per cell).** A_static_sig12: sharp-seed hits per exposure [1;1;0;1;0;0], >=3/6 1/20; A_static_sig20: sharp-seed hits per exposure [3;1;4;3;1;3], >=3/6 3/20; A_static_sig40: sharp-seed hits per exposure [7;3;5;2;5;2], >=3/6 3/20; B_single_sig20: sharp-seed hits per exposure [3;0;4;1;1;3], >=3/6 2/20; C_psf_static_sig20: sharp-seed hits per exposure [8;1;1;5;4;2], >=3/6 3/20; E_static_sig100: sharp-seed hits per exposure [15;5;11;8;3;7], >=3/6 8/20; F_static_sig300: sharp-seed hits per exposure [18;14;17;14;13;13], >=3/6 19/20; D_pair_h_static_sig20: sharp-seed hits per exposure [1;1;4;3;1;3], >=3/6 3/20.
  Positions are quiet in all 6 substrate exposures including 5x5
  neighbourhoods (Amendment A2; the first planted run, planted_v1.csv in
  the bundle, chose positions quiet on one exposure only and recovered
  ~0 because neighbouring star pixels in the other pointings exceed
  spikes of these amplitudes — a crowding result in itself, kept in the
  bundle). ERR-scaled sig12/20/40 plants are only a few to ~16 counts in
  these images (ERR ~0.3-0.5 counts) and mostly fail the block-background
  significance in crowded bulge blocks (Amendment A6); the sig100/300
  static cells test the same detector at headline-like absolute
  excesses. Single-exposure plants cannot be empirical static by
  construction; PSF-shaped plants at a fixed detector pixel test the
  sharp cuts. Planted recovery is reported per cell above and is not
  folded into any headline count.

## Inferred

The pipeline DQ HOT/WARM flags recover 0.974
of the pixels that behave as sharp static defects across bulge
pointings, but the flagged union (1472700 pixels) is about two orders of
magnitude larger than the empirical sharp-static set (13071):
DQ alone does not identify the sharp-static subset, and the empirical
cross-pointing repeat criteria select a much smaller, sharper
population whose coincidence floor is the shifted control
(6 pooled). The inverted arm
(64657 negative static pixels) shows the detector
also carries a larger cold-pixel static population that a positive-only
census does not count.

## Confidence and limits

Confidence rests on the controls as measured: the shifted-coincidence
level reported beside every headline count, the catalogue-star bound
(bright stars essentially never at sharp-seeds), the classic-seed
comparison showing what the sharp cuts remove, and the planted cells
above (with the superseded v1 planted run kept in the bundle).
Limits: F146 only at 66.41 s, one exposure per subfield; empirical
static is a detector-coordinate repeat measurement at exact pixels (no
subpixel matching), not a physical classification of every counted
pixel — chance cross-pointing coincidences at bulge densities are
estimated by the shifted control and stated per detector; DQ bit
meanings as in the release data model; no within-subfield repeat claim
(same-pointing stars repeat by design, which is why the headline
repeats across subfields); other filters/exposure times not measured;
no latent-image test applies because no sky source is claimed; no
external query was made.
