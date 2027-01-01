# Program 1043 main-pointing persistence / latent measurement — frozen rules

Date frozen: 2026-12-13, before any successor-exposure pixel flux or successor
catalogue latent match is measured for the analysis samples below. The only
data examined before freezing are exposure times, filters, catalogue footprint
centres and matched-source pixel displacements (astrometry only), from
`00_inventory.py`, `00b_displacements.py`, `00c_longpairs.py` and
`00d_tiletimes.py` (outputs in `work/muse_1043persistence/`: `inventory.csv`,
`consecutive_displacements.csv`, `pair_displacements.csv`, `longpairs.csv`,
`tile_exposure_times.csv`). No latent flux, and no successor-catalogue source
at a predecessor pixel for these samples, has been computed.

## Novelty / dedup (checked 2026-12-13 before freezing)
- PR920, Skydex `roman-wfi-persistence-decay-law`: forced L2 aperture
  photometry for 8,205 predecessor targets in 12 exposure triples in programs
  1084 (297 s) and 1049 (60 s); lag-1/2/3 latent flux and fraction versus
  predecessor AB/saturation, exposure time, and detector (wfi06 not sampled).
  Same-filter, equal-exposure-time pairs with pointing shifts over 60 arcsec;
  same-pointing repeats excluded.
- `muse_lmcpersistence` (programs 1006/1018, 66 s): dense-field bracketed
  limits, no detection under a frozen bracket gate; its estimator lessons
  (clipped-mean sky; bracket of diff-of-medians and paired difference with
  bootstrap errors and a symmetric-clean subset) are adopted here from the
  outset. No LMC number is re-measured or pooled. The bulge (1054) and
  ecliptic (1020/1083) persistence drafts likewise use other programs.
- `keppersistence` (program 1087 Kepler tile): no such folder exists on this
  host (glob-checked 2026-12-13); dedup is by program/pointing (1043 main
  pointing only) plus the Skydex index. This limitation is stated in the entry.
- This entry is restricted by design to the program-1043 main pointing only,
  in the three sibling epoch blocks E1 (2026-09-20..2026-10-08, 6 dates),
  E2 (2026-10-14..2026-11-06, 6 dates) and E3 (2026-11-11..2026-12-06, 5 dates)
  defined by the sibling deepvar/alert4 processing (F062/F158 compact cache).
  Exposure times are 66.41 s for F062/F158/F213/F184/F129/F106/F087 and
  60.09 s for F146 (tile-times inventory). No 1084/1049/1006/1018/1087 target
  or number is re-measured or pooled.

## Inventory findings that fix the design (2026-12-13, before freezing)
- Within-date repeats (four per filter per tile visit, 82 s start-to-start)
  are same-pointing: matched-source median pixel displacement per consecutive
  pair is at most about 2.5 px (median 0.8 px over 145 pairs). Cross-filter
  steps within a tile are 0.8-3.5 px, and most cross-date returns to the same
  tile are at most about 1 px. A latent at the predecessor pixel in such a
  successor sits under the star's own PSF and is not separable by aperture
  photometry; no same-pointing latent flux is claimed (Sample C below).
- Separated repeats (predecessor pixel displaced by at least 20 px on the
  sampled detector; see per-detector displacement table in 02_select.py)
  occur only at tile steps. Within an epoch block, the separated pairs in
  time order are: (a) three within-date tile steps, F158 last repeat of tile
  A to F062 first repeat of tile B, start-to-start 34.5-35.1 min, overall
  matched displacements 229-906 px; (b) three cross-date tile jumps at
  3.4-6.8 days. Epoch-to-epoch (E-block boundary) returns are at the same
  pixel (at most about 1 px) and give no separated pair.
- Each tile visit is eight filters in sequence (about 50 min). The F158
  predecessor pixel is therefore re-illuminated at the same pointing by the
  intervening tile-A filters (F184, F146, F087, F213) after the F158 block,
  and the last tile-A exposure (F213, repeat 4) ends 8.5-9.7 min (end to
  start) before the tile-B successor starts. Sample A elapsed times are
  thus bracketed: 35 min since the F158 predecessor exposure, about
  10-11 min start-to-start since the last tile-A illumination. The measured
  Sample-A latent is the combined decayed latent of the tile-A illumination
  sequence, reported as a bracket, never as a clean single-exposure lag-1
  decay point, and never pooled with PR920 lag-1/2/3 values.

## Sample A: within-epoch tile steps (primary, separated, about 35 min)
Three pairs, predecessor = last F158 repeat of tile A, successor lag 1 =
first F062 exposure of tile B, lag 2 = next F062 exposure in time (segment
002 repeat 1, about 1.7 min later):
- A1 (E2): pred r0104304001001005001_0004 (f158) -> succ1
  r0104304002001001001_0001 (f062), succ2 r0104304002001002001_0001 (f062).
- A2 (E3): pred r0104305001001005001_0004 (f158) -> succ1
  r0104305002001001001_0001 (f062), succ2 r0104305002001002001_0001 (f062).
- A3 (E3): pred r0104306001001005001_0004 (f158) -> succ1
  r0104306002001001001_0001 (f062), succ2 r0104306002001002001_0001 (f062).
All 18 detectors. No E1 within-date tile step exists in the F062/F158 cache
(the E1 separated pair is the Sample-B1 cross-date jump).

## Sample B: cross-date tile jumps within an epoch block (days bracket)
Predecessor = last repeat of the filter on the predecessor tile date,
successor = first exposure of the same filter on the successor tile date
(same filter, 66.41 s both). Six pair-instances (three jumps x F062/F158):
- B1 (E1): 2026-09-21 tile r0104302002 -> 2026-09-28 tile r0104303001
  (elapsed about 6.7 d; overall matched displacement about 160 px).
- B2 (E2): 2026-10-18 tile r0104304001 -> 2026-10-23 tile r0104304003
  (elapsed about 5.6 d; displacement about 216-260 px).
- B3 (E3): 2026-11-11 tile r0104305001 -> 2026-11-15 tile r0104305003
  (elapsed about 3.4 d; displacement about 893-898 px).
Detector subsets rotate in blocks of six by pair-instance order
(B1-F062 wfi01-06, B1-F158 wfi07-12, B2-F062 wfi13-18, B2-F158 wfi01-06,
B3-F062 wfi07-12, B3-F158 wfi13-18; all 18 detectors sampled twice).
Epoch-to-epoch lags are days and the decay at such lags cannot be fitted
from these data alone: Sample B is reported as a separate days-lag bracket
(expected latent effectively zero under any minutes-scale decay law),
never pooled with Sample A and never used in a decay ratio.

## Sample C: same-pointing repeats (diagnostic only, no latent flux)
The 145 within-date consecutive repeat pairs, 22 within-tile cross-filter
steps, and same-tile cross-date returns catalogued in the inventory
(median displacements at most about 2.5 px within date) are reported as a
displacement table only. No forced photometry at a same-pointing
predecessor pixel is used as a latent measurement, because the star sits
on that pixel in the successor.

## Predecessor targets (from the sibling F062/F158 compact L4 cache)
Per sampled detector: finite x_psf/y_psf in [60, 4030] px (shifted controls
and annuli stay on the detector); psf_flux > 0;
AB_psf = 31.4 - 2.5*log10(psf_flux) in bins [<15, 15-16, 16-17, 17-18,
18-19, 19-20, 20-21]; no other predecessor catalogue source with psf_flux
> 1% of the target within 12 px. Within each (detector, AB bin, pair) at
most 8 targets (Sample A) or 5 (Sample B), chosen by seeded shuffle
(seed 20261213). Recorded: psf_flux, aper02_flux, image_flags (saturated =
bit 2, as in PR920), x_psf, y_psf, ra_psf, dec_psf, and for the lag-1
successor catalogue the source nearest the predecessor pixel (same
detector, within 2.5 px): distance, aper02_flux, aper02_flux_err, ra, dec.
The compact cache has no kron_flux or aper04 columns; predecessor brightness
and the contamination/positive-control fluxes therefore use psf_flux and
aper02_flux throughout, stated in the entry. Per-(pair, detector) matched
pixel displacement (predecessor to lag-1 successor, catalogue astrometry)
is recorded; (pair, detector) rows with displacement under 20 px are
flagged and excluded from fits.

## Contamination exclusions (catalogue-based, frozen; flagged rows kept, excluded from fits)
- Lag-1 fit: any successor (lag-1) catalogue source on the same detector
  within 2.5 px of the predecessor pixel with aper02_flux > 0.005 *
  pred_psf_flux and aper02_flux > 10 * aper02_flux_err (a real sky source
  at the latent pixel; the expected latent ratio about 1e-4 is 50x below).
- Lag-2 fit (Sample A): additionally the same test within 3 px in the
  lag-1 catalogue and within 2.5 px in the lag-2 catalogue (cumulative).
- Any row with a DQ-flagged pixel inside the r = 1.818 px aperture, or with
  per-(pair, detector) displacement under 20 px.
Sample B uses the lag-1 rule only.

## Measurement (forced L2 pixel photometry, as PR920; bracket estimator frozen here)
L2 *_cal.asdf data+dq read by HTTP range requests (own copy of the range
reader in calio.py; nothing written to disk for images). data *
njy_per_pix (file meta) = nJy per pixel. Primary flux: pixel-centre
aperture sum r = 1.818 px (aper02 equivalent), sky per pixel = iteratively
3-sigma-clipped MEAN of the 10-16 px annulus excluding pixels within 3 px
of any successor-catalogue source centre (same detector); error from the
clipped annulus MAD propagated through the aperture. (Clipped-mean sky is
frozen from the outset: the LMC measurement showed median sky biased low
by 150-200 nJy in dense fields.) Secondary r = 3.636 px recorded. Measured
at every target: centre at lags 1, 2 (Sample A) and lag 1 (Sample B);
shifted pixels (+37,-29) and (-29,+41) px at lag 1 (both samples).
Planted proof (standalone 03b_planted.py, before any headline use):
synthetic stamps of known aperture flux (a real bright-star stamp from the
Sample-A1 F158 predecessor wfi01 image) added to empty pixels of the
Sample-A1 F062 successor wfi01 image and recovered with the same aperture
code; recovery fractions reported.

## Controls, brackets and fits (frozen)
Per-target lag-1 shifted mean S = mean(flux at the two shifted pixels,
lag 1), with error propagated in quadrature. For each group
(sample x saturation flag x AB bin) on clean rows, report: n, centre median,
shifted median, diff-of-medians DOM = median(centre) - median(S),
paired-difference median PD = median(centre - S), bootstrap SE of DOM
(400 resamples over targets, seed 20261213), and DOM on the symmetric-clean
subset (no lag-1 successor catalogue source within 3 px of centre or either
shifted position). A group is called a latent detection iff ALL hold:
DOM > 0; PD > 0; DOM > 2 x its bootstrap SE; DOM_sym > 0; n >= 30.
Groups failing any item are reported as bracketed limits (DOM +/- SE and
PD), not detections. Unsaturated AB 18-21 bins are the control groups.
- Decay: for Sample A detected groups only, lag2/lag1 from centre medians
  by lag minus the lag-1 shifted-mean median, with n; the 82 s-1.7 min
  lag-1-to-lag-2 interval at about 35 min elapsed (about 10-11 min since
  last tile-A illumination) is stated, and no decay law is fitted across
  samples. Sample B (days) is never in a decay ratio.
- Per-detector: DOM at lag 1 for clean saturated AB<18 Sample-A targets
  per detector (all 18), with n; no correction recommended unless a
  detector is consistent across at least two pairs.
- Per-filter/pair: Sample A is a single cross-filter combination
  (F158 -> F062); report DOM per pair (A1/A2/A3, i.e. per epoch block)
  for saturated AB<18. Sample B per filter (F062/F158) DOMs pooled over
  the three jumps only within Sample B, and per jump in the tables.
- Shifted controls: median flux at the two shifted pixels at lag 1 per
  AB bin (expected about 0 in the clipped-mean estimator).
- Positive control: targets whose lag-1 successor catalogue has a source
  within 1.5 px of the predecessor pixel with aper02 S/N > 5,
  aper02/pred_psf < 0.005 and not contamination-flagged: fraction
  recovered at > 3 sigma by forced photometry (paired-difference flux),
  and median pixel/catalogue aper02 ratio. Reported separately for
  Sample A (cross-filter, colour caveat) and Sample B (same-filter).

## Transient-like latent outliers (frozen gates; tabled only, never claimed)
A clean (not contamination/DQ/displacement-flagged) target from Sample A or
B enters the outlier table iff ALL hold: lag-1 paired-difference flux02
> 5 sigma; centre-minus-shifted flux02 > 0; R1 = paired_diff_flux02 /
  pred_psf_flux > 8 x the median R1 of its (sample x saturation x AB bin)
  group (group n >= 50); symmetric-clean (no lag-1 successor catalogue
  source within 3 px of centre). Each tabled row receives: (a) same-sky
  check — sky position of the latent pixel by local affine interpolation
  from lag-1 successor catalogue sources (validated on that catalogue),
  then a catalogue source within 1.0 arcsec in any other sampled exposure
  catalogue of the same pair (predecessor, lag 2 where present, any sampled
  detector) -> "sky source seen elsewhere"; (b) Skydex index match within
  10 arcsec (code/skydex/match.py). Only rows not classified in (a) are
  called "unexplained latent outliers"; even those are measurements at
  latent pixels, not transient candidates, and no new source is claimed.
If the table would exceed 450 KB, only the 400 rows with largest
paired-difference significance are tabled and the truncation is stated.

## Machine, deliverables, credit
1 computing worker at a time; load gates for this task: wait while the
1-minute load is >= 40 before starting a compute step, never start at
>= 48 (read via /proc/loadavg or uptime); nice -n 19 ionice -c3; thread
env vars = 1 set before numpy/scipy import in every script. Own folders
only: code/muse_1043persistence/, work/muse_1043persistence/,
skydex/muse_1043persistence/. No git, no PR, no publication by the agent.
Draft entry credit exactly: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out
by Muse Ember 1.1 (AI agent) on the public products".
Amendments, if any, will be dated below this line with reasons, and will
state what had already been measured when the amendment was made.
Amendment 2026-12-13 (planted-proof mechanics, before any image read): 03b_planted.py initially split the 03_measure.py header at the first occurrence of the jobs-dict marker, which appeared in a comment line, so the exec header contained no measure function (KeyError, exit before any L2 read). Fixed by splitting at the actual jobs-dict line (03_measure.py comment reworded; no measurement code changed). Recorded here per RULES.md amendment policy; no thresholds or samples affected.

Amendment 2026-12-14 (outlier-table clarification, after 04_fit.py and
05_outliers.py had run; no gate, sample or measurement changed): the frozen
outlier gate compares R1 with 8 x the group median R1. For groups whose
median R1 is negative (several unsaturated and Sample-B groups, where the
median paired difference is a few nJy below zero), the frozen test is
passed by any positive R1, and the tabled ratio_to_median for those rows is
negative by arithmetic. The gate is unchanged; the entry states the
outlier counts without interpreting ratio_to_median for such groups, and
no row is claimed as a transient in any case.
