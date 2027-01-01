# Ecliptic persistence / latent measurement (programs 1020 and 1083) — frozen rules

Date frozen: 2026-12-13, before any successor-exposure pixel flux or successor
catalogue latent match is measured for the analysis samples below. The only
data examined before freezing are exposure pointings, times, filters and
exposure times, obtained from the Level-4 catalogue schema metadata of
representative exposures (three segment types, three exposures each) and the
project visit index. No latent flux, successor-catalogue source at a
predecessor pixel, or any fit statistic has been computed.

## Novelty / dedup (checked 2026-12-13 before freezing)
- PR920, Skydex `roman-wfi-persistence-decay-law`: forced L2 aperture
  photometry for 8,205 predecessor targets in 12 exposure triples in
  programs 1084 (297 s) and 1049 (60 s); lag-1/2/3 latent flux and fraction
  versus predecessor brightness/saturation, exposure time, and detector
  (wfi06 not sampled). Same-filter, equal-exposure-time pairs with pointing
  shifts over 60 arcsec; same-pointing repeats excluded.
- The LMC counterpart (Skydex draft `roman-lmc-persistence-latent-measurement`,
  programs 1006/1018, 66 s) is crowding-limited and reports brackets only.
- This entry is restricted by design to the ecliptic programs 1020 and 1083
  only, and to their on-disk repeat series (see the audit in 01_inventory.py):
  three distinct exposure-time/cadence regimes that PR920 and the LMC entry
  do not sample, in sparse ecliptic/Orion fields:
  (a) program 1020 strip, 120.17 s, 2026-11-29: exposure pairs (_0001,_0002)
      stepping 473 arcsec in 2.85 min (start-to-start), tiles every ~4.8 min;
  (b) program 1083 strip, 294.11 s, 2026-10-08: triples (_0001,_0002,_0003)
      stepping 473 arcsec every 5.53 min, tiles cross-stepped by 1130 arcsec;
  (c) program 1020 field visits, 306.76 s: quadruples in an A-A-B-B pointing
      pattern (two exposures at pointing A, two at B, A-to-B shift about
      205-237 arcsec, steps every ~5.4 min). Only the second exposure of each
      pointing pair has a separated immediate successor, so sample S307 uses
      predecessors _0002 with successors _0003 (lag 1) and _0004 (lag 2),
      same filter.
  No 1084/1049/1006/1018 target, triple, or number is re-measured or pooled.
  Samples are never pooled across exposure times in headline brackets.

## Audit scope (01_inventory.py, run before selection)
Enumerate every on-disk Level-4 catalogue exposure of programs 1020 and 1083
from the public bucket listing; fetch the wfi01 catalogue schema metadata
(start/end, exposure time, wcsinfo ra_ref/dec_ref/roll) for each exposure by
HTTP range reads. Classify each segment (exposure-id prefix without the
final _NNNN suffix) by its on-disk suffix set and pointing pattern, and each
pointing cluster (0.05 deg, per program) by: number of exposures, number of
consecutive on-disk steps (next exposure of the same program in time order
with start-to-start gap under 30 min), and number of those steps separated
by over 60 arcsec. A pointing cluster with no separated consecutive step is
a scoped stop (reported, not measured): the 1083 stare segments
(24-48 exposures at one pointing, shift <0.1 arcsec) are the expected case.
The full on-disk exposure list (not only the first/last exposures in the
project visit index) is the sequence used for lags, because intermediate
exposures (_0002, _0003) exist on disk even where the visit index lists
only _0001 and _0004.

## Sample S120: program 1020 strip quadruples (120.17 s)
Exposure sequence: program-1020 exposures with exposure time 120.17 s
(2026-11-29 strip), sorted by start time from the audit. A qualifying
quadruple is four consecutive on-disk exposures i..i+3 with the same filter,
exposure times equal within 2%, start-to-start gaps under 15 min, and
pointing shifts over 60 arcsec for each of the three steps. Selection:
earliest qualifying quadruple per filter (7 filters: f158, f184, f087,
f213, f062, f106, f129), non-overlapping. Lag-1/2/3 successors are
i+1/i+2/i+3 (start-to-start elapsed about 2.9 / 7.7 / 10.5 min).

## Sample S294: program 1083 strip quadruples (294.11 s)
Same quadruple rule on program-1083 exposures with exposure time 294.11 s
in the 2026-10-08 strip sequence (the same-pointing stare exposures are
excluded by the shift rule). Earliest qualifying quadruple per filter
(5 filters: f213, f062, f106, f158, f146), non-overlapping. Lag elapsed
about 5.5 / 11.1 / 16.6 min start-to-start.

## Sample S307: program 1020 field-visit second-of-pair predecessors (306.76 s)
Predecessors are the _0002 exposures (second at pointing A) of the earliest
segment per filter in the 2026-09-15 field-visit block (7 filters),
successors _0003 (lag 1, pointing B) and _0004 (lag 2, pointing B), same
filter, exposure time 306.76 s. Lag elapsed about 5.5 / 10.9 min
start-to-start. The _0001 predecessors (lag 1 at the same pointing) and the
next segment's exposures (pointing returns to A) are not used as separated
successors. Detector subsets for all samples rotate in blocks of 6 by
accepted predecessor order within each sample: items 0,3,6,.. use
wfi01-06; 1,4,7,.. use wfi07-12; 2,5,8,.. use wfi13-18 (all 18 detectors,
including wfi06, are sampled in each sample with at least 5 items).

## Predecessor targets (from the L4 catalogue of the predecessor exposure)
Per sampled detector: finite x_psf/y_psf; kron_flux > 0;
AB_kron = 31.4 - 2.5*log10(kron_flux) in bins [<15, 15-16, 16-17, 17-18,
18-19, 19-20, 20-21]; 50 px from every detector edge; no other predecessor
catalogue source with kron > 1% of the target kron within 12 px. Within
each (detector, AB bin, predecessor item) at most 8 targets, chosen by
seeded shuffle (seed 20261213). Recorded: kron, psf, aper02/04 predecessor
fluxes, image_flags (saturated = bit 2, as in PR920), x_psf, y_psf, ra, dec.
Also recorded, for the successor catalogue source nearest the predecessor
pixel (same detector, within 2.5 px) at lag 1, its aper02/04 flux and error
and sky position, for the catalogue-level positive control and the outlier
checks below.

## Contamination exclusions (catalogue-based, frozen; flagged rows kept, excluded from fits)
- Lag-1 fit: any successor (lag-1) catalogue source on the same detector
  within 2.5 px of the predecessor pixel with aper04_flux > 0.005 *
  pred_kron and aper04_flux > 10 * aper04_flux_err (a real sky source at
  the latent pixel; the expected latent ratio about 1e-4 is 50x below).
- Lag-2/3 fits additionally: any source in the intervening lag-1 (and for
  lag 3, lag-2) catalogue within 3 px passing the same flux test.
- Any row with a DQ-flagged pixel inside the r = 1.818 px aperture.
Samples keep their own lag structure (S307 has lags 1-2 only).

## Measurement (forced L2 pixel photometry, as PR920; estimator as LMC Amendment A1)
L2 *_cal.asdf data+dq read by HTTP range requests (own copy of the range
reader in calio.py; nothing written to disk for images). data *
njy_per_pix (file meta) = nJy per pixel. Primary flux: pixel-centre
aperture sum r = 1.818 px (aper02 equivalent), sky per pixel = iteratively
3-sigma-clipped MEAN of the 10-16 px annulus excluding pixels within
3 px of any successor-catalogue source centre (same detector); error from
the clipped annulus MAD propagated through the aperture. (The clipped-mean
sky and the paired-difference headline estimator below are adopted from the
start here, following the LMC entry's Amendment A1, which showed the
median-sky estimator biased in dense fields; no median-sky run is made.)
Secondary r = 3.636 px (aper04) recorded. Measured at every target: centre
at lags 1, 2, 3 (S307: lags 1, 2) and shifted pixels (+37,-29) and (-29,+41)
px at lag 1. Primary latent flux for centre measurements:
F_corr(lag) = F_centre(lag) - mean(F_shiftA, F_shiftB at lag 1), errors in
quadrature. Planted proof: synthetic stamps of known aperture flux from a
bright predecessor star added to empty pixels of a measured successor image
and recovered with the same aperture code, standalone script 03b_planted.py
(own implementation of the PR920 test); recovery fractions reported.

## Controls and fits (frozen)
- Positive control (catalogue-detected latents): per sample, targets whose
  successor catalogue has a source within 1.5 px of the predecessor pixel
  with aper04 S/N > 5, ratio aper04/pred_kron < 0.005 and not
  contamination-flagged: fraction recovered at > 3 sigma by forced pixel
  photometry at lag 1 (F_corr), and median pixel/catalogue aper02 ratio.
- Headline brackets per sample (clean rows): per (saturation flag x AB bin)
  at lag 1, the Amendment-A2 bracket of the LMC entry: (i) diff-of-medians
  median(centre) - median(shift-mean) with seeded bootstrap SE over targets
  (400 resamples, seed 20261213), and (ii) median per-target paired
  difference F_corr, plus the symmetric-clean subset diff-of-medians (no
  successor catalogue source within 3 px of centre or either shifted
  position). A group is a latent detection iff ALL hold: diff-of-medians > 0;
  paired-diff median > 0; diff-of-medians > 2 x its bootstrap SE; and the
  symmetric-clean diff-of-medians > 0. Groups failing any item are reported
  as bracketed limits, not detections. Unsaturated predecessors are the
  control groups (expected latent about zero).
- Decay: only for detected groups, per sample: centre medians by lag minus
  the group's lag-1 shift-mean median, giving lag2/lag1 and (where present)
  lag3/lag1 ratios of medians with n. Start-to-start gaps are near-constant
  within each sample, so lag-count and elapsed-time decay are confounded
  within a sample and are stated as such; the three samples (elapsed
  lag-1 about 2.9, 5.5 and 5.5 min at exposure times 120, 294 and 307 s) are
  reported as separate points, never pooled into one decay fit.
- Per-detector: median R (F_corr/kron) at lag 1 for clean saturated AB<19
  targets per detector per sample (all 18), with n.
- Per-filter: median F_corr and R at lag 1 for clean saturated AB<19 per
  filter per sample.
- Shifted controls: median raw flux02 at the two shifted pixels, lag 1, per
  AB bin per sample (expected about 0 in these sparse fields).
- Scatter/outliers are reported as medians and percentiles; weighted means
  are tabulated only as supplementary diagnostics.

## Transient-like latent outliers (frozen gates; tabled only, never claimed as transients)
A clean lag-1 target (any sample) enters the outlier table iff ALL hold:
F_corr > 5 sigma; R1 > 8 x the median R of its (sample x saturation x AB
bin) group (group n >= 50); not contamination-flagged; DQ-clean in aperture;
and no successor catalogue source within 3 px of the centre pixel
(symmetric-clean centre rule). Each tabled row then receives: (a) same-sky
check — a catalogue source within 1.0 arcsec of the successor-image sky
position of the latent pixel (derived by local affine interpolation of the
successor catalogue, validated on the catalogue sources themselves) in any
other sampled exposure catalogue of the same predecessor item
(predecessor/lag2/lag3, same sampled detectors) -> classified "sky source
seen elsewhere", rejected; (b) Skydex index match within 10 arcsec
(code/skydex/match.py --csv) -> recorded; (c) a pixel stamp figure row
(predecessor, lag1 centre, lag1 shifted, lag2 centre) with flux04/flux02.
Only rows NOT classified in (a) are called "unexplained latent outliers";
even those are tabled as measurements at latent pixels, not as transient
candidates, and no new source is claimed from this table.

## Machine, deliverables, credit
1 computing worker at a time; load gates for this task: wait while the
1-minute load is >= 40 before starting a compute step, never start at
>= 48 (read via /proc/loadavg where present, else uptime); nice -n 19
ionice -c3 (ionice where available); thread env vars = 1 set before
numpy/scipy import in every script. Own folders only:
code/muse_eclipticpersistence/, work/muse_eclipticpersistence/,
skydex/muse_eclipticpersistence/. No git, no PR, no publication by the agent.
Draft entry credit exactly: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out
by Muse Ember 1.1 (AI agent) on the public products".
Amendments, if any, will be dated below this line with reasons, and will
state what had already been measured when the amendment was made.

Amendment 2026-12-13 (inventory corrections and one added sample; made
after 01_inventory.py finished and before 02_select.py was run; the only
data seen at this point are on-disk exposure times, exposure times and
pointings from catalogue schema metadata — no successor pixel flux and no
successor-catalogue latent match has been measured for any sample):
(1) The 1083 strip triples step 237 arcsec per exposure (_0001 to _0003 is
473 arcsec in two steps), not 473 arcsec per step as written above; every
step is still over 60 arcsec, so no rule changes. (2) The program-1020
306.76 s field pattern is A-A-B-B only in the 2026-09-15 block; the
2026-10-24 to 2026-11-01 segments step 205 arcsec at every exposure
(four distinct pointings). Sample S307 as frozen above (2026-09-15,
predecessors _0002, successors _0003/_0004) is unaffected. (3) Added
sample S307Q: program-1020 306.76 s quadruples from the 2026-10-24 onward
stepping segments, using the same quadruple rule as S120/S294 (four
consecutive on-disk exposures, same filter, equal exposure time, gaps
under 15 min, shifts over 60 arcsec per step; earliest qualifying
quadruple per filter, non-overlapping; lags 1-3, elapsed about
6 / 12 / 18 min start-to-start). Detector rotation as above. (4) The
audit's one scoped stop is confirmed: 1083 pointing cluster 0
(303.187, -19.973), the stare pointing, has 120 exposures and zero
separated consecutive steps; it is not measured. All other pointing
clusters in programs 1020 and 1083 have separated consecutive repeats.
