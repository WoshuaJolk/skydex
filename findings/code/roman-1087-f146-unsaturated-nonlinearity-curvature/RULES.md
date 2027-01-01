# muse_kepnonlin RULES — frozen 2026-12-14T10:25Z, BEFORE any flux-ratio residual is computed

Task: Unsaturated nonlinearity measurement in the Kepler tile (program 1087,
F146 only): flux-dependent residual curvature of Roman catalogue fluxes
relative to a Gaia DR4 prediction, per detector (18 WFI detectors). The
Gaia-predicted F146 flux comes from a colour transform fitted ONLY on faint
stars (Roman mag 19.0–20.0, where peak-pixel nonlinearity is negligible by
construction of the faint cut). The headline is the per-detector, per-flux-bin
median log10(F_Roman / F_Gaia-pred), differential to each detector's own faint
bin, plus a per-detector flux-slope coefficient. This is a measurement entry,
not a candidate search: no new celestial object is claimed.

Machine/folders (task brief): ONLY code/muse_kepnonlin/,
work/muse_kepnonlin/, skydex/muse_kepnonlin/ in the shared project tree,
accessed via ssh to the shared machine. Max 1 computing worker; start a
worker only while 1-min load < 40, NEVER at >= 48 (rechecked before every
launch); nice -n 19 ionice -c3; OMP/OPENBLAS/MKL/NUMEXPR threads = 1 set in
os.environ BEFORE numpy import in every script and in the shell;
<= ~20 GB/process. No git/PRs/submissions. Read-only reuse of other agents'
caches and code (copied, never edited). Offline validator and staging are
short single steps (gate-exempt per AGENTS_COMMON).

## Dedup vs siblings (checked 2026-12-14 before this freeze)
- Wave-32 sibling nonlindeep: deep fields (1049/1062/1084), its own folders;
  disjoint footprint/filter/exposure times from program 1087 F146 here.
  Wave-32 sibling bulgenonlin: bulge program 1054. Neither covers 1087.
- muse_kepbrightflux (published measurement): SATURATED-core flux recovery
  for bright Gaia G<13 stars vs Gaia prediction at L2 pixel level (median
  logR −0.72 dex, saturated/NaN cores). This task is disjoint: UNSATURATED
  catalogue-level residual curvature below saturation, per detector, faint-
  anchored. No saturated star is in the headline sample (rule below).
- muse_kepcosmic / kephotpix / keppersistence / kepskyflat / kepreadnoise /
  kepcrosstalk: detector censuses of other quantities in 1087; none measures
  flux-ratio curvature vs a Gaia prediction.
- Skydex program-1087 entries (index checked 2026-12-14): no unsaturated
  nonlinearity / flux-curvature entry. Verdict: PASSED (not a duplicate).
  If it had failed: stop with HANDOFF, no counts.

## Inputs (read-only reuse, inventoried in 00_inventory.py BEFORE this freeze
## was applied to residuals; counts/columns/magnitude ranges only)
- Roman per-exposure L4 catalogues: the pm Kepler-tile cache, 988 F146 files
  (work/pm/kepler1087/roman/*_f146.parquet), columns incl. ra_psf, dec_psf,
  x_psf, y_psf, psf_flux, psf_flux_err, aper08_flux, sharpness, image_flags,
  psf_flags, det. Exposure MJD from work/pm/kepler1087/footprint_det.csv.
- Roman consolidated sample: work/muse_kepgaia4new/sample_1087.parquet
  (30,750 sources; per-detection mag <= 20, S/N >= 10, sharpness 0.3–1.3,
  not extended upstream; clustered within 1 arcsec; median mag_f146,
  best detection, nn_arcsec). POSITION list only for this task.
- Gaia match: work/muse_kepgaia4new/match_1087.parquet (same 30,750 rids;
  dr4_id, dr4_gmag, dr4_bp_rp, dr4_d_prop = separation to the DR4 position
  propagated to the Roman epoch, dr4_matched1). Reused read-only; the
  propagated-separation cut below is this task's own.
- L2 pixel subset: public bucket range reads via a copied reader (provenance
  in the copy), data+dq only, nothing retained.

## Frozen sample (this task's own cuts, applied in 01_build.py)
Join sample+match on rid. Eligible source (ALL):
- dr4_matched1 true AND dr4_d_prop <= 1.0 arcsec AND finite dr4_gmag, dr4_bp_rp.
- nn_arcsec >= 3.0 (nearest other Roman sample source; isolation).
- sample mag_f146 in [15.0, 20.0] (the cache range; bright end is further
  gated by the saturation rule below).
Counts at every cut are reported (cut-flow table) BEFORE any residual.

## Per-detector units (frozen; built in 02_scan.py, BEFORE transform fit)
For every eligible source, scan all 988 per-exposure catalogues; a detection
belongs to the source iff its (ra_psf, dec_psf) is within 1.0 arcsec of the
sample position (local tangent scaling). Unit = (source, detector):
- n_det_unit >= 2 detections on that detector (Amendment A4 below).
- mag_unit = median over the unit's detections of 31.4 − 2.5*log10(psf_flux)
  (finite psf_flux > 0 only).
- Also recorded per unit: n_dates (distinct floor(mjd)), median sharpness,
  sat_frac = fraction of detections with (image_flags & 2) != 0
  (SATURATED pixel bit, roman_datamodels pixel DQ enum),
  nonlin_frac = fraction with (image_flags & 65536) != 0 (NONLINEAR bit),
  aper_ratio = median(aper08_flux / psf_flux) over finite detections,
  epoch medians mag_oct (mjd < 61340) and mag_nov (mjd >= 61340) when the
  unit has >= 2 detections in that epoch, best (highest S/N) exposure/detector
  position (x_psf, y_psf, exp) for the pixel subset.
UNSATURED headline rule: a unit is headline-eligible iff sat_frac == 0.
Units failing it are counted per flux bin and excluded from headline
medians (they are the saturated tier, reported separately, never modelled
as nonlinearity). nonlin_frac is recorded and a sensitivity tier
(nonlin_frac == 0) is reported alongside, not substituted post hoc.

## Colour transform (frozen form; fitted in 03_fit.py on FAINT units only)
Calibration units: headline-eligible units with mag_unit in [19.0, 20.0]
AND >= 2 detections (Amendment A4 below; frozen text said >= 5). Fit (least squares, then 2 iterations of 3-sigma
clipping with sigma = 1.4826*MAD of residuals):
  magF146_pred = a + b*(G − 17) + c*(bp_rp − 1) + d*(bp_rp − 1)^2
using dr4_gmag (G) and dr4_bp_rp. Record a,b,c,d, n, clipped n, residual
MAD (mag), and colour range = [1st, 99th] percentile of bp_rp in clipped
inliers. F_pred[nJy] = 10^((31.4 − magF146_pred)/2.5).
Measurement units: headline-eligible units with bp_rp inside the calibration
colour range (units outside are counted and excluded from headline).
logR = log10(F_Roman_unit / F_pred), F_Roman_unit from mag_unit.

## Headline statistics (frozen; computed in 04_analyze.py)
Flux bins by PREDICTED mag magF146_pred (1-mag bins, frozen edges;
Amendment A1, 2026-12-14T10:28Z, before any residual: binning by the
measured mag would let the nonlinearity itself move stars between bins):
[15,16), [16,17), [17,18), [18,19), [19,20) — the last is the calibration bin.
Calibration selection above stays by measured mag_unit [19,20) (faint,
linear regime). The differential reference bin [19,20) is by predicted mag
for both pooled and per-detector medians.
Per detector (1..18) and bin: n, median logR, MAD-based sigma_median =
1.4826*MAD/sqrt(n).
DIFFERENTIAL headline: dlogR(det,bin) = median_logR(det,bin) −
median_logR(det,[19,20)). Pooled (all detectors) bin medians likewise
differential to the pooled [19,20) median.
Flux-slope coefficient: x = F_pred / F_ref with F_ref = predicted flux at
magF146_pred = 19.5 (per star). Model logR = alpha_det − k_det * x, fitted
per detector by least squares on star-level (x, logR) over headline units
with magF146_pred in [15,20); k_det is the per-detector curvature coefficient
(dex per unit x; x = 32.4 at mag 15.75… evaluated per star from its own
F_pred). Errors: analytic OLS standard error on k_det. Pooled k likewise
with alpha pooled. ALSO reported, model-free: the bin-median table above is
the primary result; k_det is a summary, not a replacement.
Interpretation guard (pre-stated): a nonzero k_det is DETECTOR nonlinearity
only if it survives controls C1–C5 below; otherwise it is reported as a
flux-dependent catalogue-vs-Gaia residual of unattributed origin.

## Controls (frozen; all computed, real vs control stated at each)
- C1 faint detector offsets: per-detector median logR in [19,20) with
  sigma_median; scatter of the 18 offsets vs their errors (chi2). This is
  the null floor for dlogR.
- C2 scramble: shuffle F_pred (hence x and logR) among headline units within
  (detector × bp_rp tertile) strata, seeded rng(20261214), 200 reps; pooled
  and max-|k_det| distributions vs real. Real k must exceed the 99th
  percentile of |scramble k| to be called detector curvature.
- C3 colour split: k_pooled and bin medians separately for bp_rp below/above
  the calibration median; a transform-error origin predicts different
  curvature by colour, nonlinearity predicts the same k(x) shape.
- C4 epoch split: recompute unit mags from epoch medians (Oct vs Nov) for
  units with both; pooled bin medians per epoch and their difference.
- C5 planted validation (05_planted.py): take headline units, ADD a known
  curvature logR_add = −k_inj * x with k_inj = 0.005 (dex at x=1, i.e.
  −0.16 dex at x=32) and a null k_inj = 0; run the identical slope fit;
  PASS iff recovered k_inj within 30% (injected) and |k_null| < 3 sigma
  (null). Reported before the real k_det is interpreted.
- C6 aperture diagnostic: aper_ratio (median aper08/psf) binned by mag_unit
  pooled and per detector — reported as a diagnostic, not a gate.

## Pixel-level second way (frozen; 06_pixels.py)
Seeded (rng 20261214) subset: up to 2 units per detector from the brightest
headline bin present per detector (mag_unit < 17.5 preferred), never units
with sat_frac > 0. For each: L2 _cal range-read (data+dq) of its best
exposure/detector; centre = round(x_psf), round(y_psf); peak = max in 5x5
of (data − sky128) * njy_per_pix (sky128 = median of the 129x129 box edge
or full-frame every-4th-pixel median, recorded); sat_dq_5x5 = any pixel in
5x5 with dq & 2; nonlin_dq_5x5 = any with dq & 65536; aperture flux in
R=8 pix (sky-subtracted, finite pixels) vs catalogue psf_flux of that
detection (ratio recorded). PASS-pixel iff finite peak, no saturated DQ in
5x5, and 0.7 <= aper8/psf <= 1.4. The saturated-DQ and peak values vs
mag_unit document where the unsaturated headline actually ends.

## Figures (frozen list; 07_figs.py)
F1 pooled bin medians dlogR vs bin centre with errors (calibration bin at 0).
F2 per-detector dlogR heatmap/table-figure (detectors x bins, n annotated).
F3 k_det per detector with errors, scramble band marked.
F4 calibration transform fit + residuals vs colour and vs mag.
F5 epoch-split pooled bin medians (Oct vs Nov) and colour-split slopes.
F6 pixel-subset peak vs mag_unit coloured by sat/nonlin DQ (second way).

## Limits pre-stated
- Single program (1087), single filter (F146), single exposure time
  (28.46 s); no extrapolation to other filters/programs (deep-field sibling
  is separate). Catalogue psf_flux is pipeline linearity-corrected already;
  this measures RESIDUAL curvature after that correction.
- Gaia mean magnitudes average over variability and the Gaia epoch differs
  from Roman 2026; variable stars scatter logR but do not create a common
  flux trend unless variability correlates with brightness (C2/C3 guard).
- Faint anchor [19,20) assumed linear; if nonlinearity is already present
  there, all dlogR are differential lower bounds on curvature vs true zero.
- Sample mag floor 15.0 is the cache limit (per-detection mag <= 20 cut
  upstream, median >= 15.37 observed); brighter saturated stars are the
  kepbrightflux tier, excluded here by sat_frac and by the mag floor.
- Latent/persistence test: not applicable as a detection claim (no source
  claimed; per-detector census units with >= 2 detections). Stated in entry.

Amendment A2 (2026-12-14T10:30Z, before any fit): C5 PASS is judged on the
RECOVERED INCREMENT k(with injection) − k(without injection) using the
identical fit (injected 0.005; null increment must be < 3 sigma), because
the real units already carry whatever real curvature exists.

Amendment A5 (2026-12-14, before any valid residual is interpreted):
the frozen faint-only fit is INVALID by construction and withdrawn.
Fitting mag_unit on the slice mag_unit in [19,20] truncates the dependent
variable: the fit returned slope b=0.275 (MAD 0.246 mag), predicted-mag
bins below 18 were empty, and corr(G, mag_unit) inside the slice is only
0.25. The resulting logR/k numbers from that run are discarded, not
reported. Replacement (read-only reuse, provenance stated): the published
kepbrightflux transform for this same tile/sample/cache, fitted on
catalogue-unsaturated controls (G 14-19, Roman mag 16-20.5):
magF146_pred = a + b*(G-16) + c*(bp_rp-1) + d*(bp_rp-1)^2 with
a=15.939, b=0.994, c=-1.322, d=0.222 (n_inlier 11531 of 12421, residual
MAD 0.110 mag, calibration colour range 0.71-2.59). My own wide-selection
diagnostic fit (G 14-19, mag 16-20, per-detector units) gives b=0.963,
MAD 0.144 and is recorded in the tables as a cross-check only. Headline
per-detector differential binning (reference = predicted-mag [19,20) bin
per detector) is unchanged, so per-detector faint zeropoints absorb any
small transform offset. The withdrawn run is kept in the log; no bin/k
value from it enters the entry.

Amendment A7 (2026-12-14, AFTER the first valid run; control-design fix
with reason, thresholds unchanged): control C2 as frozen (shuffle F_pred
within strata) is mechanically invalid — shuffling the predicted flux
creates a built-in anticorrelation between scrambled logR and scrambled x
(scramble pooled k median +0.118 vs real +0.0064, SD 0.001: the control
cannot null by construction). C2 is replaced for interpretation by C2b:
permute logR itself within the same (detector x colour-tertile) strata,
x fixed, same seed/reps. The invalid C2 numbers are kept in the tables,
labelled invalid, and never quoted as evidence. Also recorded from that
first valid run (no threshold changed): predicted-mag bin [15,16) has
zero headline units (100% of measured-mag 15-bin units carry a saturated
flag), so the brightest populated headline bin is [16,17); epoch control
C4 has 0 units with >=2 detections in both epochs (units have only 2
detections total) and is reported as not measurable, not as agreement.

Amendment A6 (2026-12-14, before any valid residual): the star-level slope
fits (pooled, per-detector, colour-split, scramble, planted) use iterative
3-sigma-clipped OLS (clip on MAD sigma, 3 iterations, same style as the
transform fit) instead of plain OLS. Star-level logR contains mismatch/
blend outliers with high flux leverage; bin medians remain the primary
result and the clipped slope is the summary. No threshold on the slope
value itself is changed.

Amendment A4 (2026-12-14, before any residual; prompted by the A3 rerun):
the completed scan (93,523 matched detections) shows tile coverage is
~2 exposures per point, so (source,detector) units have at most 2 detections
and the frozen >=3 (calibration >=5) rule yields ZERO units — a sample-size
fact from detection counts only, no flux ratio seen. Unit threshold becomes
>=2 detections (calibration >=2); 24,345 units qualify (brightest 1-mag bin
259 pooled). Single-detection units are counted in tables, not headlined.

Amendment A3 (2026-12-14, mechanics only, before any unit/residual exists):
02_scan aggregation crashed on a Series/scalar bug in the n_dates line
(no output written). Fixed to a direct nunique-of-floor-mjd computation;
no definition changed.

## Entry / staging (frozen)
Measurement entry, claim_type measurement, viewer data-plot with
images.figure points from F1 (pooled bin medians). claim: and reproduce:
(with files list naming every staged file) complete. House credit EXACTLY:
discoverer "@pmcao"; found_by "@pmcao, with Muse Ember 1.1 (AI agent)"; measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent)
on the public products". Staging limits: <= 95 files, < 4 MB total,
<= 500 KB/file, <= 150 KB/image; stage script enforces them and its
leftover-path test (if-grep-then-exit form) is proven with a planted bad
file in a scratch dry run. Offline validator must exit 0. Figures viewed
by the agent before finalising; coordinator views independently.
Unknown/secondary tiers are tabled, never silently dropped. Null/k~0
with stated sensitivity is a valid headline.
