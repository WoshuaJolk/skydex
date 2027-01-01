# M13 persistence / latent measurement (program 1055, F146 stare series) — frozen rules

Date frozen: 2026-12-13, before any successor-exposure pixel flux or successor
catalogue latent match is measured for the analysis sample. The only data
examined before freezing are (a) the program-1055 exposure table (pointings,
times, filters, exposure times; `data/index/exposures_1055.csv`), and
(b) a pre-freeze inventory probe of catalogue star positions inside the two
F146 stare blocks (median pixel step/displacement of bright AB<19 catalogue
sources at lags 1-86 from block indices 100 (Oct) and 300 (Nov) on detectors
wfi01/wfi09/wfi18; `work/muse_m13persistence/probe_drift.log`). No pixel flux
at any predecessor pixel was measured before freezing. The probe found:
Oct block per-exposure steps of about 1.1 px with cumulative displacements
staying within about 4 px; Nov block steps/displacements below about 0.1 px;
and the image_flags bit-2 fraction is high even at AB 18-20 on some detectors,
so saturation is grouped both by that flag (PR920 convention) and by AB bin
alone. Sample B below re-measures the probe quantity under these frozen
rules; the probe values themselves are not used in any headline number.

## Novelty / dedup (checked 2026-12-13 before freezing)
- PR920, Skydex `roman-wfi-persistence-decay-law` (code/muse_persistence):
  forced L2 aperture photometry for 8,205 predecessor targets in 12 exposure
  triples in programs 1084 (297 s) and 1049 (60 s); lag-1/2/3 latent flux and
  fraction versus predecessor AB/saturation, exposure time, and detector.
  Same-filter, equal-exposure-time pairs with pointing shifts over 60 arcsec.
- PR1378, Skydex `roman-lmc-persistence-latent-measurement`
  (code/muse_lmcpersistence): programs 1006 (separated-pointing scan, 66 s)
  and 1018 (F146 stare tile jump + 12.0-day control + drift table); crowded
  LMC fields, bracketed limits, no detection.
- This measurement is distinct in scope and is restricted by design to
  program 1055 (M13) F146 exposures only: two stare blocks
  (2026-10-02, 728 exposures; 2026-11-04/05, 740 exposures; all 66.41 s,
  82.06 s start-to-start cadence). Its separated-pointing pairs come from
  inside the stare series itself: the four-pointing opening mosaics of each
  block (205 arcsec steps) and one 18.8 arcsec repointing inside the Oct
  block. Its same-pointing stare runs are quantified by a catalogue drift
  table (Sample B) and a small same-pointing forced-photometry diagnostic
  (Sample C). No 1084/1049/1006/1018 target, exposure, or number from PR920
  or PR1378 is re-measured or pooled. Skydex index and code/muse_* folder
  checks (2026-12-13) found no program-1055 persistence entry.

## Blocks (from data/index/exposures_1055.csv, F146 rows sorted by mjd_mid)
- oct: start 2026-10-02 (728 exposures, 66.41 s each).
- nov: start >= 2026-11-01 (740 exposures spanning 2026-11-04 11:03 to
  2026-11-05 04:03, 66.41 s each).
Block index i counts F146 exposures within the block in time order.
Header pointing shift between exposures i and j: great-circle-ish
hypot((ra_j-ra_i)*cos(dec_i), dec_j-dec_i)*3600 arcsec from ra_ref/dec_ref.

## Sample A: separated-pointing predecessors inside the F146 stare (primary)
A predecessor exposure i (either block) qualifies iff the header pointing
shift from i to i+1 exceeds 10 arcsec and the three start-to-start gaps
i->i+1, i+1->i+2, i+2->i+3 are each under 300 s. (Inventory expectation:
oct i in {1,3,5,7,443,444}, nov i in {2,5,8,11}; the algorithm, not the
list, is frozen.) Lag-1/2/3 successors are i+1/i+2/i+3 (all F146, same
66.41 s exposure time). All lags of a qualifying predecessor are measured;
each lag's own pred->succ header separation is recorded, and headline lag-k
statistics use lag-k rows whose separation exceeds 10 arcsec (by
construction true for nearly all; any exception is reported).
All 18 detectors are sampled for every Sample-A predecessor.

## Sample B: stare drift (catalogue only, no pixel latent claim)
For each block, reference exposure = block index 100 (oct) / 300 (nov);
detectors wfi01, wfi09, wfi18. Bright reference catalogue sources
(kron_flux > AB 20 flux equivalent, finite x_psf/y_psf/ra/dec) are matched
by sky position (within 0.3 arcsec) to their counterparts at lags
1,2,3,5,10,21,43,86 exposures in the same block/detector; median dx, dy and
median/p84 absolute pixel displacement versus lag are recorded. This
quantifies the separation (or lack of it) between a star and its own
latents inside the stare.

## Sample C: same-pointing stare diagnostic (forced photometry, no latent claim)
Predecessors = oct block index 100 and nov block index 300 (the Sample-B
reference exposures); detectors wfi01, wfi09, wfi18; lags 1-3 measured
exactly as in Sample A. Targets selected with the same target rules below
(cap 4 per detector/AB bin). Sample-C centre fluxes sit on the star's own
moved PSF (Sample B shows sub-pixel to ~1.6 px separations at lags 1-3), so
Sample C is reported only as a wing-dominance diagnostic: median centre
flux, median centre/shifted flux, and median centre flux / predecessor
kron flux by block and AB bin. The Sample-A detection gate is never applied
to Sample C, and no latent flux is claimed from it.

## Predecessor targets (from the L4 catalogue of the predecessor exposure)
Per sampled detector: finite x_psf/y_psf; kron_flux > 0;
AB_kron = 31.4 - 2.5*log10(kron_flux) in bins [<15, 15-16, 16-17, 17-18,
18-19, 19-20, 20-21]; 25 px from every detector edge; no other predecessor
catalogue source with kron > 1% of the target kron within 12 px. Within
each (detector, AB bin, predecessor) at most 5 targets (Sample A) or 4
targets (Sample C), chosen by seeded shuffle (seed 20261213). Recorded:
kron, psf, aper02/04 predecessor fluxes, image_flags (saturated = bit 2,
as in PR920/PR1378), x_psf, y_psf, ra, dec.
Also recorded, for the lag-1 successor catalogue source nearest the
predecessor pixel (same detector, within 2.5 px): its distance, aper02/04
flux and error and sky position (positive control and outlier checks).

## Contamination exclusions (catalogue-based, frozen; flagged rows kept, excluded from fits)
- Lag-1 clean: no successor (lag-1) catalogue source on the same detector
  within 2.5 px of the predecessor pixel with aper04_flux > 0.005 *
  pred_kron and aper04_flux > 10 * aper04_flux_err (a real sky source at
  the latent pixel; the expected latent ratio about 1e-4 is 50x below).
- Lag-2 clean additionally: no such source within 3 px in the intervening
  lag-1 catalogue.
- Lag-3 clean additionally: no such source within 3 px in either the
  intervening lag-1 or lag-2 catalogue.
- Any row with a DQ-flagged pixel inside the r = 1.818 px aperture is
  excluded from fits (ndq > 0).
Sample C rows carry the same flags for the record but are not excluded by
them (the star itself is at the centre pixel by construction).

## Measurement (forced L2 pixel photometry, as PR920/PR1378)
L2 *_cal.asdf data+dq read by HTTP range requests (own copy of the range
reader in calio.py; nothing written to disk for images). data *
njy_per_pix (file meta) = nJy per pixel. Primary flux: pixel-centre
aperture sum r = 1.818 px (aper02 equivalent), sky per pixel = iteratively
3-sigma-clipped MEAN of the 10-16 px annulus excluding pixels within 3 px
of any successor-catalogue source centre (same detector); error from the
clipped annulus MAD propagated through the aperture. (Clipped-mean sky is
frozen from the start, following the PR1378 Amendment-A1 finding that
median sky is biased low in dense fields.) Secondary r = 3.636 px (aper04)
recorded. Measured at every target and every lag 1, 2, 3: centre at the
predecessor pixel, and shifted controls (+37,-29) px and (-29,+41) px at
the same lag (shifted controls at all lags, unlike PR1378 which measured
them at lag 1 only, so that each lag has its own same-lag control median).
Planted proof (standalone script 03b_planted.py, same aperture code):
synthetic stamps of known aperture flux from a bright predecessor target
added to empty pixels of the lag-1 successor image and recovered; recovery
fractions reported.

## Estimators, fits and detection gate (frozen)
Per-target paired flux at lag k: Fcorr_k = flux02(centre,k) -
mean(flux02(shiftA,k), flux02(shiftB,k)); errors in quadrature
(shift-mean error = sqrt(errA^2+errB^2)/2). R_k = Fcorr_k / pred_kron.
Per group, at each lag, report: n (clean, DQ-clean rows), raw centre median,
same-lag shifted-mean median, diff-of-medians DOM = centre median -
shifted median, DOM bootstrap SE (400 seeded resamples over targets,
seed 20261213, same resample indices applied to centre and shifted arrays),
paired-diff median (median of Fcorr), and median R.
- Headline lag-1 law (Sample A, clean rows): per (saturation flag x AB bin),
  pooled blocks; and per (block x saturation x AB bin) for the date split.
- Detection gate: a group is called a latent detection iff ALL hold:
  DOM > 0; paired-diff median > 0; DOM > 2 x bootstrap SE; and the same
  DOM on the symmetric-clean subset (no successor catalogue source within
  3 px of centre or of either shifted position, from the cached successor
  catalogue positions) > 0. Groups failing any item are bracketed limits.
- Decay: for each detected lag-1 group, DOM at lags 1/2/3 (same-lag shifted
  medians) and ratios DOM2/DOM1, DOM3/DOM1; plus, as diagnostics for the
  bright saturated group (saturated AB 16-19), paired per-target median
  ratios restricted to Fcorr_1 > 30 nJy. If no group is detected, DOMs by
  lag are still tabulated and no decay ratio is claimed as a measurement.
  Start-to-start cadence is 82.06 s throughout, so lag-count and elapsed
  time (82 s steps) are the same axis here and are stated as such.
- Per-detector: lag-1 DOM and paired-diff median per detector (all 18) for
  (i) saturated AB<19 and (ii) all-flag AB<17 Sample-A targets, with n and
  bootstrap SE; spread reported, no correction recommended unless a
  detector is consistent across both blocks.
- Per-date: lag-1 DOM/paired by block for saturated AB<17 and for each
  saturation x AB group.
- Shifted controls: median raw flux02 at shifted positions by lag (expected
  about 0 after sky subtraction).
- Positive control (catalogue-detected latents): Sample-A targets whose
  lag-1 successor catalogue has a source within 1.5 px of the predecessor
  pixel with aper04 S/N > 5, ratio aper04/pred_kron < 0.005 (below the
  contamination threshold) and not contamination-flagged: fraction
  recovered at > 3 sigma by forced pixel photometry (Fcorr_1), and median
  Fcorr_1/successor aper02 ratio. Reported as a photometry-consistency
  check; in the crowded M13 core many such sources are coincident sky
  sources.
- Scatter/outliers are reported as medians and percentiles; weighted means
  are tabulated only as supplementary diagnostics.

## Transient-like latent outliers (frozen gates; tabled only, never claimed as transients)
Part 1 (04_fit.py): a clean Sample-A lag-1 target (lag-1 clean, DQ-clean)
enters the preliminary outlier list iff flux_corr > 5 sigma_corr and
R_corr > 8 x the median R of its (saturation x AB bin) group (group n >= 50).
Part 2 (04b_bracket.py): the list is then restricted to symmetric-clean
targets (no lag-1 successor catalogue source within 3 px of centre or
either shifted position). Each surviving row then receives, and the table
records: (a) same-sky check — a catalogue source within 1.0 arcsec of the
successor-catalogue sky position of the latent candidate (derived by local
affine interpolation from successor catalogue sources, validated on the
first successor catalogue) in any other sampled exposure of the same
predecessor group (predecessor/lag2/lag3, any of the 18 detectors) ->
classified "sky source seen elsewhere", rejected; (b) Skydex index match
within 10 arcsec (code/skydex/match.py) -> recorded; (c) flux02/err02/R and
group ratio. Only rows NOT classified in (a) are called "unexplained latent
outliers" in the entry; even those are tabled as measurements at latent
pixels, not as transient candidates, and no new source is claimed from
this table.

## Machine, deliverables, credit
1 computing worker at a time; load gates for this task: wait while the
1-minute load is >= 40 before starting a compute step, never start at
>= 48; nice -n 19 ionice -c3; thread env vars = 1 set before numpy/scipy
import in every script. Own folders only: code/muse_m13persistence/,
work/muse_m13persistence/, skydex/muse_m13persistence/. No git, no PR, no
publication by the agent. Draft entry credit exactly: discoverer
"@pmcao"; found_by "@pmcao,
with Muse Ember 1.1 (AI agent)"; measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on
the public products".
Amendments, if any, will be dated below this line with reasons, and will
state what had already been measured when the amendment was made.

Amendment 2026-12-13 (post-fit supplementary diagnostic; stated after
04_fit.py and the first 04b_bracket.py run, before the entry was written):
the frozen kron-flux AB<15 saturated group shows no lag-1 latent
(diff-of-medians about -3 nJy) while AB 15-16/16-17/17-18 saturated groups
are detected at 66/53/23 nJy. Inspection of the already-measured target
table shows the kron AB<15 group in this crowded field is mis-binned:
its median aper02/kron flux ratio is 0.014 and its median PSF-flux AB is
18.7, i.e. kron_flux is inflated by neighbours/bleed for most of these
sources, and the subset with PSF AB<16 does show a large latent. As a
supplementary diagnostic only (headline frozen kron grouping, thresholds,
detection gate and outlier gates unchanged), 04b_bracket.py additionally
tabulates lag-1 brackets by PSF-flux AB bins and per-detector brackets at
fixed saturated kron AB 15-17, with the kron AB<15 group composition
quantified. No sample, measurement, or headline number changes.
