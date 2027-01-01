# RULES — muse_nonlindeep: detector nonlinearity (flux-dependent gain) curve, deep fields 1049/1062/1084
Frozen 2026-12-14 10:20 UTC (kurn clock), BEFORE any Gaia-predicted-vs-Roman
residual or curvature statistic for this task was computed. Seen before
freezing: AGENTS_COMMON.md and PLAN_BACKGROUND.md (kurn copies, 2026-12-14);
progress.md tail; the muse_zpconsist RULES/methods (read-only prior);
muse_bfdeepfields RULES (read-only prior, distinct observable below);
muse_gaiadr4brightflux RULES/methods and muse_eclipticbrightflux Amendment A2
(read-only priors); our own 00_audit.py output (counts/schema/mag-bin counts,
exposure inventories, match counts at separation thresholds, and image_flags
bit fractions by mag bin ONLY — no residual, no curvature, no fitted quantity
of any kind). Any later change = dated amendment stating what had been seen.
No threshold changes after unblinding.

## Dedup (checked 2026-12-14 before freezing; stop-and-report if wrong)
- `grep -rni nonlinearity` over code/, work/, skydex/ (this checkout and
  kurn): the only product hits are muse_zpconsist, whose frozen
  "magnitude-split (nonlinearity check)" is a bright/faint median split of
  per-detector colour offsets; its entry states explicitly "non-linearity
  beyond the frozen bright/faint magnitude split: not tested". No
  flux-dependent gain/nonlinearity CURVE product exists on disk. A program
  title string "Count-rate dependent nonlinearity (Lamp-on-Lamp-off)"
  appears once in a WD entry's metadata dump (program 172 title, not a
  measurement). Proceeding; stop-and-report NOT triggered.
- Distinct from the brightflux series (muse_gaiadr4brightflux and siblings
  muse_1007/1026/1043/1061/ecliptic/bulgebrightflux): those measure the
  SATURATED flux LOSS / total-flux recovery of G<13 stars (stamp growth +
  corridors vs Gaia prediction, saturated cores included). This task
  measures the UNSATURATED-to-MILD regime only: catalogue psf_flux of
  unsaturated stars (saturation-flagged detections excluded) versus
  Gaia-predicted flux, as a flux/magnitude curve. The saturated regime is
  explicitly out of scope and is covered by the brightflux entries.
- Distinct from muse_bfdeepfields (brighter-fatter: PSF size/shape vs flux,
  no Gaia reference, no photometric gain). Distinct from muse_zpconsist
  (per-detector colour zeropoints between Roman filters; no Gaia fluxes, no
  curvature). Distinct from muse_deeppsfspatial (PSF vs detector position).

## Resource / load gate (brief, binding)
kurn only, NO Mac compute (scripts authored in the synced tree, scp'd, every
execution on kurn; only figure viewing on the Mac). 1 computing worker.
Gates: wait while 1-min load >= 40; never start >= 48. nice -n 19 ionice -c3;
OMP/OPENBLAS/MKL/NUMEXPR threads=1 in os.environ before numpy import and in
the shell. Own folders only: code/muse_nonlindeep/, work/muse_nonlindeep/,
skydex/muse_nonlindeep/. No git/PRs/publishing. Other agents' files are
read-only inputs, never edited. No new downloads in the primary path
(on-disk slim catalogues + cached Gaia DR4 boxes only).

## Inputs (frozen, all read-only)
- Roman slim catalogues (mag 17.0-21.5 window, columns incl. ra_psf/dec_psf,
  psf_flux(+err), x_psf/y_psf, is_extended, nn_distance, image_flags,
  psf_flags, mag, prog, exp, filt, det, start):
  1049 work/muse_binaries/cat_slim/1049 (864 files);
  1062 work/muse_psfshape/cat_slim/1062 (432 files);
  1084 work/muse_bfdeepfields/cat_slim1084 (918 files, built by that agent
  from the transients cache; read-only reuse, provenance stated).
- Gaia DR4 boxes work/muse_gaia4xp/gaia_dr4_box_{1049,1062,1084}.csv
  (source_id, ra, dec, pmra, pmdec, phot_g_mean_mag, bp_rp finite required).
  Positions propagated with DR4 proper motions to decimal year 2026.75
  (all exposures fall in 2026-09..2026-11 per data/index/exposures_*.csv;
  spread-induced error <0.05 arcsec for pm < 200 mas/yr; the separation
  hygiene cut below makes any failure visible).
- Saturation flag: unsaturated iff (image_flags & 2) == 0 (value-2 bit =
  SATURATED, per DQ bit table in code/transients2/t2lib.py and the control
  definition in muse_gaiadr4brightflux 01_select.py). Audit counts support
  this reading (value-2 fraction 0.79 at mag 17-19 vs 0.04 at mag 20-21.5
  in 1062). No OTHER_BAD_PIXEL (bit 30) cut (AGENTS_COMMON lesson); bit
  fractions reported.

## Sample (frozen)
Detection level, per slim row, ALL of:
- psf_flux > 0, psf_flux/psf_flux_err > 50, finite ra_psf/dec_psf
- 17.0 <= mag_psf <= 21.5, mag_psf = 31.4 - 2.5*log10(psf_flux)
- is_extended == False; psf_flags == 0; (image_flags & 2) == 0 (unsaturated)
- nn_distance > 1.0 arcsec; 20 <= x_psf,y_psf <= 4060
Match level (Gaia hygiene, cf. muse_eclipticbrightflux Amendment A2):
- nearest propagated Gaia source within sep <= 0.10 arcsec (primary);
  the match must be unique (no second Gaia source within 0.10 arcsec is
  impossible by construction of KD-tree nearest; second-nearest distance
  recorded) and no OTHER Gaia source (finite-pm/bp_rp pool) within
  2.5 arcsec of the Gaia position (isolation).
- finite G and bp_rp; -0.5 <= bp_rp <= 3.5 (colour validity window).
Aggregation (frozen): per (source_id, prog, filt, det) cell ("star-cell"):
median mag_obs over passing detections, n_det, median sep, median
nn_distance. One star-cell is the unit of the curvature fits below.
Cells with the same star on different detectors enter separately per det.

## Gaia calibration (frozen; anchor-only fit)
Per (prog, filt), fit on ANCHOR star-cells only (mag_obs in [20.0, 21.5],
the faint, unsaturated, low-count regime), pooled over detectors:
  log10(psf_flux) = a + b*G + c*(bp_rp) + d*(bp_rp)^2
least squares on per-star-cell median fluxes, 3 iterations of 4-sigma
clipping. Predicted mag_pred = 31.4 - 2.5*log10(F_pred) for every star-cell.
The anchor restriction is the point: the bright/mild end is NEVER used to
fit the calibration, so a flux-dependent gain error appears as residual
curvature at the bright end instead of being absorbed into b.
Residual r = mag_obs - mag_pred (r > 0 = observed fainter than Gaia
prediction = flux suppression). Report per (prog,filt): coefficients, n,
clipped n, anchor RMS (mag).

## Estimators (frozen)
Per (prog,filt,det) cell and pooled per (prog,filt) (pooled fit includes a
per-detector intercept; slope/curvature common):
- Quadratic OLS: r = alpha + beta*(mag_pred-20) + q*(mag_pred-20)^2.
  q is the headline curvature (mag per mag^2). q > 0 with r rising toward
  bright magnitudes (mag_pred << 20) = bright-end flux suppression.
- Binned medians of r in mag_pred bins [17,18),[18,19),[19,20),[20,21),
  [21,22) (median, MAD-based SE, n per bin).
- Amplitude A = median r[17,19) - median r[20,21] where both bins exist
  (A > 0 = brighter stars suppressed relative to faint anchor).
Measurable cell (frozen): n_star_cells >= 100 AND >= 3 pred-mag bins with
n >= 10 AND (p90-p10 of mag_pred) >= 1.5 mag. Below: listed as
insufficient, no q claim.

## Detection rule (frozen; per (prog,filt,det) cell, observable q)
A cell shows a nonlinearity CURVE signal iff ALL hold:
- |q| > 3 * (C1 scramble SD) and |q| > 99th percentile of |q_scramble|
  (200 permutations of r within the cell, seeds 5000..5199);
- C2 star split-half (source_id parity): q has the same sign in both halves;
- C3 cubic-colour refit (add (bp_rp)^3 term to the anchor calibration):
  q same sign and within a factor 0.5-2.0 of the primary q.
Pooled (prog,filt) results reported beside cells with the same controls
(scramble within (det) strata for pooled). If no cell passes, the entry
reports q/A per cell as a limits measurement with scramble sensitivities.
No per-star or per-source claims; no new sources claimed.

## Controls (frozen, all reported beside real)
- C1 Scramble: permute r within cell (pooled: within det), 200 realisations,
  q distribution per cell/group. Binding null.
- C2 Split-half stars by source parity: q per half.
- C3 Colour robustness: (a) cubic-colour anchor refit, q recomputed;
  (b) q per bp_rp colour tercile (pooled per prog,filt, det intercepts).
- C4 Anchor sensitivity: anchor [19.5,21.5] refit; q and A recomputed.
- C5 Separation hygiene (A2-style): primary sep<=0.10; sensitivity
  sep<=0.05; loose sample sep in (0.10,0.50] (contamination-prone) q
  reported — a signal present only in the loose sample is a mismatch
  artefact, not a curve. Median sep by mag_pred bin also reported
  (centroid-shift diagnostic: bright-end sep inflation).
- C6 Isolation sensitivity: drop the 2.5-arcsec Gaia isolation requirement;
  q recomputed.
- C7 Planted: add Delta r = +0.08*((20-mag_pred)/3)^2 for mag_pred<20
  (0 otherwise) to every star-cell r in the primary sample; rerun pooled
  and per-cell q. q_plant_fit = q fitted to Delta alone on the same
  mag_pred distribution. Pass iff |(q_planted-q_real) - q_plant_fit| <=
  0.25*|q_plant_fit| for the pooled (prog,filt) groups. Also planted
  null check: q fit inside the anchor range [20.0,21.5] only (C8 self-null,
  expected ~0 by construction of the anchor fit; reported).
- C9 Exposure-time sanity (descriptive): per (prog,filt) exptime from
  data/index/exposures_*.csv (unique value per group if constant) listed
  beside q; no pooling across exptimes is claimed.

## Deliverables (measurement entry, no candidate claims)
- work/muse_nonlindeep/: audit.txt, star_cells.parquet (primary sample),
  calibration.csv, curvature_per_cell.csv, curvature_pooled.csv,
  binned_medians.csv, controls.csv (C1-C8 numerical results),
  planted.csv, summary_numbers.txt, figures (<=150 KB each), HANDOFF.md.
- Skydex draft in skydex/muse_nonlindeep/<id>/ (id:
  roman-deep-fields-detector-nonlinearity-curve-measurement), claim_type
  measurement, viewer figure, images.figure set, reproduce.files naming
  EVERY staged file, batch_count = number of measurable (prog,filt,det)
  cells (>=2), short_description <=120 chars. House credit EXACTLY:
  discoverer "@pmcao";
  found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
  measured_by "@pmcao, with the analysis carried out
  by Muse Ember 1.1 (AI agent) on the public products".
  Staging script enforces <=95 files, <4 MB total, <=500 KB/file, <=150 KB/
  image, with the if-form leftover-path grep proven by a planted bad file
  in a scratch dry run; offline validator exit 0. No git/PR.

## Limits / not checked (stated in entry)
Slim window mag 17.0-21.5 truncates both ends (no claim brighter than 17 or
fainter than 21.5); saturated regime out of scope by construction
(brightflux entries cover it); Gaia DR4 single-epoch mean fluxes (star
variability between Gaia epoch and Roman epoch is scatter, not curvature,
unless variability correlates with brightness — C3 terciles guard colour,
not variability); bp_rp polynomial is an empirical SED proxy (residual
colour structure at the anchor is the calibration RMS, reported);
catalogue psf_flux is the L4 pipeline product (pipeline flux estimator
bias vs brightness would be indistinguishable from detector gain here —
stated plainly); no latent-image test (no source claimed); no external
queries made; per-cell claims only where the frozen rule passes.

## Amendments
### Amendment A1 — 2026-12-14 (after first full run; first-run q values DISCARDED, stated plainly)
What was seen: first-run pooled q values (e.g. +0.42 to +0.70 for 1049 F158
and most 1062/1084 redder filters, near-zero for both F062 groups) with
anchor RMS 0.18-0.29 mag and fitted b_G = -0.21..-0.29 (vs -0.39..-0.41 in
the full-range muse_gaiadr4brightflux calibration). Diagnosis (from the
calibration table and G/mag_obs ranges, no new fitting): defining the
anchor by mag_obs in [20.0,21.5] truncates the DEPENDENT variable; with
0.2-mag-class scatter and a G range of only ~19-21.2 in the anchor, the
OLS slope in G is attenuated, predicted magnitudes are compressed, and
the resulting "curvature" is an artefact of the anchor definition. The
F062 groups (smaller scatter, b_G=-0.39) were unaffected.
Fix (intent unchanged — fit the calibration only at the faint/low-flux
end, never at the bright end): anchor defined on the REGRESSOR side,
G >= 19.5 (and the frozen bp_rp window), i.e. anchor star-cells are those
with G in [19.5, ~21.5] regardless of mag_obs. Selection on G does not
attenuate the G slope. C4 sensitivity anchor becomes G >= 19.0. C8
self-null becomes the q fit on the G-anchor cells themselves.
Second fix, same amendment: star split-half parity uses bit 7 of
source_id ((source_id>>7)&1), not source_id%2: Gaia source_ids in these
boxes are all even (first run: half1 empty, half0 = full sample — seen in
curvature_per_cell.csv q_half1=NaN). All other frozen definitions,
thresholds (scramble rule, measurability, planted band) unchanged.
First-run outputs are retained as summary_v1_discarded.txt and are NOT
used in the entry.

### Amendment A2 — 2026-12-14 (after A1 rerun; binned medians seen, q-fit domain restricted)
What was seen: with the A1 G-anchor, pooled q = -0.06..-0.15 for the
redder filters (49/97 measurable cells passing the frozen rule) — but the
binned medians show the parabola is driven by the FAINT end: bin
mp[21,22) median r = -0.13..-0.56 mag with n=8..74, while bright bins are
small (mp[18,19): -0.02..-0.06; mp[17,18): -0.09..-0.17 where present;
both F062 groups flat ~0.00). Mechanism: the slim sample truncates
mag_obs <= 21.5, so cells with mag_pred > 21 can only enter the sample
with r << 0 (truncation selection), which a quadratic fit reads as
downward curvature. A1-run q values are therefore also discarded as
headlines (retained in summary_v1_discarded.txt together with A1 outputs
before this amendment; rerun logs kept).
Fix: all q/beta fits (real, scramble, planted, controls) are restricted
to star-cells with 17.0 <= mag_pred < 21.0, where the mag_obs<=21.5
truncation is at most ~1.6 sigma of the anchor scatter at the domain
edge and the mag_obs>=17 truncation affects only mp<17.5. Binned medians
(all bins incl. [21,22), flagged as truncation-affected) and the
amplitude A are unchanged. No threshold (scramble rule, measurability,
planted band) changes.

### Amendment A3 — 2026-12-14 (diagnostic added after A2 run; frozen estimators unchanged and reported as-is)
What was seen in the A2 run: pooled q = +0.002/+0.009 (not significant)
for 1049/1062 F062, but q = -0.04..-0.09 for every redder filter, with
26/97 measurable cells passing the frozen curve rule; amplitudes A
negative (-0.03..-0.12 mag, i.e. bright cells BRIGHTER than the faint
anchor prediction, opposite to flux-suppression sign). Three frozen
controls say this q is NOT a detector-counts effect: (i) C8 anchor-only
q (G>=19.5 cells, low counts where detector nonlinearity must vanish) is
the same size as the primary q; (ii) C3 colour terciles: the reddest
tercile q is near zero or positive while blue/mid terciles carry the
negative q (SED-relation systematics, not gain); (iii) C9 exposure
times: A for F158 is -0.112 (1049, 60 s), -0.080 (1062, 307 s), -0.120
(1084, 294/601 s) — a counts-driven nonlinearity would scale strongly
with exposure time; it does not. The frozen-rule flags are therefore
reported in the entry as residual-relation curvature flags, explicitly
NOT as detector-nonlinearity detections, with (i)-(iii) as the stated
reason.
Diagnostic added (labelled diagnostic, no new detection claim): per
(prog,filt), fit the quadratic r(mag_pred) on FAINT cells only
(19<=mp<21, det intercepts), extrapolate to mp[17,18) and [18,19), and
report the median bright-end excess (observed r minus faint-quadratic
prediction) with a 200-resample star-cell bootstrap SE; plus the C1
scramble SD of the frozen amplitude A per group. This measures any
bright-end deviation BEYOND the smooth faint-end relation curvature —
the quantity a counts-nonlinearity would actually produce.

### Amendment A4 — 2026-12-14 (diagnostic estimator replaced after seeing A3-diagnostic output)
What was seen: the A3 quadratic extrapolation gives +0.56 mag excess at
mp[17,18) for 1049 F158 (and SEs that omit faint-fit uncertainty) —
extrapolation leverage over a 2-mag baseline, not a measurement. The
diagnostic is replaced by a LINEAR faint-end extrapolation: linear
r(mag_pred) fit (det intercepts) on mp[19,21) cells, excess = median
observed-minus-predicted r in mp[17,18) and [18,19), SE from 200
bootstrap resamples that refit the faint line and resample the bright
cells. Frozen estimators (q, A, controls) unchanged; both diagnostic
versions' outputs retained (bright_excess_diag.csv = A4 version;
A3 version quoted here for 1049 F158).
