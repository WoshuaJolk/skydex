---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1061-persistence-latent-measurement
name: 'Roman WFI persistence in program 1061 sequential filter blocks: same-filter and cross-filter latent brackets'
short_description: 'Program 1061 sequential-filter persistence: same-filter and cross-filter lag-1 latent brackets at 152-225 s'
claim: 'Measurement only; no new source is claimed. Forced aperture photometry on Level-2 pixels at the exact predecessor detector pixel in the next one to three exposures, for 6129 predecessor targets in program 1061 (sequential filter blocks within 0.283 d: F213 193 s, F062 225 s, F106/F158 193 s, F146 152 s; 3-5 min cadence), measures two regimes frozen before any successor flux was measured: Sample A, 3734 targets in same-filter quadruples whose lag-1 successor is separated by over 60 arcsec (205 arcsec header steps), and Sample B, 2395 targets whose lag-1 successor is the first exposure of the next filter block (580 arcsec, about 4-4.8 min, successive exposures across a filter change), reported separately and never pooled silently. Under the frozen detection gate (diff-of-medians and paired-difference medians positive, diff-of-medians over twice its bootstrap error, symmetric-clean diff-of-medians positive, separated successors only), detected lag-1 groups are: A|True|<15, A|True|15-16, A|True|16-17, A|True|17-18, A|True|18-19, A|False|<15, A|False|15-16, A|False|16-17, A|False|17-18, A|False|18-19, B|True|<15, B|True|15-16, B|True|16-17, B|True|17-18, B|True|18-19, B|False|<15, B|False|15-16; cross-filter transitions passing the same gate for pooled saturated AB<19 are: B0_F213->F062, B1_F062->F106, B2_F106->F158, B3_F158->F146. Sample A pooled saturated AB<19: n=840, diff-of-medians 79 +/- 4 nJy (bootstrap), paired-diff median 77 nJy, raw centre median 79 nJy, shifted median 1 nJy. Sample A saturated AB<15: n=185, diff-of-medians 125 +/- 12 nJy (bootstrap), paired-diff median 113 nJy, raw centre median 126 nJy, shifted median 1 nJy; AB 16-17: n=240, diff-of-medians 77 +/- 5 nJy (bootstrap), paired-diff median 74 nJy, raw centre median 76 nJy, shifted median -0 nJy; AB 17-18: n=124, diff-of-medians 49 +/- 4 nJy (bootstrap), paired-diff median 48 nJy, raw centre median 48 nJy, shifted median -1 nJy. Sample B pooled saturated AB<19 (cross-filter, filters named in tables): n=577, diff-of-medians 78 +/- 3 nJy (bootstrap), paired-diff median 73 nJy, raw centre median 78 nJy, shifted median -1 nJy. Per transition saturated AB<19: F213->F062 saturated AB<19 n=109, diff-of-medians 71 +/- 6 nJy (bootstrap), paired-diff median 72 nJy, raw centre median 72 nJy, shifted median 1 nJy (detection gate passes: True); F062->F106 saturated AB<19 n=161, diff-of-medians 142 +/- 10 nJy (bootstrap), paired-diff median 143 nJy, raw centre median 140 nJy, shifted median -2 nJy (detection gate passes: True); F106->F158 saturated AB<19 n=164, diff-of-medians 88 +/- 6 nJy (bootstrap), paired-diff median 89 nJy, raw centre median 86 nJy, shifted median -3 nJy (detection gate passes: True); F158->F146 saturated AB<19 n=143, diff-of-medians 40 +/- 4 nJy (bootstrap), paired-diff median 37 nJy, raw centre median 41 nJy, shifted median 0 nJy (detection gate passes: True). Faint unsaturated predecessors give few-nJy brackets (Sample A AB 17-18 n=399, diff-of-medians 4 +/- 2 nJy (bootstrap), paired-diff median 4 nJy, raw centre median 3 nJy, shifted median -0 nJy; Sample B AB 17-18 n=217, diff-of-medians 3 +/- 2 nJy (bootstrap), paired-diff median 2 nJy, raw centre median 3 nJy, shifted median 0 nJy), near the systematics floor set by the shifted controls. Decay diagnostics on separated rows (centre median minus lag-1 shifted median): Sample A saturated AB<19 lag1 79 nJy, lag2 21 nJy, lag3 10 nJy; Sample B lag1 78 nJy, lag2 24 nJy, lag3 14 nJy, with no decay ratio claimed for a group failing its lag-1 gate. Same-pointing repeat lags (0.1 arcsec steps within pairs) are excluded from all headline brackets because the latent then sits under the predecessor star. Planted stamps are recovered with median ratio 1.000 (n=12). Under the frozen outlier gates (symmetric-clean), 75 transient-like latent outliers are tabled and 51 remain unexplained after same-sky and Skydex-index checks; none is claimed as a transient.'
claim_type: measurement
status: candidate
kind: program1061-persistence-latent-measurement
batch_count: 6129
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-13'
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-1061-persistence-latent-measurement/latent_stamps.png
    label: 'Pixel stamps for representative clean saturated targets near 100 nJy corrected flux (three Sample A same-filter and three Sample B cross-filter, one per quadruple/transition; symmetric-clean with no successor catalogue source within 12 px): predecessor exposure, lag-1 centre (predecessor pixel, successor filter), lag-1 shifted control (+37,-29 px), lag-2 centre. Cyan cross = measured pixel centre. Latents at this level are statistical and are not expected to be individually obvious in single stamps.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1061-persistence-latent-measurement/persistence_1061.png
  figure_caption: 'Top left: Sample A (same-filter) saturated lag-1 bracket by predecessor brightness (diff-of-medians with bootstrap errors, paired-diff medians, raw centre medians). Top right: Sample B cross-filter lag-1 brackets for saturated AB<19 per transition. Bottom left: Sample A per-detector diff-of-medians for saturated AB<19. Bottom right: separated-row centre-minus-shifted medians by lag for Samples A and B.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1061 Abell 3128 persistence measurement
summary_rows:
- label: 'Searched'
  value: '10 Sample A same-filter quadruples + 4 Sample B cross-filter transitions; 6129 predecessor targets (3734 A, 2395 B)'
  dim: 'Sequential blocks F213/F062/F106/F158/F146 within 0.283 d; separated successors only (205 arcsec same-filter, 580 arcsec cross-filter)'
- label: 'Lag-1 Sample A pooled saturated AB<19'
  value: 'diff-of-medians 79 +/- 4 nJy, paired-diff median 77 nJy (n=840)'
  dim: 'raw centre median 79 nJy vs shifted median 1 nJy; detection gate: True'
- label: 'Lag-1 Sample A saturated AB<15'
  value: 'diff-of-medians 125 +/- 12 nJy, paired-diff median 113 nJy (n=185)'
  dim: 'raw centre median 126 nJy vs shifted median 1 nJy; detection gate: True'
- label: 'Lag-1 Sample B pooled saturated AB<19 (cross-filter)'
  value: 'diff-of-medians 78 +/- 3 nJy, paired-diff median 73 nJy (n=577)'
  dim: 'raw centre median 78 nJy vs shifted median -1 nJy; detection gate: True'
- label: 'Cross-filter transitions (sat AB<19)'
  value: 'F213->F062 saturated AB<19 n=109, diff-of-medians 71 +/- 6 nJy (bootstrap), paired-diff median 72 nJy, raw centre median 72 nJy, shifted median 1 nJy (detection gate passes: True); F062->F106 saturated AB<19 n=161, diff-of-medians 142 +/- 10 nJy (bootstrap), paired-diff median 143 nJy, raw centre median 140 nJy, shifted median -2 nJy (detection gate passes: True); F106->F158 saturated AB<19 n=164, diff-of-medians 88 +/- 6 nJy (bootstrap), paired-diff median 89 nJy, raw centre median 86 nJy, shifted median -3 nJy (detection gate passes: True); F158->F146 saturated AB<19 n=143, diff-of-medians 40 +/- 4 nJy (bootstrap), paired-diff median 37 nJy, raw centre median 41 nJy, shifted median 0 nJy (detection gate passes: True)'
  dim: 'Each transition named pred->succ filter with its own bracket and gate verdict; exposure-time ratios in tables'
- label: 'Decay (diagnostic, separated rows)'
  value: 'A lag1 79 nJy lag2 21 nJy lag3 10 nJy; B lag1 78 nJy lag2 24 nJy lag3 14 nJy'
  dim: 'No decay ratio claimed where the lag-1 gate fails; same-pointing lags excluded'
- label: 'Controls'
  value: 'Planted stamps median 1.000 (n=12); catalogue candidates at pixel A 240/267, B 205/218 recovered over 3 sigma in corrected flux'
  dim: 'Shifted controls and unsaturated bins tabulated per sample in tables.txt'
- label: 'Latent outliers (frozen gates)'
  value: '75 tabled; 51 unexplained after same-sky/Skydex checks; none claimed'
  dim: 'Tabled only as measurements at latent pixels, not transient candidates'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1061 (sequential filter blocks GRISM/F213/F062/F106/F158/F146); data processed and served by the Roman Science Operations Center at STScI (MAST), from the public bucket.'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1061
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: 'Program 1061 at 152-225 s: same-filter and cross-filter (successive-exposure) lag-1 latent brackets from forced photometry at predecessor pixels, with shifted controls'
reproduce:
  command: 'sh findings/code/roman-1061-persistence-latent-measurement/run_all.sh'
  files:
  - path: findings/code/roman-1061-persistence-latent-measurement/run_all.sh
    label: 'Commands in the order they were run'
  - path: findings/code/roman-1061-persistence-latent-measurement/run_gated.sh
    label: 'Load-gated single-worker launcher (waits while 1-min load is at least 40, never starts at 48 or above)'
  - path: findings/code/roman-1061-persistence-latent-measurement/RULES.md
    label: 'Frozen dated rules (2026-12-13), written before any successor flux was measured'
  - path: findings/code/roman-1061-persistence-latent-measurement/01_inventory.py
    label: 'Exposure inventory for program 1061 (pointings, filter blocks, gaps, shifts)'
  - path: findings/code/roman-1061-persistence-latent-measurement/02_select.py
    label: 'Quadruple/transition and target selection from Level-4 catalogues by HTTP range reads, including cross-filter successors'
  - path: findings/code/roman-1061-persistence-latent-measurement/03_measure.py
    label: 'Forced Level-2 aperture photometry at predecessor pixels, lags 1-3 in each successor filter, shifted controls'
  - path: findings/code/roman-1061-persistence-latent-measurement/03b_planted.py
    label: 'Standalone bright-stamp planted proof of the aperture photometry (median ratio in tables; see RULES amendment)'
  - path: findings/code/roman-1061-persistence-latent-measurement/03c_planted.py
    label: 'Compact-stamp planted proof governing the aperture arithmetic (see RULES amendment)'
  - path: findings/code/roman-1061-persistence-latent-measurement/04_bracket.py
    label: 'Bracket estimators, bootstrap errors, detection gate, Sample A/B splits, decay, per-detector/filter/transition splits, outlier prelim table'
  - path: findings/code/roman-1061-persistence-latent-measurement/05_outliers.py
    label: 'Same-sky (local catalogue interpolation, per-filter catalogues) and Skydex-index vetting of latent outliers'
  - path: findings/code/roman-1061-persistence-latent-measurement/06_fig.py
    label: 'Main bracket figure (Samples A and B) and pixel-stamp figure'
  - path: findings/code/roman-1061-persistence-latent-measurement/07_entry.py
    label: 'Generator of this entry'
  - path: findings/code/roman-1061-persistence-latent-measurement/calio.py
    label: 'HTTP range reader for Level-2 cal images (pattern copied from the published deep-field, LMC and Kepler-tile measurements)'
  - path: findings/code/roman-1061-persistence-latent-measurement/catread.py
    label: 'HTTP range reader for Level-4 catalogue columns (pattern copied from the project LMC light-curve code)'
  - path: findings/assets/roman-1061-persistence-latent-measurement/persistence_1061.png
    label: 'Main figure: Sample A saturated brackets by brightness, Sample B cross-filter transition brackets, Sample A per-detector brackets, decay diagnostics by lag'
  - path: findings/assets/roman-1061-persistence-latent-measurement/latent_stamps.png
    label: 'Pixel stamps for representative clean saturated targets near 100 nJy corrected flux (three Sample A and three Sample B, one per quadruple/transition; symmetric-clean, no successor catalogue source within 12 px): predecessor, lag-1 centre, lag-1 shifted control, lag-2 centre, each in its own filter'
  - path: findings/assets/roman-1061-persistence-latent-measurement/tables.txt
    label: 'Measurement tables: brackets by sample/brightness, cross-filter transitions, decay, per-detector and per-filter splits, controls, planted proof'
  - path: findings/assets/roman-1061-persistence-latent-measurement/bracket_tables.txt
    label: 'Same bracket tables as tables.txt (bundled under both names used by the scripts)'
  - path: findings/assets/roman-1061-persistence-latent-measurement/outliers_table.txt
    label: 'Frozen-gate latent outlier table with same-sky and Skydex checks'
---

## Evidence

This entry measures persistence in program 1061 only, a single sequential-filter-block visit (GRISM, then F213, F062, F106, F158 and F146 blocks in immediate succession, imaging span 0.283 d). It does not re-measure or pool the published deep-field law for programs 1084/1049 (PR920, 297 s/60 s), the 66 s LMC measurement (programs 1006/1018), the 28 s Kepler-tile measurement (program 1087) or the M13 stare measurement (program 1055). The visit design creates two regimes that those entries do not contain together: same-filter repeats within a block whose lag-1 successor is separated by a 205 arcsec dither step, and successive exposures across a filter change, where the lag-1 successor is the first exposure of the next filter (580 arcsec step, about 4-4.8 min). Within-block pointings alternate between same-pointing repeat pairs (0.1 arcsec steps, F062 groups of four) and 205 arcsec steps; same-pointing lags put the latent under the predecessor star and are excluded from every headline bracket, which use separated successors only. The method is forced Level-2 aperture photometry at the exact predecessor pixel with clipped-mean annulus sky, per-target paired differences against shifted controls, and bracketed group estimators under a frozen detection gate, all stated in the dated rules before any successor flux was measured.

## Measured

- **Samples (frozen before measuring).** Sample A: two same-filter quadruples per imaging filter (first and last greedy qualifying quadruple; lag-1 shift over 60 arcsec, equal exposure times, steps under 15 min), rotating detector blocks of six: 3734 targets. Sample B: the four imaging-to-imaging block transitions (last exposure of one filter to the first three of the next), all 18 detectors: 2395 targets. Total 6129 predecessor targets, 30645 forced measurements. Cross-filter exposure-time ratios (successor/predecessor) are 1.16 (F213->F062), 0.86 (F062->F106), 1.00 (F106->F158) and 0.79 (F158->F146), recorded per target in the working tables rebuilt by the scripts and stated with every cross-filter fraction.
- **Lag-1 brackets.** Sample A saturated, AB<15: n=185, diff-of-medians 125 +/- 12 nJy (bootstrap), paired-diff median 113 nJy, raw centre median 126 nJy, shifted median 1 nJy. AB 16-17: n=240, diff-of-medians 77 +/- 5 nJy (bootstrap), paired-diff median 74 nJy, raw centre median 76 nJy, shifted median -0 nJy. AB 17-18: n=124, diff-of-medians 49 +/- 4 nJy (bootstrap), paired-diff median 48 nJy, raw centre median 48 nJy, shifted median -1 nJy. Pooled Sample A saturated AB<19: n=840, diff-of-medians 79 +/- 4 nJy (bootstrap), paired-diff median 77 nJy, raw centre median 79 nJy, shifted median 1 nJy. Sample B pooled saturated AB<19 (cross-filter): n=577, diff-of-medians 78 +/- 3 nJy (bootstrap), paired-diff median 73 nJy, raw centre median 78 nJy, shifted median -1 nJy. Per transition: F213->F062 saturated AB<19 n=109, diff-of-medians 71 +/- 6 nJy (bootstrap), paired-diff median 72 nJy, raw centre median 72 nJy, shifted median 1 nJy (detection gate passes: True); F062->F106 saturated AB<19 n=161, diff-of-medians 142 +/- 10 nJy (bootstrap), paired-diff median 143 nJy, raw centre median 140 nJy, shifted median -2 nJy (detection gate passes: True); F106->F158 saturated AB<19 n=164, diff-of-medians 88 +/- 6 nJy (bootstrap), paired-diff median 89 nJy, raw centre median 86 nJy, shifted median -3 nJy (detection gate passes: True); F158->F146 saturated AB<19 n=143, diff-of-medians 40 +/- 4 nJy (bootstrap), paired-diff median 37 nJy, raw centre median 41 nJy, shifted median 0 nJy (detection gate passes: True). Faint unsaturated brackets: Sample A AB 17-18 n=399, diff-of-medians 4 +/- 2 nJy (bootstrap), paired-diff median 4 nJy, raw centre median 3 nJy, shifted median -0 nJy; Sample B AB 17-18 n=217, diff-of-medians 3 +/- 2 nJy (bootstrap), paired-diff median 2 nJy, raw centre median 3 nJy, shifted median 0 nJy (bright unsaturated AB<16 brackets are larger, tabulated; they are not assumed latent-free). Detected lag-1 groups under the frozen gate: A|True|<15, A|True|15-16, A|True|16-17, A|True|17-18, A|True|18-19, A|False|<15, A|False|15-16, A|False|16-17, A|False|17-18, A|False|18-19, B|True|<15, B|True|15-16, B|True|16-17, B|True|17-18, B|True|18-19, B|False|<15, B|False|15-16; Sample B transitions passing for pooled saturated AB<19: B0_F213->F062, B1_F062->F106, B2_F106->F158, B3_F158->F146. Groups failing the gate are bracketed limits, not detections. Cross-filter fractions divide the successor-filter latent by the predecessor-filter kron flux and are tabulated per transition.
- **Decay.** Separated-row centre medians minus the lag-1 shifted median, saturated AB<19: Sample A lag1 79 nJy (n=21), lag2 10 nJy (n=864), lag3 873 nJy (n=877); Sample B lag1 78 nJy (n=24), lag2 14 nJy (n=582), lag3 587 nJy (n=588). Paired lag2/lag1 medians and restricted values are in tables.txt. No decay ratio is claimed for a group whose lag-1 gate fails in its sample. Per-lag elapsed minutes are recorded per target; within-block cadence is near-constant, so lag count and elapsed time are confounded there and are stated as such, while Sample B lag-1 elapsed times are the 4-4.8 min block-transition gaps.
- **Per-detector and per-filter splits.** Per-detector lag-1 diff-of-medians for clean separated saturated AB<19 for Samples A and B (all 18 detectors), Sample A per-predecessor-filter brackets, and Sample B per-transition brackets are tabulated in tables.txt with bootstrap errors and counts. No per-detector correction is supported unless those brackets jointly pass the gate.
- **Controls, planted proof, outliers.** Planted stamps of known flux added to a Sample A successor image are recovered with median ratio 1.000 (16-84%: 1.00-1.00, n=12). Successor-catalogue candidates at the latent pixel (within 1.5 px, aper04 S/N over 5, below the contamination threshold): Sample A 240/267 and Sample B 205/218 recovered over 3 sigma in corrected flux (median ratios 0.94 and 0.97); a photometry-consistency check only. Under the frozen outlier gates (corrected flux over 5 sigma, over 8 times its sample-by-saturation-by-brightness group median, DQ-clean, symmetric-clean, separated), 75 targets are tabled in outliers_table.txt, each checked for a catalogue source within 1 arcsec in the other sampled exposures of its quadruple/transition (each in its own filter catalogue, sky positions by local affine interpolation) and against the Skydex index within 10 arcsec; 51 rows are not classified as sky sources seen elsewhere. No row is claimed as a transient and no new source is claimed from the outlier table. The predecessor-pixel latent test required for single-visit sources in sequential-filter visits must use the Sample B (cross-filter) bracket for a predecessor whose successor is the next filter block, not only the same-filter bracket.

## Inferred

A detector latent is charge trapped by the predecessor exposure and released into whatever exposure reads that pixel next, whatever filter wheel position the successor uses; Sample B therefore tests directly whether the same-filter brackets transfer across a filter change at matched elapsed times (about 4 min) and comparable exposure times, with the successor-filter flux scale and the exposure-time ratio stated per transition. Saturation is proxied by the catalogue image flag and kron brightness (as in PR920); within the bootstrap errors, the saturated brackets test whether the latent tracks predecessor fluence (capped at saturation) rather than total flux. Where a bracket fails the gate, the honest product is the bracket itself (diff-of-medians and paired-difference estimators bound the latent from the shifted-control systematics), not a scaled copy of another program fraction.

## Confidence

Bracket systematics are set by the shifted and unsaturated controls per sample (tabulated) and by the bootstrap errors per group; photometry code correctness by the planted stamps. Per-transition and per-detector counts are smaller, so those splits carry wider errors, visible in tables.txt. The GRISM blocks and the 12.2 d second block provide no imaging predecessor/successor pair and are excluded, as stated in the rules.

## Left out

- GRISM as predecessor or successor (dispersed-light catalogues; the GRISM->F213 and F146->GRISM (12.2 d) pairs are not measured).
- Same-pointing repeat lags (0.1 arcsec steps): the latent sits under the predecessor star; excluded from headline brackets by the separated-row rule, stated in the rules.
- Predecessor peak-pixel fluence (saturation proxied by flag and kron flux).
- An elapsed-time decay law beyond the recorded per-lag elapsed minutes: cadence within blocks is near-constant and Sample B lag-1 gaps span only 4.0-4.8 min.
- The working row-level measurement table is not bundled; the scripts rebuild it from the public bucket (Level-2 and Level-4 range reads).

## Open questions

- Does the cross-filter lag-1 latent match the same-filter latent at the same elapsed time and predecessor fluence, transition by transition, or does the successor exposure time / filter throughput rescale it? The per-transition brackets here are the discriminating numbers.
- A fluence-based law from predecessor images, and long-gap imaging successors, remain open.

## Reproduce

The attached code bundle contains the dated frozen rules, the exposure inventory, the quadruple/transition and target selection, the Level-2 range-read forced photometry with its planted-stamp proof, the bracket fits with bootstrap errors, the outlier vetting, the figure scripts, and run_all.sh listing the commands in order. Level-2 images and the row-level measurement table are not bundled; the scripts rebuild them from the public bucket. Tables are in tables.txt and bracket_tables.txt, and the frozen-gate outlier table is in outliers_table.txt.
