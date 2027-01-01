# RULES — muse_eclipticnonlin: unsaturated nonlinearity curvature, ecliptic fields 1020/1083
Frozen 2026-12-14 (kurn clock), BEFORE any Gaia-predicted flux, residual,
curvature coefficient, or residual-vs-flux bin for 1020/1083 under this task
was computed.

Seen before freezing: AGENTS_COMMON.md and PLAN_BACKGROUND.md (kurn copies,
2026-12-14), progress-muse.md tail (kurn, wave-32 launch line for
kepnonlin/bulgenonlin/nondeep), the published muse_nonlindeep RULES
(incl. Amendments A1-A4) and HANDOFF, the published muse_kepnonlin RULES
(incl. A1-A7) and HANDOFF, the muse_bulgenonlin RULES, the muse_eclipticbf
RULES and its audit/selected-exposure inventory (counts and exptime values
only: 1020 at 120.17387 s and 306.75962 s classes, 1083 at 294.10974 s),
and the muse_eclipticbrightflux exposure/subfield inventory (centres and
counts only). No 1020/1083 residual-vs-Gaia statistic existed at freeze
time. Any later change = dated amendment stating what had been seen.

## Novelty / dedup (checked 2026-12-14 before freezing; stop-and-report if wrong)
- muse_nonlindeep: deep fields 1049/1062/1084 only (published). muse_kepnonlin:
  Kepler tile 1087 F146 only (published). muse_bulgenonlin: bulge 1054 only
  (local complete). This task is ecliptic programs 1020 and 1083 ONLY.
- muse_eclipticbrightflux measures SATURATED (G<13) star flux recovery at
  L2 pixel level in the same programs: disjoint regime (saturated cores vs
  unsaturated catalogue curvature here; disjoint sample below).
- muse_eclipticbf measures brighter-fatter PSF size vs flux in 1020/1083
  (no Gaia reference, distinct observable). muse_eclipticpsfspatial measures
  spatial PSF variation (distinct). No sibling measures catalogue
  photometric residual vs a Gaia prediction as a function of flux in
  1020/1083.
- Skydex index grep for nonlinearity/curvature over 1020/1083 at freeze:
  re-run at entry build; proceed, stop-if-duplicate not met at freeze.

## Exposure-time classes (brief, binding)
Classes are NEVER pooled for headline results. 1020 has two classes
(120s strip, 307s field visits) and 1083 one (294s). Every calibration,
curvature fit, gate, control and pixel unit below carries
(prog,tclass,filt). No cross-class pooled slope/curvature is computed
anywhere in this entry; class comparison is by side-by-side tables only.
If any other rounded exptime appears in the audit it forms its own class
and is reported, never merged.

## Resource / load gate (brief, binding)
kurn only, NO Mac compute (scripts authored in the synced tree, scp'd,
every execution on kurn; only viewing copied figures on the Mac is local).
1 computing worker. Gates: wait while 1-min load >= 40; never start >= 48
(gated_run.py re-checks before every step). nice -n 19 ionice -c3;
OMP/OPENBLAS/MKL/NUMEXPR threads=1 in os.environ before numpy import and
in the shell. Own folders only: code/muse_eclipticnonlin/,
work/muse_eclipticnonlin/, skydex/muse_eclipticnonlin/. No git/PRs.
Other agents' files are read-only inputs. L2 downloads only for the frozen
pixel subset P1 (range reads, nothing retained). External queries:
Gaia DR4 TAP only (generic client name, read-only, sequential),
plus the Skydex local index. At most 4 concurrent requests per host.

## Inputs (frozen, all read-only except our own Gaia query)
- Roman slim catalogues: muse_eclipticbf cat_slim (work/muse_eclipticbf/
  cat_slim/{1020,1083}/, per-detector parquets with prog/tclass/filt/exp/
  det/exptime, mag window 17.0-21.5 built by that agent from the frozen
  selected-exposure subset: up to 10 evenly spaced exposures per
  (prog,tclass,filt) group). Reused read-only; our audit rebuilds the
  inventory in our own folder and stops if a frozen column is missing.
- Gaia DR4: fresh cone queries (radius 0.6 deg) around the 55 distinct
  subfield centres in work/muse_eclipticbrightflux/exposures.csv
  (38 for 1020, 17 for 1083; centres read-only), phot_g_mean_mag < 22.5,
  columns source_id/ra/dec/ref_epoch/pmra/pmdec/phot_g_mean_mag/bp_rp.
  Must-return control first (Sirius cone must return a row); failures
  recorded, never silently dropped. Positions propagated with DR4 proper
  motions to decimal year 2026.75 (all selected exposures 2026-09..11).
  The sibling gaia_all.csv (G<19 only) is NOT used: it has no faint anchor.

## Sample (frozen; identical cuts to muse_nonlindeep, plus tclass everywhere)
Detection level, per slim row, ALL of:
- psf_flux > 0, psf_flux/psf_flux_err > 50, finite ra_psf/dec_psf
- 17.0 <= mag_psf <= 21.5, mag_psf = 31.4 - 2.5*log10(psf_flux)
- is_extended == False; psf_flags == 0; (image_flags & 2) == 0 (unsaturated)
- nn_distance > 1.0 arcsec; 20 <= x_psf,y_psf <= 4060
Match level (Gaia hygiene):
- nearest propagated Gaia source within sep <= 0.10 arcsec (primary);
  no other Gaia source (finite pm/bp_rp pool) within 2.5 arcsec of the
  Gaia position (isolation > 2.5 arcsec).
- finite G and bp_rp; -0.5 <= bp_rp <= 3.5 (colour validity window).
Aggregation (frozen): per (source_id, prog, tclass, filt, det) star-cell:
median mag_obs and median psf_flux over passing detections, median sep,
n_det. One star-cell is the unit of the curvature fits. Cells with the
same star on different detectors/classes enter separately.

## Gaia calibration (frozen; G-anchor, per (prog,tclass,filt))
Per (prog,tclass,filt), fit on ANCHOR star-cells only (G >= 19.5, regressor
side — nonlindeep Amendment A1 fix): log10(psf_flux) = a + b*G + c*bp_rp +
d*bp_rp^2, least squares on per-star-cell median fluxes, 3 iterations of
4-sigma clipping. Predicted mag_pred for every star-cell. Residual
r = mag_obs - mag_pred (r > 0 = observed fainter than prediction = flux
suppression). Report per (prog,tclass,filt): coefficients, n_anchor,
n_clipped, anchor RMS (mag). Calibration is fitted separately per
exposure-time class; classes are never pooled into one transform.

## Estimators (frozen)
Per (prog,tclass,filt,det) cell and pooled per (prog,tclass,filt) (pooled
fit includes per-detector intercepts; slope/curvature common; NO pooling
across tclass anywhere):
- Quadratic OLS: r = alpha + beta*(mag_pred-20) + q*(mag_pred-20)^2 on
  star-cells with 17.0 <= mag_pred < 21.0 (nonlindeep Amendment A2 domain
  guard against the mag_obs<=21.5 slim truncation). q is the headline
  curvature (mag/mag^2).
- Binned medians of r in mag_pred bins [17,18),[18,19),[19,20),[20,21),
  [21,22) (median, MAD-based SE, n per bin); the [21,22) bin is flagged
  truncation-affected wherever shown.
- Amplitude A = median r[17,19) - median r[20,21] where both bins exist.
Measurable cell (frozen): n_star_cells >= 100 AND >= 3 pred-mag bins with
n >= 10 AND (p90-p10 of mag_pred) >= 1.5 mag. Below: listed insufficient,
no q claim.

## Detection rule (frozen; per (prog,tclass,filt,det) cell, observable q)
A cell shows a nonlinearity CURVE signal iff ALL hold:
- |q| > 3 * (C1 scramble SD) and |q| > 99th percentile of |q_scramble|
  (200 permutations of r within the cell, seeds 5000..5199);
- C2 star split-half (source_id bit-7 parity): q same sign in both halves;
- C3 cubic-colour refit: q same sign and within factor 0.5-2.0 of primary q.
Pooled (prog,tclass,filt) results reported beside cells with the same
controls (scramble within detector strata). COLOUR-SPLIT CAVEAT (frozen,
after kepnonlin C3 / nonlindeep A3): even if a cell passes the rule, it is
reported as detector nonlinearity ONLY if it also survives C3b (colour
terciles: q not confined to one tercile with the others ~0/opposite) and
C8 (anchor-only q materially smaller than primary q). Otherwise it is
reported as residual-relation curvature of unattributed origin, with the
controls quoted. If no cell passes, the entry reports q/A per cell as a
limits measurement with scramble sensitivities.

## Controls (frozen, all reported beside real)
- C1 Scramble: permute r within cell (pooled: within det), 200 reps,
  q distribution. Binding null. (Permuting r, x fixed — the valid form,
  kepnonlin Amendment A7.)
- C2 Split-half stars by (source_id>>7)&1 parity: q per half.
- C3 Colour robustness: (a) cubic-colour anchor refit, q recomputed;
  (b) q per bp_rp colour tercile (pooled per prog,tclass,filt, det
  intercepts) — the colour-split caveat control.
- C4 Anchor sensitivity: anchor G >= 19.0 refit; q and A recomputed.
- C5 Separation hygiene: primary sep<=0.10; sensitivity sep<=0.05; loose
  sample sep in (0.10,0.50] q reported. Median sep by mag_pred bin too.
- C6 Isolation sensitivity: drop the 2.5-arcsec isolation requirement.
- C7 Planted: add Delta r = +0.08*((20-mag_pred)/3)^2 for mag_pred<20
  (0 otherwise) to every star-cell r; rerun pooled and per-cell q.
  Pass iff |(q_planted-q_real) - q_plant_fit| <= 0.25*|q_plant_fit| for the
  pooled (prog,tclass,filt) groups (q_plant_fit = q fitted to Delta alone).
  Planted null: g=0 must return q_planted == q_real through the same path.
- C8 Anchor self-null: q fitted inside the G>=19.5 anchor cells only
  (low counts; by construction near the transform, reported as the
  leakage bound and the nonlinearity-attribution guard).
- C9 Exposure-time sanity (descriptive, side-by-side only): per
  (prog,tclass,filt) exptime listed beside q/A; no cross-class pooling.
- D1 Bright-end diagnostic (labelled diagnostic, nonlindeep A4 form):
  linear r(mag_pred) fit (det intercepts) on mp[19,21) cells per
  (prog,tclass,filt); excess = median observed-minus-predicted r in
  mp[17,18) and [18,19); SE from 200 bootstrap resamples refitting the
  faint line and resampling bright cells. No new detection claim from D1.

## Pixel verification subset P1 (frozen; catalogue-vs-pixel second way)
- Units: the three (prog,tclass) classes present. Per unit: the first
  selected F158 exposure (sorted by exp id) in that unit.
- Detectors 1, 9, 18 per unit (9 L2 files, range reads, deleted/not kept).
- Stars: primary-sample detections in those (exp,det) with 17<=mag<=20,
  nn_distance>2, 30<=x_psf,y_psf<=4066, sep<=0.10 and isolated.
- Measurement per star (kepnonlin 06_pixels form): L2 cal data+dq via the
  copied range reader; sky = median of every-4th-pixel finite values;
  peak = max in centred 5x5 of (data*scale - sky); sat_dq_5x5 = any
  dq&2 in 5x5; nonlin_dq_5x5 = any dq&65536; aperture flux R=8 pix
  (sky-subtracted) vs catalogue psf_flux of that detection.
- Frozen pass per star: finite peak, no sat DQ in 5x5, and
  0.7 <= aper8/psf <= 1.4. Per-(prog,tclass) pixel pass fractions and
  median aper8/psf by mag bin reported regardless of pass/fail.
  Attempted/finite/DQ-excluded/kept counts recorded.

## Deliverables (measurement entry, no candidate claims)
- work/muse_eclipticnonlin/: audit.json, exposures_full.csv,
  gaia_query_log.txt, detections_matched.parquet,
  star_cells_primary.parquet, calibration.csv, curvature_per_cell.csv,
  curvature_pooled.csv, binned_medians.csv, controls.csv,
  planted.csv, bright_excess_diag.csv, pixel_subset.csv,
  pixel_summary.csv, summary_numbers.txt, figures (<=150 KB each),
  HANDOFF.md.
- Skydex draft in skydex/muse_eclipticnonlin/<id>/ (id:
  roman-ecliptic-1020-1083-unsaturated-nonlinearity-curvature-measurement),
  claim_type measurement, viewer figure, images.figure set,
  reproduce.files naming EVERY staged file, batch_count = number of
  measurable (prog,tclass,filt,det) cells (>=2), short_description
  <=120 chars. House credit EXACTLY:
  discoverer "@pmcao";
  found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
  measured_by "@pmcao, with the analysis carried out
  by Muse Ember 1.1 (AI agent) on the public products".
  Staging script enforces <=95 files, <4 MB total, <=500 KB/file, <=150 KB/
  image, with the if-form leftover-path grep proven by a planted bad file
  in a scratch dry run; offline validator exit 0. No git/PR.

## Limits / not checked (stated in entry)
Slim mag window 17.0-21.5 truncates both ends (no claim brighter than 17
or beyond the mp<21 fit domain); saturated regime out of scope
(eclipticbrightflux covers it); selected-exposure subset only (up to 10
per prog,tclass,filt group, not the full 1020/1083 releases); Gaia DR4
mean fluxes (variability between Gaia and Roman epochs is scatter, not
curvature, unless brightness-correlated — C3 guards colour, not
variability); bp_rp polynomial is an empirical SED proxy (anchor RMS is
the calibration floor); catalogue psf_flux is the L4 pipeline product
(pipeline estimator bias vs brightness is indistinguishable from detector
gain here — stated plainly); exposure-time classes never pooled, so no
single ecliptic curvature is quoted; 1083 has one class only (no
within-program class comparison there); no latent-image test (no source
claimed); per-cell claims only where the frozen rule + colour caveat pass.

## Amendments
### Amendment A1 — 2026-12-14 (retrieval reorder only; no threshold changed)
What had been seen: the frozen fresh-query audit ran (slim inventory counts
only, no residual): 1020 exptimes [120.17387, 306.75962], 1083 [294.10974],
19 (prog,tclass,filt) groups in the slim subset. The Sirius must-return
control then failed to parse because the ESA TAP endpoint returned HTTP 200
with a "Gaia ESA Archive — Temporarily unavailable" HTML page (verified by a
raw-response test, both with and without "=1" on CONTAINS; the same outage
is logged in work/muse_gaiadr4eclipticxp/HANDOFF.md). No Gaia row was trusted.
Fix (retrieval only, mirroring the gaiadr4eclipticxp Amendment A1 reorder):
the primary Gaia pool becomes the cached muse_gaiadr4ecliptic DR4 cone-union
files (work/muse_gaiadr4ecliptic/gaia/dr4_s1020_p*.csv for 1020 and
dr4_1083_303stare.csv + dr4_1083_orion_irvar.csv for 1083; non-tile unions,
read-only), with bp_rp derived as phot_bp_mean_mag - phot_rp_mean_mag where
the cached tables carry BP/RP magnitudes instead of a bp_rp column. The
audit still attempts the fresh ESA control and cones (HTML responses logged
as unavailable, never parsed as data) and unions any successful fresh rows.
Per-group primary detection counts are logged in 01_build; a group with no
cached coverage appears as insufficient in 02_measure, never silently
pooled across classes. All sample cuts, calibration, detection rule,
controls and pixel rules are unchanged.
