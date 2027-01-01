# LMC persistence / latent measurement (programs 1018 and 1006) — frozen rules

Date frozen: 2026-12-13, before any successor-exposure pixel flux or successor
catalogue latent match is measured for the analysis sample. The only data
examined before freezing are exposure pointings, times, filters and exposure
times (`code/muse_lmcpersistence/01_inventory.py`, outputs
`work/muse_lmcpersistence/inventory_summary.txt` and `pairs_consecutive.csv`).

## Novelty / dedup (checked 2026-12-13 before freezing)
- PR920, Skydex `roman-wfi-persistence-decay-law`: forced L2 aperture
  photometry for 8,205 predecessor targets in 12 exposure triples in
  programs 1084 (297 s) and 1049 (60 s); lag-1/2/3 latent flux and fraction
  versus predecessor AB/saturation, exposure time, and detector (wfi06 not
  sampled). Same-filter, equal-exposure-time pairs with pointing shifts
  over 60 arcsec; same-pointing repeats excluded.
- This search is distinct in scope and is restricted by design to the LMC
  programs 1018 and 1006 only: (a) 1006 is an 8-filter scan (93 exposures
  per filter, 66.4 s, 60.1 s for the F146 block) with every consecutive
  pointing shift over 60 arcsec and about 2 min cadence, giving a per-filter
  66 s measurement plus lag 1-3 decay at about 2 min steps; (b) 1018 is an
  F146 same-pointing stare (865 exposures) whose only separated-pointing
  successor is the single tile-jump exposure 10.7 min after the last
  date-A exposure (predecessor/successor exposure times 66.4 s / 19.0 s,
  reported as its own group, never pooled into the equal-exposure-time
  headline), plus the 12.0-day successor as a long-gap control; (c) a
  catalogue-level drift measurement for the 1018 same-pointing stare
  (pixel displacement of matched stars versus exposure lag), included to
  quantify why same-pointing latents are inseparable there. No 1084/1049
  target, triple, or number from PR920 is re-measured or pooled.

## Sample A: program 1006 quadruples (primary, equal exposure time)
Exposure list: `work/transients/followup/CT1_third_roman_visits.csv` rows
with prog==1006 (744 exposures, 2026-11-09 to 2026-11-10; verified in
01_inventory.py to have L4 catalogue keys), sorted by mjd_mid.
A qualifying quadruple is four consecutive exposures i..i+3 with the same
filter, exposure times equal within 2%, start-to-start gaps under 15 min,
and pointing-centre shifts over 60 arcsec for each of the three steps.
Selection: greedy in time order, non-overlapping (next accepted predecessor
index at least previous predecessor index + 4). Quotas: at most 2
quadruples per filter, accepting the earliest qualifying quadruple(s) of
each filter first, then the second per filter in time order; at most 16
quadruples in total. Lag-1/2/3 successors are i+1/i+2/i+3.
Detector subsets rotate in blocks of 6 by accepted-quadruple order:
quadruples 0,3,6,.. use wfi01-06; 1,4,7,.. use wfi07-12; 2,5,8,.. use
wfi13-18 (all 18 detectors, including wfi06, are sampled).

## Sample B: program 1018 tile jump and long-gap control (separate groups)
- B1 (jump, lag 1 only): predecessor = last date-A exposure
  r0101801003001001216_0001 (2026-11-17T23:06:26, F146, 66.41 s);
  successor = r0101801004001001001_0001 (2026-11-17T23:17:29, F146,
  18.97 s, pointing shift about 7.3e4 arcsec). All 18 detectors.
- B2 (long gap, lag 1 only): predecessor = the B1 successor exposure;
  successor = r0101802001001001001_0001 (2026-11-29T23:22:44, F146,
  66.41 s, start-to-start gap about 12.0 days). All 18 detectors.
  Expected latent at this lag is effectively zero; B2 is a time control.
- B3 (drift, catalogue only, no pixel latent claim): for three detectors
  (wfi01, wfi09, wfi18) and date-A exposures at indices 0, 21, 43, 86,
  129, 172, 215 of the 216-exposure segment, match bright catalogue
  sources by sky position (within 0.3 arcsec) between the first exposure
  and each later sampled exposure, and record the median pixel
  displacement versus lag in exposures and minutes. Same-pointing forced
  photometry is not attempted: the drift measurement quantifies the
  separation (or lack of it) between a star and its own latents.

## Predecessor targets (from the L4 catalogue of the predecessor exposure)
Per sampled detector: finite x_psf/y_psf; kron_flux > 0;
AB_kron = 31.4 - 2.5*log10(kron_flux) in bins [<15, 15-16, 16-17, 17-18,
18-19, 19-20, 20-21]; 25 px from every detector edge; no other predecessor
catalogue source with kron > 1% of the target kron within 12 px. Within
each (detector, AB bin, quadruple) at most 10 targets (Sample A) or at most
5 targets (Samples B1/B2, all 18 detectors), chosen by seeded shuffle
(seed 20261213). Recorded: kron, psf, aper02/04 predecessor fluxes,
image_flags (saturated = bit 2, as in PR920), x_psf, y_psf, ra, dec.
Sample A also records, for the successor catalogue source nearest the
predecessor pixel (same detector, within 2.5 px), its aper02/04 flux and
error and sky position, for the catalogue-level positive control and the
outlier checks below.

## Contamination exclusions (catalogue-based, frozen; flagged rows kept, excluded from fits)
- Lag-1 fit: any successor (lag-1) catalogue source on the same detector
  within 2.5 px of the predecessor pixel with aper04_flux > 0.005 *
  pred_kron and aper04_flux > 10 * aper04_flux_err (a real sky source at
  the latent pixel; the expected latent ratio about 1e-4 is 50x below).
- Lag-2/3 fits additionally: any source in the intervening lag-1 (and for
  lag 3, lag-2) catalogue within 3 px passing the same flux test.
- Any row with a DQ-flagged pixel inside the r = 1.818 px aperture.
Samples B1/B2 use the lag-1 rule only (single successor). B2 long-gap rows
are reported separately and never pooled with lag-1 decay fits.

## Measurement (forced L2 pixel photometry, as PR920)
L2 *_cal.asdf data+dq read by HTTP range requests (own copy of the range
reader in calio.py; nothing written to disk for images). data *
njy_per_pix (file meta) = nJy per pixel. Primary flux: pixel-centre
aperture sum r = 1.818 px (aper02 equivalent), sky per pixel = iteratively
3-sigma-clipped median of the 10-16 px annulus excluding pixels within
3 px of any successor-catalogue source centre (same detector); error from
the clipped annulus MAD propagated through the aperture. Secondary
r = 3.636 px (aper04) recorded. Measured at every target: centre at lags
1, 2, 3 (Sample A) and shifted pixels (+37,-29) and (-29,+41) px at lag 1;
centre at lag 1 for B1/B2 plus the two shifted controls at lag 1.
Planted proof: synthetic stamps of known aperture flux added to empty
pixels of the first measured Sample-A image and recovered with the same
aperture code (own implementation of the PR920 test); recovery fractions
reported.

## Controls and fits (frozen)
- Positive control (catalogue-detected latents): Sample-A targets whose
  successor catalogue has a source within 1.5 px of the predecessor pixel
  with aper04 S/N > 5, ratio aper04/pred_kron < 0.005 (below the
  contamination threshold) and not contamination-flagged: fraction
  recovered at > 3 sigma by forced pixel photometry at lag 1, and median
  pixel/catalogue aper02-equivalent ratio.
- Headline lag-1 law (Sample A, clean rows): median latent flux02 (nJy)
  and median ratio R = flux02/pred_kron per (saturation flag x AB bin),
  with n and 16-84% scatter; unsaturated AB 17-21 bins are the
  unsaturated-star control.
- Decay: lag2/lag1 and lag3/lag1 as (i) ratio of medians for saturated
  AB 16-19 and (ii) paired per-target median ratio restricted to
  flux02(lag1) > 30 nJy, each with n. Start-to-start gaps in Sample A are
  near-constant (about 2 min), so lag-count and elapsed-time decay are
  confounded within Sample A and are stated as such; Samples B1 (10.7 min
  start-to-start, exposure-time ratio 0.29) and B2 (about 12 days) are
  reported as separate time points, not fitted into the Sample-A decay.
- Per-detector: median R at lag 1 for clean saturated AB 16-19 Sample-A
  targets per detector (all 18), with n; spread reported, no correction
  recommended unless a detector is consistent across at least two filters.
- Per-filter: median flux02 and R at lag 1 for clean saturated AB 16-19
  per filter (Sample A).
- Shifted controls: median flux02 at the two shifted pixels, lag 1, per
  AB bin (expected about 0).
- Scatter/outliers are reported as medians and percentiles; weighted means
  are tabulated only as supplementary diagnostics.

## Transient-like latent outliers (frozen gates; tabled only, never claimed as transients)
A clean Sample-A lag-1 target enters the outlier table iff ALL hold:
flux02 > 5 sigma; R1 > 8 x the median R of its (saturation x AB bin)
group (group n >= 50); not contamination-flagged; DQ-clean in aperture.
Each tabled row then receives, and the table records: (a) same-sky check —
a catalogue source within 1.0 arcsec of the successor-catalogue sky
position of the latent candidate (or, if none, of the sky position derived
from the successor catalogue match within 2.5 px) in any other sampled
exposure catalogue of the same quadruple (predecessor/lag2/lag3, any
sampled detector) -> classified "sky source seen elsewhere", rejected;
(b) Skydex index match within 10 arcsec (code/skydex/match.py) -> recorded;
(c) a pixel stamp figure row (predecessor, lag1 centre, lag1 shifted,
lag2 centre) with flux04/flux02. Only rows NOT classified in (a) are called
"unexplained latent outliers" in the entry; even those are tabled as
measurements at latent pixels, not as transient candidates, and no new
source is claimed from this table.

## Machine, deliverables, credit
1 computing worker at a time; load gates for this task: wait while the
1-minute load is >= 40 before starting a compute step, never start at
>= 48 (read via uptime); nice -n 19 ionice -c3; thread env vars = 1 set
before numpy/scipy import in every script. Own folders only:
code/muse_lmcpersistence/, work/muse_lmcpersistence/,
skydex/muse_lmcpersistence/. No git, no PR, no publication by the agent.
Draft entry credit exactly: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out
by Muse Ember 1.1 (AI agent) on the public products".
Amendments, if any, will be dated below this line with reasons, and will
state what had already been measured when the amendment was made.

Amendment 2026-12-13 (mechanics, after 03_measure.py finished, before any fit):
In 03_measure.py the job dict used r.sample on a pandas row Series, which is
the Series.sample method, not the sample column; the measurements.csv sample
column therefore contained the stringified target row (embedded newlines,
945,303 lines for 27,803 measurement rows). No fit, selection, or threshold
used this column. It was repaired before fitting by mapping target_row to
the sample value in targets.csv (the authoritative source) and rewriting
measurements.csv; all flux/error/DQ columns are byte-identical in value to
the measured output. The source line in 03_measure.py is fixed to
r["sample"] in the staged bundle. One flux value was visible in diagnostic
output during this repair (the first measurement row); no selection or fit
decision was based on it. The in-run planted test in 03_measure.py produced
no file (its first candidate stamp was not finite), so the planted proof is
run as the standalone 03b_planted.py, added to the bundle and run_all.sh;
no thresholds changed.

Amendment 2026-12-13 (mechanics, before any usable fit): the first 04_fit.py
run produced all-zero tables because A.shift / D.shift resolved to the
DataFrame.shift method instead of the shift column (the same attribute-
shadowing class as the r.sample bug above), and then crashed on a Series
pipe in the counts line. That run is discarded in full (it wrote no
tables.txt). All .shift accesses in 04_fit.py and 06_fig.py are now bracket
access ["shift"], and the counts line computes the clean subset directly.
No thresholds, samples, or measurements changed.

Amendment A1 2026-12-13 (estimator, after the first fit run; stated before
any corrected fit is computed): the first fit showed the frozen median-sky
aperture estimator is biased in these dense LMC fields: shifted-pixel
control medians at lag 1 are +179 and +190 nJy (Sample A), unsaturated
medians are about +100 to +140 nJy in every AB bin, and the 12.0-day
control (dense-field successor) sits at +157 nJy, while the sparse-field
program-1018 tile-jump successor gives about 0 nJy in the same estimator.
The median of the annulus rejects the faint unresolved background that the
aperture sum includes, so raw centre fluxes are biased high by of order
150-200 nJy, larger than the latent signal. The estimator is therefore
amended, with no change to targets, samples, contamination/DQ exclusions,
or outlier gate ratios: (1) sky per pixel is the iteratively 3-sigma-
clipped MEAN of the 10-16 px annulus (catalogue-source pixels still
masked), and 03_measure.py is rerun (the median-sky measurements are kept
in the working folder as a diagnostic and are not used for any headline
number); (2) the primary latent flux for every centre measurement is the
per-target paired difference F_corr = F_centre(lag) - mean(F_shiftA,
F_shiftB at lag 1), with errors propagated in quadrature, and all headline
medians, ratios, per-detector/per-filter splits, decay ratios and outlier
gates use F_corr (for lags 2/3 the lag-1 shifted mean of the same target
is the crowding-bias proxy, an independent draw from the same bias
distribution). Raw centre medians are still tabulated for transparency.
The catalogue-detected positive control is likewise recomputed on
F_corr, and a program-1018 B1 (sparse successor) version is added; in
dense fields a successor-catalogue source at the latent pixel is usually
a coincident sky source, so that control is reported as a photometry
consistency check, not as latent recovery.

Amendment A2 2026-12-13 (estimators and detection gate, after Amendment A1
fits; stated before any bootstrap or bracket fit is computed): neither the
raw centre median (biased high by crowding, about +150-320 nJy in Sample A)
nor the per-target paired difference (biased low, about -100 to -200 nJy
for most groups in Sample A, including unsaturated predecessors whose
latent should be about zero) isolates a tens-of-nJy latent in these dense
fields; the predecessor pixel itself is systematically suppressed relative
to pixels 37 px away in the successor image, by an amount that grows with
local crowding and is not explained by catalogue-source contamination
(symmetric no-source exclusions at 2.5-5 px do not remove it). Headline
latent fluxes are therefore reported as a bracket per group:
(i) diff-of-medians, median(centre) - median(shift-mean), and
(ii) median of the per-target paired difference, each with a seeded
bootstrap standard error over targets (400 resamples, seed 20261213).
A group is called a latent detection iff ALL hold: diff-of-medians > 0;
paired-diff median > 0; diff-of-medians > 2 x its bootstrap SE; and the
same diff-of-medians computed on the symmetric-clean subset (no successor
catalogue source within 3 px of centre or either shifted position, from
the cached successor catalogue positions) is > 0. Groups failing any item
are reported as bracketed limits, not detections. Decay is reported only
for detected groups, as centre medians by lag minus the group's lag-1
shift-mean median. The frozen outlier gates are unchanged in form but are
applied to the raw centre flux with the additional requirement that the
target be symmetric-clean (no successor catalogue source within 3 px of
centre), because in dense fields a catalogue source at the centre pixel
is a detected sky source, not a latent outlier; the outlier count under
the amended gate is reported alongside the unamended count from the
Amendment-A1 fit (572) for transparency. No sample, target, or measure-
ment changes; this amendment changes only estimators, gates, and wording.
