---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1043-persistence-latent-measurement
name: 'Roman WFI persistence in the program 1043 main pointing: tile-step brackets at about 35 min and days-lag limits'
short_description: 'Program 1043 main pointing: tile-step latent brackets at 35 min (10 min since last tile light) and days-lag limits'
claim: 'Measurement and bracketed limits only; no new source is claimed. Forced aperture photometry on Level-2 pixels at the exact predecessor detector pixel, for 4284 predecessor targets in the program-1043 main pointing (F158/F062 compact-cache catalogues, 66.41 s exposures, epochs E1-E3 2026-09-20 to 2026-12-06), in the only separated-repeat geometry this program offers: Sample A, three within-epoch tile steps (F158 last repeat of a tile to F062 first repeat of the next tile, start-to-start 34.5-35.1 min; the predecessor pixel was re-illuminated at the same pointing by the intervening tile-A filters, the last tile-A exposure ending 8.5-9.7 min before the successor starts, so the elapsed-time bracket is about 10-11 min to 35 min and the measured latent is the combined decayed latent of the tile-A sequence, reported as a bracket and never pooled with the PR920 lag law), and Sample B, three cross-date tile jumps within epoch blocks at 3.4-6.8 days (same filter), reported only as a days-lag bracket. Within-date repeats in this program are same-pointing (matched-source displacements at most about 2.5 px over 145 pairs), so no same-pointing latent flux is claimed. Under the frozen bracket detection gate (diff-of-medians and paired-difference medians both positive, diff-of-medians over twice its bootstrap error, positive on a symmetric-clean subset, n at least 30), 2 predecessor group(s) pass (A saturated AB<15, A saturated AB15-16). For Sample-A saturated AB<15 predecessors the lag-1 bracket is paired-diff median 18 nJy, diff-of-medians 20 +/- 3 nJy (bootstrap) and symmetric-clean diff-of-medians 19 nJy (n=375), with raw centre median 20 nJy against a shifted-position median of 0 nJy (n=385). Sample-B days-lag brackets for saturated AB<18 are F062 diff-of-medians -2 +/- 4 nJy (n=254) and F158 -1 +/- 8 nJy (n=224), i.e. long-lag limits, not decay points. Planted stamps are recovered with median ratio 1.016 (n=12). Under the frozen outlier gates, 38 transient-like latent outliers are tabled and 21 remain unexplained after same-sky and Skydex-index checks; none is claimed as a transient, and no per-detector correction is supported by these data.'
claim_type: measurement
status: candidate
kind: program-1043-persistence-latent-measurement
batch_count: 4284
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-14'
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-1043-persistence-latent-measurement/latent_stamps.png
    label: 'Pixel stamps for the six strongest clean Sample-A paired-difference targets (one per pair-detector): F158 predecessor, F062 lag-1 centre (predecessor pixel), F062 lag-1 shifted control (+37,-29 px), F062 lag-2 centre. Cyan cross = measured pixel centre. Largest centre-minus-shifted fluctuations, shown as diagnostics, not as latent detections unless the group gate passes.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1043-persistence-latent-measurement/persistence_1043.png
  figure_caption: 'Top left: Sample-A lag-1 brackets by predecessor AB_psf (diff-of-medians with bootstrap errors and paired-difference medians, saturated and unsaturated). Top right: Sample-A raw centre medians at lags 1 and 2. Bottom left: per-pair Sample-A brackets (blue) and Sample-B days-lag per-filter brackets (orange) for saturated AB<18. Bottom right: Sample-A per-detector brackets.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1043 main pointing persistence measurement
summary_rows:
- label: 'Searched'
  value: '3 Sample-A tile steps (34.5-35.1 min) + 3 Sample-B cross-date jumps (3.4-6.8 d, x2 filters); 4284 predecessor targets'
  dim: '1043 main pointing only, epochs E1-E3; 66.41 s; all detectors (A) / rotating blocks (B)'
- label: 'Sample-A bracket, saturated AB<15 (n=385)'
  value: 'paired-diff median 18 nJy; DOM 20 +/- 3 nJy; sym-clean DOM 19 nJy'
  dim: 'Raw centre 20 nJy vs shifted 0 nJy; elapsed bracket 10-11 min (last tile light) to 35 min (F158 predecessor)'
- label: 'Other Sample-A groups'
  value: 'saturated AB15-18 DOM/PD and unsaturated control brackets in tables; 2 group(s) pass the frozen detection gate'
  dim: 'Unsaturated bins calibrate the estimator bias at the predecessor pixel'
- label: 'Decay within Sample A'
  value: 'AB<15 saturated centre medians lag1 20 nJy, lag2 17 nJy (82 s-1.7 min later, at ~36 min elapsed)'
  dim: 'Ratio claimed only for detected groups under the frozen rule; days-lag Sample B is never in a decay ratio'
- label: 'Days-lag bracket (Sample B)'
  value: 'saturated AB<18 DOM F062 -2 +/- 4 nJy (n=254); F158 -1 +/- 8 nJy (n=224)'
  dim: '3.4-6.8 day lags; expected latent effectively zero under any minutes-scale decay; systematics bracket only'
- label: 'Controls'
  value: 'planted stamps median 1.016 (n=12); catalogue candidates recovered A 4/4, B 3/3 over 3 sigma'
  dim: 'Shifted controls and unsaturated bins in tables'
- label: 'Latent outliers (frozen gates)'
  value: '38 tabled; 21 unexplained after same-sky/Skydex checks; none claimed'
  dim: 'Measurements at latent pixels only, not transient candidates'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1043 (CAR-201 Ice Characterization, imaging), main pointing; data processed and served by the Roman Science Operations Center at STScI (MAST), from the public bucket.'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1043 main pointing (F062/F158)
  release: First public commissioning release (bucket listing as on disk 2026-12-13; sibling F062/F158 compact cache)
viewer_data:
  export_pill: 'In program 1043 the only separated repeats are tile steps: a combined-latent bracket at 10-35 min elapsed and days-lag limits; within-date repeats are same-pointing and inseparable'
reproduce:
  command: 'sh findings/code/roman-1043-persistence-latent-measurement/run_all.sh'
  files:
  - path: findings/code/roman-1043-persistence-latent-measurement/run_all.sh
    label: 'Commands in the order they were run'
  - path: findings/code/roman-1043-persistence-latent-measurement/run_gated.sh
    label: 'Load-gated single-worker launcher (waits while 1-min load is at least 40, never starts at 48 or above)'
  - path: findings/code/roman-1043-persistence-latent-measurement/RULES.md
    label: 'Frozen dated rules (2026-12-13), written before any successor pixel flux was measured; two dated amendments (planted-proof header split; outlier-ratio clarification)'
  - path: findings/code/roman-1043-persistence-latent-measurement/00_inventory.py
    label: 'Exposure inventory for the 1043 F062/F158 main pointing (times, footprint centres)'
  - path: findings/code/roman-1043-persistence-latent-measurement/00b_displacements.py
    label: 'Matched-source pixel displacements for cross-filter steps, tile steps and cross-date returns (astrometry only)'
  - path: findings/code/roman-1043-persistence-latent-measurement/00c_longpairs.py
    label: 'Time-consecutive pairs with 30 min to 48 h gaps (astrometry only; completes the separated-pair census)'
  - path: findings/code/roman-1043-persistence-latent-measurement/00d_tiletimes.py
    label: 'All-filter exposure times for the five predecessor tiles (wfi01 schema metadata by range reads)'
  - path: findings/code/roman-1043-persistence-latent-measurement/02_select.py
    label: 'Pair and predecessor-target selection from the sibling compact L4 cache; per-detector displacements; successor xy caches'
  - path: findings/code/roman-1043-persistence-latent-measurement/03_measure.py
    label: 'Forced Level-2 aperture photometry at predecessor pixels, lags 1-2, shifted controls'
  - path: findings/code/roman-1043-persistence-latent-measurement/03b_planted.py
    label: 'Standalone planted-stamp proof of the aperture photometry'
  - path: findings/code/roman-1043-persistence-latent-measurement/04_fit.py
    label: 'Bracket estimators, bootstrap errors, detection gate, per-detector/per-pair/per-filter brackets, positive control, outlier gates, inventory tables'
  - path: findings/code/roman-1043-persistence-latent-measurement/05_outliers.py
    label: 'Same-sky (local catalogue affine interpolation) and Skydex-index vetting of latent outliers'
  - path: findings/code/roman-1043-persistence-latent-measurement/06_fig.py
    label: 'Bracket figure and pixel-stamp figure'
  - path: findings/code/roman-1043-persistence-latent-measurement/07_entry.py
    label: 'Generator of this entry'
  - path: findings/code/roman-1043-persistence-latent-measurement/calio.py
    label: 'HTTP range reader for Level-2 cal images (pattern copied from the published deep-field measurement)'
  - path: findings/code/roman-1043-persistence-latent-measurement/catread.py
    label: 'HTTP range reader for Level-4 catalogue schema metadata (pattern copied from the project LMC light-curve code)'
  - path: findings/assets/roman-1043-persistence-latent-measurement/persistence_1043.png
    label: 'Main figure: Sample-A brackets by predecessor brightness, centre medians by lag, per-pair and days-lag (Sample B) brackets, per-detector brackets'
  - path: findings/assets/roman-1043-persistence-latent-measurement/latent_stamps.png
    label: 'Pixel stamps for the six strongest clean Sample-A targets: predecessor, lag-1 centre, lag-1 shifted control, lag-2 centre'
  - path: findings/assets/roman-1043-persistence-latent-measurement/bracket_tables.txt
    label: 'Bracket tables with bootstrap errors, detection-gate outcomes, per-detector/per-pair/per-filter splits, controls'
  - path: findings/assets/roman-1043-persistence-latent-measurement/outliers_table.txt
    label: 'Frozen-gate latent outlier table with same-sky and Skydex checks'
  - path: findings/assets/roman-1043-persistence-latent-measurement/inventory_tables.txt
    label: 'Astrometry-only inventory tables: within-date repeat displacements, pair displacements, tile exposure times'
---

## Evidence

This entry is the program-1043 main-pointing counterpart to the published deep-field decay law for programs 1084 and 1049 (Skydex `roman-wfi-persistence-decay-law`, PR920) and to the LMC bracketed measurement (programs 1006/1018). It is restricted to the 1043 main pointing in epoch blocks E1-E3 and re-measures no PR920, LMC, Kepler-tile (1087), bulge (1054) or ecliptic (1020/1083) target or number. The Kepler-tile persistence folder (`keppersistence`) does not exist on the analysis host (glob-checked 2026-12-13); dedup there is by program/pointing and the Skydex index, and that limitation is stated here rather than assumed away.

The central inventory finding shapes everything below: in program 1043, four repeats per filter at 82 s cadence are taken at the same pointing (matched-source median displacements at most about 2.5 px over 145 consecutive pairs; cross-filter steps within a tile 0.8-3.5 px; most cross-date returns at most about 1 px). A latent at the predecessor pixel in such a successor sits under its own star, so - following PR920's exclusion of same-pointing repeats - no same-pointing latent flux is claimed. Separated repeats exist only at tile steps: three within-date steps at 34.5-35.1 min start-to-start with displacements of hundreds of pixels, and three cross-date jumps within epoch blocks at 3.4-6.8 days. Epoch-block boundaries return to the same pixel and give no separated pair. The elapsed-time bracket for Sample A is stated wherever its numbers appear: 35 min since the F158 predecessor exposure, but the pixel was re-illuminated at the same pointing by the intervening tile-A filters (F184 66.41 s, F146 60.09 s, F087 and F213 66.41 s), the last tile-A exposure (F213 repeat 4) ending 8.5-9.7 min before the tile-B successor starts; the measured latent is therefore the combined decayed latent of the whole tile-A illumination sequence, bracketed between about 10-11 min (since last tile light) and 35 min (since the F158 block), and it is never presented as a clean single-exposure decay point.

The attached figure shows the Sample-A brackets by brightness, centre medians by lag, per-pair and days-lag brackets, and per-detector brackets; the stamp figure shows the strongest paired-difference fluctuations as diagnostics.

## Measured

- **Sample (frozen before measuring; dated rules in the bundle).** Sample A: three tile steps (E2 2026-10-18, E3 2026-11-11 and 2026-12-06; no E1 within-date step exists), predecessor last F158 repeat of tile A, successors the first two F062 exposures of tile B, all 18 detectors. Sample B: three cross-date tile jumps within epoch blocks (2026-09-21 to 09-28, 2026-10-18 tile A to 10-23, 2026-11-11 tile A to 11-15), same filter, 3.4-6.8 days, detector blocks rotating over all 18. 4284 predecessor targets (3024 Sample A, 1260 Sample B) from the sibling F062/F158 compact cache: psf_flux > 0, AB_psf bins below 15 to 21, isolated from brighter neighbours, caps per (pair, detector, bin) by seeded shuffle. Per-(pair, detector) matched displacements are hundreds of pixels or off-detector (no same-detector sky overlap); none is under 20 px. Contamination, DQ and symmetric-clean rules follow the frozen rules; predecessor brightness uses psf_flux and aper02_flux because the compact cache carries no kron_flux or aper04 columns.
- **Lag-1 brackets.** Sample A saturated AB<15 (n=385): centre median 20 nJy, shifted median 0 nJy, diff-of-medians 20 +/- 3 nJy (bootstrap), paired-diff median 18 nJy, symmetric-clean DOM 19 nJy (n=375). Saturated AB 15-16 / 16-17 / 17-18 DOMs are 10 +/- 3, 3 +/- 3 and -7 +/- 19 nJy with paired-diff medians 5, -0 and 1 nJy. Unsaturated control brackets, including AB 17-18 (paired-diff -6 nJy) and AB 20-21 (-2 nJy), are tabulated in bracket_tables.txt and calibrate the estimator bias at predecessor pixels in this field. 2 group(s) pass the frozen detection gate (A saturated AB<15, A saturated AB15-16); all other groups are bracketed limits, and Sample-A values carry the 10-35 min elapsed bracket and the cross-filter (F158 predecessor sequence to F062 successor) caveat.
- **Decay and the days bracket.** Within Sample A, lag 2 is the next F062 exposure of tile B, 82 s to 1.7 min after lag 1 at about 35 min elapsed since the F158 block (about 10-12 min since last tile-A light): AB<15 saturated raw centre medians are 20 nJy (lag 1, n=385) and 17 nJy (lag 2, n=388) against a lag-1 shifted median of 0 nJy; the corresponding lag2/lag1 ratios (centre medians minus the lag-1 shifted median, detected groups only) are 0.86 for AB<15 and 1.02 for AB15-16, i.e. no measurable decay over the 82 s - 1.7 min lag-1-to-lag-2 interval at this elapsed time, and no decay law is fitted across the 35 min and days samples. Sample B at 3.4-6.8 days gives saturated AB<18 DOMs of -2 +/- 4 nJy (F062, n=254) and -1 +/- 8 nJy (F158, n=224): days-lag brackets consistent with the latent having decayed below the aperture systematics at such lags, reported as limits and systematics diagnostics, never as decay points. Epoch-to-epoch lags here are days, and that bracket is the statement the data support.
- **Per-detector and per-pair splits.** Sample-A per-detector DOMs for saturated AB<18 (all 18 detectors, bootstrap errors in bracket_tables.txt) and per-pair DOMs (A1/A2/A3) are tabulated; no detector correction is recommended unless a detector is consistent across at least two pairs, and no such pattern is claimed beyond what the tables show. Sample A has a single cross-filter combination (tile-A sequence ending in F213 to F062 tile B, predecessor catalogue F158), so there is no per-filter Sample-A split to report; Sample-B per-filter brackets are in the tables.
- **Controls, planted proof, outliers.** Planted bright-star stamps are recovered with median ratio 1.016 (16-84%: 0.99-1.02, n=12), so the aperture code is not the limiting factor. Catalogue candidates at the latent pixel (within 1.5 px, aper02 S/N over 5, below the contamination threshold): Sample A 4/4 recovered over 3 sigma in paired-difference flux (median pixel/catalogue ratio 0.84; cross-filter, colour caveat applies), Sample B 3/3 (ratio 1.02). Under the frozen outlier gates (paired-difference flux over 5 sigma, over 8 times its group median, symmetric-clean, DQ- and displacement-clean), 38 targets are tabled in outliers_table.txt; each received a same-sky check (local affine sky position validated on the successor catalogue, then a 1 arcsec search in the predecessor and lag-2 catalogues over sampled detectors) and a Skydex-index check within 10 arcsec, and 21 rows are not classified as sky sources seen elsewhere. No row is claimed as a transient.

## Inferred

For program-1043 main-pointing work, the operational predecessor-pixel latent test has two distinct regimes. At same-pointing repeats (the 82 s repeats that dominate this program's cadence) a latent cannot be separated from its star by aperture photometry at all, and a faint source at a saturated star's pixel in the next repeat must not be attributed to or cleared of persistence from catalogue fluxes. At tile steps, where the star moves hundreds of pixels, the latent left by the whole tile-A illumination sequence is bracketed here at 10-35 min elapsed (last-light to F158-block), and at days lags it is bracketed by Sample B; interpolating a minutes-scale decay law (the PR920 sparse-field scale remains the best available estimate for a single-population latent) across those brackets is inference, not measurement, and no such interpolation is claimed as a result. A cleaner minutes-lag point is available in principle from the last tile-A exposure itself (F213 repeat 4 to tile-B F062, about 10 min start-to-start, no intervening illumination); it was left out of the frozen F062/F158-cache scope and is recorded as an open follow-up, not folded into these brackets after the fact. Nothing in this entry re-adjudicates any named source.

## Confidence

Confidence is high in the inventory geometry (displacements measured directly from matched catalogue sources over all 145 within-date pairs and every long-gap consecutive pair, and tile illumination times from all-filter schema metadata). Confidence in the bracket values is set by the bootstrap errors and by the agreement (or not) of the two estimators and the symmetric-clean subset, group by group in bracket_tables.txt; where the estimators or the symmetric-clean subset disagree beyond the bootstrap errors the entry reports a bracket, not a latent flux. The planted proof validates the aperture code to a few per cent in median ratio. The cross-filter nature of Sample A (predecessor catalogue F158, successor images F062, intervening filters F184/F146/F087/F213) is a stated caveat on every Sample-A number: colours of the latent carriers are not measured here.

## Left out

- Same-pointing repeat latents (Sample C): quantified by the displacement tables only; no flux claimed, by design, because the star occupies the latent pixel.
- A clean single-exposure minutes-lag latent from the last tile-A exposure (F213 repeat 4) to tile B at about 10 min, and any predecessor pair in filters other than the F062/F158 compact cache: outside the frozen scope (see Open questions).
- A decay law in elapsed time: the samples sit at about 10-35 min (combined sequence) and at 3.4-6.8 days (bracket); no power-law or exponential fit across them is attempted.
- Predecessor peak-pixel fluence (saturation is proxied by the catalogue flag and psf_flux, as in PR920), kron/aper04-based ratios (columns absent from the compact cache), and Level-1 ramp analysis of trap capture or release.
- The working row-level measurement table is not bundled; the scripts rebuild it from the public bucket and the sibling compact cache.

## Open questions

- The F213-last-exposure tile-step pair (about 10 min start-to-start, no intervening illumination) would give the cleanest short-elapsed 1043 latent point; measuring it from the F213 public catalogues is the natural follow-up to the bracket frozen here.
- Does the combined tile-sequence latent depend on the intervening filter sequence (fluence in F184/F146/F087/F213, including the 60.09 s F146 block) beyond the elapsed bracket stated here?
- PSF-fitting photometry with neighbour masking at predecessor pixels could extend the required latent test to same-pointing repeats; the displacement tables here define where that test is and is not separable.

## Reproduce

The attached code bundle contains the dated frozen rules (with two dated amendments), the astrometry/times inventories, the pair and target selection from the sibling F062/F158 compact cache, the Level-2 range-read forced photometry with its planted-stamp proof, the bracket fits, the outlier vetting, the figure scripts, and run_all.sh listing the commands in order. Level-2 images and the row-level measurement table are not bundled (the scripts rebuild them from the public bucket); the bracket tables, outlier table and inventory tables are attached as assets.
