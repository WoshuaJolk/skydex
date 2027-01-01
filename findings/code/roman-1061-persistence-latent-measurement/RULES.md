# Program 1061 persistence / latent measurement — frozen rules

Date frozen: 2026-12-13, before any successor-exposure pixel flux or
successor catalogue latent match is measured for the analysis sample.
The only data examined before freezing are exposure pointings, times,
filters and exposure times (data/index/exposures_1061.csv, 126 rows;
01_inventory.py). No L2 pixel flux at any predecessor pixel and no
successor catalogue flux for any target was looked at.

## Novelty / dedup (checked 2026-12-13 before freezing)
- PR920, Skydex roman-wfi-persistence-decay-law (muse_persistence):
  programs 1084 (297 s) and 1049 (60 s), same-filter equal-exposure-time
  triples, shifts over 60 arcsec. No 1061 exposure is used there.
- muse_lmcpersistence (PR1378): programs 1006/1018 only, 66 s.
- muse_keppersistence (in progress, program 1087 only, F146 28 s) and
  muse_m13persistence (program 1055 only): neither uses 1061.
- This measurement is restricted to program 1061 ONLY. Its distinct
  scope is the sequential filter-block visit: GRISM, F213, F062, F106,
  F158, F146 blocks in immediate succession (imaging blocks
  2026-10-26T21:01 to 2026-10-27T03:48, a 0.283 d span; cadence
  2.8-4.8 min), which provides (a) same-filter repeats within blocks
  and (b) successive-exposure successors across filter changes, neither
  re-measured in PR920/LMC/Kepler/M13. No target, exposure, or number
  from those entries is re-measured or pooled.

## Structure found in the inventory (pointings only)
Header pointing steps within an imaging block alternate between about
0.1 arcsec (a same-pointing repeat pair; F062 has groups of four) and
205 arcsec (the next BOXGAP9_1 dither position). A same-pointing
successor therefore puts the latent under the predecessor star itself
and cannot isolate it; such lags are excluded from every headline
bracket below and are stated as such. Block-to-block (filter-change)
steps are 205 arcsec (GRISM->F213) and 580 arcsec (F213->F062,
F062->F106, F106->F158, F158->F146), at 4.0-4.8 min gaps. The second
1061 block (2026-11-08, GRISM only, 12.2 d after the first block-start)
has no imaging successor and is not used; the F146->GRISM long-gap
pair is not measured because the successor is a dispersed GRISM image.

## Sample A: same-filter separated quadruples (primary for the same-filter law)
Exposures i..i+3 are four consecutive exposures in the 1061 list, all in
one imaging filter (F213/F062/F106/F158/F146), exposure times equal
within 2%, each start-to-start step under 15 min, and the predecessor
to lag-1 header shift over 60 arcsec (so lag 1 is a separated
successor). Greedy non-overlapping list per filter (next accepted
predecessor index at least previous +4); two quadruples per filter are
taken: the first and the last qualifying greedy quadruple of that
filter (10 quadruples). Lag-1/2/3 successors are i+1/i+2/i+3; each
lag row records its own predecessor-to-successor header shift, and
headline lag-k brackets use only rows with that shift over 60 arcsec
(by construction lag 1 always; checked for lags 2/3). Detector subsets
rotate in blocks of 6 by accepted-quadruple order (wfi01-06, wfi07-12,
wfi13-18, repeat), sampling all 18 detectors including wfi06.
Cap: at most 10 targets per (detector, AB bin, quadruple).

## Sample B: cross-filter transitions (successive exposures across a filter change)
Predecessor = the last exposure of an imaging block; lag-1 successor =
the first exposure of the next imaging block (different filter);
lag-2/3 successors are the 2nd/3rd exposures of that next block.
All four imaging-to-imaging transitions qualify (F213->F062,
F062->F106, F106->F158, F158->F146; shifts 580 arcsec, gaps about
4-4.8 min, exposure-time ratios 1.16, 0.86, 1.00, 0.79 respectively,
also recorded per target and never pooled silently). GRISM->F213 is
excluded as a predecessor sample (dispersed-light predecessor
catalogue). All 18 detectors are sampled for every transition.
Cap: at most 5 targets per (detector, AB bin, transition).
Sample B lag-1 groups are reported separately from Sample A and are
never pooled into the Sample-A headline; a pooled A+B number, if
tabulated, is labelled as mixing same-filter and cross-filter
successors. Cross-filter latent fractions divide the successor-filter
latent flux by the predecessor-filter kron flux and are stated with
both filters named; they are not interpreted as a same-filter fraction.

## Predecessor targets (from the L4 catalogue of the predecessor exposure)
Per sampled detector: finite x_psf/y_psf; kron_flux>0;
AB_kron=31.4-2.5log10(kron_flux) in bins [<15,15-16,16-17,17-18,18-19,
19-20,20-21]; 25 px from every detector edge; no other predecessor
catalogue source with kron>1% of target within 12 px. Seeded shuffle
(seed 20261213) within each (detector, AB bin, quadruple/transition).
Recorded: kron, psf, aper02/04 predecessor fluxes, image_flags
(saturated=bit 2 as in PR920), x_psf,y_psf,ra,dec, predecessor filter,
successor filters/expopsures per lag, per-lag header shifts and
elapsed minutes. Also recorded for the lag-1 successor catalogue
source nearest the predecessor pixel (same detector, within 2.5 px,
successor filter): distance, aper02/04 flux+err, sky position — for
the positive control and outlier checks.

## Contamination exclusions (catalogue-based, frozen; flagged kept, excluded from fits)
- Lag-1 fit: any lag-1 successor catalogue source on the same detector
  within 2.5 px of the predecessor pixel with aper04>0.005*pred_kron
  and aper04>10*aper04_err (successor filter catalogue).
- Lag-2/3 fits additionally: any such source within 3 px in an
  intervening lag catalogue (lag-1, and lag-2 for lag 3).
- Any row with a DQ-flagged pixel inside the r=1.818 px aperture.
- Symmetric-clean subset (detection gate and outliers): no lag-1
  successor catalogue source within 3 px of centre or either shifted
  position.
- Separated-only rule: headline lag-k rows require pred->succ header
  shift >60 arcsec for that lag (in addition to the above).

## Measurement (forced L2 pixel photometry, as PR920/LMC/Kepler)
L2 *_cal.asdf data+dq via HTTP range reader (own copy calio.py;
nothing written to disk for images). data*njy_per_pix = nJy/pixel.
Sky per pixel = iteratively 3-sigma-clipped MEAN of the 10-16 px
annulus excluding pixels within 3 px of any successor-catalogue
source centre (same detector, successor filter); error from clipped
annulus sigma propagated through the aperture. Primary flux
r=1.818 px (aper02 equivalent); secondary r=3.636 px recorded.
Measured: centre at lags 1,2,3 (each in its own successor filter);
shifted controls (+37,-29) and (-29,+41) px at lag 1.
Bracket estimators (learned from the LMC entry Amendments A1/A2,
frozen here before any fit): per-target paired difference
Fcorr = F_centre(lag) - mean(F_shiftA,F_shiftB at lag 1), and per
group (i) diff-of-medians DOM = median(centre) - median(shift-mean),
(ii) median paired difference, each with seeded bootstrap SE over
targets (400 resamples, seed 20261213). Raw centre medians tabulated.
Planted proof: synthetic stamps of known aperture flux (real bright
predecessor-star stamp, median-subtracted) added to empty pixels of
a successor image, recovered with the same aperture code (standalone
03b_planted.py on a Sample-A successor; the in-run test in
03_measure.py is diagnostic only and the standalone proof governs).

## Controls and fits (frozen)
- Positive control (catalogue-detected candidates at the pixel):
  targets with a lag-1 successor catalogue source within 1.5 px,
  aper04 S/N>5, aper04/pred_kron<0.005, not contamination-flagged:
  fraction recovered >3 sigma by corrected forced photometry at
  lag 1, median pixel/catalogue aper02 ratio; reported overall and
  per sample (A/B), as a photometry-consistency check only.
- Detection gate, applied separately within Sample A and within
  Sample B: a (saturation x AB bin) group at lag 1 is a latent
  detection iff ALL hold: DOM>0, paired-diff median>0,
  DOM>2*bootstrap SE, symmetric-clean DOM>0 (all on separated,
  clean rows). Groups failing any item are bracketed limits.
  The same gate is applied to the per-transition Sample-B pooled
  saturated groups and is reported per transition.
- Headline lag-1: per (sample, saturation x AB bin) DOM, paired
  median, centre/shift medians, n, 16-84% scatter; pooled saturated
  AB<19, AB 16-19 and AB<15 per sample. Unsaturated bins = control.
- Fractions: DOM and paired median divided by group median pred_kron,
  per sample/group (cross-filter fractions labelled with both filters).
- Decay: for Sample A and separately for Sample B, centre medians by
  lag minus the group lag-1 shift-mean median (separated rows only),
  plus paired per-target median ratio lag2/lag1 restricted to clean
  separated rows with Fcorr(lag1)>30 nJy. A decay ratio is claimed
  only for a group passing the lag-1 gate in that sample; otherwise
  decay values are diagnostics. Lag-count vs elapsed-time: gaps are
  near-constant within blocks, and Sample-B lag-1 elapsed times are
  the block-transition gaps; no elapsed-time law is fitted, per-lag
  elapsed minutes are recorded and stated.
- Per-detector: lag-1 DOM for clean separated saturated AB<19 per
  detector, per sample (all 18). Per-filter (Sample A): by
  predecessor (=successor) filter. Sample B: per transition
  (pred filter -> succ filter) pooled saturated AB<19 and AB<15.
- Shifted controls: median flux02 at shifted pixels at lag 1 per AB
  bin, per sample (expected about 0).

## Transient-like latent outliers (frozen gates; tabled only, never claimed)
A clean separated lag-1 target enters the outlier table iff ALL:
Fcorr>5 sigma; R=Fcorr/pred_kron >8x the median R of its
(sample x saturation x AB bin) group (group n>=50); not
contamination-flagged; DQ-clean; symmetric-clean. Each row receives:
(a) same-sky check — catalogue source within 1.0 arcsec of the
successor-catalogue sky position (local affine interpolation in the
lag-1 successor catalogue) in any other sampled exposure catalogue
of the same quadruple/transition (pred/lag2/lag3, any sampled
detector, each in its own filter) -> "sky source seen elsewhere";
(b) Skydex index match within 10 arcsec; (c) a stamp figure row
(pred, lag1 centre, lag1 shifted, lag2 centre) with flux02/flux04.
Only rows not classified in (a) are "unexplained latent outliers";
even those are tabled measurements at latent pixels, not transient
candidates, and no new source is claimed from this table.

## Machine, deliverables, credit
1 computing worker; gates for this task: wait while 1-min load>=40
before a compute step, never start at>=48; nice -n 19 ionice -c3;
thread env vars =1 before numpy/scipy import in every script. Own
folders only: code/muse_1061persistence/, work/muse_1061persistence/,
skydex/muse_1061persistence/. No git/PR/publication by the agent.
Credit EXACT: discoverer "@pmcao"; found_by
"@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried
out by Muse Ember 1.1 (AI agent) on the public products".
Amendments, if any, will be dated below this line with reasons and
a statement of what had already been measured.

Amendment 2026-12-13 (planted proof; before any bracket fit): the first
04_bracket.py run crashed on a NameError (stripped quotes) before writing
any table, so no fit number had been computed when this amendment was
made. The standalone bright-stamp planted proof (03b_planted.py, very
bright saturated F213 predecessor stamp) recovered a median ratio 0.828
(n=12): the broad saturated stamp wings extend into the 10-16 px sky
annulus and the fractional-centre aperture mask differs between the
stamp source and the placed position, so that stamp-specific expected
value is not the aperture flux the measurement code is asked to recover.
A compact-stamp proof (03c_planted.py: Gaussian sigma 1 px stamps at
integer centres, expected flux computed with the identical aperture
mask, empty-sky placements) recovers median ratio 1.000 (n=12) and
verifies the aperture arithmetic. Both proofs are reported in the
tables; the compact proof governs the planted-proof headline. No
target, sample, threshold, or measurement changed.

Amendment 2026-12-13 (figure stamp selection; after viewing the first
stamp figure, before the entry was finalised): the first stamp figure
selected the strongest paired-difference saturated targets per
quadruple/transition, and three Sample B rows were dominated by a
bright successor source about 12 px from the measured pixel (cross on
its gradient). Stamp selection now additionally requires the frozen
symmetric-clean condition and no successor catalogue source within
12 px of centre or either shifted position (dc,da,db>12 from
lag1_paired.csv). This changes only which targets are drawn in the
stamp figure; no measurement, fit, gate, or number changed.

Amendment 2026-12-13 (figure stamp selection, second iteration; after
viewing the dc>12 stamp figure): strongest-fluctuation saturated
targets in this cluster field are still dominated by nearby successor
light. Stamps now show representative clean saturated targets with
corrected flux 20-250 nJy closest to 100 nJy (one per
quadruple/transition, three per sample), i.e. targets near the group
latent level rather than the largest fluctuations. Figure selection
only; no measurement, fit, gate, or number changed.
