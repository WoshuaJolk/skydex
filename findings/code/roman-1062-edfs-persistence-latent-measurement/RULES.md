# Program 1062 (EDFS) persistence (latent-image) decay — frozen rules
Date frozen: 2026-12-14 (before any analysis-sample successor-exposure pixel flux
is measured; only exposure-table pairing checks, catalogue inventory counts and
key-existence checks have been run — no pixel statistic beyond inventory counts).
Prior-scope design copied read-only from code/muse_persistence + work/muse_persistence
(RULES 2026-12-12); deviations required by 1062's exposure structure are listed and
justified below. Amendments, if any, will be dated below with reasons.

## Novelty / distinct scope (checked 2026-12-14 before freezing)
- Skydex index refreshed and queried 2026-12-14 (commit 33772f73685d9be6ebbfe5f5fa4e40735ae987e4,
  975 findings): "roman-wfi-persistence-decay-law" (persistence-decay-law-measurement)
  covers programs 1084 + 1049 ONLY (lag-1/lag-2 forced-photometry decay law).
- 65 Skydex findings mention program 1062; none is a persistence/latent measurement
  (match.py 600-arcsec cone at the EDFS centre 58.62,-49.36 checked; full
  roman_programs.csv scan for 1062 checked for persist/latent/hot/pixel/defect).
- The eight other persistence agents (muse_keppersistence 1087, muse_bulgepersistence
  1054, muse_m13persistence, muse_eclipticpersistence, muse_1061persistence,
  muse_1007persistence, muse_1043persistence, muse_lmcpersistence) do not mention
  1062 in HANDOFF/RULES (grep-checked).
- work/muse_romandeeptrans and work/muse_edfdeepvar use the latent effect only as a
  VETO test for transient/variable candidates, assuming the published 1.2e-4 lag-1
  fraction; neither measures a decay law. muse_skyflat measured flat-field patterns.
- Distinct scope here: an unbiased L2 pixel-level forced measurement of the latent
  flux at the predecessor pixel in program 1062 (EDFS), per lag and per brightness
  tier, with per-detector and per-filter splits, negative controls (shifted pixels,
  far-lag nulls) and positive controls (saturated stars), plus the operational
  accumulated-fraction decomposition for 1062's same-pointing repeat pattern.
  No named-source claim is made; this is an instrumental calibration measurement.

## Exposure structure of 1062 (from data/index/exposures_1062.csv; verified 2026-12-14)
96 exposures, 2 dates (2026-09-29, 2026-10-11), all quality OK, 6 filters
(F062,F087,F106,F129,F158 at 306.76 s; F184 at 407.96 s). Per date, three blocks:
block 1 = F062,F106,F129 at pointings P1/P2 (~25.2 arcmin apart); block 2 =
F158,F184,F087 at the SAME P1/P2; block 3 = all six filters at P1'/P2' (P1'/P1 and
P2'/P2 offsets ~1 arcmin). Each (block, filter) visits its first pointing twice
(same-pointing repeats, shift < 0.05 arcsec, 5.4-7.8 min apart), then the second
pointing twice. There are NO mosaic dither triples as in 1084; the muse_persistence
triple definition (three consecutive mutually >60 arcsec-shifted exposures) does not
exist in 1062.

## Pairs (frozen; 01_select.py implements exactly this)
For each (date, filter) the 8 same-filter exposures in mjd order form four
same-pointing pairs g0..g3 (asserted: intra-pair shift < 1 arcsec). A qualifying
LAG PAIR is (pred = g_k[1], lag1 = g_{k+1}[0], lag2 = g_{k+1}[1]) with: same filter;
exptime equal within 2%; start-to-start gaps pred->lag1 and lag1->lag2 each
0 < gap < 15 min; pointing shift pred->lag1 > 60 arcsec. This yields exactly 24
pairs (verified 2026-12-14: shifts 1509-1514 arcsec, gap1 6.0-7.8 min, gap2
5.4-7.1 min): the block-internal g0->g1 pair of each of blocks 1, 2 and 3, per
filter per date (12 block-1/2 pairs + 12 block-3 pairs).
DEVIATION from the copied triple rule, justified and frozen: the lag1->lag2 shift
is ~0 arcsec (same-pointing repeat), not >60 arcsec. The purpose of the copied
>60 arcsec cut is that the latent pixel sees star-free sky; in 1062 the lag-2 sky
at the latent pixel is IDENTICAL to the lag-1 sky (same pointing, same filter,
same exptime), so star-freeness is inherited from the lag-1 contamination cut
(below). This makes lag 2 a same-sky repeat of lag 1: the paired lag2-lag1 flux
difference is additionally a sky-free decay estimator (reported, supplementary).
ACCUMULATION (frozen model, stated in advance): the pred pixel is illuminated by
the target star in BOTH same-pointing repeats (g_k[0] and g_k[1]), so the measured
lag-1 latent is R1* = f1 + f2 and the lag-2 latent is R2* = f2 + f3 in units of
the pred kron flux (constant-star, equal-gap approximation; f_n = latent fraction
n exposures after a single illumination). R1*, R2* are the PRIMARY measured
quantities (the operational latent fractions for 1062's dither pattern).
Supplementary inferred single-illumination fractions (for comparison with the
published 1084/1049 values): f2 = R2*/(1+0.65), f1 = R1* - f2, where 0.65 is the
published 1084 shape f3/f2 = (lag3/lag1)/(lag2/lag1) = 0.13/0.20, STATED from
work/muse_persistence, not re-measured here. These are labelled inferred.
FAR-LAG NULL (frozen): for the 12 block-1/2 pairs only, a far-lag exposure is
measured: the block-3 same-filter exposure at the second-visited pointing
(g2 of that filter, first exposure; = 7th of the 8 same-filter exposures). It is
verified per pair (00_pairs_check.py) that at least 3 exposures on the same
detector separate the last exposure that directly illuminated the pred pixel
(the last same-pointing-family exposure after pred, or pred itself) from the
far-lag exposure (verified: 5-25 exposures, 184-211 min after pred). Expected
residual: ~0 (deeply decayed, cross-band). Far-lag is measured on a rotating
6-detector subset (block = far-lag-pair index mod 3 -> wfi01-06 / wfi07-12 /
wfi13-18) to bound cost; it is a control, not a per-detector measurement.

## Predecessor targets (frozen; from the cached L4 catalogues
work/transients/cat/1062/<exp>_<filt>.parquet, read-only, all 96 exposures cached;
no L4 downloads needed)
Per pair, per detector (ALL 18 detectors for every pair — deliberate deviation from
the copied 6-detector rotation, justified: only 24 pairs exist and full detector
coverage removes the filter-detector confounding and enables per-detector splits):
finite x_psf/y_psf; kron_flux > 0; AB_kron = 31.4 - 2.5*log10(kron_flux) in bins
[<15, 15-16, 16-17, 17-18, 18-19, 19-20, 20-21]; 25 px from every detector edge
(4088 px arrays: 25 < x,y < 4063); isolation: no other predecessor catalogue source
with kron > 1% of the target's kron within 12 px. Caps per (pair, detector, AB bin):
25 for bins with AB < 19, 8 for bins 19-20 and 20-21 (faint control bins; the cost
per extra target is compute only, images are read anyway). Selection by seeded
shuffle (seed 20261214, deterministic). Recorded per target: kron_flux, psf_flux,
aper02/aper04 flux (predecessor), image_flags (saturated = flag & 2, copied
convention), x_psf, y_psf, ra, dec.
CONTAMINATION FLAGS (catalogue-based, frozen thresholds, copied from
muse_persistence; flagged rows are kept in the output but excluded from fits):
- contam1: any lag-1 catalogue source (same detector) within 2.5 px with
  aper04_flux > 0.005 * pred_kron and aper04_flux > 10 * aper04_flux_err;
  excludes the row from lag-1 fits. Because lag-2 sky == lag-1 sky, contam1
  (recomputed against the lag-2 catalogue with the same thresholds, "contam2")
  excludes the row from lag-2 fits.
- interv_cat (lag-2 rows only, copied rule): any source in the intervening lag-1
  catalogue within 3 px passing the same flux test (a bright star that sat on the
  pixel in the intervening exposure would inject its own lag-1 latent into lag 2).
- interv_bad (lag-2 rows only, copied rule, applied at fit time): measured lag-1
  centre flux02 > 0.005 * pred_kron.
- contamF (far-lag rows only): same 2.5 px flux test against the far-lag
  exposure's own catalogue (its sky differs from the pred pointing).

## Measurement (frozen; 02_measure.py, copied mechanics from muse_persistence)
L2 *_cal.asdf data+dq are read by HTTP range requests (copy of calio.py; nothing
written to disk; nchunk=3). data * njy_per_pix (from the file meta) gives nJy per
pixel. Primary flux: aperture sum with r = 1.818 px (0.2 arcsec aper02 equivalent),
pixel-centre inclusion (copied amendment), sky per pixel = iteratively
3-sigma-clipped median of the 10-16 px annulus after excluding annulus pixels
within 3 px of any successor-catalogue source centre (same detector, that image's
own cached catalogue); flux = (sum data - sky*npix) * njy_per_pix. Secondary:
r = 3.636 px (aper04 equivalent). Error from the clipped annulus MAD propagated
through the aperture weights (copied formula). Edge guard: 16 px margin.
Controls measured identically at every target and lag: shifted pixels (+37,-29)
and (-29,+41) in the same successor image (negative controls); far-lag (lag=3
label) on its rotating detector subset. DQ: fraction of aperture pixels with
dq != 0 recorded; rows with any dq != 0 inside r = 1.818 px are excluded from fits.
PLANTED PROOF (machinery): on the first measured image, >=8 synthetic stamps of
known total flux (finite stamps only; the muse_persistence v1 NaN-stamp failure is
designed out by requiring finite stamp pixels) placed on catalogue-empty pixels in
a copy of the array and recovered with the same aperture code. PASS: median
recovered/expected in [0.9, 1.1]; the 16-84% range is reported.
POSITIVE CONTROLS (signal): per pair, up to 3 saturated (flag & 2) stars with
AB_kron < 17, passing the same edge/isolation cuts, on rotating detectors
(det = 1 + (pair_index*5 + k*6) mod 18, k = 0,1,2), measured identically at lag-1
centre. PASS: >= 80% with flux > 3 sigma. They may overlap the analysis sample by
construction (disclosed): the criterion tests end-to-end signal presence, not an
independent rate; they are reported separately and never added to fits.

## Fits (frozen; 03_fit.py mechanics copied)
Primary ratio R = F_lat(ap02-equiv, nJy) / pred_kron (nJy) per lag (1, 2; 3 =
far-lag control). All pairs are same-filter/equal-exptime, so no zeropoint or
exposure-time correction enters R.
- Pooled per lag: weighted mean (weights 1/err^2), median, 16-84 percentiles,
  bootstrap error (seed 20261214, 200 draws) for (a) all AB<=19, (b) saturated
  AB<=19, (c) unsaturated AB<=19, (d) each AB bin.
- Brightness law: weighted-mean R per AB bin (lag 1) and power-law slope
  dlogF/dlogKron from binned weighted means (n_bin >= 20); detection-restricted
  slope also reported, labelled detection-biased.
- Decay: lag2/lag1 ratio of pooled weighted means (sat AB<=19 and all AB<=19);
  paired per-target medians for F_lag1 > 30 nJy (copied label); the same-sky
  paired flux difference F2-F1 median is reported as a supplementary sky-free
  decay estimator; far-lag (lag=3) pooled centre vs its own shifted controls.
- Per-filter: weighted-mean R per (filter) at lag 1 and lag 2 (sat AB<=19, n>=20).
- Per-detector: weighted-mean R per detector (lag 1, AB<=19, n >= 30) with a
  chi-square consistency test against the pooled value; per-detector sat AB16-18
  subset also reported (n >= 10).
- Inferred single-illumination decomposition (frozen above): f2 = R2*/(1+0.65),
  f1 = R1* - f2 from sat AB<=19 pooled weighted means; labelled inferred.
- Comparisons STATED, not re-measured: published 1084 lag-1 sat AB16-18 fraction
  1.15e-4 (297 s), 1049 4.7e-5 (60 s), published lag2/lag1 0.20 and lag3/lag1
  0.13 (work/muse_persistence). 1062 exposure times (306.76 s / 407.96 s) are
  stated alongside; the exptime^0.54 empirical scaling between the published
  1049/1084 points is quoted as context only, labelled inferred.
Nulls are reported as fitted values with errors, not as absences.

## Frozen pass/fail gates (decided before any successor pixel flux is measured)
G1 negative (shifted) controls: per lag (1, 2) and pooled, the shifted-control
weighted mean is consistent with 0 within 3 sigma (|wmean| < 3 * max(werr, boot)).
G2 far-lag null: far-lag centre wmean is consistent with 0 within 3 sigma OR
pointwise below the lag-2 centre wmean (decay continues). FAIL only if far-lag
centre exceeds BOTH 0 and the lag-2 centre at > 3 sigma.
G3 positive controls: >= 80% of saturated-star controls with lag-1 flux > 3 sigma.
G4 planted proof: median recovered/expected in [0.9, 1.1].
G5 headline signal: sat AB<=19 lag-1 centre wmean > 3 * its error AND exceeds the
pooled shifted-control wmean by > 3 sigma (real vs control).
A quantified null or a gate failure is reported as such; thresholds are never
moved after seeing outliers (dated mechanics-only amendments allowed).

## Limits of scope (stated in advance)
Same-filter/equal-exptime pairs only; cross-filter latents are not measured
(between-block filter changes at fixed pointing have shift ~0 and fail the
shift cut by design, as in the copied rules). The accumulation model assumes
constant stars and equal decay per gap; variable stars inflate the scatter, not
the point estimates (medians and clipped means used). The far-lag residual is
cross-band (its last illuminations are in other filters) and is a null control,
not a same-band lag-3 measurement. Elapsed-time and lag-count dependence are
confounded (gaps near-constant within blocks); both reported, confound stated.
Saturation is via the catalogue flag and kron flux only; predecessor peak-pixel
fluence is not measured. Bleed-trail latents may bias the sky annulus for
saturated targets; accepted as in the copied design, and the centre-vs-shifted
sky medians are reported as a diagnostic. Catalogues are the cached public L4
products (work/transients/cat/1062, built by the transients agent); no catalogue
re-processing is done here. Figures are generated but NOT viewed by the agent
(text-only model): verified by file size and numeric tables only; the coordinator
views them via scp.

## Machine / deliverables
1 computing worker; load gate: start a compute step only while the 1-minute load
(cut -d' ' -f1 /proc/loadavg) is < 27; if >= 40 wait; never start at >= 48.
nice -n 19 ionice -c3; OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
NUMEXPR_NUM_THREADS=1 in the shell AND at the top of every script before numpy.
No process above ~100% CPU. Retained disk <= 2 GB: L2 never written to disk
(range reads); cached catalogue parquets are read from the existing shared cache
(no copies retained); outputs are CSVs/PNGs only (measurements CSV is the largest
file, deleted-or-kept at <= a few hundred MB). No git/PR/publishing. Own folders
only: code/muse_edfpersistence, work/muse_edfpersistence, skydex/muse_edfpersistence.
House credit EXACTLY: discoverer "@pmcao"; found_by "@pmcao, with Muse Ember 1.1 (AI agent)"; measured_by "@pmcao, 
Cao and , with the analysis carried out by Muse Ember 1.1 (AI agent) on
the public products".
Staging: <= 95 files, < 4 MB total, <= 500 KB/file, <= 150 KB/image; stage script
uses the if-grep-then-exit leftover-path test, proven by a planted bad file in a
scratch dry run; offline validator scripts/check_finding.py --offline exit 0 in a
scratch checkout under work/muse_edfpersistence (never /tmp clones, never the
shared skydex_repo).
