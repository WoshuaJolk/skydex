# RULES — muse_eclipticbrightflux: saturated-flux recovery for bright Gaia stars in Roman ecliptic fields 1020/1083
Frozen 2026-12-13 BEFORE any bright-star flux, wing-fit, catalogue-ratio or
control statistic for this task was computed. Seen before freezing:
AGENTS_COMMON.md, progress.md, README.md (this host); the launch brief
(own folders code|work|skydex/muse_eclipticbrightflux/, no git/PRs, gates
wait load>=40 never>=48, 1 worker, ecliptic 1020/1083 only, house credit
with Muse Ember 1.1). progress-muse.md and PLAN_BACKGROUND.md do NOT exist
on this host (glob checked 2026-12-13; other muse_* agents on this host
record the same). Bookkeeping seen before freezing (counts/filters/dates
only, no fluxes): visit index
work/transients/followup/CT1_third_roman_visits.csv rows for prog 1020
(280 exposures, 7 filters, 2026-09-15..2026-11-29) and prog 1083 (86
exposures, 5 filters, 2026-09-30..2026-10-08); other brightflux agents on
this host are muse_1007brightflux (program 1007) and muse_1026brightflux
(program 1026) — different programs, no overlap with 1020/1083; published
irvar Orion saturation note (SATURATED bit near H~16.5 at 294 s, catalogue
fluxes agreeing with ground-based to 0.03-0.08 mag to H~11.5-12.5) and
code/muse_1026brightflux/calcut.py (read-only remote-cal-cutout helper,
copied-adapted into this folder as calcut.py). Any later change = dated
amendment stating what had been seen. No thresholds change after
unblinding.

## Dedup
- Scope is programs 1020 and 1083 ONLY (the brief's ecliptic fields).
  Other brightflux agents own 1007 and 1026; their pixels/samples are not
  touched. Skydex index checked 2026-12-13 (work/skydex_index/findings.csv
  + roman_programs.csv): no bright/saturated-flux-recovery measurement
  entry for any program; 1020/1083 entries are movers, lenses, transients
  and trapezium work — different observables. Re-checked in step 00_audit
  and recorded in audit.json.

## Resource / load gate (brief, binding; overrides AGENTS_COMMON caps)
Cap 1 computing worker. Wait while 1-min load >= 40; never start at >= 48.
gated_run.py re-checks before EVERY step (no launch loop without the test).
nice -n 19 (ionice -c3 used in scripts on Linux; on this macOS host ionice
is absent and the launcher degrades to nice only — recorded here, not a
silent change of intent). OMP/OPENBLAS/MKL/NUMEXPR threads=1 in os.environ
before numpy/scipy/pyarrow and in shell. Own folders only. No git, no PRs,
no publishing, no submissions. Generic User-Agent on public queries;
read-only public bucket + Gaia TAP only. This host is macOS (not kurn);
paths in staged files must contain no home/account strings.

## Question
For stars bright enough to saturate Roman WFI cores (Gaia G<13), does the
L4 catalogue psf_flux still recover the total flux, and can the flux be
recovered independently from the unsaturated PSF wings in L2 cal pixels?
Deliverable is a MEASUREMENT per subfield/filter plus unsaturated
controls; no new-source claim. Headline per cell: median
log10(wing_flux / catalogue_flux), MAD scatter, n, fraction of Gaia-bright
stars with no catalogue row, fraction with saturated core pixels.

## Sample (frozen)
- Programs/exposures: every row of the visit index with prog in
  {1020,1083} (366 exposures). No exposure dropped after seeing fluxes;
  unreadable files logged with reason.
- Subfield: pointing cluster. Distinct (ra_ref,dec_ref) first-exposure
  values per program clustered within 0.05 deg (repeat visits of one
  pointing agree to ~1e-6 deg; mosaic steps are ~0.4 deg). Subfield id =
  cluster index by sorted (ra,dec). Headline cells = (prog, subfield,
  filt); pooled cells = (prog, filt) and (prog).
- Bright stars: Gaia TAP gaiadr4.gaia_source (control query first; if the
  DR4 main table is unavailable the dated fallback is gaiadr3.gaia_source,
  recorded BEFORE any flux statistic), phot_g_mean_mag < 13.0, cone radius
  0.50 deg about each subfield centre. Columns: source_id, ra, dec,
  ref_epoch (if present else 2016.0), pmra, pmdec, parallax, bp_rp,
  phot_g_mean_mag. Positions propagated linearly in (ra*cosdec, dec) by
  proper motion to each exposure epoch (parallax term omitted:
  <=~0.1 arcsec for these, below the 1.5 arcsec match radius; stated as a
  limit). TAP query log (exact queries, dates, row counts) saved.
- Catalogue match: L4 _cat.parquet per (exp,det), remote column reads
  only. Columns requested (schema audited in 00; missing optional columns
  logged, not silently dropped from the log): ra_psf, dec_psf, x_psf,
  y_psf, psf_flux, psf_flux_err, sharpness, image_flags, psf_flags,
  is_extended (if present). Match = nearest catalogue row within
  1.5 arcsec of the propagated Gaia position, same detector catalogue.
  No flag vetoes (AGENTS_COMMON lesson): flag fractions reported, rows
  kept. nn_distance_arcsec computed per catalogue from all rows of that
  (exp,det) (nearest other row; brute force on cosdec-scaled coords).
- Bright measurement row (wing fit attempted) iff ALL: G<13; matched
  catalogue row with 25<=x_psf,y_psf<=4063; nn_distance > 3.0 arcsec;
  psf_flux>0. Rows failing isolation/edge are counted and listed in the
  work table (reason column), never refit post hoc.
- Saturated label (pixel, frozen): any pixel with DQ&2 (SATURATED) within
  r<=3 px of the catalogue centre in the L2 cal cutout. Also reported:
  n_saturated_pixels within r<=10 px, saturated if >0 there (secondary).

## Wing-flux estimator (frozen; radial-profile, per exp/det)
Cutouts: L2 cal, half=20 px (41x41) via HTTP range requests (adapted
calcut.py); data in DN/s; njy_per_dn from the file header conversion.
Per (exp,det,filt) with >=1 bright row:
- Controls (unsaturated, frozen selection): catalogue rows with
  AB=31.4-2.5log10(psf_flux) in [16.5,19.0], psf_flux/psf_flux_err>50,
  nn_distance>3.0 arcsec, 25<=x,y<=4063. Deterministic pick: sort by
  psf_flux descending, take up to 6 evenly spaced ranks (indices
  round(linspace(0,n-1,min(6,n)))). A control is USED for the profile only
  if its cutout centre 3x3 has zero DQ&2 pixels (checked after fetch;
  failures logged, replacement = next even-rank candidates, at most 12
  fetches per cell — count reported).
- Radial profile: for each used control, per-pixel value
  v=(data-bg)/ (psf_flux_njy/njy_per_dn), bg = median of pixels with
  15<=r<=20 from the fractional catalogue centre; annuli = 1-px bins
  r in [0,1),[1,2),...,[19,20) about the fractional centre, median over
  pixels per annulus (pixels with DQ&1 or DQ&2 excluded). Profile P(r) =
  median over controls of the per-annulus medians, renormalised so
  sum over annuli of P(r)*npix(r) = 1 exactly (npix = geometric pixel
  count per annulus about a generic centre: use the control-averaged
  counts). If <3 usable controls in a cell, the cell is NOT_MEASURED
  (logged; no template borrowed across exp/det in the primary path).
- Wing fit for a target (bright star or control): annulus median surface
  brightness about its fractional centre (bright: catalogue x_psf/y_psf;
  pixels DQ&1|DQ&2 excluded; pixels within 3 px of any OTHER catalogue
  source centre in the same cutout excluded). Annuli used: centres
  r=3..14 px (bins [3,4)...[14,15)), requiring >=50% of geometric pixels
  usable per annulus. Fit by least squares over annuli:
  obs_r = A * P(r) * (psf_flux_scale) ... concretely model per-pixel
  median = A * P(r) + B, where P is the unit-total profile (per-pixel),
  A in DN/s summed units, B a constant background (DN/s) refit per
  target (the profile was built background-subtracted, so B absorbs
  residual local sky). Two passes: pass1 OLS; reject annuli with
  |resid| > 4*1.4826*MAD(resid); pass2 OLS on survivors; require >=6
  surviving annuli else fit status FAIL (logged with reason).
  recovered_flux_njy = A * njy_per_dn. Formal error from OLS covariance
  scaled by pass-2 residual variance; if that is degenerate, NaN (logged).
- Controls go through the IDENTICAL wing fit (core annuli r<3 withheld
  from their own fit, exactly as for bright stars). Control ratio =
  wing_flux/catalogue psf_flux. Template controls exclude themselves?
  No: profile is a median over up to 6 controls; leaving one out changes
  little; stated as a limit. (Leave-one-out was considered and rejected
  before freezing to keep one frozen estimator.)

## Controls and planted test (frozen, all reported beside real)
C1 Unsaturated controls (above): per (prog,filt) and pooled: median
   log10(wing/cat), MAD, n. Expectation stated in advance: ~0 if the
   radial wings carry a stable fraction.
C2 Planted saturation: repeat the control wing fit with annuli r<6 px
   withheld AND all pixels within r<=6 masked (simulating a larger
   saturated core; annuli 6..14 used, >=5 required). Report median
   log10(planted/cat) per (prog,filt) and pooled, and the fraction of
   planted fits within 0.10 dex of catalogue. This goes through the whole
   cutout->profile->fit pipeline on real pixels.
C3 Scrambled centres: for each control, refit at a centre displaced by
   (+30,-30) px from a random other control in the same cutout-set?
   Simpler frozen version: displaced-centre fits at (x+25,y-25) clipped
   into the detector using the same profile/background machinery on the
   target's own fetched cutout re-centred there — implemented as a fresh
   cutout fetch at the displaced pixel in the same exp/det (max 1 extra
   fetch per control). Expectation: no consistent flux (median log ratio
   far below 0 / fit FAIL majority). Report counts.
C4 Split-half replication of bright ratios: bright stars measured in
   >=2 exposures: sign agreement of log10(wing/cat) deviation from the
   (prog,filt) median across halves (odd/even by exposure order).

## Outlier gate (frozen; table staged ONLY if >=1 row passes)
A bright row enters the outlier table only if ALL hold:
- wing fit status OK, >=6 annuli (C2-style >=5 does not apply here);
- |log10(wing/cat)| > 0.30 dex;
- deviation from its (prog,filt) cell median log10(wing/cat) exceeds
  5 * cell MAD-sigma (1.4826*MAD; cells with n<8 use the pooled-prog
  median/MAD, stated per row);
- the same Gaia source has another OK bright row (any filt/exp) whose
  log10(wing/cat) is within 0.15 dex of this row's value and on the same
  side of its cell median;
- its (prog,filt) control cell (C1) has >=5 controls and
  |median log10(control wing/cat)| <= 0.10 dex.
If zero rows pass, the entry states that and NO outlier table is staged
(the full bright table stays in work/ and is rebuilt by run_all.sh).

## Deliverables (measurement entry, no candidate claims)
- work/muse_eclipticbrightflux/: RULES.md, audit.json (+gaia_query_log.txt),
  exposures.csv, gaia_bright.csv, catalogue_matches.csv (per Gaia x exp:
  matched row fluxes or MISSING, nn, flags summary), bright_rows.csv
  (wing fits incl. FAIL reasons), control_rows.csv (C1), planted_rows.csv
  (C2), scramble_rows.csv (C3), cells.csv (per prog/subfield/filt headline
  + pooled), outliers.csv ONLY if the gate passes >=1 row (empty file with
  header + gate count in summary if none — work copy only, not staged),
  summary_numbers.txt, fig_wing_vs_cat.png + fig_cells.png (<=150 KB
  each, viewed), HANDOFF.md kept current, load_log.txt.
- Skydex draft skydex/muse_eclipticbrightflux/roman-ecliptic-bright-star-saturated-flux-recovery-measurement/
  claim_type measurement, viewer figure, images.figure set,
  reproduce.files naming EVERY staged file, batch_count = number of
  (prog,subfield,filt) cells with >=1 bright row (must be >=2 or omitted
  per validator), short_description <=120 chars. House credit EXACTLY:
  discoverer "@pmcao";
  found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
  measured_by "@pmcao, with the analysis carried out
  by Muse Ember 1.1 (AI agent) on the public products".
  Staging script enforces <=95 files, <4 MB total, <=500 KB/file,
  <=150 KB/image, if-form leftover-path grep proven by a planted bad file
  in a scratch dry run; offline validator exit 0. No git/PR/publishing.
- code/muse_eclipticbrightflux/run_all.sh lists every step in order (gated).

## Limits / not checked (stated in entry)
Radial (azimuthally averaged) profiles only — no 2-D PSF fit, no
ellipticity/spike modelling; template = per-exp/det median of <=6 bright
unsaturated controls (subpixel blur averaged in annuli, not modelled);
parallax term omitted in Gaia propagation; bright sample requires a
catalogue row (stars with no row are counted per cell but get no wing
fit in the primary path — a WCS-predicted-position extension is NOT
substituted post hoc); charge bleeding along columns beyond r=15 px is
outside the fit annuli (stated); no latent-image test (no source claimed;
the measurement is of known Gaia stars); Gaia variability not checked
per star (phot_variable_flag carried if returned); no external
photometric truth beyond the L4 catalogue itself — wing/cat agreement
tests catalogue consistency, and C1/C2 bound the wing method's bias.

## Amendments (dated, with what had been seen)

### Amendment A1b — 2026-12-13 (resume bugfix; no estimator/sample change)
The first 01_match run on the Mac host was SIGTERM-killed after program
1020 matching (4,659 catalogues read, 4,749 slim cells cached; rows were
memory-only and lost). No flux ratio had been computed. Fix: per-subfield
part files (skip-if-done) and slim-cache reuse in 01_match.py. Matching
definition, radius, columns and gates unchanged. Per coordinator order the
work was offloaded to kurn (the project root there) and resumed there via gated
ssh launches only (wait load>=40, never>=48, 1 worker).

### Amendment A3 — 2026-12-13 (additive clean-control diagnostic; bright table unchanged)
02b_control_clean.py recomputes fit-sample control medians from
fit-quality detections only (sep<=0.10, satbit clear, S/N>50, nn>3,
sharpness range, edge) and applies the identical resid gates. Reported
beside C1 in controls_clean.csv and in the entry. Bright categories,
fits and gates are not changed by A3. (Figure revisions in 05_figures.py
— onset y-range to +8 mag, cells figure pooled by prog/filter with
per-cell medians unlabelled — are presentation only, same data.)

### Amendment A2 — 2026-12-13 (calibration-sample hygiene; bright gates unchanged)
Seen after the first full run: fit-sample (G 16.5-19) star-filters with
median match separation 0.05-0.5 arcsec have resid>=0.20 mag in 58% of
cases vs 4% at sep<=0.05 arcsec (genuine unsaturated centroids: median
0.007 arcsec, p90 0.036 arcsec); the C1 false-loss rate was 6.9%.
Fix, fit sample ONLY (bright sample, gates, thresholds untouched):
fit detections additionally require sep_arcsec <= 0.10 and Gaia-neighbour
isolation (no other gaia_all source within 2.5 arcsec; none within
8 arcsec with G < G_target+3). Rationale and the pre-fix C1 rate are
stated in the entry; the post-fix C1 rate is reported as measured.
Figure fix (same amendment): onset figure uses binned medians for the
control panel (file-size limit), bright panel unchanged in data.

### Amendment A1 — 2026-12-13 (BEFORE any flux ratio; bookkeeping only seen)
Seen: 00_audit results — Gaia DR4 control OK; G<13 cones returned 4321
(prog,subfield,source) rows / 2182 unique sources (density ~200/deg2, i.e.
~3 bright stars per detector footprint and ~56 per exposure); 7 of 55 cones
failed with ESA HTTP 503 (1020 subfields 0,5,6,14; 1083 subfields 3,15,16).
No catalogue flux, wing flux or residual for this task has been computed.
Consequence: the original full-sample pixel wing fit (Deliverables above)
would need ~10^5 L2 cutout fetches and is not executable at 1 worker; it is
DEMOTED to a capped confirmatory pixel vet (below), exactly the scale used
by the sibling brightflux rules on this host (muse_1007brightflux frozen
2026-12-13, read-only). The primary measurement becomes the catalogue-level
Gaia-prediction recovery. Everything else in the frozen text (sample,
subfields, matching radius, no flag vetoes for the bright sample, credit,
gates discipline) stands unless superseded here. The original wing-fit
outlier gate is superseded by the gate below.

A1.1 Gaia pull v2 (00b_gaia_extra.py, before matching, still flux-blind):
pointing clusters = subfield centres chain-clustered within 0.8 deg
(1020/1083); one cone per cluster centred at the cluster mean with radius
= max centre-to-subfield distance + 0.55 deg, phot_g_mean_mag < 19.0
(bright G<13 subset included; the 7 failed G<13 cones are thereby retried
where covered — any subfield still uncovered is logged as a stated limit,
never silently dropped). MAXREC raised explicitly; failures retried
(3 tries) and logged. gaia_all.csv = unique sources over clusters.
Bright sample = G<13.0 from gaia_all (bp_rp finite required for prediction;
missing/out-of-range colour = COLOUR-EXTRAPOLATED label, measured mags
still tabled). Per-subfield lists derived by 0.50 deg cone about each
subfield centre (catalogue-epoch positions, before propagation).

A1.2 Catalogue matching (01_match.py rewritten): every exposure of both
programs, all 18 detectors, remote column reads; columns ra_psf, dec_psf,
x_psf, y_psf, psf_flux, psf_flux_err, aper02_flux, sharpness, image_flags,
psf_flags, nn_distance (column present per audit), is_extended where
present. Match = nearest row within 1.5 arcsec of PM-propagated Gaia
position (DR4 ref_epoch 2017.5). No flag vetoes on bright rows. Slim
extracts saved for cells with >=1 G<19 match (for controls/pixel vet).
Displaced control C5 simultaneous: bright positions shifted +60 arcsec in
Dec, matched identically, counts recorded (catalogue_matches_displaced.csv).
Failed fetches logged with key+reason; exposure/detector cells lost are
counted in cells.csv denominators where the subfield/filter has other dets.

A1.3 Prediction (02_predict.py; form copied from muse_1007brightflux,
adapted to multiple epochs): fit sample per filter over BOTH programs
pooled-detection level unique stars: Gaia G in [16.5,19.0], bp_rp in
[-0.5,3.5], matched with S/N>50, nn_distance>3 arcsec, 25px edge,
sharpness in [0.3,1.3] where present, image_flags SATURATED bit (value 2)
clear, is_extended false where present, >=2 detections in that filter.
Per star-filter measured mag = median AB over detections (psf_flux and,
secondarily, aper02_flux). Fit: (median AB - G) = a + b*c + c2*c^2,
c=bp_rp, equal weight per star, iterative 3.5-sigma clipping, 4 iterations.
sigma_filt = 1.4826*MAD of kept fit residuals. Validity gate per filter:
fit stars >=100 AND sigma_filt <= 0.06 mag, else NOT_CALIBRATED (no
outlier tabled from that filter, residuals still reported). Same fit on
aper02 (secondary). Residual per star-filter = median measured AB -
predicted AB (positive = flux missing). Per-detection residuals also kept
for cells/onset.

A1.4 Headline cells (per prog,subfield,filt): per-detection bright rows
(G<13, colour in fit range): n_det, n_sources, median resid (mag),
MAD sigma, frac image_flags SATURATED-bit, frac |resid|>0.20 mag,
n_missing_catalogue (Gaia x exposure pairs with no row, from matching).
Pooled (prog,filt) and (prog) likewise. batch_count = cells with >=1
bright detection with computable residual.

A1.5 Frozen outlier gate (per star x filter; supersedes wing gate):
eligible iff residual computable AND >=2 detections in that filter AND
(replication: same-sign median residual in >=2 subfields with >=1
detection each, OR >=3 detections in one subfield with same sign in both
odd/even detection halves). Categories:
- RECOVERED: |resid_psf| <= 0.10 mag.
- FLUX-LOSS-OUTLIER: resid_psf >= max(0.20, 5*sigma_filt) AND
  resid_aper02 >= 0.15 mag AND replication sign as above.
- FLUX-EXCESS-OUTLIER: mirror image (<= -max(0.20,5sigma), aper02 <= -0.15).
- INTERMEDIATE: computable, none of the above. SAT-FLAGGED label if
  saturated-bit fraction >=0.5. INSUFFICIENT/ COLOUR-EXTRAPOLATED listed.
Headline table = LOSS+EXCESS rows only, staged only if >=1 (else stated).

A1.6 Controls: C1 identical gate on (a) fit sample, (b) 13<=G<15 sample,
(c) 15<=G<16.5 sample (false-outlier rates). C2 onset curve: median resid
+ outlier fraction per filter in G bins [<13],[13,15),[15,16.5),[16.5,19]
(bright bin from bright sample; others from matched Gaia samples).
C3 bp_rp scramble: permute bp_rp among fit stars (seed 20261213), refit,
report sigma and fit-sample outlier rate. C4 split-half by subfield:
fit on even subfields, evaluate odd (and vice versa pooled): median/sigma/
outlier rate per filter. C5 displaced positions (A1.2).

A1.7 Planted test (catalogue level, through the gate function): add
delta in {0,0.15,0.30,0.60} mag to fit-sample star-filter median mags
(psf and aper02), recompute categories with real sigma_filt. Required:
delta>=0.30 recovered as FLUX-LOSS at >=90% else gate power reported as
lacking. Plus the staging planted-bad-file test (scratch dry run).

A1.8 Pixel vet (03_pixel.py; the frozen wing estimator, CAPPED): subjects
= (i) up to 6 FLUX-LOSS and up to 6 FLUX-EXCESS star-filters (resid desc,
tie G asc), one detection each (first by exp), and (ii) a deterministic
subsample of 24 RECOVERED/INTERMEDIATE bright star-filters (sorted by
source_id, every k-th, seed-free) as pixel controls. Estimator = frozen
radial-profile wing fit (annuli 3-15 px) with <=6 unsaturated controls per
(exp,det), planted-core C2 and displaced C3 computed within those cells
only, reported pooled. Pixel verdicts confirm/question; they never move
rows in/out of the outlier table. If a subject's cell has <3 usable
controls it is NOT_MEASURED (logged).
New deliverables from A1: gaia_all.csv, catalogue_matches_displaced.csv,
fit_results.csv (per filter a,b,c2,sigma,n), star_filter.csv (per
star-filter residuals+category), onset.csv, controls_summary.csv,
planted_gate.csv, cells.csv (residual form), outliers.csv (gate form),
pixel_rows.csv + pixel_controls pooled in summary; figures =
fig_resid_onset.png (resid vs G by filter) + fig_cells.png; the wing-vs-cat
figure becomes pixel-subsample only if >=10 pixel fits OK else omitted
(stated). 04_figures/05_entry rewritten accordingly.
