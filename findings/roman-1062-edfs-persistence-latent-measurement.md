---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1062-edfs-persistence-latent-measurement
name: 'Roman WFI persistence in program 1062 (EDFS): accumulated latent fractions per lag in same-pointing repeat visits'
short_description: 'Program 1062 (EDFS) persistence: accumulated latent fractions per lag; one frozen control gate fails'
claim: 'Measurement only; no new source is claimed. Forced aperture photometry on Level-2 pixels at the exact predecessor detector pixel for 30472 predecessor targets in program 1062 (EDFS; 24 qualifying consecutive same-filter exposure pairs on 2026-09-29 and 2026-10-11; exposure times 306.76 s for F062/F087/F106/F129/F158 and 407.96 s for F184; all 18 detectors per pair), measured under rules frozen before any successor pixel flux was read. Program 1062 has no mosaic dither triples: each pointing is repeated twice at the same position (shift under 0.05 arcsec) before a 1509-1514 arcsec step, so the predecessor pixel is illuminated twice and the measured lag-1 latent is the accumulated fraction R1* = f1 + f2 (and lag-2 R2* = f2 + f3) in predecessor kron units; the single-illumination fractions are reported as inferred using the published 1084 decay shape. Saturated (catalogue flag) AB<=19 predecessors: lag-1 accumulated fraction R1* = 2.65e-05 +- 8.90e-07 (weighted mean; median 1.21e-04, n=10098), lag-2 R2* = 8.35e-06 +- 3.39e-07 (median 2.58e-05, n=10817); operational decay R2*/R1* = 3.15e-01 pooled and 0.267 paired, matching the 0.275 predicted by the frozen accumulation model from the published decay shape. Per-tier saturated lag-1 median fluxes are 131.8, 129.2, 107.9, 61.5 and 33.7 nJy at AB <15, 15-16, 16-17, 17-18 and 18-19, that is 1.12 to 1.36 times the published single-illumination 1084 values (97, 100, 82, 48, 30 nJy; stated, not re-measured), consistent with the predicted accumulation factor of about 1.2; the inferred single-illumination fractions are f1 = 2.15e-05 and f2 = 5.06e-06 (published: 1084 at 297 s f1 = 1.15e-4, 1049 at 60 s 4.7e-5 for saturated AB 16-18). Far-lag nulls (5-25 exposures after the last direct illumination, 184-211 min): centre 1.22e-06 +- 2.03e-07 (n=3505), 0.04 of lag-1 by ratio of medians. Negative controls: the frozen wmean-based gate G1 FAILS (shifted-pixel weighted means 9.07e-07 and 6.18e-07, 5-7 sigma from zero at n about 20,000 per lag) - reported as a gate failure; the shifted medians are 0.4-0.7 nJy against per-aperture sigma about 10 nJy, the positivity scales inversely with predecessor kron (unsaturated 3.4e-05 above saturated 8.0e-06), and the paired centre-minus-shifted estimator gives median 74.8 nJy or 1.12e-04 of kron, so the shifted excess is an uncut faint-source outlier tail at a small fraction of shifted positions, not a typical-level offset; the centre detection fraction above 3 sigma is 0.45 against 0.03 at the shifted positions. Remaining frozen gates: far-lag G2 PASS; positive controls 194 of 216 saturated stars above 3 sigma (90 percent, G3 PASS); planted stamps median ratio 1.000 (G4 PASS); headline signal above the pooled shifted controls at more than 3 sigma (G5 PASS).'
claim_type: measurement
status: candidate
kind: program1062-persistence-latent-measurement
batch_count: 30472
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-14'
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-1062-edfs-persistence-latent-measurement/fig_lags.png
    label: 'Weighted-mean latent fraction per lag (all targets AB<=19) versus the pooled shifted-pixel control: lag 1, lag 2, far-lag null.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1062-edfs-persistence-latent-measurement/fig_decay.png
  figure_caption: 'Left: latent fraction (ap02-equivalent forced flux / predecessor kron flux) versus predecessor AB (kron) for lag 1 (next exposure), lag 2 (exposure+2, same-sky repeat) and the far-lag null, with the 3-sigma band of the shifted-pixel controls. Right: per-detector lag-1 fraction (all filters), with the pooled value and its 1-sigma band.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1062 EDFS accumulated persistence latent fractions per lag (same-pointing repeat visits, 306.76-407.96 s)
- 'Roman WFI exposures r0106201001001001001_0002 and r0106201002001001002_0001 (example predecessor and lag-1 pair, 2026-09-29 F062)'
- WFI detectors wfi01-wfi18
summary_rows:
- label: 'Searched'
  value: '24 consecutive same-filter pairs (2 dates x 3 blocks x 6 filters x 2 pointings x 2 repeats; 1509-1514 arcsec steps, 5.4-7.8 min gaps), 30472 predecessor targets, 198513 forced measurements, all 18 detectors'
  dim: 'Lags 1 and 2 plus two shifted controls per target; 12 far-lag nulls on rotating 6-detector blocks'
- label: 'Lag-1 accumulated fraction (saturated AB<=19)'
  value: 'R1* = 2.65e-05 +- 8.90e-07 weighted (median 1.21e-04, n=10098); shifted controls 9.07e-07'
  dim: 'R1* = f1 + f2 because the predecessor pixel is illuminated by both same-pointing repeats; fraction of predecessor kron flux'
- label: 'Lag-2 and decay'
  value: 'R2* = 8.35e-06 +- 3.39e-07 (median 2.58e-05, n=10817); R2*/R1* = 3.15e-01; inferred single-illumination f1 = 2.15e-05, f2 = 5.06e-06'
  dim: 'Inferred values use the published 1084 decay shape f3/f2 = 0.65, stated not re-measured; published 1084 f1 (297 s) = 1.15e-4, 1049 (60 s) = 4.7e-5 for saturated AB 16-18'
- label: 'Controls and gates'
  value: 'Frozen wmean control gate G1 FAILS (shifted wmeans 9.07e-07 and 6.18e-07, 5-7 sigma at n~20k); shifted medians 0.4-0.7 nJy vs sigma~10 nJy; paired centre-minus-shifted median 74.8 nJy (1.12e-04 of kron); G2 PASS; 194/216 positive controls >3 sigma (G3 PASS); planted 1.000 (G4 PASS); headline vs shifted controls (G5 PASS)'
  dim: 'Gates frozen before any successor pixel flux was measured (RULES.md, 2026-12-14); the G1 failure is reported as a failure with its diagnosis, thresholds unchanged'
- label: 'Splits'
  value: 'Per-detector lag-1 weighted means span 8.61e-06 to 7.80e-05 (n>=30 per detector); per-filter rows in tables.txt'
  dim: 'All 18 detectors on every pair removes the filter-detector confounding of the published 1084/1049 design'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1062 (Euclid Deep Field Fornax / EDFS); data processed and served by the Roman Science Operations Center at STScI (MAST), from the public bucket.'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1062 (EDFS)
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: 'Program 1062 at 306.76-407.96 s: accumulated lag-1/lag-2 latent fractions from forced photometry at predecessor pixels, with shifted-pixel controls, far-lag nulls and per-detector splits'
reproduce:
  command: 'sh findings/code/roman-1062-edfs-persistence-latent-measurement/run_all.sh'
  files:
  - path: findings/code/roman-1062-edfs-persistence-latent-measurement/run_all.sh
    label: 'Commands in the order they were run (load-gated, single worker)'
  - path: findings/code/roman-1062-edfs-persistence-latent-measurement/gated_run.sh
    label: 'Load-gated launcher for the long Level-2 measurement step (gate <27, wait at >=40, never start at >=48)'
  - path: findings/code/roman-1062-edfs-persistence-latent-measurement/RULES.md
    label: 'Frozen dated rules (2026-12-14), written before any successor pixel flux was measured'
  - path: findings/code/roman-1062-edfs-persistence-latent-measurement/00_pairs_check.py
    label: 'Exposure-table pairing check: 24 qualifying pairs and 12 far-lag nulls from the block/repeat structure'
  - path: findings/code/roman-1062-edfs-persistence-latent-measurement/01_select.py
    label: 'Target selection (brightness tiers, isolation, caps) and contamination flags from the cached Level-4 catalogues'
  - path: findings/code/roman-1062-edfs-persistence-latent-measurement/02_measure.py
    label: 'Forced Level-2 aperture photometry at predecessor pixels (HTTP range reads), lags 1-3, shifted controls, positive controls, planted proof'
  - path: findings/code/roman-1062-edfs-persistence-latent-measurement/03_fit.py
    label: 'Frozen fits: pooled/binned fractions, decay, per-detector and per-filter splits, inferred decomposition, gates G1-G5'
  - path: findings/code/roman-1062-edfs-persistence-latent-measurement/04_extra.py
    label: 'Supplementary tables: flux by brightness x saturation, same-sky paired differences, alternative denominators'
  - path: findings/code/roman-1062-edfs-persistence-latent-measurement/05_fig.py
    label: 'Figures (decay curve, lag bar chart); figures were not viewed by the agent (text model), verified by file size and numeric tables'
  - path: findings/code/roman-1062-edfs-persistence-latent-measurement/06_entry.py
    label: 'Generator of this entry (all numbers read from the pipeline outputs)'
  - path: findings/code/roman-1062-edfs-persistence-latent-measurement/07_bundle.py
    label: 'Bundles the small result tables into tables.txt'
  - path: findings/code/roman-1062-edfs-persistence-latent-measurement/calio.py
    label: 'HTTP range reader for Level-2 cal images (copied from the published persistence measurement code)'
  - path: findings/code/roman-1062-edfs-persistence-latent-measurement/post_measure.sh
    label: 'Chain that waits for the measurement worker and runs the downstream steps behind the load gate'
  - path: findings/assets/roman-1062-edfs-persistence-latent-measurement/fig_decay.png
    label: 'Main figure: latent fraction versus predecessor AB per lag with control band, and per-detector lag-1 fractions'
  - path: findings/assets/roman-1062-edfs-persistence-latent-measurement/fig_lags.png
    label: 'Weighted-mean latent fraction per lag versus the pooled shifted-pixel control'
  - path: findings/assets/roman-1062-edfs-persistence-latent-measurement/tables.txt
    label: 'All result tables: pairs, fits by bin/lag/filter/detector, gates, controls, planted proof, supplementary tables'
---


## Evidence

This entry measures persistence (latent images) in program 1062 (EDFS) only. It does not re-measure or pool the published decay law for programs 1084/1049 (297 s / 60 s), the LMC, Kepler-tile, M13, bulge, ecliptic, 1007, 1043 or 1061 persistence measurements; those values are quoted as stated comparisons. Program 1062 was omitted from the published deep-field law, and its visit structure differs fundamentally: there are no mosaic dither triples. Each of the two pointings per block is observed twice at the same position (repeat pairs, shift under 0.05 arcsec, 5.4-7.8 min apart) before a 1509-1514 arcsec step to the other pointing, in three blocks per date (F062/F106/F129 and F158/F184/F087 at pointings P1/P2, then all six filters at P1'/P2' about 1 arcmin away), on two dates (2026-09-29 and 2026-10-11). The 24 qualifying consecutive same-filter pairs (predecessor = second repeat at the first-visited pointing, lag-1 = first exposure at the second pointing, lag-2 = its same-pointing repeat) are the complete set satisfying the frozen cuts (same filter, equal exposure time within 2 percent, gaps under 15 min, pointing shift over 60 arcsec). All 18 detectors are sampled in every pair, removing the filter-detector confounding of the published 1084/1049 design. The method is forced Level-2 aperture photometry at the exact predecessor pixel (ap02 and ap04 equivalents, clipped annulus sky excluding catalogue sources), with two shifted-pixel negative controls per target per lag, far-lag nulls, saturated-star positive controls and a planted-stamp proof, under rules frozen before any successor pixel flux was measured.

## Measured

- **Samples (frozen before measuring).** 24 pairs, 30472 predecessor targets in seven kron-AB brightness tiers (saturated fraction 0.41), 198513 forced measurements. Per (pair, detector, tier) caps of 25 (AB<19) and 8 (19-21); isolation cut (no other source over 1 percent of kron within 12 px); catalogue contamination cuts at the latent pixel (2.5 px, 0.5 percent of predecessor kron, 10 sigma) against the lag-1 and lag-2 catalogues; intervening-exposure cut for lag-2 rows; DQ-clean aperture required. The lag-2 exposure is a same-pointing repeat of lag-1, so the sky at the latent pixel is identical in both: star-freeness is inherited from the lag-1 catalogue cut, and the paired lag2-minus-lag1 flux difference is an additional sky-free decay estimator (SAME-SKY PAIRED DIFF sat AB<=19: median(F2-F1)=-58.1 nJy (n=9750), median F1=78.5).
- **Lag-1 accumulated fraction.** Because the predecessor pixel is illuminated by both same-pointing repeats, the measured lag-1 fraction is the accumulated R1* = f1 + f2 (frozen model, constant-star, equal-gap approximation). Saturated AB<=19: weighted mean 2.65e-05 +- 8.90e-07, median 1.21e-04 (n=10098); the weighted mean is dominated by the brightest tiers, whose fractions are smallest. Saturated per-tier medians (flux, fraction): AB<15: 131.8 nJy, 2.21e-05 (n=1129); AB15-16: 129.2 nJy, 5.64e-05 (n=1779); AB16-17: 107.9 nJy, 1.21e-04 (n=2311); AB17-18: 61.5 nJy, 1.75e-04 (n=3281); AB18-19: 33.7 nJy, 1.97e-04 (n=1598) - that is 1.12 to 1.36 times the published single-illumination 1084 values (97, 100, 82, 48, 30 nJy; stated, not re-measured), consistent with the accumulation factor of about 1.2 predicted from the published decay shape. Unsaturated tiers give medians of a few nJy (tables.txt), far below the saturated tiers at matched brightness. Brightness power law from binned weighted means: POWERLAW lag1 binned AB<=19: slope dlogF/dlogKron = -0.478 +- 0.007 (n_bins=5).
- **Decay.** Lag-2 accumulated R2* = f2 + f3: weighted mean 8.35e-06 +- 3.39e-07, median 2.58e-05 (n=10817). Operational decay R2*/R1* = 3.15e-01 (DECAY SAT centre lag=1 AB<=19 lag2/lag1 = 0.3146 +- 0.0166); paired estimator: PAIRED sat AB16-18 n=5398 medianF1=76.3 medianF2=19.8 ratio_of_medians=0.259 median_paired_ratio(F1>30,n=4737)=0.261. Inferred single-illumination fractions (using the published 1084 shape f3/f2 = 0.65, stated not re-measured): f1 = 2.15e-05, f2 = 5.06e-06; published comparisons stated, not re-measured: 1084 (297 s) saturated AB 16-18 f1 = 1.15e-4; 1049 (60 s) 4.7e-5; published lag2/lag1 0.20, lag3/lag1 0.13. 1062 exposure times are 306.76 s (F062-F158) and 407.96 s (F184); the published 1049/1084 pair implies an exposure-time scaling of about exptime^0.54, quoted as context only.
- **Far-lag nulls.** For the 12 block-1/2 pairs, the predecessor pixel is measured in the block-3 same-filter exposure at the second pointing, 5-25 exposures after the last exposure that directly illuminated that pixel (184-211 min after the predecessor): centre 1.22e-06 +- 2.03e-07 (n=3505), 0.04 of the lag-1 median for saturated AB<=19, against its own shifted controls (tables.txt); the frozen gate G2 verdict is PASS (DECAY ALL centre lag=1 AB<=19 lag3/lag1 = 0.0510 +- 0.0086).
- **Splits.** Per-detector lag-1 weighted means (AB<=19, n>=30 per detector) span 8.61e-06 to 7.80e-05; saturated AB 16-18 per-detector median fractions span 9.10e-05 (det01) to 2.67e-04 (det12) (tables.txt); DETECTOR chi2 vs pooled lag1: chi2=86300.8 dof=17 (pooled 2.3938e-05), i.e. detector-to-detector differences are highly significant and, unlike the published 1084/1049 design, unconfounded with filter here. Per-filter saturated lag-1 medians span 1.00e-04 (f158) to 1.47e-04 (f087) (tables.txt).
- **Controls and gates (frozen before measurement).** The frozen wmean-based negative-control gate G1 FAILS and is reported as a failure: shifted-pixel weighted means are 9.07e-07 (shiftA) and 6.18e-07 (shiftB) at lag 1, 5-7 sigma from zero with n about 20,000 per lag. Diagnosis (no threshold was moved): the shifted medians are 0.4-0.7 nJy (saturated) against per-aperture sigma about 10 nJy; the shifted wmean positivity scales inversely with predecessor kron flux (unsaturated 3.4e-05 above saturated 8.0e-06), and the shifted wmean rises with brightness tier for saturated stars (1.1e-06 to 1.2e-05 across AB<15 to 18-19), so it is an uncut faint-real-source outlier tail at a small fraction of shifted positions (the copied design applies contamination cuts only at the centre) plus a possible broad-latent-wing contribution at the brightest tiers. The robust contrasts: paired centre-minus-shifted median 74.8 nJy (1.12e-04 of kron, n=7680); centre detection fraction above 3 sigma 0.45 against 0.03 shifted; sky annulus medians identical for centre and shifted positions (39.12 vs 39.04/39.07 nJy per pixel). Far-lag gate G2 PASS (far-lag centre below lag-2 centre; far-lag/lag-1 ratio of medians 0.04 for saturated AB<=19). Saturated-star positive controls: 194 of 216 above 3 sigma (90 percent; G3 PASS). Planted stamps: median recovered/expected 1.000 (G4 PASS). Headline signal above errors and above the pooled shifted controls (G5 PASS). OVERALL: SEE GATE LINES ABOVE

## Inferred

The accumulated fractions R1*, R2* are the operational quantities for program 1062's repeat pattern: a transient- or variable-hunting agent working in 1062 will see exactly these latent levels at predecessor pixels in the first and second exposures after a pointing step. The single-illumination fractions f1, f2 are inferred under the frozen constant-star, equal-gap model with the published 1084 decay shape. Because the latent fraction rises steeply with predecessor AB, pooled summaries depend on the brightness mix: the pooled weighted mean is dominated by the brightest (AB<16) saturated stars and is not comparable across programs; the tier-by-tier comparison is the transfer test. Dividing the accumulated per-tier medians by the model accumulation factor 1.24 (from the measured pooled decay 3.15e-01 and the published f3/f2 = 0.65 shape) gives 107, 105, 87, 50, 27 nJy at AB <15, 15-16, 16-17, 17-18 and 18-19, against the published 1084 values 97, 100, 82, 48 and 30 nJy (297 s; stated, not re-measured): the deep-field law transfers to 1062 within about 10 percent per tier at a comparable exposure time (306.76 s; F184 at 407.96 s separately tabulated). The far-lag nulls test that the latent continues to decay across the many intervening exposures and filters, as expected for trapped charge.

## Confidence

Systematics are set by the shifted-pixel controls (measured identically at every target and lag) and the bootstrap errors; photometry correctness by the planted stamps; end-to-end signal by the saturated-star positive controls. One frozen gate fails and is reported: the wmean-based shifted-control test is sensitive, at n about 20,000 per lag, to a small uncut faint-source outlier tail at shifted positions (medians remain sub-nJy); the paired centre-minus-shifted estimator and the detection-fraction contrast (0.45 vs 0.03) are the robust real-versus-control comparisons, and no threshold was moved after seeing the failure. The weighted means are dominated by the highest-weight (brightest) targets while the medians reflect the per-target scatter (16-84 percent ranges in tables.txt); both are reported. The accumulation model assumes constant stars; variable predecessors inflate the scatter, not the point estimates. The far-lag residual is cross-band (the last direct illuminations are in other filters) and is a null control, not a same-band lag-3 measurement.

## Left out

- Cross-filter latents (predecessor and successor in different filters) are not measured: between-block filter changes at fixed pointing have shift ~0 and fail the frozen shift cut by design.
- Same-pointing pairs as predecessor/successor (the latent sits under the predecessor star) are excluded by the shift cut, as in the published rules.
- Predecessor peak-pixel fluence is not measured (saturation proxied by the catalogue flag and kron flux).
- Elapsed-time and lag-count dependence are confounded (gaps near-constant within blocks); per-lag elapsed minutes are recorded per pair in tables.txt.
- The row-level measurement table is not bundled; the scripts rebuild it from the public bucket (Level-2 range reads and the public Level-4 catalogues).

## Open questions

- Does the inferred single-illumination f1 match the published 1084 value at the same exposure time within the errors, or does the EDFS field depth (crowding) or the 12-day-wide date pair shift it?
- Per-detector fractions here are unconfounded by filter; whether any detector-specific latent behaviour appears (the published design could not test this) is answered by the per-detector table.

## Reproduce

The attached code bundle contains the dated frozen rules, the pairing check, the target selection, the Level-2 range-read forced photometry with its planted proof, the frozen fits and gates, the supplementary tables, the figure scripts, the entry generator and run_all.sh listing the commands in order. Level-2 images and the row-level measurement table are not bundled; the scripts rebuild them from the public bucket. All result tables are bundled in tables.txt.
