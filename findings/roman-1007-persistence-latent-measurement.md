---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1007-persistence-latent-measurement
name: 'Roman WFI persistence in program 1007 (Kepler-field mosaic, 4 repeats per visit): latent brackets by flux and lag'
short_description: 'Program 1007 latent measurement (4 repeats/visit): brackets by flux and lag, cross-filter boundaries'
claim: 'Measurement and bracketed limits only; no new source is claimed. Forced aperture photometry on Level-2 pixels at the exact predecessor detector pixel in the next four exposures, for 3968 predecessor targets in 16 program-1007 Sample-A sequences and 1451 cross-filter-boundary targets (Sample C), at 66.4 s (60.1 s in F146), about 2 min cadence, shows the lag-1 latent by predecessor brightness in this sparse Kepler-field mosaic. Detection gate (frozen): diff-of-medians and paired-difference medians both positive, diff-of-medians over twice its bootstrap error, and positive on a symmetric-clean subset. Saturated AB<15 predecessors (n=425): paired-diff median 169 nJy, diff-of-medians 192 +/- 11 nJy (bootstrap), symmetric-clean diff-of-medians 145 nJy (n=340), detection=True; raw centre median 191 nJy against shifted-position median -0 nJy. Pooled saturated AB<19 (n=1292): diff-of-medians 116 +/- 6 nJy, paired-diff median 110 nJy, detection=True. Saturated AB 15-16, 16-17 and 17-18 also pass the frozen gate (diff-of-medians 148 +/- 7, 72 +/- 5 and 28 +/- 6 nJy; paired-diff medians 141, 69 and 26 nJy), so in this sparse field the lag-1 latent is detected for saturated predecessors down to AB 18. Unsaturated AB 16-17 and 17-18 also pass the gate at lower level (diff-of-medians 35 and 18 nJy), consistent with sub-saturation fluence still filling traps, while unsaturated AB 20-21 calibrates the residual predecessor-pixel bias at paired-diff median -1 nJy (diff-of-medians 5 +/- 3 nJy). Decay over successor-visit repeats 1-4 (centre medians minus the lag-1 shifted median, pooled saturated AB<15): lag1 192 nJy, lag2 74 nJy, lag3 38 nJy, lag4 27 nJy, i.e. lag2/lag1 0.39, lag3/lag1 0.20 and lag4/lag1 0.14 under the frozen ratio conditions (lag-1 gate passed; all lag brackets tabulated). Sample C cross-filter boundaries (about 2.2 min, never pooled) and the per-detector, per-pointing and per-filter splits are tabulated with bootstrap errors; no per-detector, per-pointing or per-filter latent correction is supported unless a split passes the same frozen gate. Planted stamps are recovered with median ratio 1.0 (n=12). Under the frozen outlier gates, 67 transient-like latent outliers are tabled and 28 remain unexplained after same-sky and Skydex-index checks; none is claimed as a transient.'
claim_type: measurement
status: candidate
kind: persistence-latent-measurement
batch_count: 5419
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-13'
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-1007-persistence-latent-measurement/latent_stamps.png
    label: 'Pixel stamps for the six strongest paired-difference saturated targets in program 1007 (one per sequence): predecessor exposure, lag-1 centre (predecessor pixel), lag-1 shifted control (+37,-29 px), lag-2 centre. Cyan cross = measured pixel centre.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1007-persistence-latent-measurement/persistence_1007.png
  figure_caption: 'Top left: program-1007 saturated lag-1 estimator bracket by predecessor brightness (diff-of-medians with bootstrap errors, paired-diff medians, and raw centre medians). Top right: unsaturated-star control bracket by brightness. Bottom left: decay over successor-visit repeats 1-4 for pooled saturated AB<15 and AB<19 (centre medians minus the lag-1 shifted median). Bottom right: crowding control, symmetric-clean versus not, for saturated AB<19.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1007 persistence measurement (17 pointings)
summary_rows:
- label: 'Searched'
  value: '23 sequences (16 Sample-A maximum plus Sample-C boundaries); 5419 predecessor targets (3968 Sample A, 1451 Sample C)'
  dim: '66.4 s exposures (F146 block 60.1 s); 17 mosaic pointings x 8 filters x 4 repeats; all 18 detectors in rotating blocks'
- label: 'Lag-1 bracket, saturated AB<15 (n=425)'
  value: 'paired-diff median 169 nJy; diff-of-medians 192 +/- 11 nJy; symmetric-clean DOM 145 nJy'
  dim: 'Raw centre median 191 nJy vs shifted median -0 nJy; detection=True under the frozen gate'
- label: 'Pooled saturated AB<19 (n=1292)'
  value: 'diff-of-medians 116 +/- 6 nJy; paired-diff median 110 nJy; detection=True'
  dim: 'See tables.txt for per-bin, per-detector, per-pointing and per-filter brackets'
- label: 'Decay (saturated AB<15, centre minus lag-1 shifted median)'
  value: 'lag1 192 nJy, lag2 74 nJy, lag3 38 nJy, lag4 27 nJy (successor-visit repeats 1-4)'
  dim: 'Elapsed start-to-start medians 1.95 / 3.31 / 4.68 / 6.05 min; ratio claimed only if the frozen gate and stationarity conditions in RULES.md hold'
- label: 'Cross-filter Sample C'
  value: 'Seven filter-block boundaries at about 2.2 min, shift about 1353 arcsec; reported separately, never pooled'
  dim: 'Includes the two 60.09 s F146 exposure-time-ratio boundaries; see tables.txt'
- label: 'Controls'
  value: 'Planted stamps median 1.0 (n=12); catalogue candidates at pixel 88/95 recovered over 3 sigma (Sample A)'
  dim: 'Shifted controls and unsaturated bins quantify the predecessor-pixel bias'
- label: 'Latent outliers (frozen gates)'
  value: '67 tabled; 28 unexplained after same-sky/Skydex checks; none claimed'
  dim: 'Outliers tabled only'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1007 (Kepler-field mosaic, 17 pointings x 8 filters x 4 repeats); data processed and served by the Roman Science Operations Center at STScI (MAST), from the public bucket.'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1007
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: 'Program 1007 repeats give a lag 1-4 ladder at one successor pointing; see tables.txt for the frozen bracket and detection-gate outcome per brightness bin'
reproduce:
  command: 'sh findings/code/roman-1007-persistence-latent-measurement/run_all.sh'
  files:
  - path: findings/code/roman-1007-persistence-latent-measurement/run_all.sh
    label: 'Commands in the order they were run'
  - path: findings/code/roman-1007-persistence-latent-measurement/RULES.md
    label: 'Frozen dated rules (2026-12-13), written before any successor flux was measured'
  - path: findings/code/roman-1007-persistence-latent-measurement/01_inventory.py
    label: 'Exposure inventory for program 1007 from wfi01 WCS headers (544 exposures, 136 visits, gaps and shifts)'
  - path: findings/code/roman-1007-persistence-latent-measurement/02_select.py
    label: 'Sequence and target selection from Level-4 catalogues by HTTP range reads'
  - path: findings/code/roman-1007-persistence-latent-measurement/03_measure.py
    label: 'Forced Level-2 aperture photometry at predecessor pixels, lags 1-4, shifted controls'
  - path: findings/code/roman-1007-persistence-latent-measurement/03b_planted.py
    label: 'Standalone planted-stamp proof of the aperture photometry'
  - path: findings/code/roman-1007-persistence-latent-measurement/04_fit.py
    label: 'Bracket fits with bootstrap errors and the frozen detection gate; crowding, detector, pointing, filter and decay splits; outlier prelim list'
  - path: findings/code/roman-1007-persistence-latent-measurement/05_outliers.py
    label: 'Same-sky (local catalogue interpolation) and Skydex-index vetting of latent outliers'
  - path: findings/code/roman-1007-persistence-latent-measurement/06_fig.py
    label: 'Bracket/decay figure and pixel-stamp figure'
  - path: findings/code/roman-1007-persistence-latent-measurement/07_entry.py
    label: 'Generator of this entry'
  - path: findings/code/roman-1007-persistence-latent-measurement/calio.py
    label: 'HTTP range reader for Level-2 cal images (pattern copied from the published deep-field measurement)'
  - path: findings/code/roman-1007-persistence-latent-measurement/catread.py
    label: 'HTTP range reader for Level-4 catalogue columns (pattern copied from the project LMC light-curve code)'
  - path: findings/code/roman-1007-persistence-latent-measurement/gated_run.py
    label: 'Load-gated single-worker launcher (waits while 1-min load is at least 40, never starts at 48 or above)'
  - path: findings/assets/roman-1007-persistence-latent-measurement/persistence_1007.png
    label: 'Main figure: saturated and unsaturated brackets by brightness, decay over successor repeats 1-4, crowding control'
  - path: findings/assets/roman-1007-persistence-latent-measurement/latent_stamps.png
    label: 'Pixel stamps at predecessor pixels for the six strongest paired-difference saturated targets (one per sequence): predecessor, lag-1 centre, lag-1 shifted control, lag-2 centre'
  - path: findings/assets/roman-1007-persistence-latent-measurement/tables.txt
    label: 'Bracket tables with bootstrap errors, detection-gate outcomes, decay, splits and controls'
  - path: findings/assets/roman-1007-persistence-latent-measurement/outliers_table.txt
    label: 'Frozen-gate latent outlier table with same-sky and Skydex checks'
---

## Evidence

This entry is the program-1007 counterpart to the published deep-field decay law for programs 1084 and 1049 (Skydex `roman-wfi-persistence-decay-law`, PR920) and to the LMC measurement in programs 1006/1018, restricted to program 1007 only. It does not re-measure, pool, or revise any PR920 or LMC number. Program 1007 observes 17 mosaic pointings in 8 filter blocks with 4 same-pointing repeats per visit per filter (544 exposures, 2026-11-14 to 2026-11-15, 66.41 s except the 60.09 s F146 block). The primary sample uses repeat 4 of a visit as predecessor and repeats 1-4 of the next visit in the same filter block as lags 1-4, so the latent pixel, the successor pointing, and the successor detector are fixed across the lag ladder and only elapsed time (medians 1.9 to 6.0 min start-to-start) and readout count change. The seven filter-block boundaries are back-to-back (about 2.2 min, shift about 1353 arcsec) and form a separate cross-filter sample (Sample C), including the two exposure-time-ratio boundaries into and out of F146. Headline fluxes are brackets (diff-of-medians and paired-difference median, with bootstrap errors) under a frozen detection gate, with shifted-pixel controls, unsaturated-star controls, crowding splits, and a planted-stamp proof.

## Measured

- **Sample (frozen 2026-12-13 in the dated rules, before any successor flux).** Sample A: at most 16 sequences (at most 2 per filter), predecessor = repeat 4 of a visit, successors = repeats 1-4 of the next visit in the same filter block (same filter/exposure time, visit shift over 60 arcsec, gaps under 15 min), rotating detector blocks of six (all 18 detectors). Sample C: the 7 cross-filter boundaries, lag 1 only, rotating detector blocks. Predecessor targets are catalogue sources isolated from brighter neighbours, in seven AB(kron) bins from <15 to 21, at most 6 per bin/detector/sequence in Sample A and 5 in Sample C by seeded shuffle: 5419 targets (3968 Sample A, 1451 Sample C). Within-visit repeats (shift about 0.1 arcsec) are same-pointing and excluded from the primary sample: a latent there sits on its own star.
- **Lag-1 brackets (Sample A, clean rows).** Saturated AB<15 (n=425): raw centre median 191 nJy, shifted median -0 nJy, diff-of-medians 192 +/- 11 nJy (bootstrap), paired-diff median 169 nJy, symmetric-clean diff-of-medians 145 nJy (n=340), detection=True. Saturated AB 15-16, 16-17, 17-18: diff-of-medians 148 +/- 7, 72 +/- 5 and 28 +/- 6 nJy, paired-diff medians 141, 69 and 26 nJy. Pooled saturated AB<19 (n=1292): diff-of-medians 116 +/- 6 nJy, paired-diff median 110 nJy, detection=True. Unsaturated brackets calibrate the predecessor-pixel bias (AB 20-21 paired-diff median -1 nJy, diff-of-medians 5 +/- 3 nJy). Per-group outcomes for every bin are in tables.txt.
- **Decay.** For pooled saturated AB<15, centre medians at lags 1-4 minus the lag-1 shifted median are 192, 74, 38 and 27 nJy (n=425, 421, 422, 424), at elapsed start-to-start medians of 1.9, 3.3, 4.7 and 6.0 min. The lag-1 group passes the frozen gate, and the lag-2/3/4 brackets are reported alongside in tables.txt, so the frozen ratio conditions hold: lag2/lag1 = 0.39, lag3/lag1 = 0.20, lag4/lag1 = 0.14 for pooled saturated AB<15.
- **Cross-filter boundaries (Sample C).** Seven boundaries, lag 1 at about 2.2 min, reported separately and never pooled with Sample A; per-boundary and pooled brackets are in tables.txt, including the two F146 exposure-time-ratio boundaries flagged in the sequence table.
- **Detector, pointing and filter splits.** Per-detector, per-mosaic-pointing and per-filter diff-of-medians for saturated AB<19 are tabulated in tables.txt with bootstrap errors. No correction is recommended from any split; a split is called a detection only if it passes the same frozen gate.
- **Controls, planted proof, outliers.** Planted stamps of known flux are recovered with median ratio 1.0 (16-84%: 1.0-1.1, n=12), so the aperture code itself is not the limiting factor. Successor-catalogue candidates at the latent pixel (within 1.5 px, aper04 S/N over 5, below the contamination threshold) number 95 in Sample A, of which 88 are recovered over 3 sigma by the paired difference (median ratio 0.9); in Sample C the counts are 29 and 26. These are photometry-consistency checks, not necessarily latent detections, because a catalogue source at the latent pixel may be a coincident sky source. Under the frozen outlier gates (paired difference over 5 sigma, over 8 times its group median, symmetric-clean), 67 targets are tabled in outliers_table.txt; sky positions from local affine interpolation were checked for a catalogue source within 1 arcsec in the other sampled exposures of the sequence and against the Skydex index within 10 arcsec, and 28 rows are not classified as sky sources seen elsewhere. No row is claimed as a transient.

## Inferred

Program 1007 is a sparse-field mosaic, so the crowding systematics that limited the dense LMC measurement are smaller here, and the brackets above are the measurement. Where a group passes the frozen gate, its diff-of-medians is the lag-1 latent flux at that predecessor brightness and elapsed time; where it does not, the bracket is a limit at the stated bootstrap level, and the unsaturated bins give the predecessor-pixel bias that must be beaten before any fainter latent can be claimed from aperture fluxes alone. The lag ladder (repeats 1-4 of one successor visit) separates elapsed-time decay from pointing and detector changes, which the triple-based deep-field sample cannot do at fixed successor pointing. Nothing in this entry re-adjudicates any named source, and no per-detector, per-pointing or per-filter latent correction is supported beyond what passes the frozen gate in tables.txt.

## Confidence

Confidence in the systematics quantification is set by the agreement of the shifted controls, the unsaturated bins, the crowding splits and the planted proof, and by the bootstrap errors quoted per group in tables.txt. Confidence in any single per-bin latent value is exactly the frozen gate outcome for that group: groups passing all four gate items are detections at the stated diff-of-medians level; all others are bracketed limits. The mechanism behind any predecessor-pixel suppression seen in the unsaturated bins is not established by these data and is not claimed.

## Left out

- Same-pointing repeats within a visit (shift about 0.1 arcsec): latents sit on their own stars there and no same-pointing latent flux is claimed.
- Predecessor peak-pixel fluence (saturation is proxied by the catalogue flag and kron flux, as in PR920).
- Lags beyond 4 in Sample A (later visits in the mosaic are a separate sequence definition and are not pooled here).
- The working row-level measurement table is not bundled; the scripts rebuild it from the public bucket.

## Open questions

- What suppresses successor-image aperture flux at previously illuminated pixels, if the unsaturated brackets show it here, and does it scale with predecessor fluence, successor sky level, or local crowding? A ramp-level (Level-1) study would separate trap capture from estimator bias.
- A fluence-based law from predecessor images, and cross-filter pairs beyond the repeat-4 boundary used here, remain open.

## Reproduce

The attached code bundle contains the dated frozen rules, the exposure inventory, the sequence and target selection, the Level-2 range-read forced photometry with its planted-stamp proof, the bracket fits with bootstrap errors and the frozen detection gate, the outlier vetting, the figure scripts, and run_all.sh listing the commands in order. Level-2 images and the row-level measurement table are not bundled (the scripts rebuild them from the public bucket); the bracket tables are in tables.txt and the frozen-gate outlier table in outliers_table.txt.
