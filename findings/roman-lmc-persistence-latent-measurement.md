---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-lmc-persistence-latent-measurement
name: 'Roman WFI persistence in the LMC fields (programs 1006 and 1018): a crowding-limited bracketed measurement at 66 s'
short_description: 'LMC 1006/1018 latent measurement at 66 s: crowding-limited brackets, sparse-field limit under 10 nJy at 10.7 min'
claim: 'Measurement and bracketed limits only; no new source is claimed. Forced aperture photometry on Level-2 pixels at the exact predecessor detector pixel in the next one to three exposures, for 4855 predecessor targets in 12 program-1006 quadruples (8 filters, 66.4 s exposures, 60.1 s for F146, about 2 min cadence) and 1176 program-1018 targets at a tile jump and a 12.0-day successor, shows that in these dense LMC fields the 66 s latent is below the crowding systematics of aperture photometry. No predecessor group passes the frozen detection gate (Amendment A2: diff-of-medians and paired-difference medians both positive, diff-of-medians over twice its bootstrap error, and positive on a symmetric-clean subset). For saturated AB<15 predecessors the lag-1 bracket is paired-diff median 58 nJy, diff-of-medians -12 +/- 51 nJy (bootstrap) and symmetric-clean diff-of-medians 106 nJy (n=291), with raw centre median 313 nJy against a shifted-position median of 325 nJy: consistent with a tens-of-nJy latent of the size expected by scaling the published 297 s/60 s deep-field law to 66 s fluence, but not a detection in these data. Saturated AB 15-16, 16-17 and 17-18 brackets are centred at or below zero (paired-diff medians -109, -188 and -181 nJy), and unsaturated predecessors show the same negative paired-difference bias (for example AB 20-21 paired-diff median -227 nJy), demonstrating a predecessor-pixel suppression of order 100-200 nJy in aperture sums in dense fields that no estimator here removes. The clean measurement is the sparse-field program-1018 tile jump: at 10.7 min start-to-start (exposure-time ratio 0.29, reported separately), saturated AB<19 predecessors give diff-of-medians -0.3 +/- 5.0 nJy (n=277), i.e. a lag-1-equivalent latent below about 10 nJy at that elapsed time, while the 12.0-day control successor is a dense LMC field and is crowding-dominated (raw centre median 71 nJy, paired-diff median -321 nJy) and is used only as a systematics diagnostic. Planted stamps are recovered with median ratio 1.001 (n=12). Under the frozen outlier gates as amended (symmetric-clean), 338 transient-like latent outliers are tabled and 27 remain unexplained after same-sky and Skydex-index checks; none is claimed as a transient, and no per-detector or per-filter latent correction is supported by these data.'
claim_type: measurement
status: candidate
kind: lmc-persistence-latent-measurement
batch_count: 6031
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-13'
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-lmc-persistence-latent-measurement/latent_stamps.png
    label: 'Pixel stamps for the six strongest paired-difference saturated targets in program 1006 (one per quadruple): predecessor exposure, lag-1 centre (predecessor pixel), lag-1 shifted control (+37,-29 px), lag-2 centre. Cyan cross = measured pixel centre. These are the largest centre-minus-shifted fluctuations, shown as diagnostics in a crowded field, not as latent detections.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-lmc-persistence-latent-measurement/persistence_lmc.png
  figure_caption: 'Top left: program-1006 saturated lag-1 estimator bracket by predecessor brightness (diff-of-medians with bootstrap errors, paired-diff medians, and raw centre medians). Top right: AB<15 saturated raw centre medians by lag against the lag-1 shifted median. Bottom left: per-filter diff-of-medians for AB<15 saturated predecessors. Bottom right: sparse-field program-1018 tile-jump brackets by brightness (10.7 min, exposure-time ratio 0.29).'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1006
- Roman WFI program 1018
summary_rows:
- label: 'Searched'
  value: '12 program-1006 quadruples (8 filters) + 1018 tile jump (10.7 min) and 12.0-day control; 6031 predecessor targets'
  dim: '66.4 s exposures (F146 block 60.1 s); shifts over 60 arcsec per step in program 1006; all 18 detectors in rotating blocks'
- label: 'Lag-1 bracket, saturated AB<15 (n=466)'
  value: 'paired-diff median 58 nJy; diff-of-medians -12 +/- 51 nJy; symmetric-clean DOM 106 nJy'
  dim: 'Raw centre median 313 nJy vs shifted median 325 nJy; no group passes the Amendment-A2 detection gate'
- label: 'Other groups'
  value: 'Saturated AB 15-18 and all unsaturated brackets centred at or below zero; unsaturated paired-diff medians reach -227 nJy (AB 20-21)'
  dim: 'Predecessor-pixel suppression of order 100-200 nJy in dense-field aperture sums; see tables'
- label: 'Decay (AB<15 saturated, raw centre medians)'
  value: '312 nJy (lag 1), 167 (lag 2), 149 (lag 3) against a lag-1 shift-mean median of 325 nJy'
  dim: 'Lag-to-lag bias is not stationary enough to convert this into a decay ratio; none is claimed'
- label: 'Sparse-field limit (1018 tile jump)'
  value: 'Saturated AB<19 diff-of-medians -0.3 +/- 5.0 nJy (n=277): latent below about 10 nJy at 10.7 min'
  dim: 'Exposure-time ratio 0.29, reported separately; 12.0-day dense successor is crowding-dominated'
- label: 'Controls'
  value: 'Planted stamps median 1.001 (n=12); catalogue candidates at pixel 45/53 recovered over 3 sigma in corrected flux (mostly coincident sky sources in dense fields)'
  dim: 'Shifted controls and unsaturated bins quantify the crowding systematics'
- label: 'Latent outliers (frozen gates, as amended)'
  value: '338 tabled; 27 unexplained after same-sky/Skydex checks; none claimed'
  dim: 'Outliers tabled only; in dense fields most are crowding/neighbour-wing fluctuations'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning programs 1006 (LMC scan, 8 filters) and 1018 (LMC F146 stare); data processed and served by the Roman Science Operations Center at STScI (MAST), from the public bucket.'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
data:
  survey: Roman Space Telescope WFI commissioning data, programs 1006 and 1018
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: 'In dense LMC fields at 66 s, aperture photometry at predecessor pixels is crowding-limited at the 100-200 nJy level; the sparse-field 1018 jump limits the 10.7-min latent below about 13 nJy'
reproduce:
  command: 'sh findings/code/roman-lmc-persistence-latent-measurement/run_all.sh'
  files:
  - path: findings/code/roman-lmc-persistence-latent-measurement/run_all.sh
    label: 'Commands in the order they were run'
  - path: findings/code/roman-lmc-persistence-latent-measurement/run_gated.sh
    label: 'Load-gated single-worker launcher (waits while 1-min load is at least 40, never starts at 48 or above)'
  - path: findings/code/roman-lmc-persistence-latent-measurement/RULES.md
    label: 'Frozen dated rules (2026-12-13) with Amendments A1-A2, written before the fits they govern'
  - path: findings/code/roman-lmc-persistence-latent-measurement/01_inventory.py
    label: 'Exposure inventory for programs 1018 and 1006 (pointings, gaps, shifts)'
  - path: findings/code/roman-lmc-persistence-latent-measurement/02_select.py
    label: 'Quadruple and target selection from Level-4 catalogues by HTTP range reads'
  - path: findings/code/roman-lmc-persistence-latent-measurement/03_measure.py
    label: 'Forced Level-2 aperture photometry at predecessor pixels, lags 1-3, shifted controls'
  - path: findings/code/roman-lmc-persistence-latent-measurement/03b_planted.py
    label: 'Standalone planted-stamp proof of the aperture photometry'
  - path: findings/code/roman-lmc-persistence-latent-measurement/04_fit.py
    label: 'First (Amendment A1) corrected-flux fits; retained as the diagnostic record of the dense-field bias'
  - path: findings/code/roman-lmc-persistence-latent-measurement/04b_bracket.py
    label: 'Bracket estimators, bootstrap errors, detection gate, per-detector/per-filter brackets (Amendment A2)'
  - path: findings/code/roman-lmc-persistence-latent-measurement/05_outliers.py
    label: 'Same-sky (local catalogue interpolation) and Skydex-index vetting of latent outliers'
  - path: findings/code/roman-lmc-persistence-latent-measurement/06_fig.py
    label: 'Bracket figure and pixel-stamp figure'
  - path: findings/code/roman-lmc-persistence-latent-measurement/07_entry.py
    label: 'Generator of this entry'
  - path: findings/code/roman-lmc-persistence-latent-measurement/calio.py
    label: 'HTTP range reader for Level-2 cal images (pattern copied from the published deep-field measurement)'
  - path: findings/code/roman-lmc-persistence-latent-measurement/catread.py
    label: 'HTTP range reader for Level-4 catalogue columns (pattern copied from the project LMC light-curve code)'
  - path: findings/assets/roman-lmc-persistence-latent-measurement/persistence_lmc.png
    label: 'Main figure: estimator brackets by brightness, AB<15 centre medians by lag, per-filter brackets, sparse-field tile-jump brackets'
  - path: findings/assets/roman-lmc-persistence-latent-measurement/latent_stamps.png
    label: 'Pixel stamps at predecessor pixels for the six strongest paired-difference saturated targets in program 1006'
  - path: findings/assets/roman-lmc-persistence-latent-measurement/tables.txt
    label: 'Amendment-A1 diagnostic tables (raw and corrected medians)'
  - path: findings/assets/roman-lmc-persistence-latent-measurement/bracket_tables.txt
    label: 'Amendment-A2 bracket tables with bootstrap errors and the detection-gate outcomes'
  - path: findings/assets/roman-lmc-persistence-latent-measurement/outliers_table.txt
    label: 'Frozen-gate latent outlier table with same-sky and Skydex checks'
---

## Evidence

This entry is the LMC-field counterpart to the published deep-field decay law for programs 1084 and 1049 (Skydex `roman-wfi-persistence-decay-law`, PR920), restricted to programs 1006 and 1018 and measuring the 66 s regime in dense fields. It does not re-measure, pool, or revise any PR920 number. Its main result is negative in a specific and useful way: the aperture-photometry method that measures tens-of-nJy latents cleanly in sparse deep fields does not isolate a latent in the crowded LMC bar at 66 s, because crowding and a predecessor-pixel suppression bias aperture fluxes at the 100-200 nJy level in estimator-dependent directions. The entry therefore reports bracketed limits per predecessor group, a clean sparse-field limit from the program-1018 tile jump, and a quantified systematics budget that other LMC analyses can use when applying the required predecessor-pixel latent test.

The attached figure shows the bracket by predecessor brightness, the AB<15 centre medians by lag, the per-filter brackets for AB<15 saturated predecessors, and the sparse-field tile-jump brackets. The stamp figure shows the strongest paired-difference fluctuations as diagnostics.

## Measured

- **Sample (frozen before measuring, dated rules and amendments in the bundle).** Program 1006: twelve non-overlapping quadruples of four consecutive exposures (same filter, exposure times equal within 2%, gaps under 15 min, pointing shifts over 60 arcsec per step), at most two per filter across F213, F062, F106, F129, F158, F184, F146 (60.1 s) and F087, in rotating detector blocks of six (all 18 detectors including wfi06). Program 1018: the tile jump from the last date-A exposure to the single stray-pointing exposure 10.7 min later (exposure-time ratio 0.29, all 18 detectors, reported separately), the same stray exposure to the first date-B exposure 12.0 days later, and a catalogue-only drift measurement for the same-pointing stare. Predecessor targets are catalogue sources isolated from brighter neighbours, in seven AB(kron) bins from <15 to 21, at most 10 per bin/detector/quadruple in program 1006 and 5 in program 1018 by seeded shuffle: 6031 targets (4855 in program 1006). Contamination and DQ exclusions follow the frozen rules.
- **Measurement and Amendment A1.** Level-2 data and DQ are read by HTTP range requests (nothing written to disk). Aperture radius 1.818 px (aper02 equivalent) at the exact predecessor pixel, with a 0.4 arcsec aperture also recorded. The frozen median-sky estimator was found from its own shifted controls to be biased high by about 150-200 nJy in these dense fields (sparse-field successor: about 0), so Amendment A1 changed the sky to a clipped annulus mean and made the headline flux the per-target paired difference centre minus mean shifted controls; the median-sky measurements are retained in the working folder as a diagnostic and no headline number uses them. Amendment A2 then replaced single-estimator headlines with the bracket and detection gate described in the claim, after the Amendment-A1 fits showed the paired difference itself biased low by 100-200 nJy for most groups including unsaturated predecessors. Both amendments are dated in RULES.md with what had been seen when each was made; no sample or measurement changed after freezing.
- **Lag-1 brackets (program 1006, clean rows).** Saturated AB<15 (n=466): raw centre median 313 nJy, shifted median 325 nJy, diff-of-medians -12 +/- 51 nJy (bootstrap), paired-diff median 58 nJy, symmetric-clean diff-of-medians 106 nJy (n=291). Saturated AB 15-16, 16-17, 17-18: diff-of-medians -87 +/- 44, -176 +/- 54 and -113 +/- 113 nJy, paired-diff medians -109, -188 and -181 nJy. No saturated targets carry the saturation flag at AB 18-19 or fainter in program 1006 (the flag onset is filter-dependent; in F213 it sets in only below AB 16). Unsaturated brackets are centred at or below zero in every bin, most extremely AB 20-21 (paired-diff median -227 nJy, diff-of-medians -231 +/- 40 nJy), which calibrates the predecessor-pixel suppression that biases the paired difference. No group passes the Amendment-A2 detection gate.
- **Decay.** For AB<15 saturated predecessors the raw centre medians by lag are 312 nJy (lag 1, n=474), 167 (lag 2) and 149 (lag 3), against a lag-1 shifted-position median of 325 nJy for the same group. The lag-1 centre median sits about 145 nJy above the lag-2 median, but the bias level at the predecessor pixel is not stationary between lags (lag-2/3 centre medians lie well below the lag-1 shifted median), so no lag-2/lag-1 ratio is claimed from these data. Elapsed-time leverage instead comes from program 1018: the sparse tile-jump successor at 10.7 min gives saturated AB<19 diff-of-medians -0.3 +/- 5.0 nJy (paired-diff median -2.4 nJy, n=277), and the 12.0-day successor is crowding-dominated (raw centre median 71 nJy, paired-diff median -321 nJy for saturated AB<19) and is reported only as a systematics diagnostic.
- **Filter and detector splits.** Per-filter diff-of-medians for AB<15 saturated predecessors (bootstrap errors in bracket_tables.txt) range from -905 to 201 nJy with errors of 60-800 nJy; per-detector values (all 18, n=14-37 each) are likewise consistent with zero within their large bootstrap errors. No per-detector or per-filter latent correction is supported; the splits are tabulated so that the absence is documented, not fitted.
- **Program 1018 same-pointing stare.** The 865 F146 exposures are a same-pointing stare, so a latent sits on its own star at lag 1 and cannot be separated there (only the tile jump is used for program-1018 pixel photometry). The catalogue drift measurement (tables.txt T10) gives median star-pixel displacements on date A reaching about 11 px (wfi01), 48 px (wfi09) and 52 px (wfi18) by lag 215 (about 7 h), with about 2-9 px already by lag 21 (40 min) depending on detector; latents from individual exposures are therefore smeared along the drift track under the star's own PSF wings in the stare, and no same-pointing latent flux is claimed.
- **Controls, planted proof, outliers.** Planted stamps of known flux are recovered with median ratio 1.001 (16-84%: 1.00-1.02, n=12), so the aperture code itself is not the limiting factor. Successor-catalogue candidates at the latent pixel (within 2.5 px, aper04 S/N over 5, below the contamination threshold) number 53 in program 1006, of which 45 are recovered over 3 sigma in corrected flux (median ratio 0.74); in dense fields these are mostly coincident sky sources, so this is a photometry-consistency check, not latent recovery, and the sparse program-1018 successor has no such candidates at these fluxes. Under the frozen outlier gates as amended in Amendment A2 (corrected flux over 5 sigma, over 8 times its group median, and symmetric-clean), 338 targets are tabled in outliers_table.txt; sky positions for the same-sky check were derived by local affine interpolation from successor catalogue sources (validated median error 0.023 arcsec on the first successor catalogue), each row was checked for a catalogue source within 1 arcsec in the other sampled exposures of its quadruple and against the Skydex index within 10 arcsec, and 27 rows are not classified as sky sources seen elsewhere. No row is claimed as a transient.

## Inferred

For LMC-field work at 66 s, the operational predecessor-pixel check cannot be applied at the tens-of-nJy level with aperture photometry in the dense bar: centre fluxes carry crowding biases of order +150-300 nJy (raw) and predecessor-pixel suppression of order 100-200 nJy (paired difference), both estimator-dependent and both demonstrated here by the shifted controls, the unsaturated bins, and the 12-day dense control. A claimed faint source within a few pixels of a saturated predecessor pixel in programs 1006/1018 therefore cannot be attributed to, or cleared of, a latent at the 30-100 nJy level (the PR920 sparse-field scale, which remains the best available estimate for the latent itself) from catalogue or aperture fluxes alone; pixel-level PSF fitting with neighbour masking, or a sparse subfield like the program-1018 tile-jump successor, is needed. The AB<15 saturated bracket is consistent with a lag-1 latent of order tens of nJy at 66 s (paired-diff median 58 nJy), and the sparse-field limit at 10.7 min (below about 10 nJy for saturated AB<19) is consistent with decay over that interval, but neither constitutes a detection under the frozen gate and no decay ratio is measured here. Nothing in this entry re-adjudicates any named source.

## Confidence

Confidence is moderate in the systematics quantification itself (the bias is seen independently in shifted controls, unsaturated bins, the 12-day dense control, and the estimator spread, and the photometry code is verified by planted stamps to 0.1% in median ratio) and in the sparse-field program-1018 limit (bootstrap error about 5 nJy on the saturated AB<19 diff-of-medians). Confidence in any per-bin latent value in program 1006 is low: bootstrap errors are 40-120 nJy for the main bins and larger for detector/filter splits, and the two estimators disagree by up to about 200 nJy. The mechanism of the predecessor-pixel suppression (trap capture during the successor integration is a candidate) is not established by these data and is not claimed.

## Left out

- A detection-level latent law per brightness, detector, or filter in the dense program-1006/1018 fields at 66 s: attempted under frozen rules and amendments, and shown to be crowding-limited; the brackets and limits above are the result.
- Same-pointing repeats in program 1018 (all but the tile jump), quantified only by the drift table, with no same-pointing latent flux claimed.
- Cross-filter predecessor/successor pairs as a headline law (the primary sample is same-filter quadruples; filter-change boundaries were not measured as primary pairs).
- Predecessor peak-pixel fluence (saturation is proxied by the catalogue flag and kron flux, as in PR920).
- The working row-level measurement table is not bundled; the scripts rebuild it from the public bucket. The median-sky (pre-Amendment-A1) measurements are kept in the working folder only and are not bundled.

## Open questions

- What suppresses successor-image aperture flux at previously illuminated pixels in dense fields, and does it scale with predecessor fluence, successor sky level, or local crowding? A ramp-level (Level-1) study or a sparse-field control with matched fluence would separate trap capture from crowding estimator bias.
- PSF-fitting photometry with simultaneous neighbour subtraction at predecessor pixels, instead of aperture sums, could recover the tens-of-nJy latent in the LMC bar; the bracket tables here define the systematics it must beat.
- A fluence-based law from predecessor images, and cross-filter pairs at the program-1006 filter-change boundaries, remain open in these fields as in PR920.

## Reproduce

The attached code bundle contains the dated frozen rules with Amendments A1-A2, the exposure inventory, the quadruple and target selection, the Level-2 range-read forced photometry with its planted-stamp proof, the Amendment-A1 diagnostic fits, the Amendment-A2 bracket fits with bootstrap errors, the outlier vetting, the figure scripts, and run_all.sh listing the commands in order. Level-2 images and the row-level measurement table are not bundled (the scripts rebuild them from the public bucket); the Amendment-A1 tables are in tables.txt, the bracket tables in bracket_tables.txt, and the frozen-gate outlier table in outliers_table.txt.
