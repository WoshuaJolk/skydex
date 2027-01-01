# RULES — muse_1007brightflux (bright Gaia DR4 stars in program 1007 pointings × Roman saturated-flux recovery)

Frozen: 2026-12-13, BEFORE any Gaia DR4 query for this footprint has succeeded,
before any G<13 star has been matched to a 1007 catalogue in this search, and
before any bright-star flux residual or outlier has been computed.
Seen before this freeze (recorded, not used to tune gates): AGENTS_COMMON.md;
the bucket census of program 1007 (00_audit.py: L2/L4/L3 key counts, filters,
exposure ids; 544 exposures = 17 pointings × 8 filters × 4 subpixel exposures,
2026-11-14/15, 66.41188 s except one filter group at 60.08694 s); the release
visit index rows for 1007 (17 visit centres per filter, RA 294.06–294.78,
Dec 46.29–46.42); ONE L4 catalogue file downloaded for schema check only
(r0100701001001001001_0001_wfi05_f213_cat.parquet, 5528 rows; columns and
aperture/flag conventions recorded; its brightest rows were visible in the
schema printout and no gate below was derived from them — gate forms and
thresholds are copied from the frozen sibling rules cited below);
Skydex `--program 1007` index check (no bright-flux entry; the one hit is a
false-positive text match in a trapezium entry).
Method precedents (read-only siblings): muse_1043brightflux RULES/scripts
(multi-filter catalogue-flux recovery vs Gaia prediction; frozen gates copied
where the observable is the same), muse_1026brightflux RULES (L2 aperture
growth; planted-test form and per-detector prediction validity gate),
code/exoplanet/kepler/06d_saturation_gaia.py (prediction form),
code/lmc/calcut.py via muse_1026brightflux/calcut.py (range-request L2
cutouts; copied, see script header).
Amendments: appended dated, with reason and what had already been seen.
No frozen gate is loosened after seeing outliers.

## Dedup vs kepbrightflux (checked first, 2026-12-13)
- Task prompt: dedup against kepbrightflux (program 1087 Kepler tile).
  On this host `code/muse_kepbrightflux*/`, `work/muse_kepbrightflux*/`,
  `skydex/muse_kepbrightflux*/` do NOT exist (checked 2026-12-13), and
  `progress-muse.md` / `PLAN_BACKGROUND.md` do not exist on this host
  (glob-checked, as recorded by every sibling muse_* agent). The 1087
  kepbrightflux object list is therefore NOT available row-by-row; dedup is
  by program + observable (1007 pointings only here) plus a Skydex position
  index cone (10 arcsec) per bright star, any hit reported as REPEAT-SKYDEX.
- Distinct from muse_1043brightflux (same saturated-flux observable, program
  1043 pointings, filters F062/F158/F213): 1043 and 1007 footprints overlap
  on the same Cygnus strip, so a star could in principle appear in both
  entries; that is a repeat measurement in a different program (different
  exposures/filters), reported, not re-claimed as new. This entry uses
  program 1007 exposures ONLY, all 8 filters on disk.
- Distinct from muse_1026brightflux (program 1026, single F146 epoch, L2
  growth headline) and muse_1061brightflux (program 1061).

## Question
For Gaia DR4 stars with G < 13 in the program-1007 pointings, does the Roman
L4 catalogue flux (per-exposure `_cat.parquet`, all 8 filters on disk:
F062, F087, F106, F129, F146, F158, F184, F213) recover the flux predicted
from Gaia (G + a per-filter colour term fitted on unsaturated controls in
the same data), or is flux lost to saturation / distorted by it — per filter
and per pointing? Unsaturated controls in the same footprint/filter set the
zero point and scatter; the identical frozen gate applied to controls gives
the false-outlier rate. Deliverable is a measurement entry with a gated
outlier table. No new objects are claimed: every subject is a catalogued
Gaia DR4 star.

## Data and exposure selection (frozen, flux-blind)
- Program 1007 per-exposure L4 catalogues (`_cat.parquet` per detector only;
  sky-cell coadds not used), bucket `roman/public/1007/L4/`, all 8 filters.
- Pointings: 17 visit centres per filter (visit index `ra_ref/dec_ref` of
  the first exposure of each visit); pointing index assigned by sorting the
  17 centres by (ra_ref, dec_ref) of the F213 visits and matching each
  filter's visit to the nearest F213 centre within 0.05 deg. A star's
  "pointing" for a detection is the pointing of its exposure's visit.
  Each visit has 4 subpixel exposures (_0001–_0004); all 4 are eligible.
- Footprint selection (before any flux is looked at): download the L2
  `_wcs.asdf` (51 KB) for exposure _0001 of each F213 visit, all 18
  detectors (306 files), read `wcsinfo.s_region` detector polygons, expand
  each polygon by 0.02 deg (buffer in RA/Dec for selection only), and assign
  each pointing a detector footprint set. A per-detector catalogue file is
  downloaded iff its (pointing, detector) expanded footprint contains at
  least one Gaia-box star (G < 18, sec. Samples). Actual containment is
  decided afterwards by the 2.5 arcsec catalogue match, never by the
  footprint buffer. Downloaded raws are slimmed to the columns in
  sec. Matching and deleted; slim files cached in
  work/muse_1007brightflux/cache/catcompact/.
- Gaia DR4 `gaiadr4.gaia_source` via ESA TAP (generic UA `brightflux1007/1.0`,
  1 concurrent request, canary first; a canary failure = Gaia NOT CHECKED and
  no ratio quoted, with retries logged): bounding box RA 293.55–295.30,
  Dec 45.80–46.90 (1007 mosaic extent expanded by >0.4 deg), G < 18.
  Columns: source_id, ra, dec, ref_epoch, pmra, pmdec, phot_g_mean_mag,
  bp_rp (or phot_bp/phot_rp difference), phot_variable_flag, ruwe
  (availability probed on one row first; missing columns recorded).
  Positions PM-propagated to 2026.87 (Roman epoch 2026-11-14.5) before
  matching. Query date/endpoint logged.

## Samples (frozen)
- BRIGHT: phot_g_mean_mag < 13.0 in the box. A bright star is "in the 1007
  pointings" iff it has >=1 Roman detection within the match radius in at
  least one filter. Bright stars with no detection: NO-ROMAN-DETECTION,
  listed, never given a residual.
- CONTROL (fit sample parent): 15.0 <= G < 18.0, BP-RP finite in [0.2, 2.5],
  ruwe < 1.4 and phot_variable_flag != VARIABLE where those columns exist,
  no second Gaia source (G<18 box sample) within 2.0 arcsec, per-star
  median nn_distance >= 2.0 arcsec.
- NEAR-BRIGHT controls (never fitted): 13.0 <= G < 15.0, same cuts.
- MID band (onset curve only): all matched stars in G bins
  [13,14), [14,15), [15,16), [16,17), [17,18), per filter.

## Matching and measurement (frozen)
- Per slim catalogue file, nearest Roman detection to the PM-propagated
  Gaia position within 2.5 arcsec (saturated cores can shift centroids;
  achieved separation distribution reported). One row per
  (star, detector-exposure); duplicates across overlapping detectors in
  the same exposure-file set are counted, nearest kept per exposure.
- NO sharpness/extended/flag cut at match/measurement stage (such cuts
  would hide saturation). Measured iff psf_flux > 0 finite and S/N >= 5.
  Flags recorded: satbit = (image_flags & 2)!=0 (SATURATED bit, sibling
  precedent), psf_flags, warning_flags, sharpness, is_extended,
  nn_distance.
- Slim columns kept: ra_psf, dec_psf, x_psf, y_psf, psf_flux, psf_flux_err,
  aper02_flux, aper02_flux_err, aper08_flux, aper16_flux, sharpness,
  is_extended, image_flags, image_flags2, psf_flags, warning_flags,
  label, nn_distance, det (from filename).
- Per (star, filter): n_det, n_pointings, median psf mag and aper02 mag
  (AB = 31.4 - 2.5 log10 flux_nJy), MAD scatter, satbit fraction,
  sharpness median, extended fraction, nn median, separation median.
- Per (star, filter, pointing): median psf mag over that pointing's
  detections (the per-pointing split table).

## Gaia-predicted Roman magnitude and residuals (frozen)
- Fit sample per filter: controls with G in [16.0, 18.0], satbit fraction
  == 0, median sharpness in [0.3, 1.3], not-extended fraction <= 0.1,
  >= 8 detections, >= 2 pointings in that filter. Pre-declared fallback:
  if < 100 stars, widen G to [15.0, 18.0] for that filter and record it.
- Fit: (median Roman psf mag - G) = a + b*c + c2*c^2, c = BP-RP, equal
  weight per star, iterative 3.5-sigma clipping (robust sigma 1.4826*MAD),
  4 iterations. Same fit on aper02 mags (secondary). sigma_filter =
  1.4826*MAD of fit-sample psf residuals (post-clipping kept set).
- Prediction validity gate (frozen, per filter): fit sample >= 100 stars
  AND sigma_filter <= 0.06 mag; else that filter's residuals are
  NOT CALIBRATED and no outlier is tabled from it.
- Residual = measured median Roman mag - predicted mag (positive = flux
  missing). BP-RP missing or outside the fit sample's range: residual =
  NOT COMPUTED (COLOUR-EXTRAPOLATED), measured mags still tabled.

## Frozen gates and categories (per star-filter)
Eligible iff >= 8 detections and >= 2 pointings in that filter (1007 has
one night; per-pointing replication replaces the 1043 per-date rule);
else INSUFFICIENT-EPOCHS (listed, no category), with
COLOUR-EXTRAPOLATED taking precedence where applicable.
- RECOVERED: |resid_psf| <= 0.10 mag (and <= 3*sigma_filter).
- FLUX-LOSS-OUTLIER (headline): resid_psf >= max(0.20, 5*sigma_filter)
  AND resid_aper02 >= 0.15 mag AND the per-pointing median residuals have
  the same sign (loss) in >= 2 pointings with >= 2 detections each
  (per-pointing split confirmation).
- FLUX-EXCESS-OUTLIER (headline): resid_psf <= -max(0.20, 5*sigma_filter)
  AND resid_aper02 <= -0.15 mag AND same-sign excess in >= 2 pointings.
- INTERMEDIATE: computable residual, none of the above.
- SAT-FLAGGED: satbit fraction >= 0.5 (label on top of any category).
- POINTING-OUTLIER (per star-filter-pointing): pointing residual >= 0.20 mag
  while the star-filter overall |resid_psf| < 0.10 mag. Counts/rows tabled.
- Headline outlier table = FLUX-LOSS-OUTLIER + FLUX-EXCESS-OUTLIER rows
  (star × filter), with pointing-split columns. Gates are not moved after
  seeing bright residuals.

## Controls (frozen)
- C1 False-outlier rate: identical gate on (a) the fit sample, (b) near-
  bright controls 13 <= G < 15, (c) controls 15 <= G < 16 excluded from fit.
- C2 Onset curve: median resid + outlier fraction in the G bins above,
  per filter (bins on Gaia G, never on measured Roman mag).
- C3 Scramble: permute BP-RP among fit-sample stars (seed 1007), refit,
  recompute fit-sample residuals and outlier rate.
- C4 Split-half by pointing: fit on detections from even pointing indices
  only, evaluate on odd pointings (and vice versa pooled): median/sigma/
  outlier rate per filter. This is the per-pointing split control.
- C5 Displaced-position control: Gaia positions shifted by +60 arcsec in
  Dec, re-matched identically; matched bright/control counts reported
  (expected ~background-level bright matches).

## Planted test (frozen, before any real outlier is tabled)
- Magnitude-offset planting on fit-sample stars (per filter): delta in
  {0.0, 0.15, 0.30, 0.60} mag added to measured median Roman mags (psf and
  aper02), identical gate function with the real sigma_filter. Required:
  delta=0 gives the C1a false rate; delta >= 0.30 recovered as
  FLUX-LOSS-OUTLIER at >= 90%; else the gate's power is reported as lacking.
- Synthetic-stamp planting through the L2 growth code (form copied from
  muse_1026brightflux sec.6): clean synthetic recovers input flux within
  2% at R30; saturated synthetic shows ratio < 0.80 at R30 with
  F65/F12 > 1.15. Run on the growth-code path used for pixel vetting.
- Staging planted-bad-file test in a scratch dry run (sec. Deliverables).

## Pixel vet (frozen, confirmatory, capped)
- Cap 6 FLUX-LOSS-OUTLIER star-filters, ranked resid_psf descending,
  tie-break G ascending. For one detection each: L2 `_cal.asdf` via
  range-request cutout (calcut pattern), stamp at catalogue (x_psf, y_psf),
  DQ SATURATED counts in 3x3 and 7x7 core, peak pixel, aperture growth at
  the frozen radii (1026 sec.2 form, stamps 90 px). PASS-SATURATED-CORE =
  >=1 DQ-SATURATED pixel in the 3x3 core. Every stamp inspected (viewed).
  Pixel verdicts confirm/question the saturation reading; they do not move
  rows in/out of the outlier table.
- Latent/persistence note: subjects are bright catalogued Gaia stars with
  multi-pointing detections, not faint single-date claims; the latent test
  is not a gate. Stated in the entry.

## Known-object / dedup checks (per bright star, frozen)
- Gaia DR4 vari presence (vari_summary/summary lookup by source_id,
  canary-gated like the main query; failure = NOT CHECKED recorded):
  VARIABLE flag per star; variable stars stay tabled with the flag.
- Skydex index match.py cone 10 arcsec per bright star and `--program 1007`.
  Hit = REPEAT-SKYDEX (residual still tabled as a 1007 measurement).
- SIMBAD per-star cones are NOT run (every subject is a catalogued DR4
  source; a SIMBAD identity check adds no class information here) —
  recorded as not checked, per 1043 precedent.

## Verdicts (frozen)
Per star-filter: RECOVERED / FLUX-LOSS-OUTLIER(±SAT-FLAGGED) /
FLUX-EXCESS-OUTLIER / INTERMEDIATE / INSUFFICIENT-EPOCHS /
COLOUR-EXTRAPOLATED / NO-ROMAN-DETECTION / NOT-CALIBRATED (filter gate).
Headline = gated outlier table. No new-object claim for any row.

## Deliverables (frozen)
- Tables in work/muse_1007brightflux/: audit.json, exposures.csv,
  gaia_box.csv + query log, matches.parquet (work only, rebuilt by run_all),
  star_filter.csv, bright_measurements.csv, outlier_table.csv (headline),
  pointing_table.csv, controls_summary, planted results, pixel_vet.csv,
  summary_numbers.txt.
- Figures (PNG <=150 KB each, every one viewed): (1) resid vs Gaia G per
  filter (onset plot, controls grey, bright highlighted); (2) resid vs
  predicted mag with 0.10/0.20 gate lines, bright only; (3) per-pointing
  residuals for headline outliers (cap 6 panels); (4) pixel/DQ stamp
  contact sheet for capped pixel-vet rows.
- Draft entry skydex/muse_1007brightflux/<id>/ with claim:/reproduce:
  naming ALL staged files, images.figure set, staging limits stated
  (<=95 files, <4 MB total, <=500 KB/file, <=150 KB/image,
  short_description <=120); stage script fails on limits, if-grep
  leftover-path test proven by planted bad file in scratch dry run;
  offline validator exit 0 logged. House credit EXACTLY:
  discoverer "@pmcao";
  found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
  measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products".
- HANDOFF.md in work/muse_1007brightflux/ kept current. No git/PRs.

## Machine gates (brief, binding)
1 computing worker; start only while 1-min load < 40, wait while >= 40,
NEVER start at >= 48 (gated_run.py / run_all.sh recheck before every
launch); nice -n 19 (ionice -c3 where available; this macOS host: nice
only, recorded); OMP/OPENBLAS/MKL/NUMEXPR = 1 in os.environ before numpy
and in shell. Own folders only. Bucket/Gaia TAP read-only public queries,
generic UA, no personal details. Raw cats deleted after slimming; L2 cal
fetched by range request / one at a time and deleted.

## Not checked / limitations (to state in entry)
Single night (2026-11-14/15): no variability separation is possible —
a flux deficit at the Roman epoch vs a Gaia-mean prediction cannot be
attributed to saturation alone for any single star without the saturated-
core/growth signature, and variable stars (vari flag) carry that caveat
explicitly. Gaia BP-RP for very bright stars can be unreliable/absent
(COLOUR-EXTRAPOLATED). kepbrightflux (1087) list not on this host (dedup
by program + Skydex cone only). SIMBAD not checked (above). Pixel vet
capped at 6. Footprint-buffer selection may miss detections in exposures
whose true footprint extends >0.02 deg beyond the F213 _0001 footprint at
a detector edge; counts of such misses are bounded by the displaced
control and stated.

## Amendments
- A1 (2026-12-13, before any Gaia success and before any VISIT-level flux
  measurement for this search; seen by then: bucket census, visit-index
  centres, one schema-check catalogue): the catalogue census uses exposure
  _0001 of each visit only (136 exposures × 18 detectors × all 8 filters),
  all four subpixel exposures being near-duplicates (visit-index centres of
  _0001 vs _0004 differ by ~0.1 arcsec) and a full 4-exposure download
  (9792 files, ~24 GB raw) being disproportionate for one worker.
  Eligibility is therefore >=3 detections in >=2 pointings per star-filter
  (was >=8/>=2), and the fit-sample detection floor is >=3 (was >=8);
  the >=2-pointing replication, all residual gates, validity gate and
  per-pointing confirmation are unchanged. Pixel vet may use any exposure.
  The _0001-only restriction and its cost (fewer detections per star-filter;
  stars covered by <2 pointings become INSUFFICIENT-EPOCHS) are stated in
  the entry. The Gaia TAP 503 failures before this freeze are recorded in
  HANDOFF.md — endpoint retries are logged in the query log, not a gate change.
- A2 (2026-12-13, consistency fix to A1, before any matched flux): with the
  _0001-only census a star-filter-pointing cell normally contains ONE
  detection (one exposure, one detector), so the per-pointing confirmation
  clause reads: FLUX-LOSS requires >=2 pointings whose pointing median
  residual is >= +0.15 mag; FLUX-EXCESS requires >=2 pointings <= -0.15 mag.
  POINTING-OUTLIER rows require >=1 detection in the pointing (stated per
  row). The headline thresholds (0.20 mag / 5 sigma, aper02 0.15 mag) are
  unchanged. (Also fixes the Limitations line above: A1 replaced the
  footprint-buffer selection with the complete _0001 census, so no
  footprint-buffer misses arise.)
- A3 (2026-12-13, fit-sample definition fix; seen before this amendment:
  per-filter fit counts/sigmas for the 7 filters that fitted under the
  frozen definition, and CONTROL-ONLY (G>=16) diagnostics for F146 —
  satbit fraction vs magnitude and an all-controls F146 colour fit
  (sigma 0.0241 mag, n=917). Bright-star residuals/categories were NOT
  inspected (the first 04_gates.py run crashed at the bright-table concat
  after writing star_filter.csv; no bright row was printed or used).
  Reason: the copied satbit-fraction==0 fit criterion (from the 1043
  precedent, filters F062/F158/F213) leaves 3 F146 controls (satbit is set
  on ~97% of G16-18 F146 rows; saturation onset in F146 is ~1 mag fainter
  than in F158, where controls at mag 17-18 are satbit-free), yet those
  F146 control fluxes follow the colour relation at 0.024 mag scatter —
  the catalogue PSF fit recovers them despite the flag. Amendment: the
  fit sample drops the sat_frac==0 requirement in ALL filters (other cuts
  unchanged); fit validity is judged by the existing gates (iterative
  3.5-sigma clipping, n_fit>=100, sigma<=0.06 mag) and the fit sample's
  sat_frac distribution is reported per filter. No category threshold
  (0.20 mag / 5 sigma / aper02 0.15 / pointing confirmation) is changed.
- A4 (2026-12-13, presentation/headline-population amendment, written after
  viewing the first figures and the match-separation diagnostics; NO gate
  threshold, fit definition, or category is changed): (i) the entry headline
  outlier table is restricted to the task population G<13 (the full all-G
  gated table, 558 rows, remains in the tables bundle with its G-bin
  composition stated); (ii) every headline row carries sep_med (median
  Gaia-to-catalogue separation): unsaturated matches sit at ~0.005 arcsec
  median (p90 0.016 arcsec, match step), while bright-star matches sit at
  ~0.45 arcsec median — saturated cores displace catalogue centroids, so
  sep_med is part of the measurement, not a cut; (iii) headline rows with
  resid_psf > +3 mag are flagged EXTREME-CATALOGUE-FAILURE in the entry
  list (the matched catalogue row's flux is not a measurement of the star
  at that level; pixel apertures on the capped rows show the bright star
  present with flux still being recovered beyond R30, F65/F12 > 1). The
  pixel-vet cap remains the 6 largest-resid FLUX-LOSS rows.
