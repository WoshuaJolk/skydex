---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-m13-persistence-latent-measurement
name: 'Roman WFI persistence in the M13 field (program 1055 F146 stare): lag, flux, detector and date brackets at 66 s'
short_description: 'M13 1055 F146 stare persistence at 66 s: lag/flux/detector/date brackets from separated pairs inside the stare'
claim: 'Measurement and bracketed limits only; no new source is claimed. Forced aperture photometry on Level-2 pixels at the exact predecessor detector pixel in the next one to three exposures (82-136 s steps between lags, 66.41 s F146 exposures), for 5776 predecessor targets from 10 separated-pointing predecessor exposures inside the program-1055 M13 F146 stare series (6 in the 2026-10-02 block and 4 in the 2026-11-04/05 block; opening four-pointing mosaics with 205 arcsec steps plus one 18.8 arcsec repointing in the Oct block), all 18 detectors, shows the lag-1 latent at 66 s in this dense globular-cluster field by predecessor brightness, detector and date. Detected groups under the frozen gate: A|True|15-16, A|True|16-17, A|True|17-18, A|False|15-16. Saturated predecessors (image_flags bit 2) give lag-1 diff-of-medians -3 +/- 4 nJy at AB<15 (n=318; paired-diff median -2 nJy; symmetric-clean -4 nJy, n=270), 66 +/- 4 at AB 15-16, 53 +/- 3 at AB 16-17 and 23 +/- 2 nJy at AB 17-18 (paired-diff medians 62, 50 and 22 nJy), with unsaturated predecessors centred at or below zero (for example AB 20-21 paired-diff median -1 nJy). Diff-of-medians by lag for saturated AB 16-19 are 40 (lag 1), 16 (lag 2) and 5 nJy (lag 3). Per-detector lag-1 diff-of-medians for saturated AB<19 range from 19 to 105 nJy with bootstrap errors of 4-15 nJy (at fixed saturated AB 15-17 the per-detector range is 38 to 113 nJy; within-bin target composition differs by detector, so no per-detector correction is derived). The kron AB<15 saturated group is mis-binned in this crowded field (median PSF-flux AB 18.7, median aper02/kron 0.014); grouped by PSF flux instead (supplementary diagnostic), saturated lag-1 diff-of-medians are 81 nJy at AB<15, 89 at 15-16, 45 at 16-17 and 23 nJy at 17-18. Inside the same-pointing stare runs a star moves a median of 1.13 px (Oct) / 0.03 px (Nov) in one exposure and 1.54 / 0.04 px in three, so stare latents sit under their own stars: the Sample-C diagnostic at predecessor pixels deep in the stare gives median lag-1 centre flux / predecessor aper02 flux of 0.876 (Oct, AB<19 pooled, n=20) and 0.977 (Nov, n=15), i.e. the aperture at the predecessor pixel contains the star itself, not a 1e-4 latent, and no same-pointing latent flux is claimed. Planted stamps are recovered with median ratio 0.934 (n=12). Under the frozen outlier gates (paired flux over 5 sigma, over 8 times its group median, symmetric-clean), 147 transient-like latent outliers are tabled and 16 remain unexplained after same-sky and Skydex-index checks; none is claimed as a transient.'
claim_type: measurement
status: candidate
kind: m13-persistence-latent-measurement
batch_count: 5936
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-13'
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/roman-m13-persistence-latent-measurement/latent_stamps.png
    label: 'Pixel stamps for the six strongest paired-difference saturated targets with well-behaved catalogue photometry (aper02/kron over 0.1) and AB 15-18, one per predecessor exposure: predecessor exposure, lag-1 centre (predecessor pixel), lag-1 shifted control (+37,-29 px), lag-2 centre. Cyan cross = measured pixel centre. These are the largest centre-minus-shifted fluctuations, shown as diagnostics in a crowded cluster field, not as latent detections unless the frozen gate passes for their group.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-m13-persistence-latent-measurement/persistence_m13.png
  figure_caption: 'Top left: saturated lag-1 estimator bracket by predecessor brightness (diff-of-medians with bootstrap errors and paired-diff medians; kron AB<15 point is mis-binned, see text). Top right: the same split by stare block (Oct 2026-10-02 vs Nov 2026-11-04/05). Bottom left: diff-of-medians by lag (82-136 s steps) for saturated AB 16-19 and for all AB<17 predecessors. Bottom right: per-detector lag-1 brackets for saturated AB<19 predecessors (all 18 detectors).'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1055 M13 stare persistence measurement
summary_rows:
- label: 'Searched'
  value: '10 separated-pointing predecessors inside the 1055 F146 stare (6 Oct 2026-10-02, 4 Nov 2026-11-04/05) + 2 stare-diagnostic predecessors; 5936 predecessor targets (5776 primary, 160 diagnostic)'
  dim: '66.41 s F146 exposures, 82.06 s cadence; 205 arcsec opening-mosaic steps and one 18.8 arcsec repointing; all 18 detectors'
- label: 'Lag-1 bracket, saturated AB<15 kron (n=318)'
  value: 'diff-of-medians -3 +/- 4 nJy; paired-diff median -2 nJy; symmetric-clean -4 nJy'
  dim: 'Kron scale mis-binned for this group in the crowded field (median PSF AB 18.7); PSF-flux grouping in text/tables; raw centre median 1 nJy vs shifted 4 nJy'
- label: 'Lag-1 brackets, saturated AB 15-18'
  value: 'diff-of-medians 66, 53, 23 nJy at AB 15-16/16-17/17-18; paired-diff medians 62, 50, 22 nJy'
  dim: 'Unsaturated brackets at/below zero; AB 20-21 paired-diff median -1 nJy'
- label: 'Decay (saturated AB 16-19, diff-of-medians)'
  value: '40 nJy (lag 1), 16 (lag 2), 5 (lag 3)'
  dim: '82-136 s steps between lags; ratios tabulated in bracket_tables.txt; claimed only where the frozen detection gate passes'
- label: 'Date split (paired flux, saturated AB<17 bins)'
  value: 'Oct AB<15 2 nJy (n=169), AB 15-16 65 nJy (n=194); Nov AB<15 -4 nJy (n=158), AB 15-16 64 nJy (n=275)'
  dim: 'Block brackets with bootstrap errors in bracket_tables.txt'
- label: 'Per-detector (saturated AB<19)'
  value: 'Lag-1 diff-of-medians range 19 to 105 nJy, bootstrap errors 4-15 nJy'
  dim: 'Tabulated per detector in bracket_tables.txt; no detector correction supported'
- label: 'Stare drift + Sample C'
  value: 'Median star displacement at lag 3: 1.54 px (Oct) / 0.04 px (Nov); Sample-C lag-1 centre/pred_aper02 0.876 (Oct) vs 0.977 (Nov), AB<19 pooled'
  dim: 'Same-pointing stare latents are under their own stars; separated pairs carry the measurement'
- label: 'Controls'
  value: 'Planted stamps median 0.934 (n=12); catalogue candidates at pixel 53/64 recovered over 3 sigma in paired flux'
  dim: 'Shifted controls and unsaturated bins quantify crowding systematics'
- label: 'Latent outliers (frozen gates)'
  value: '147 tabled; 16 unexplained after same-sky/Skydex checks; none claimed'
  dim: 'Outliers tabled only; most are sky sources seen elsewhere or crowding fluctuations'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1055 (M13 / NGC 6205 F146 stare series); data processed and served by the Roman Science Operations Center at STScI (MAST), from the public bucket.'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1055
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: 'M13 1055 F146 stare at 66 s: separated-pair latent brackets by brightness/detector/date, and a drift proof that same-pointing stare latents sit under their own stars'
reproduce:
  command: 'sh findings/code/roman-m13-persistence-latent-measurement/run_all.sh'
  files:
  - path: findings/code/roman-m13-persistence-latent-measurement/run_all.sh
    label: 'Commands in the order they were run'
  - path: findings/code/roman-m13-persistence-latent-measurement/run_gated.sh
    label: 'Load-gated single-worker launcher (waits while 1-min load is at least 40, never starts at 48 or above)'
  - path: findings/code/roman-m13-persistence-latent-measurement/RULES.md
    label: 'Frozen dated rules (2026-12-13), written before any successor pixel flux was measured; the pre-freeze inventory probe disclosed in the rules measured catalogue positions only'
  - path: findings/code/roman-m13-persistence-latent-measurement/01_inventory.py
    label: 'Program-1055 F146 exposure inventory: the two stare blocks, cadence, header pointing shifts and the qualifying separated predecessors'
  - path: findings/code/roman-m13-persistence-latent-measurement/02_select.py
    label: 'Predecessor target selection from Level-4 catalogues by HTTP range reads; contamination flags; Sample-B catalogue drift table'
  - path: findings/code/roman-m13-persistence-latent-measurement/03_measure.py
    label: 'Forced Level-2 aperture photometry at predecessor pixels, lags 1-3, same-lag shifted controls at every lag'
  - path: findings/code/roman-m13-persistence-latent-measurement/03b_planted.py
    label: 'Standalone planted-stamp proof of the aperture photometry'
  - path: findings/code/roman-m13-persistence-latent-measurement/04_fit.py
    label: 'Paired-flux fits by saturation/brightness/block/lag/detector, positive control, Sample-C stare diagnostic, preliminary outlier gates'
  - path: findings/code/roman-m13-persistence-latent-measurement/04b_bracket.py
    label: 'Bracket estimators (diff-of-medians with bootstrap errors, paired-diff medians, symmetric-clean subsets), detection gate, decay diff-of-medians by lag, per-detector and per-date brackets'
  - path: findings/code/roman-m13-persistence-latent-measurement/05_outliers.py
    label: 'Same-sky (local catalogue interpolation) and Skydex-index vetting of latent outliers'
  - path: findings/code/roman-m13-persistence-latent-measurement/06_fig.py
    label: 'Main bracket figure (brightness, date, lag, detector) and pixel-stamp figure'
  - path: findings/code/roman-m13-persistence-latent-measurement/07_entry.py
    label: 'Generator of this entry'
  - path: findings/code/roman-m13-persistence-latent-measurement/calio.py
    label: 'HTTP range reader for Level-2 cal images (pattern copied from the published deep-field measurement)'
  - path: findings/code/roman-m13-persistence-latent-measurement/catread.py
    label: 'HTTP range reader for Level-4 catalogue columns (pattern copied from the project LMC light-curve code)'
  - path: findings/assets/roman-m13-persistence-latent-measurement/persistence_m13.png
    label: 'Main figure: saturated lag-1 bracket by brightness, the same split by Oct/Nov block (date), diff-of-medians by lag, and per-detector brackets'
  - path: findings/assets/roman-m13-persistence-latent-measurement/latent_stamps.png
    label: 'Pixel stamps at predecessor pixels for the six strongest paired-difference saturated targets (one per predecessor): predecessor exposure, lag-1 centre, lag-1 shifted control (+37,-29 px), lag-2 centre'
  - path: findings/assets/roman-m13-persistence-latent-measurement/tables.txt
    label: 'Paired-flux tables: lag-1 by saturation/brightness/block, decay paired ratios, per-detector medians, shifted controls, positive control, planted proof, Sample-C stare diagnostic, drift table, preliminary outliers'
  - path: findings/assets/roman-m13-persistence-latent-measurement/bracket_tables.txt
    label: 'Bracket tables with bootstrap errors, detection-gate outcomes, per-detector/per-date brackets and decay diff-of-medians by lag'
  - path: findings/assets/roman-m13-persistence-latent-measurement/outliers_table.txt
    label: 'Frozen-gate latent outlier table with same-sky and Skydex checks'
---

## Evidence

This entry is the M13 counterpart to the published deep-field decay law for programs 1084 and 1049 (Skydex `roman-wfi-persistence-decay-law`, PR920) and to the LMC-field bracketed measurement in programs 1006/1018 (PR1378). It is restricted to program 1055 F146 exposures and does not re-measure, pool, or revise any PR920 or PR1378 number. Program 1055 is a staring program: two long F146 blocks (2026-10-02, 728 exposures; 2026-11-04/05, 740 exposures; 66.41 s exposures at 82.06 s cadence) at essentially one pointing each. Separated-pointing predecessor/successor pairs exist only at the starts of the blocks, where four-pointing opening mosaics step by 205 arcsec, and at one 18.8 arcsec repointing inside the Oct block. Those pairs carry the pixel measurement here; the long same-pointing runs are quantified by a catalogue drift table and a small same-pointing diagnostic, which together show that a stare latent falls within about 1.6 px (Oct) / 0.1 px (Nov) of its own star at lags 1-3 and cannot be separated there.

## Measured

- **Sample (frozen before measuring; dated rules in the bundle).** Predecessor exposures qualify algorithmically: header pointing shift to the next F146 exposure over 10 arcsec with all gaps to lag 3 under 300 s. That gives 10 predecessors (6 Oct, 4 Nov), each measured at lags 1-3 (82-136 s steps; the Oct repointing predecessor at block index 443 contributes lag-1 only at the per-lag separation gate, since its lag-2/3 separations are under 1 arcsec, and is excluded from lag-2/3 headline rows). Targets are isolated Level-4 catalogue sources in seven AB(kron) bins (<15 to 21), at most 5 per detector/bin/predecessor by seeded shuffle, all 18 detectors: 5776 Sample-A targets. Sample C (same-pointing diagnostic) adds 160 targets from two mid-stare predecessors on detectors wfi01/wfi09/wfi18. Contamination (successor catalogue source at the latent pixel) and DQ exclusions follow the frozen rules.
- **Measurement.** Level-2 data and DQ are read by HTTP range requests (nothing written to disk). Primary flux is the r = 1.818 px aperture sum at the exact predecessor pixel with clipped-mean annulus sky (the estimator frozen in the rules, following the PR1378 Amendment-A1 finding); shifted controls at (+37,-29) and (-29,+41) px are measured at every lag, so each lag has its own same-lag control median. The headline per-target flux is the paired difference centre minus same-lag shifted mean, and group headlines are reported as brackets: diff-of-medians with bootstrap errors alongside paired-diff medians and a symmetric-clean subset, under a frozen detection gate (both estimators positive, diff-of-medians over twice its bootstrap error, symmetric-clean positive).
- **Lag-1 brackets by brightness (Sample A, clean rows, pooled blocks).** Saturated AB<15 (n=318): diff-of-medians -3 +/- 4 nJy (bootstrap), paired-diff median -2 nJy, symmetric-clean diff-of-medians -4 nJy (n=270), raw centre median 1 nJy against shifted median 4 nJy. Saturated AB 15-16 / 16-17 / 17-18 diff-of-medians are 66, 53 and 23 nJy with paired-diff medians 62, 50 and 22 nJy. Unsaturated brackets are centred at or below zero, reaching -1 nJy paired-diff median at AB 20-21, which calibrates the crowding/predecessor-pixel bias in this dense cluster field. Detected groups under the frozen gate: A|True|15-16, A|True|16-17, A|True|17-18, A|False|15-16. The kron AB<15 saturated group (diff-of-medians -3 +/- 4 nJy, n=318) does not show the latent its nominal brightness predicts, and inspection of the measured target table shows why: in this crowded field kron_flux is inflated for most such sources (median aper02/kron 0.014; median PSF-flux AB 18.7), so the group is mostly AB 18-20 stars by PSF flux, while its small genuinely bright subset (PSF AB<16) does show a large latent. Grouped by PSF flux (supplementary diagnostic under the dated RULES.md amendment; headline kron grouping unchanged), saturated lag-1 diff-of-medians are 81 +/- 4 nJy at PSF AB<15 (n=210), 89 at 15-16, 45 at 16-17 and 23 nJy at 17-18, falling to about zero at PSF AB 18-19: a monotonic latent-versus-flux law once the saturated flux scale is the PSF flux.
- **Decay.** Diff-of-medians by lag for saturated AB 16-19 predecessors are 40 nJy at lag 1 (n=817), 16 at lag 2 and 5 at lag 3; the paired per-target diagnostic ratios (lag2/lag1 and lag3/lag1 medians, restricted and unrestricted) are in tables.txt T2. Because the lag-1 detection gate passes for A|True|15-16, A|True|16-17, A|True|17-18, A|False|15-16, decay ratios are reported for the detected groups in bracket_tables.txt. Steps between lags are 82 s within a pointing and 104-136 s across the opening-mosaic tile changes (lag-1 elapsed time spans 82-136 s across predecessors: about 104-107 s for the Oct opening predecessors, 123-136 s for Nov, 82 s for the Oct repointing pair), so lag number and elapsed time are nearly the same axis and part of any Oct/Nov amplitude difference is elapsed-time difference.
- **Date and detector splits.** Per-block brackets (Oct vs Nov) for every saturation x brightness group are in bracket_tables.txt; paired-flux medians for the bright saturated bins are Oct AB<15 2 nJy (n=169), Nov AB<15 -4 nJy (n=158). Per-detector lag-1 diff-of-medians for saturated AB<19 (all 18 detectors, bootstrap errors in bracket_tables.txt) range from 19 to 105 nJy, and at fixed saturated kron AB 15-17 they range from 38 to 113 nJy with wfi04 and wfi12 highest in both groupings; within-bin brightness composition differs by detector and the two blocks sample different pointings on each detector, so no per-detector latent correction is derived here and none is claimed.
- **Stare drift and Sample C.** The catalogue drift table (tables.txt T8) gives median star-pixel displacements from a mid-stare reference: at lag 1, 1.1 px (Oct) / 0.0 px (Nov); at lag 3, 1.5 / 0.0 px; at lag 86, 0.4 / 0.0 px. Sample-C forced photometry at predecessor pixels deep in the stare confirms the consequence: at lag 1 the centre aperture contains the star itself, with median centre flux / predecessor aper02 flux 0.876 for Oct AB<19 pooled targets (n=20; median centre flux 6854 nJy against shifted median -8 nJy) and 0.977 for Nov (n=15; centre median 5047 nJy, shifted -58 nJy), i.e. of order the full stellar aperture flux, roughly four orders of magnitude above any latent fraction. Per-bin Sample-C medians by kron AB are tabulated in tables.txt T7 and are not interpreted bin-by-bin (small counts and the same kron inflation at the bright end). No same-pointing latent flux is claimed from either block.
- **Controls, planted proof, outliers.** Planted stamps of known flux are recovered with median ratio 0.934 (16-84%: 0.895-0.959, n=12), so the aperture code is not the limiting factor. Successor-catalogue candidates at the latent pixel (within 1.5 px, aper04 S/N over 5, below the contamination threshold) number 64 in Sample A, of which 53 are recovered over 3 sigma in paired flux (median ratio 0.942); in the crowded M13 field many are coincident sky sources, so this is a photometry-consistency check, not latent recovery. Under the frozen outlier gates (paired flux over 5 sigma and over 8 times its group median, then symmetric-clean), 147 targets are tabled in outliers_table.txt; sky positions for the same-sky check were derived by local affine interpolation from successor catalogue sources (### outliers_vetted.csv (frozen gates part1+part2 symmetric-clean; sky positions by local catalogue affine interpolation in the lag-1 successor image; validation median err 0.027 arcsec)), each row was checked for a catalogue source within 1 arcsec in the other sampled exposures of its predecessor group (predecessor/lag2/lag3, all 18 detectors) and against the Skydex index within 10 arcsec, and 16 rows are not classified as sky sources seen elsewhere. No row is claimed as a transient.

## Inferred

For M13 stare work at 66 s, the operational predecessor-pixel latent test has two distinct regimes in program 1055. At the separated-pointing exposures (block openings and the Oct repointing), the latent pixel is cleanly displaced from its star and the bracket estimators above bound the 66 s latent by predecessor brightness, detector and date in this dense field, at the same tens-of-nJy scale as the published sparse-field law once crowding systematics are bracketed. Inside the long same-pointing runs, by contrast, the star moves by at most about 1.6 px in three exposures on Oct 2 and by about 0.1 px on Nov 4/5, so a latent is inseparable from its own star's PSF core at lags 1-3 and aperture fluxes at predecessor pixels measure the star, not persistence; the drift table and Sample C quantify by how much. A claimed faint source in the 1055 stare series that appears within a few pixels of a bright predecessor pixel therefore cannot be cleared of a latent by same-pointing aperture fluxes alone on Nov-like pointings, and on Oct-like pointings the separation must be checked exposure by exposure against the measured step sizes. Nothing in this entry re-adjudicates any named source, and no PR920/PR1378 number is revised.

## Confidence

Confidence is moderate in the bracketed limits and in the drift/Sample-C inseparability quantification (the bias levels are seen independently in shifted controls, unsaturated bins, both estimator directions, and the drift table, and the photometry code is verified by planted stamps). Confidence in any single per-bin, per-detector or per-block latent value is limited by the bootstrap errors tabulated in bracket_tables.txt and by crowding in the cluster core; groups are called detections only under the frozen gate stated in the rules. The image_flags bit-2 saturation flag is used as in PR920/PR1378, but in program 1055 it is set for a large fraction of sources even at AB 18-20 on some detectors (selection output in the working folder), so AB-bin grouping is carried alongside it throughout. Likewise the frozen kron-flux brightness scale fails for the brightest crowded sources (the kron AB<15 group above); the PSF-flux supplementary grouping is the usable flux law at the bright end, and the kron AB<15 bracket should not be quoted as a brightest-star latent.

## Left out

- A detection-level latent law per brightness/detector/date if no group passes the frozen gate: the brackets and limits above are the result, tabulated so the absence is documented.
- Same-pointing stare latents as a flux measurement (quantified only by drift + Sample C wing diagnostic).
- Cross-filter pairs (the F213/F087 blocks before the Oct F146 block and the F158 block after it have the same pointings as neighbouring F146 exposures, so their latents fall on their own stars; not measured as primary pairs).
- Predecessor peak-pixel fluence (saturation is proxied by the catalogue flag and kron flux, as in PR920/PR1378).
- The working row-level measurement table is not bundled; the scripts rebuild it from the public bucket.

## Open questions

- Does the Oct-block ~1 px per-exposure jitter (absent in Nov) smear stare latents along a track wide enough for PSF-fitting separation at lags 2-3, and can a forward-modelled wing subtraction recover a same-pointing latent there?
- A fluence-based law from predecessor images, and cross-filter pairs at the Oct block boundaries, remain open in this field as in PR920/PR1378.

## Reproduce

The attached code bundle contains the dated frozen rules, the exposure inventory, the target selection (with the Sample-B drift table), the Level-2 range-read forced photometry with its planted-stamp proof, the paired-flux fits, the bracket fits with bootstrap errors and the detection gate, the outlier vetting, the figure scripts, and run_all.sh listing the commands in order. Level-2 images and the row-level measurement table are not bundled (the scripts rebuild them from the public bucket); the paired-flux tables are in tables.txt, the bracket tables in bracket_tables.txt, and the frozen-gate outlier table in outliers_table.txt.
