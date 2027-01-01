---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-wfi-persistence-kepler-tile-1087-measurement
name: 'Roman WFI persistence in the Kepler tile (program 1087, F146): a 28 s bracketed latent measurement'
short_description: 'Kepler tile 1087 F146 28 s persistence measurement: bracketed lag-1 latents, decay, detector splits'
claim: 'Measurement only; no new source is claimed. Forced aperture photometry on Level-2 pixels at the exact predecessor detector pixel in the next one to three exposures, for 6287 predecessor targets in 16 program-1087 quadruples (Kepler tile, F146 only, 28.46223 s exposures, about 2 min cadence, pointing shifts over 60 arcsec per step), measures the short-exposure persistence regime not covered by the published 297 s and 60 s deep-field law (PR920) or the 66 s LMC measurement, neither of which is re-measured or pooled here. Under the frozen detection gate (diff-of-medians and paired-difference medians both positive, diff-of-medians over twice its bootstrap error, and positive on a symmetric-clean subset), detected lag-1 groups are: saturated 15-16, saturated 16-17. Pooled saturated AB<19 predecessors give n=1708, diff-of-medians 17 +/- 3 nJy (bootstrap), paired-diff median 18 nJy, raw centre median 19 nJy, shifted median 1 nJy; saturated AB 16-19 give n=500, diff-of-medians 14 +/- 4 nJy (bootstrap), paired-diff median 11 nJy, raw centre median 15 nJy, shifted median 1 nJy; saturated AB<15 give n=424, diff-of-medians 2 +/- 6 nJy (bootstrap), paired-diff median -2 nJy, raw centre median 4 nJy, shifted median 3 nJy. Saturated brackets by brightness are: AB<15 n=424, diff-of-medians 2 +/- 5 nJy (bootstrap), paired-diff median -2 nJy, raw centre median 4 nJy, shifted median 3 nJy; AB 15-16 n=784, diff-of-medians 30 +/- 4 nJy (bootstrap), paired-diff median 31 nJy, raw centre median 31 nJy, shifted median 1 nJy; AB 16-17 n=494, diff-of-medians 14 +/- 4 nJy (bootstrap), paired-diff median 11 nJy, raw centre median 15 nJy, shifted median 1 nJy; AB 17-18 n=6, diff-of-medians 22 nJy (bootstrap error undefined, n<10), paired-diff median -9 nJy, raw centre median 7 nJy, shifted median -16 nJy; AB 18-19 no clean targets. Unsaturated predecessors are the control: AB 17-18 n=832, diff-of-medians 0 +/- 3 nJy (bootstrap), paired-diff median -0 nJy, raw centre median 2 nJy, shifted median 1 nJy; AB 20-21 n=859, diff-of-medians -4 +/- 3 nJy (bootstrap), paired-diff median -6 nJy, raw centre median -2 nJy, shifted median 1 nJy. Decay for pooled saturated AB<19 (centre median minus lag-1 shifted median by lag) is lag1 18 nJy, lag2 3 nJy, lag3 -2 nJy (paired lag2/lag1 median 0.410, n=1714; restricted to lag-1 corrected flux over 30 nJy, 0.274, n=752), reported as a diagnostic unless the lag-1 gate passes for that group. Elapsed-time split for saturated AB<19 at lag 1: dt1 under 5 min n=1708, diff-of-medians 17 +/- 3 nJy (bootstrap), paired-diff median 18 nJy, raw centre median 19 nJy, shifted median 1 nJy; dt1 at least 5 min no clean targets. Planted stamps are recovered with median ratio 1.000 (n=12). Under the frozen outlier gates (symmetric-clean), 107 transient-like latent outliers are tabled and 76 remain unexplained after same-sky and Skydex-index checks; none is claimed as a transient, and no per-detector latent correction is supported unless the per-detector brackets in the tables support one.'
claim_type: measurement
status: candidate
kind: kepler1087-persistence-latent-measurement
batch_count: 6287
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-13'
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-wfi-persistence-kepler-tile-1087-measurement/latent_stamps.png
    label: 'Pixel stamps for the six strongest paired-difference saturated targets in program 1087 (one per quadruple): predecessor exposure, lag-1 centre (predecessor pixel), lag-1 shifted control (+37,-29 px), lag-2 centre. Cyan cross = measured pixel centre.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-wfi-persistence-kepler-tile-1087-measurement/persistence_kep1087.png
  figure_caption: 'Top left: saturated lag-1 estimator bracket by predecessor brightness in program 1087 (diff-of-medians with bootstrap errors, paired-diff medians, raw centre medians). Top right: saturated AB<19 centre-minus-shifted medians by lag. Bottom left: per-detector diff-of-medians for saturated AB<19 predecessors. Bottom right: unsaturated control brackets by brightness.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1087
summary_rows:
- label: 'Searched'
  value: '16 program-1087 quadruples, F146 only, 6287 predecessor targets'
  dim: '28.46223 s exposures; shifts over 60 arcsec per step; all 18 detectors in rotating blocks including wfi06'
- label: 'Lag-1 pooled saturated AB<19'
  value: 'diff-of-medians 17 +/- 3 nJy, paired-diff median 18 nJy (n=1708)'
  dim: 'raw centre median 19 nJy vs shifted median 1 nJy; detection gate: True'
- label: 'Lag-1 saturated AB<15'
  value: 'diff-of-medians 2 +/- 6 nJy, paired-diff median -2 nJy (n=424)'
  dim: 'raw centre median 4 nJy vs shifted median 3 nJy; detection gate: False'
- label: 'Lag-1 saturated AB 16-19'
  value: 'diff-of-medians 14 +/- 4 nJy, paired-diff median 11 nJy (n=500)'
  dim: 'raw centre median 15 nJy vs shifted median 1 nJy; detection gate: True'
- label: 'Decay (saturated AB<19, diagnostic)'
  value: 'centre DOM lag1 18 nJy, lag2 3 nJy, lag3 -2 nJy; paired lag2/lag1 0.410 (n=1714)'
  dim: 'Ratio claimed only where the lag-1 detection gate passes; see tables'
- label: 'Elapsed-time split dt1>=5min saturated AB<19'
  value: 'no clean targets'
  dim: ''
- label: 'Controls'
  value: 'Planted stamps median 1.000 (n=12); catalogue candidates at pixel 7/7 recovered over 3 sigma in corrected flux'
  dim: 'Shifted controls and unsaturated bins are tabulated in tables.txt'
- label: 'Latent outliers (frozen gates)'
  value: '107 tabled; 76 unexplained after same-sky/Skydex checks; none claimed'
  dim: 'Outliers tabled only as measurements at latent pixels, not transient candidates'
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
  command: 'sh findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/run_all.sh'
  files:
  - path: findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/run_all.sh
    label: 'Commands in the order they were run'
  - path: findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/run_gated.sh
    label: 'Load-gated single-worker launcher (waits while 1-min load is at least 40, never starts at 48 or above)'
  - path: findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/RULES.md
    label: 'Frozen dated rules (2026-12-13), written before any successor flux was measured'
  - path: findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/01_inventory.py
    label: 'Exposure inventory for program 1087 (pointings, gaps, shifts; F146 only)'
  - path: findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/02_select.py
    label: 'Quadruple and target selection from Level-4 catalogues by HTTP range reads'
  - path: findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/03_measure.py
    label: 'Forced Level-2 aperture photometry at predecessor pixels, lags 1-3, shifted controls'
  - path: findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/03b_planted.py
    label: 'Standalone planted-stamp proof of the aperture photometry'
  - path: findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/04_bracket.py
    label: 'Bracket estimators, bootstrap errors, detection gate, decay, per-detector and elapsed-time splits, outlier prelim table'
  - path: findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/05_outliers.py
    label: 'Same-sky (local catalogue interpolation) and Skydex-index vetting of latent outliers'
  - path: findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/06_fig.py
    label: 'Main bracket figure and pixel-stamp figure'
  - path: findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/07_entry.py
    label: 'Generator of this entry'
  - path: findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/calio.py
    label: 'HTTP range reader for Level-2 cal images (pattern copied from the published deep-field and LMC measurements)'
  - path: findings/code/roman-wfi-persistence-kepler-tile-1087-measurement/catread.py
    label: 'HTTP range reader for Level-4 catalogue columns (pattern copied from the project LMC light-curve code)'
  - path: findings/assets/roman-wfi-persistence-kepler-tile-1087-measurement/persistence_kep1087.png
    label: 'Main figure: saturated and unsaturated brackets by brightness, decay diagnostic by lag, per-detector brackets'
  - path: findings/assets/roman-wfi-persistence-kepler-tile-1087-measurement/latent_stamps.png
    label: 'Pixel stamps at predecessor pixels for the six strongest paired-difference saturated targets (one per quadruple)'
  - path: findings/assets/roman-wfi-persistence-kepler-tile-1087-measurement/tables.txt
    label: 'Measurement tables: brackets, decay, per-detector splits, controls, planted proof'
  - path: findings/assets/roman-wfi-persistence-kepler-tile-1087-measurement/bracket_tables.txt
    label: 'Same bracket tables as tables.txt (bundled under both names used by the scripts)'
  - path: findings/assets/roman-wfi-persistence-kepler-tile-1087-measurement/outliers_table.txt
    label: 'Frozen-gate latent outlier table with same-sky and Skydex checks'
---

## Evidence

This entry measures persistence in the 28.46223 s exposure regime of program 1087 (Kepler tile, F146 only), which neither the published deep-field decay law for programs 1084 and 1049 (297 s and 60 s, PR920, Skydex roman-wfi-persistence-decay-law) nor the 66 s LMC measurement (programs 1006/1018) covers. No target, exposure, or number from those entries is re-measured or pooled here. The method is the same forced Level-2 aperture photometry at the exact predecessor pixel, with the estimator lessons of the LMC entry applied from the start (clipped-mean annulus sky, per-target paired differences against shifted controls, and bracketed group estimators with a frozen detection gate), stated in the dated frozen rules before any successor flux was measured. The sparse Kepler field is the favourable case relative to the dense LMC bar: shifted controls and unsaturated bins show whether the bracket is clean here.

## Measured

- **Sample (frozen before measuring).** Sixteen quadruples of four consecutive program-1087 exposures (all F146, all 28.46223 s, gaps under 15 min and pointing shifts over 60 arcsec per step), taken at evenly spaced positions in the greedy non-overlapping qualifying list for date spread, in rotating detector blocks of six so all 18 detectors including wfi06 are sampled. Predecessor targets are isolated Level-4 catalogue sources in seven AB(kron) bins below 21, at most 10 per bin/detector/quadruple by seeded shuffle: 6287 targets, 31435 forced measurements (centre at lags 1-3 plus two shifted controls at lag 1). Contamination (a bright successor catalogue source at the latent pixel) and DQ exclusions follow the frozen rules; flagged rows are kept in the working tables and excluded from fits.
- **Lag-1 brackets by brightness.** Saturated predecessors, AB<15: n=424, diff-of-medians 2 +/- 5 nJy (bootstrap), paired-diff median -2 nJy, raw centre median 4 nJy, shifted median 3 nJy. AB 15-16: n=784, diff-of-medians 30 +/- 4 nJy (bootstrap), paired-diff median 31 nJy, raw centre median 31 nJy, shifted median 1 nJy. AB 16-17: n=494, diff-of-medians 14 +/- 4 nJy (bootstrap), paired-diff median 11 nJy, raw centre median 15 nJy, shifted median 1 nJy. AB 17-18: n=6, diff-of-medians 22 nJy (bootstrap error undefined, n<10), paired-diff median -9 nJy, raw centre median 7 nJy, shifted median -16 nJy. AB 18-19: no clean targets. Pooled saturated AB<19: n=1708, diff-of-medians 17 +/- 3 nJy (bootstrap), paired-diff median 18 nJy, raw centre median 19 nJy, shifted median 1 nJy. Pooled saturated AB 16-19: n=500, diff-of-medians 14 +/- 4 nJy (bootstrap), paired-diff median 11 nJy, raw centre median 15 nJy, shifted median 1 nJy. Unsaturated controls: AB 17-18 n=832, diff-of-medians 0 +/- 3 nJy (bootstrap), paired-diff median -0 nJy, raw centre median 2 nJy, shifted median 1 nJy; AB 20-21 n=859, diff-of-medians -4 +/- 3 nJy (bootstrap), paired-diff median -6 nJy, raw centre median -2 nJy, shifted median 1 nJy. Detected groups under the frozen gate (diff-of-medians and paired-diff median positive, diff-of-medians over twice its bootstrap error, symmetric-clean diff-of-medians positive): saturated 15-16, saturated 16-17. Groups failing the gate are bracketed limits, not detections. Latent fractions implied by the diff-of-medians and the group median predecessor kron flux are tabulated in tables.txt.
- **Decay and elapsed time.** For pooled saturated AB<19 predecessors the centre-median-minus-lag-1-shifted-median values are lag1 18 nJy (n=1740), lag2 3 nJy (n=1732), lag3 -2 nJy (n=1723), with paired per-target lag2/lag1 median 0.410 (n=1714) and 0.274 restricted to lag-1 corrected flux over 30 nJy (n=752). Lag-count decay is interpreted jointly with the frozen elapsed-time split at lag 1 (dt1 under 5 min: n=1708, diff-of-medians 17 +/- 3 nJy (bootstrap), paired-diff median 18 nJy, raw centre median 19 nJy, shifted median 1 nJy; dt1 at least 5 min: no clean targets), the sampled quadruples all have dt1 under 5 min (1.3-2.7 min in quads.csv), so the frozen dt1 at-least-5-min split is empty in this sample and lag-count and elapsed time are confounded at lag 1 here; per-lag elapsed gaps are recorded in quads.csv (one quadruple has a 16.5 min lag-3 step). No decay ratio is claimed for a group whose lag-1 gate fails.
- **Per-detector brackets.** Per-detector lag-1 diff-of-medians for saturated AB<19 (and the AB 16-19 subrange) for all 18 detectors are tabulated in tables.txt with bootstrap errors and counts; detectors with no clean saturated targets in the sampled rotation say so. No per-detector correction is recommended in the claim unless those brackets jointly support one, and the figure shows the AB<19 per-detector brackets directly.
- **Controls, planted proof, outliers.** Planted stamps of known flux added to successor images are recovered with median ratio 1.000 (16-84%: 1.00-1.00, n=12). Successor-catalogue candidates at the latent pixel within 1.5 px, aper04 S/N over 5 and below the contamination threshold, number 7, of which 7 are recovered over 3 sigma in corrected flux (median pixel/catalogue ratio 0.81); this is a photometry-consistency check. Under the frozen outlier gates (corrected flux over 5 sigma, over 8 times its saturation-by-brightness group median, DQ-clean and symmetric-clean), 107 targets are tabled in outliers_table.txt; each was checked for a catalogue source within 1 arcsec in the other sampled exposures of its quadruple (same-sky check, sky positions by local catalogue affine interpolation) and against the Skydex index within 10 arcsec, and 76 rows are not classified as sky sources seen elsewhere. No row is claimed as a transient and no new source is claimed from the outlier table.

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
