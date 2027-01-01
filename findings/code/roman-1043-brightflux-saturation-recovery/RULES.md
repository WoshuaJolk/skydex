# RULES — muse_1043brightflux (bright Gaia DR4 stars in program 1043 pointings × Roman saturated-flux recovery)

Frozen: 2026-12-13, BEFORE any bright-star (G<13) Roman flux, residual, or
outlier is inspected. Step-zero only before this freeze: read AGENTS_COMMON.md;
the sibling program-1043 caches on disk (`work/muse_1043deepvar/cache/catcompact/`,
exposures.csv, parent.csv — aggregate counts/filter census only); the release
visit index rows for program 1043 (filter/exposure-time census: F062, F087,
F106, F129, F146, F158, F184, F213 at 66.41188 s except F146 60.08694 s);
schema/flag conventions from sibling code (`image_flags` SATURATED bit = 2,
as in `code/exoplanet/kepler/06d_saturation_gaia.py` and `code/irvar/l2cut.py`);
the Gaia-prediction method of `code/exoplanet/kepler/06d_saturation_gaia.py`
(predict Roman mag from Gaia G + quadratic in BP-RP fitted on unsaturated
controls; residual = measured - predicted, positive = flux missing).
No G<13 star was matched, no residual was computed, no survivor was seen.

Amendments: appended dated, with reason and what had already been seen.
No frozen gate is loosened after seeing outliers.

## Dedup vs kepbrightflux (checked first, on this host, 2026-12-13)
- `code/muse_kepbrightflux*/`, `work/muse_kepbrightflux*/`,
  `skydex/muse_kepbrightflux*/`, `PLAN_BACKGROUND.md` and `progress-muse.md`
  do NOT exist on this host (glob/grep over the working tree, 2026-12-13).
  The 1087-tile kepbrightflux entry (brief: 1087 tile, overlapping pointings)
  is therefore NOT re-derived here and its object list is NOT available to
  dedupe against row-by-row; this is recorded as a limitation, not papered over.
- Distinct observable (brief): kepbrightflux = the same saturated-flux-recovery
  measurement on the program-1087 Kepler tile. This entry = program 1043
  pointings only. A star in the overlap of the 1043 and 1087 footprints could
  appear in both entries; finalists are checked against the Skydex position
  index (10 arcsec) and any hit is reported as REPEAT-SKYDEX, not re-claimed
  as new. Dedup is otherwise by program + observable + Skydex index.

## Question
For Gaia DR4 stars with G < 13 in the program-1043 pointings, does the Roman
L4 catalogue flux (per-exposure `_cat.parquet`, filters F062/F158/F213 as on
disk in the public release) recover the flux predicted from Gaia (G + a
per-filter colour term fitted on unsaturated controls in the same data), or
is flux lost to saturation — per filter and per epoch (UTC date)? Unsaturated
controls in the same footprint/filter set the zero point and the scatter;
the same frozen outlier gate applied to controls gives the false-outlier
rate. The deliverable is a measurement entry with a gated outlier table,
not a claim of new objects: every bright star is a known Gaia source.

## Data (frozen)
- Program 1043 per-exposure L4 catalogues (`_cat.parquet` only; sky-cell
  coadds are not used), filters F062, F158, F213 only, "as on disk": the
  bucket listing at run time is authoritative for which of these exist.
  Other 1043 filters (F087/F106/F129/F146/F184) are excluded by the brief.
- Compact cache: sibling `work/muse_1043deepvar/cache/catcompact/` files for
  F062/F158 (read-only reuse, documented; the download script falls back to
  the bucket if a file is absent) plus newly downloaded F213 compact files
  in `work/muse_1043brightflux/cache/catcompact/`. Raw parquet streamed,
  reduced to ra_psf, dec_psf, x_psf, y_psf, psf_flux, psf_flux_err,
  aper02_flux, aper02_flux_err, sharpness, is_extended, image_flags,
  psf_flags, warning_flags (if present in the raw file), label,
  nn_distance, det, then deleted.
- Gaia DR4 `gaiadr4.gaia_source` (TAP, canary first — see 06b pattern in
  `code/muse_1043deepvar/06b_gaia.py`): bounding box RA 293.60–295.05 deg,
  Dec 45.80–46.82 deg (the deepvar parent extent, expanded), with
  phot_g_mean_mag < 18. Columns: source_id, ra, dec, pmra, pmdec, ref_epoch,
  phot_g_mean_mag, bp_rp, ruwe, phot_variable_flag (subject to availability;
  missing columns recorded, not invented). Positions propagated with proper
  motion to epoch 2026.80 before matching. Query date, endpoint, canary
  outcome logged; 1 concurrent request.

## Samples (frozen)
- Bright sample: phot_g_mean_mag < 13.0 in the box above.
- Control sample: 15.0 <= phot_g_mean_mag < 18.0 in the same box, BP-RP
  finite and in [0.2, 2.5], ruwe < 1.4 (if the column is returned),
  phot_variable_flag != VARIABLE (if returned), no second Gaia source
  within 2.0 arcsec in the queried (G<18) sample, per-star median
  nn_distance >= 2.0 arcsec (from its Roman detections).
- Near-bright controls: 13.0 <= G < 15.0, same cuts as controls. These are
  never used in the fit; their residual distribution is the bridge between
  the fit sample and the bright sample.
- A Gaia star is "in the 1043 pointings" iff it has >=1 Roman catalogue
  detection within the match radius (below) in at least one of
  F062/F158/F213. Bright stars with no detection are listed as
  NO-ROMAN-DETECTION (inside the bounding box but outside a detector
  footprint, in a gap, or missing from the catalogues — not distinguished
  further) and are never given a residual.

## Matching and measurement (frozen)
- Per detector-exposure catalogue, nearest Roman detection to the
  PM-propagated Gaia position within 2.5 arcsec (wider than the usual
  1 arcsec because a saturated core can shift a catalogue centroid; the
  achieved separation distribution is reported). One row per
  (star, exposure-filter): if two detectors overlap, the nearest detection
  is kept and the duplicate counted.
- NO sharpness/extended/flag cut is applied at match or measurement stage
  (those cuts would hide saturation by construction). A detection is
  measured iff psf_flux > 0, finite, S/N >= 5. Flags are recorded:
  satbit = (image_flags & 2) != 0; sharpness, is_extended, nn_distance,
  psf_flags, warning_flags (where present) carried through.
- Per (star, filter): n_det, n_dates, median psf mag and aper02 mag
  (AB = 31.4 - 2.5*log10(flux_nJy)), per-date median mags (epoch table),
  satbit fraction, sharpness median, NN median.
- Per (star, filter, date): median psf mag over that date's exposures in
  that filter, n that date.

## Gaia-predicted Roman magnitude and residuals (frozen)
- Fit sample per filter: controls with G in [16.0, 18.0], satbit fraction
  == 0, median sharpness in [0.3, 1.3], not-extended fraction >= 0.9, and
  >= 5 measured detections, >= 3 dates in that filter. Fallback (count
  only, pre-declared): if a filter's fit sample has < 100 stars, widen G to
  [15.0, 18.0] for that filter and record it.
- Fit: (median Roman psf mag - G) = a + b*c + c2*c^2, c = BP-RP, weighted
  equally per star, iterative 3.5-sigma clipping (robust sigma =
  1.4826*MAD), 4 iterations. Same fit repeated on aper02 mags.
- Predicted mag for any star/filter: G + a + b*c + c2*c^2 with that star's
  BP-RP. Residual = measured median Roman mag - predicted mag
  (positive = flux missing / saturation loss).
- Control scatter sigma_filter = 1.4826*MAD of fit-sample residuals
  (psf), reported per filter, separately for aper02.
- A bright star with BP-RP missing or outside the fit sample's BP-RP range
  gets residual = NOT COMPUTED (COLOUR-EXTRAPOLATED) — never extrapolated
  silently. Its measured Roman mags and satbit fractions are still tabled.

## Frozen gates and categories (per star-filter with >=3 dates, >=5 detections)
- RECOVERED: |resid_psf| <= 0.10 mag.
- FLUX-LOSS-OUTLIER (headline gated outlier): resid_psf >= max(0.20, 5*sigma_filter)
  AND resid_aper02 >= 0.15 mag (aperture confirmation, same sign).
- FLUX-EXCESS-OUTLIER: resid_psf <= -max(0.20, 5*sigma_filter).
- INTERMEDIATE: everything else with a computable residual.
- SAT-FLAGGED: satbit fraction >= 0.5 (a label applied on top of the
  categories above, reported verbatim).
- EPOCH-OUTLIER (per star-filter-date): date residual >= 0.20 mag while the
  star-filter overall resid_psf < 0.10 mag (a single-epoch loss that the
  median hides). Counts and rows tabled.
- Stars with <3 dates or <5 detections in a filter: INSUFFICIENT-EPOCHS,
  listed, no category.
- The headline outlier table = FLUX-LOSS-OUTLIER and FLUX-EXCESS-OUTLIER
  rows. KEEPING the gate at max(0.20, 5 sigma) is pre-declared; no
  threshold is moved after seeing bright residuals.

## Controls (frozen)
- C1 False-outlier rate: the identical outlier gate applied to (a) the fit
  sample itself, (b) near-bright controls 13 <= G < 15, (c) controls
  15 <= G < 16 excluded from the fit. Rates per filter reported.
- C2 Residual vs G bins: median resid and outlier fraction in G bins
  [13,14), [14,15), [15,16), [16,17), [17,18) per filter — the saturation
  onset curve. Bins are on Gaia G (the selection variable), never on the
  measured Roman mag.
- C3 Scramble: permute BP-RP values among fit-sample stars (seed 1043),
  refit, recompute fit-sample residuals; report the outlier rate. This
  destroys the colour term only; a large rate would indict the fit, a
  near-zero rate is expected since G itself is carried along.
  (Population statement, not a gate on individual stars.)
- C4 Split-half controls: fit on a deterministic half (even index in
  source_id order) of the fit sample, evaluate residuals on the other
  half; report median/sigma and outlier rate. Guards against
  overfitting the quadratic.

## Planted test (frozen)
- Hosts: fit-sample stars (per filter, the same stars). Inject a pure
  magnitude offset into their measured median Roman mags:
  delta in {0.0, 0.15, 0.30, 0.60} mag (flux loss), one delta per host per
  pass, all hosts at all deltas (4 passes). Run the identical gate
  function (with the real sigma_filter). Report, per delta: fraction
  classified FLUX-LOSS-OUTLIER (required: delta=0 gives the false rate of
  C1a; delta >= 0.30 should be recovered at >= 90% — if not, the gate, not
  the stars, is reported as lacking power).
- Epoch planting: for 200 deterministic fit-sample stars (stride over
  source_id order, seed 1043), add 0.40 mag to one randomly chosen date's
  median (seed 1043) in F062 only; check the EPOCH-OUTLIER rule fires for
  that star-filter-date and that the overall star-filter category stays
  RECOVERED/INTERMEDIATE (not FLUX-LOSS). Report both fractions.

## Pixel vet (frozen; confirmatory, capped)
- Cap 6 FLUX-LOSS-OUTLIER star-filters, ranked by resid_psf descending,
  tie-break G ascending. For each: fetch the L2 `_cal.asdf` of one
  detection (deleted after use), 61x61 px stamp at (x_psf, y_psf) on that
  detector, DQ SATURATED counts in 3x3 and 7x7 core, peak pixel value.
  PASS-SATURATED-CORE = >=1 SATURATED pixel in the 3x3 core (physical
  saturation confirmed at pixel level); FAIL otherwise (catalogue loss
  without a saturated core — reported as such). I inspect every stamp.
  Pixel verdicts do not move any star into or out of the outlier table;
  they confirm or question the saturation interpretation.
- Latent/persistence note (AGENTS_COMMON 2026-12-12): applies to faint
  single-date claims; these are bright catalogued Gaia stars measured over
  >=3 dates, so the latent test is not a gate here. Epoch-outlier rows
  are bright-star measurements, not new faint sources; stated in entry.

## Known-object / dedup checks (per bright star, frozen)
- Gaia DR4 vari presence for the matched source_id (vari_summary lookup;
  canary-gated as in 06b): VARIABLE flag reported per star. Variable
  bright stars stay in the table with the flag set; their residuals carry
  the additional caveat that Gaia-mean vs Roman-epoch brightness can
  differ legitimately. They are never removed silently.
- Skydex index `code/skydex/match.py` cone 10 arcsec per bright star, and
  `--program 1043`. A hit = REPEAT-SKYDEX (reported, residual still
  tabled under this tile's measurement).

## Verdicts (frozen)
Per star-filter row: RECOVERED / FLUX-LOSS-OUTLIER(+/-SAT-FLAGGED) /
FLUX-EXCESS-OUTLIER / INTERMEDIATE / INSUFFICIENT-EPOCHS /
COLOUR-EXTRAPOLATED / NO-ROMAN-DETECTION. The entry headline is the gated
outlier table (FLUX-LOSS + FLUX-EXCESS rows). No new-object claim is made
for any row: all subjects are catalogued Gaia DR4 stars. "Saturation"
language is used only where the gate fires; SAT-FLAGGED is reported as a
flag fraction, never as a synonym for measured loss.

## Deliverables (frozen)
- Measurement table (every bright star × filter: Gaia id/G/BP-RP/vari flag,
  n_det, n_dates, median Roman psf+aper02 mags by filter, predicted mags,
  residuals, satbit fractions, category) — bundled into tables.txt for
  staging if >500 KB, with the full CSV in work/.
- Gated outlier table (headline) + per-epoch (per-date) residual table for
  bright stars.
- Control tables: C1 rates, C2 G-bin onset curve, C3 scramble, C4 split-half;
  planted-test recovery table (star-level deltas + epoch planting).
- Figures (PNG <=150 KB each, every one viewed by me):
  (1) residual vs Gaia G per filter (bright stars highlighted, fit sample
      grey, median-per-bin line) — the saturation onset plot;
  (2) residual vs predicted mag (or vs G) with the 0.10/0.20 mag gate lines,
      bright stars only, per filter;
  (3) per-epoch residuals for headline outliers (one panel per star-filter,
      cap 6) with gate line;
  (4) pixel stamp contact sheet for the capped pixel-vet stars (value +
      DQ-SATURATED overlay).
- Draft entry `skydex/muse_1043brightflux/<id>/` with `claim:` and
  `reproduce:` naming ALL staged files; staged payload <=95 files,
  <4 MB total, <=500 KB/file, <=150 KB/image; staging script fails on
  limits and uses the if-grep leftover-path test, proven with a planted
  bad file in a scratch dry run; offline validator exit 0 logged.
  House credit EXACTLY:
  discoverer "@pmcao";
  found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
  measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products".
- No git/PR. HANDOFF.md in work/muse_1043brightflux/ kept current.

## Machine gates (brief, this agent)
1 worker process; start a worker only while 1-minute load < 40, never
at >= 48 (wait while >= 40); nice -n 19 (macOS: ionice unavailable —
recorded), OMP/OPENBLAS/MKL/NUMEXPR threads = 1 set in shell and at the
top of every script before numpy import. Sequential downloads, 1 worker.
Short single steps (validator, plots, staging dry run) exempt per
AGENTS_COMMON.

## Not checked / limitations (to state in the entry)
kepbrightflux's object list is not on this host (dedup by program +
observable + Skydex index only; a star in the 1043/1087 overlap could
appear in both entries). Gaia BP-RP for very bright stars can be
unreliable or absent (COLOUR-EXTRAPOLATED rows). Gaia G is a mean over
the DR4 baseline; a variable bright star's Roman-epoch flux can differ
from the G prediction for astrophysical reasons (vari flag + epoch scatter
reported). No spectroscopy. Pixel vet capped at 6 star-filters.
SIMBAD per-star checks are not run (every subject is already a catalogued
Gaia DR4 source; the Skydex index cone is the dedup check) — recorded as
not checked.

## Amendments
- 2026-12-14 (implementation correction, after the first 04_gates.py run had
  been seen): (1) The C1b near-bright control line returned n=0 because
  `control_ok` hard-coded G>=15; parameterised to gmin=13 for that line only.
  No gate, fit, or category changed; C2 bins (which never had the bug) are
  unaffected. (2) Catalogue `image_flags` value-2 bit (stored as satbit /
  sat_frac): sibling conventions disagree (pixel-DQ SATURATED = bit 1 in
  `code/transients2/t2lib.py` DQBITS and `code/exoplanet/kepler/06d` uses
  `(image_flags & 2)` as sat, while `code/transients2/diff84_lib.py`
  FLAGNAMES labels value 2 as JUMP_DET), and the bit is set in 80-97% of
  detections of G<17 stars here. It is therefore reported verbatim as a flag
  fraction and NO physical saturation claim rests on it; physical saturation
  is tested only by the L2 pixel DQ in 06_pixel_skydex.py. The fit-sample
  requirement sat_frac==0 is retained as frozen (it selects the bit-clear
  subpopulation; split-half and planted tests bound the consequence).
- 2026-12-14 (implementation, before any matching): Gaia box query tiled into
  0.25-deg cone tiles after full-box queries timed out (408) at GEA; a strip
  supplement (02b_gaia_strip.py) covers the east edge RA 294.85-295.05 missed
  by the first tile arange. Columns bp_rp/ruwe/phot_variable_flag confirmed
  available. No flux/residual had been seen at that point.
