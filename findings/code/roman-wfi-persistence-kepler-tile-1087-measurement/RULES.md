# Kepler-tile (program 1087) persistence/latent measurement — frozen rules

Date frozen: 2026-12-13, before any successor-exposure pixel flux or
successor catalogue latent match is measured for the analysis sample.
Data examined before freezing: exposure pointings, times, filters and
exposure times only (01_inventory.py; CT1_third_roman_visits.csv prog=1087
rows and inventory_summary.txt). No L2 pixel flux and no successor
catalogue flux has been looked at for any target in this sample.

## Dedup / novelty (checked 2026-12-13 before freezing)
- PR920, Skydex muse_persistence/roman-wfi-persistence-decay-law: forced
  L2 aperture photometry, 8,205 targets, 12 triples, programs 1084 (297 s)
  and 1049 (60 s), wfi06 unsampled, lag1/2/3 law. NOT re-measured, NOT pooled.
- muse_lmcpersistence (published): programs 1018/1006 only, 66.4 s (F146
  block 60.1 s), bracketed limits, no detection. NOT re-measured, NOT pooled.
- This entry is restricted to program 1087 ONLY (Kepler tile, F146 only,
  28.46223 s exposures — an exposure time measured by neither predecessor:
  297 s, 60 s, and 66.4 s respectively). No 1084/1049/1006/1018 target,
  exposure, or number is used. Folders muse_keppersistence did not exist
  before this task; no other 1087 L2 forced-photometry persistence
  measurement exists in code/muse_* or skydex/muse_* (checked by listing).

## Sample: program 1087 quadruples (primary, equal exposure time)
Exposure list: CT1_third_roman_visits.csv rows prog==1087 (988 exposures,
all F146, all 28.46223 s, 2026-10-09 to 2026-11-03 per 01_inventory.py),
sorted by mjd_mid. A qualifying quadruple is four consecutive exposures
i..i+3 (in that full sorted list, so truly consecutive on the detector
timeline) with the same filter (all F146), exposure times equal within
2% (all equal), start-to-start gaps under 15 min for each of the three
steps, and pointing-centre shifts over 60 arcsec for each step.
Greedy non-overlapping qualifying list in time order (next accepted
predecessor index at least previous +4). From that greedy list, 16
quadruples are taken at evenly spaced positions
round(k*(N-1)/15), k=0..15 (deterministic, chosen for date spread
before any flux is seen; duplicates removed). Lag-1/2/3 successors are
i+1/i+2/i+3. Detector subsets rotate in blocks of 6 by accepted-quadruple
order: quads 0,3,6,.. wfi01-06; 1,4,7,.. wfi07-12; 2,5,8,.. wfi13-18
(all 18 detectors incl. wfi06 sampled across the set). Elapsed start-to-
start accumulated gaps dt1,dt2,dt3 are recorded per target; the short
28 s exposures have step gaps mostly ~2 min but a minority ~10-13 min,
so lag-count and elapsed-time behaviour are reported separately where
the data allow, and confounded where they do not.

## Predecessor targets (from L4 catalogue of predecessor exposure)
Per sampled detector: finite x_psf/y_psf; kron_flux>0;
AB_kron=31.4-2.5log10(kron_flux) in bins [<15,15-16,16-17,17-18,18-19,
19-20,20-21]; 25 px from every detector edge; no other predecessor
catalogue source with kron>1% of target within 12 px. Within each
(detector, AB bin, quadruple) at most 10 targets, seeded shuffle
(seed 20261213). Recorded kron, psf, aper02/04, image_flags
(saturated=bit2 as PR920), x_psf,y_psf,ra,dec. Also successor-catalogue
source nearest predecessor pixel (same detector, within 2.5px): aper02/04
flux+err and sky position, for positive control and outlier checks.

## Contamination exclusions (catalogue-based, frozen; flagged kept, excluded from fits)
- Lag-1 fit: any successor (lag-1) catalogue source same detector within
  2.5px of predecessor pixel with aper04_flux>0.005*pred_kron and
  aper04_flux>10*aper04_flux_err.
- Lag-2/3 fits additionally: any source in intervening lag-1 (and for lag3,
  lag-2) catalogue within 3px passing same flux test.
- Any row with DQ-flagged pixel inside r=1.818px aperture.
- Symmetric-clean subset (for detection gate and outliers): no successor
  (lag-1) catalogue source within 3px of centre OR either shifted position.

## Measurement (forced L2 pixel photometry, as PR920/LMC agents)
L2 *_cal.asdf data+dq via HTTP range reader (own copy calio.py, nothing
written to disk for images). data*njy_per_pix=nJy/pixel. Sky per pixel =
iteratively 3-sigma-clipped MEAN of 10-16px annulus excluding pixels
within 3px of any successor-catalogue source centre (same detector);
error from clipped annulus sigma propagated through aperture. Primary
flux r=1.818px (aper02 equivalent); secondary r=3.636px recorded.
Measured: centre at lags1,2,3; shifted (+37,-29) and (-29,+41) px at lag1.
Primary latent estimators frozen here (learned from LMC agent A1/A2,
stated before any fit): per-target paired difference
Fcorr=F_centre(lag)-mean(F_shiftA,F_shiftB at lag1); group bracket =
(i) diff-of-medians DOM=median(centre)-median(shiftmean), (ii) median
paired difference, each with seeded bootstrap SE over targets (400
resamples, seed 20261213). Raw centre medians also tabulated.
Planted proof: synthetic stamps of known aperture flux (from a real
bright predecessor star stamp, median-subtracted) added to empty pixels
of a successor image, recovered with same aperture code; 12 stamps,
report median recovered/expected. Standalone 03b_planted.py runs after
03_measure.py; in-run test in 03_measure.py is diagnostic only.

## Controls and fits (frozen)
- Positive control (catalogue-detected latents): targets whose successor
  catalogue has source within 1.5px of predecessor pixel, aper04 S/N>5,
  ratio aper04/pred_kron<0.005, not contamination-flagged: fraction
  recovered >3sigma by forced photometry at lag1, median pixel/catalogue
  aper02-equivalent ratio. Reported as photometry consistency check.
- Detection gate: a (saturation x AB bin) group at lag1 is a latent
  detection iff ALL: DOM>0; paired-diff median>0; DOM>2*bootstrap SE;
  symmetric-clean DOM>0. Groups failing any are bracketed limits.
- Headline lag-1: per (sat x AB bin) DOM, paired median, centre/shift
  medians, n, 16-84% scatter of centre. Unsaturated bins = control.
- Latency fraction R=Fcorr/pred_kron and DOM/kron-group-median reported
  per bin for saturated groups.
- Decay: only for detected groups: lag1/2/3 centre medians minus group
  lag-1 shift-mean median (DOM by lag), plus paired per-target median
  ratio lag2/lag1 restricted flux02(lag1)>30nJy. Also split detected-group
  lag1 DOM by dt1 step-size tercile? No: dt is recorded; if counts allow,
  report lag1 DOM for dt1<5min vs dt1>=5min as a frozen secondary split.
- Per-detector: lag1 DOM for clean saturated AB16-19 (and AB<19 pooled)
  per detector all 18, with n; no correction recommended unless consistent.
- Per-filter: not applicable (1087 is F146 only) — stated explicitly.
- Shifted controls: median flux02 at shifted pixels lag1 per AB bin.

## Transient-like latent outliers (frozen gates; tabled only, never claimed)
Clean lag-1 target enters outlier table iff ALL: raw centre flux02>5sigma;
R1 (=Fcorr/kron; and raw-centre/kron reported) >8x median R of its
(sat x AB bin) group (group n>=50); not contamination-flagged; DQ-clean;
symmetric-clean (no successor source within 3px of centre).
Each row records: (a) same-sky check — catalogue source within 1.0arcsec
of successor-catalogue sky position of candidate (or derived sky position)
in any other sampled exposure catalogue of same quadruple (pred/lag2/lag3,
any sampled detector) -> 'sky source seen elsewhere', rejected;
(b) Skydex index match within 10arcsec; (c) stamp figure row
(pred, lag1 centre, lag1 shifted, lag2 centre) flux04/flux02.
Only rows NOT classified in (a) are 'unexplained latent outliers';
even those are tabled measurements at latent pixels, not transient
candidates, and no new source is claimed from this table.

## Machine, deliverables, credit
1 computing worker; gates for this task: wait while 1-min load>=40 before
a compute step, never start at>=48; nice -n 19 ionice -c3; thread env=1
before numpy/scipy import in every script. Own folders only:
code/muse_keppersistence/, work/muse_keppersistence/,
skydex/muse_keppersistence/. No git/PR/publication by agent.
Credit EXACT: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out
by Muse Ember 1.1 (AI agent) on the public products".
Amendments dated below if any, stating what had been measured.

Amendment 2026-12-13 (planted-proof mechanics, after main chain steps 01-05): first standalone planted proof v1 gave median recovered/expected 0.772 (n=12). Diagnosis: expected aperture flux summed about predecessor fractional centre, stamps injected at integer offsets and measured about random fractional centre, apertures centred differently by up to 0.5px. Fix harness only (expected and recovery both about stamp centre pixel); no target/sample/measurement/fit/threshold changes. Rerun 03b and 04_bracket gated after main chain; v1 median stated in HANDOFF.
