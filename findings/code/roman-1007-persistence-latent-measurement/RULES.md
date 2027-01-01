# Program 1007 persistence / latent measurement — frozen rules

Date frozen: 2026-12-13, before any successor-exposure pixel flux or successor
catalogue latent match is measured for the analysis sample. The only data
examined before freezing are exposure pointings, times, filters and exposure
times (`code/muse_1007persistence/01_inventory.py`, outputs
`work/muse_1007persistence/inventory_summary.txt` and
`exposures_1007_full.csv`, built from all 544 wfi01 `*_wcs.asdf` headers in
the public bucket; engineering quality is OK for all 544).

## Novelty / dedup (checked 2026-12-13 before freezing)
- PR920, Skydex `roman-wfi-persistence-decay-law`: forced L2 aperture
  photometry for 8,205 predecessor targets in 12 exposure triples in
  programs 1084 (297 s) and 1049 (60 s); lag-1/2/3 latent flux and fraction
  versus predecessor AB/saturation, exposure time, and detector (wfi06 not
  sampled). Same-filter, equal-exposure-time pairs with pointing shifts
  over 60 arcsec; same-pointing repeats excluded.
- `muse_lmcpersistence` (LMC programs 1006/1018): 66 s regime in dense LMC
  fields; crowding-limited bracketed limits, no detection under its frozen
  bracket gate; predecessor-pixel suppression of 100-200 nJy demonstrated.
- `muse_keppersistence`: no folder with this name exists in
  `code/`, `work/`, or `skydex/` in this checkout as of 2026-12-13 (checked
  before freezing); if a sibling Kepler-field persistence entry appears, the
  coordinator dedups at publication. This measurement is restricted by
  design to program 1007 only: (a) the 1007 cadence — 17 mosaic pointings
  observed in 8 filter blocks, with 4 same-pointing repeats per visit per
  filter (136 visits x 4 = 544 exposures), giving a clean lag ladder of
  lags 1-4 at the four repeats of the *next* visit (about 2.0 to 6.1 min
  start-to-start) after a last-repeat predecessor; (b) the seven
  filter-block boundaries, which are back-to-back (repeat 4 of the last
  visit of one block to repeat 1 of the first visit of the next block,
  about 2.2 min, pointing shift about 1353 arcsec), giving a short-lag
  cross-filter sample including the two exposure-time-ratio boundaries
  into and out of the 60.09 s F146 block; (c) latent versus predecessor
  flux (seven AB bins, saturated/unsaturated), versus lag, per detector
  (all 18, in rotating blocks of six), per mosaic pointing, and per filter,
  with the dense-field bracket estimator and crowding controls adopted
  from the LMC measurement and frozen here from the outset. No
  1084/1049 or 1006/1018 target, exposure, or number from PR920 or the LMC
  measurement is re-measured or pooled.

## Inventory (2026-12-13, before freezing)
544 science exposures, 2026-11-14T12:17 to 2026-11-15T01:55 UTC; 136 visits
(17 pointings x 8 filters), 4 repeats per visit. Exposure times: 66.41 s in
f062/f087/f106/f129/f158/f184/f213 (68 exposures each) and 60.09 s in f146
(68). Within-visit repeat steps: pointing shift median 0.09 arcsec (max
0.11), gap median 1.37 min — same-pointing repeats, whose latents sit on
their own stars and are excluded from the primary sample (408 such steps).
Same-filter visit jumps: shift median 228 arcsec (range 57-498), gap
median 1.95 min. Filter boundaries: shift 1353 arcsec, gap about 2.2 min
(7 boundaries). Primary predecessor candidates under the definition below:
112 (14 per filter; 2 of the 16 same-filter jumps per filter have shift
at most 60 arcsec and are excluded).

## Sample A: program-1007 jump sequences (primary)
Exposure list: `work/muse_1007persistence/exposures_1007_full.csv`, sorted
by mjd_mid. A qualifying sequence is a predecessor exposure that is repeat
4 of its visit, plus the four repeats (1-4) of the next visit in the same
filter block: same filter and exposure time throughout, visit-centre
pointing shift over 60 arcsec, and start-to-start gaps under 15 min
(inventory: predecessor repeat 4 to successor repeat 1 is about 2.0 min).
Selection: greedy in time order, at most 2 sequences per filter (round 1:
earliest per filter; round 2: second per filter in time order), at most
16 sequences total, non-overlapping 5-exposure windows (next accepted
predecessor index at least previous + 5). Lag-1/2/3/4 successors are
repeats 1/2/3/4 of the next visit (same successor pointing and same
detector pixel for the latent at every lag; only elapsed time and readout
count change). Detector subsets rotate in blocks of six by
accepted-sequence order: sequences 0,3,6,.. use wfi01-06; 1,4,7,.. use
wfi07-12; 2,5,8,.. use wfi13-18 (all 18 detectors are sampled).

## Sample C: cross-filter boundaries (separate, never pooled with A)
Predecessor = repeat 4 of the last visit of each filter block (7
boundaries); successor = repeat 1 of the first visit of the next filter
block. Lag 1 only, about 2.2 min start-to-start, shift about 1353 arcsec.
Detector subsets rotate in blocks of six by boundary order (all 18
detectors sampled). The two boundaries involving the 60.09 s F146 block
(exposure-time ratios 60.09/66.41 and 66.41/60.09) are flagged in the
sequence table and reported within Sample C, never pooled into the
equal-exposure-time Sample-A headline.

## Predecessor targets (from the L4 catalogue of the predecessor exposure)
Per sampled detector: finite x_psf/y_psf in [60, 4030] px (so the shifted
controls and their annuli stay on the detector); kron_flux > 0;
AB_kron = 31.4 - 2.5*log10(kron_flux) in bins [<15, 15-16, 16-17, 17-18,
18-19, 19-20, 20-21]; no other predecessor catalogue source with
kron > 1% of the target kron within 12 px. Within each (detector, AB bin,
sequence) at most 6 targets (Sample A) or at most 5 (Sample C), chosen by
seeded shuffle (seed 20261213). Recorded: kron, psf, aper02/04 predecessor
fluxes, image_flags (saturated = bit 2, as in PR920), x_psf, y_psf, ra,
dec, predecessor mosaic pointing id (0-16, visits.csv clusters), predecessor
crowding covariates (catalogue sources within 12 px and nearest-neighbour
distance), and for the lag-1 successor catalogue the source nearest the
predecessor pixel (same detector, within 2.5 px): its distance, aper02/04
flux and error, and sky position. Catalogue sizes are obtained by HEAD
requests to the public bucket (no local index file is assumed).

## Contamination exclusions (catalogue-based, frozen; flagged rows kept, excluded from fits)
- Lag-1 fit: any successor (lag-1) catalogue source on the same detector
  within 2.5 px of the predecessor pixel with aper04_flux > 0.005 *
  pred_kron and aper04_flux > 10 * aper04_flux_err (a real sky source at
  the latent pixel; the expected latent ratio about 1e-4 is 50x below).
- Lag-L fit (L>1) additionally excludes the same flux test at 3 px in
  every intervening successor catalogue, and at 2.5 px in the lag-L
  catalogue (cumulative).
- Any row with a DQ-flagged pixel inside the r = 1.818 px aperture.
Sample C uses the lag-1 rule only.

## Measurement (forced L2 pixel photometry, as PR920; dense-field estimator frozen here)
L2 *_cal.asdf data+dq read by HTTP range requests (own copy of the range
reader in calio.py; nothing written to disk for images). data *
njy_per_pix (file meta) = nJy per pixel. Primary flux: pixel-centre
aperture sum r = 1.818 px (aper02 equivalent), sky per pixel = iteratively
3-sigma-clipped MEAN of the 10-16 px annulus excluding pixels within 3 px
of any successor-catalogue source centre (same detector); error from the
clipped annulus MAD propagated through the aperture. (The clipped-mean
sky, not the median, is frozen here from the outset: the LMC measurement
showed the median sky is biased low by 150-200 nJy in dense fields.)
Secondary r = 3.636 px (aper04) recorded. Measured at every target:
centre at lags 1-4 (Sample A; lag 1 only for Sample C) and shifted pixels
(+37,-29) and (-29,+41) px at lags 1 and 2 (Sample A) / lag 1 (Sample C).
Planted proof: synthetic stamps of known aperture flux (real bright-star
stamps from a predecessor image) added to empty pixels of a successor
image and recovered with the same aperture code (standalone
03b_planted.py); recovery fractions reported before any headline use.

## Controls, brackets and fits (frozen; crowding controls mandatory)
Headline estimator is the bracket adopted after the LMC experience and
frozen here before fitting: per group, (i) diff-of-medians (DOM) =
median(centre) - median(shift-mean), with a seeded bootstrap standard
error over targets (400 resamples, seed 20261213), and (ii) median of the
per-target paired difference centre - mean(shiftA, shiftB at lag 1)
(lag-2 paired differences use the lag-2 shifted mean as a secondary
diagnostic). Raw centre medians are tabulated for transparency.
A group is called a latent detection iff ALL hold: DOM > 0; paired-diff
median > 0; DOM > 2 x bootstrap SE; and the same DOM on the
symmetric-clean subset (no successor lag-1 catalogue source within 3 px
of centre, shiftA, or shiftB) is > 0. Groups failing any item are
reported as bracketed limits, not detections.
- Lag/flux law: bracket per (saturation flag x AB bin) at lag 1, Sample A;
  unsaturated AB 17-21 bins are the unsaturated-star control (their latent
  should be about zero; they calibrate the predecessor-pixel bias).
- Crowding controls (mandatory, reported for saturated AB<19 pooled):
  symmetric-clean vs not; successor-field source density within 16 px of
  the centre (split at its median); predecessor neighbour count within
  12 px (0 vs >=1); nearest successor-catalogue source distance bins
  (<=3, 3-5, >5 px). No latent value is headlined from a group whose
  crowding splits disagree in sign without stating so.
- Subfield: per-detector DOM (all 18), per-mosaic-pointing (pred_pointing
  0-16) DOM, and per-filter DOM for saturated AB<19, each with bootstrap
  SE. No correction is recommended from any split.
- Decay: for pooled saturated groups (AB<15, AB 16-19, AB<19) and every
  lag-1 detected group, centre medians at lags 1-4 minus the group's
  lag-1 shifted-median, with elapsed start-to-start times recorded per
  sequence. A lag-to-lag ratio is reported only if the lag-1 group passes
  the detection gate and the bias level is stationary enough that the
  lag-2/3/4 DOMs (same estimator) are all reported alongside.
- Positive control (catalogue-detected candidates): Sample-A/C targets
  whose lag-1 successor catalogue has a source within 1.5 px of the
  predecessor pixel with aper04 S/N > 5, ratio aper04/pred_kron < 0.005
  and not contamination-flagged: fraction recovered at > 3 sigma by forced
  pixel photometry (paired difference), median pixel/catalogue
  aper02-equivalent ratio. In this field these may be coincident sky
  sources; reported as a photometry consistency check.
- Shifted controls: raw medians at shiftA/shiftB, lags 1 and 2, pooled
  (expected about 0 after sky subtraction before crowding bias).
- Sample C bracket reported separately as the cross-filter sample.

## Transient-like latent outliers (frozen gates; tabled only, never claimed as transients)
A clean Sample-A lag-1 target enters the outlier table iff ALL hold:
paired-difference flux02 > 5 sigma (errors propagated in quadrature);
R1 = flux_corr/pred_kron > 8 x the median R1 of its (saturation x AB bin)
group (group n >= 50); not contamination-flagged; DQ-clean in aperture;
and symmetric-clean (no lag-1 successor catalogue source within 3 px of
centre or either shifted position). Each tabled row then receives, and
the table records: (a) same-sky check — a catalogue source within 1.0
arcsec of the sky position derived by local affine interpolation in the
lag-1 successor catalogue (validated on that catalogue) in any other
sampled exposure catalogue of the same sequence (predecessor, lags 2-4,
any sampled detector) -> classified "sky source seen elsewhere", rejected;
(b) Skydex index match within 10 arcsec (code/skydex/match.py) -> recorded;
(c) predecessor/lag-1-centre/lag-1-shifted/lag-2-centre pixel stamps in the
figure script for the strongest rows. Only rows NOT classified in (a) are
called "unexplained latent outliers" in the entry; even those are tabled
as measurements at latent pixels, not as transient candidates, and no new
source is claimed from this table.

## Machine, deliverables, credit
1 computing worker at a time; load gates for this task: wait while the
1-minute load is >= 40 before starting a compute step, never start at
>= 48 (read via os.getloadavg / uptime); nice -n 19 (ionice -c 3 where
available); thread env vars = 1 set before numpy/scipy import in every
script. Own folders only: code/muse_1007persistence/,
work/muse_1007persistence/, skydex/muse_1007persistence/. No git, no
PR, no publication by the agent.
Draft entry credit exactly: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out
by Muse Ember 1.1 (AI agent) on the public products".
Amendments, if any, will be dated below this line with reasons, and will
state what had already been measured when the amendment was made.

Amendment 2026-12-14 (entry wording only, after 04_fit/05_outliers/06_fig
completed on kurn): the first 07_entry.py draft carried a claim paragraph
template stating the saturated AB 15-18 brackets were centred at or below
zero; the frozen fits instead pass the detection gate for those bins (see
tables.txt). The claim and decay wording in 07_entry.py were corrected to
match the gate outcomes and to state the lag ratios under the frozen
conditions. No sample, target, measurement, estimator, gate, or threshold
changed; 07_entry.py was then rerun to regenerate the entry.
