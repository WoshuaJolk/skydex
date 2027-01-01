# muse_lmcebsat frozen rules - frozen 2026-12-13 (kurn clock, before 01_measure.py)
# BEFORE any observed EB-matched magE1/magE2/D21 was computed or inspected.
# Step-zero (00_stepzero.py) saw only: match counts, saturation/n tier counts,
# catalogue P/depth/subtype distributions, OGLE-ephemeris PREDICTED phase terms
# under the frozen eclipse model below, 1018 exposure times, and FIELD-star
# (not EB-matched) D21 noise quantiles.

## Novelty / dedup (checked first, 2026-12-13)
- muse_cephvar18: known OGLE/VMC CEPHEID two-epoch Dmag vs OGLE sinusoid phase
  in program 1018 (2 unsaturated headline, 46 saturated diagnostic). Distinct
  population (Cepheids), distinct ephemeris (sinusoid/Tmax/A_I). This work is
  OGLE ECLIPSING BINARIES (ecl.dat) with an eclipse-model prediction - no overlap.
- lmcbrightvar (Wave 15 brief): Mira/SRV/LPV bright variables. Distinct
  population/model (long-period red variables); this work is eclipsing binaries
  only, saturated tier primary. No lmcbrightvar folders were on disk at freeze
  (checked code/, work/, skydex/ listings 2026-12-13); boundary is by brief.
- muse_lmceclipse: novelty/duplicate check only (STOP file on disk), no
  measurement. muse_lmcceph/lmcrrlyr/lmcmira found no EB two-epoch phase test.
- This task measures KNOWN OGLE EB catalogue stars only. NO new eclipsing-binary
  candidates are claimed, searched for, or listed as candidates. Outliers are
  tabled only under the frozen gate below and carry no new-EB claim.

## Step-zero aggregates seen before freezing (00_stepzero.py, rc=0)
- 1018: 865 F146 exposures listed. Epoch A 2026-11-17 (217 listed, median MJD
  61361.82019, span 0.294 d); epoch B 2026-11-29/30 (648, median MJD 61374.41738,
  span 0.884 d); median separation 12.597 d. (lmcmira valid counts 216/648;
  predictions use the full listed mjd_mid lists, as in cephvar18 - stated limit.)
- Epoch product: work/muse_lmcmira/epochs_all.parquet (1,861,129 date-B rows,
  positional join per detector, mutual NN <=0.5 arcsec, read-only);
  magE1/magE2 = per-epoch median PSF-flux mags, magE1ap/magE2ap = ap02 medians,
  sat1/sat2 = saturated-exposure fractions, n1/n2 = valid counts.
- OGLE EB catalogue on disk (work/lmcvar/ext/ogle4/, ecl_README, Glowacki et al.
  2024): ecl_ident.dat 63,252 rows (NC 54,955; ELL 6,080; C 2,215; CV 2);
  ecl_ecl.dat 55,008 parsed rows (NC 52,844; C 2,162; CV 2), columns ID, I_max,
  V_max, P (d), T0 primary-eclipse epoch (HJD, full JD ~2460000), depth1 primary
  (mag), depth2 secondary (mag). NO period error column exists in ecl.dat.
  ecl_ell.dat (5,985 parsed) is EXCLUDED: ellipsoidal systems, not in ecl.dat;
  scope is eclipsing binaries in ecl.dat only.
- Matching (1 arcsec, offset-corrected; offset from raw matches with
  mean1018<19): ECL_all raw 1042 / corrected 1042, offset (-0.074,+0.031) arcsec,
  median sep 0.066 arcsec, max 0.967. Among matched: common-valid 492
  (UNSAT control 436, SATURATED 56), PARTIAL 550. Subtypes common-valid:
  NC 488 (unsat 432, sat 56), C 4 (unsat 4, sat 0), CV 0 matched.
- Predicted terms (frozen eclipse model below, ALL matched ECL): |pred_exp|
  med ~0.000, q95 0.163, max 0.598 mag; |pred_med| med 0.003, q95 0.284,
  max 1.070 mag. The near-zero median reflects within-epoch smearing of the
  median-flux estimator (short-P / narrow eclipses) - a stated feature.
- Field-star both-unsat common-valid D21 noise (field stars only): epoch offset
  +0.014..+0.019 mag by mean1018 bin; MAD-sigma 0.0108 (18-20) to 0.0267 (22-24).

## Frozen eclipse prediction model (a priori; NOT tuned to any observed delta)
- Relative flux to maximum light: f(phi)=1-a1*G(dphi_1)-a2*G(dphi_2), clipped
  [0.01,1], where a_i=1-10^(-0.4*depth_i) is the central flux-drop fraction,
  dphi_1 = wrapped phase distance to 0 (primary eclipse at T0), dphi_2 = wrapped
  distance to 0.5 (secondary assumed at phase 0.5; eccentric systems violate
  this - stated limit), G(x)=exp(-0.5*(x/sigma)^2).
- sigma (phase) by OGLE subtype, frozen: C (contact) 0.10, NC (non-contact)
  0.025, CV 0.025, other 0.05. Rationale: contact systems vary continuously
  (broad minima, duty ~0.2-0.3 cycle); detached NC eclipses are narrow
  (FWHM 0.059 cycle at sigma=0.025). No duration column exists in ecl.dat;
  this parametric shape is the dominant stated systematic.
- Phase: phi=((JD(t)-T0)/P) mod 1, JD=MJD+2400000.5, T0 as in ecl.dat (HJD).
  Heliocentric-vs-observed offset (<=~8 min, <=0.0056 d; <=0.02 cycles at
  P=0.3 d) ignored - stated limit. No Perr in ecl.dat: period-drift phase
  error over the ~2000-2026 baseline cannot be quantified from disk - stated.
- PRIMARY pred_exp: per epoch, model flux at every listed exposure mjd_mid,
  take MEDIAN flux (matching the magE median-flux estimator), convert to mag
  m_med = I_max - 2.5log10(median f); pred_exp = mB_med - mA_med (I-band scale).
  This folds in within-epoch phase smearing (epoch spans 0.294/0.884 d vs P).
- SECONDARY pred_med: same model at epoch median MJDs only.
- SENSITIVITY pred_exp_x0.5 / x2: primary with sigma scaled 0.5x / 2x for every
  star (predeclared robustness check, never used to select the primary).

## Frozen measurement (01_measure.py; no cut changes after this freeze)
### Samples and tiers
- Match: 1 arcsec offset-corrected as step-zero, to epochs_all rows; duplicate
  matches to same row: keep nearest, count stated.
- SATURATED tier (BRIEF PRIMARY): common-valid (n1>=150, n2>=450), finite
  magE1/magE2, and sat1>0.2 or sat2>0.2 (fails both-unsat in >=1 epoch).
- UNSATURATED CONTROL tier: common-valid, finite mags, sat1<=0.2 AND sat2<=0.2.
- PARTIAL tier: matched but not common-valid: counts only, no statistics.
- Observed: D21=magE2-magE1 (PSF), D21ap (ap02 check). Offset correction:
  subtract FIELD both-unsat common-valid median D21 in the star mean1018 bin
  (edges [13,16,17,18,18.5,20,22,24]; <50-star bins fall back to global field
  median), field stars only. Corrected delta denoted dD21 (ap02 own offsets).
### Statistics (per tier; per subtype only if n>=10; n<3 listed star-by-star)
- Primary: slope k through origin dD21=k*pred_exp; Pearson r, Spearman rho;
  sign agreement |pred_exp|>0.10; RMS obs/resid/pred; bootstrap SE of k
  (2000 resamples, seed 12345) when n>=10; OLS intercept descriptive.
  Same for pred_med, pred_exp_x0.5, pred_exp_x2, and ap02 vs pred_exp.
- Binned: |pred_exp| bins [0,0.05,0.15,0.30,0.50,inf): n, med|dD21|, RMS dD21;
  period bins [<1,1-3,3-10,>=10 d): n, med|dD21|, med|pred_exp|, slope if n>=3.
- Colour (descriptive only): 1006-epoch colours if on disk in epochs_all
  (c106_158/c129_158 quantiles per tier); no A/B colour change exists - none claimed.
### Controls (frozen)
- C1 random-phase permutation: shuffle pred_exp among tier stars (1000 perms,
  seed 999); report perm k median/q05/q95, real k/r percentiles.
- C2 field-noise floor: per-mag-bin field MAD-sigma (field stars only) vs tier
  RMS obs/residual - the noise floor for every tier reading.
- C3 planted tests (in 01_measure.py, thresholds frozen here):
  (a) Predictor unit cases: (i) P=20 d NC, depth1=1.0, depth2=0, T0 set so the
      epoch-B median phase is primary-eclipse centre and epoch A is out of
      eclipse -> require pred_exp>+0.30 mag; (ii) same depths at P=0.6 d ->
      require |pred_exp|<0.05 mag (median-estimator smearing); (iii) C subtype
      P=0.6 d depth1=depth2=0.5 -> require |pred_exp|<0.15 mag.
  (b) Injection: field both-unsat common-valid stars (deterministic first
      20,000 finite rows), synthetic dD21 = (field D21 - bin offset) +
      0.70*pred_assigned, pred_assigned drawn (seed 777) from the UNSAT-tier
      pred_exp distribution -> recovered slope must lie in [0.55,0.85];
      null injection (0.00*pred) slope must lie in [-0.05,+0.05].
      Injection uses epoch-median algebra only, NOT pixels - stated.
### Outliers (frozen gate; tabled only, no new-EB claim)
- In each tier (SAT, UNSAT) separately, using that tier PSF slope k_tier:
  OUTLIER iff |dD21 - k_tier*pred_exp| > 0.30 mag AND |dD21| > 0.30 mag.
  All rows passing are tabled in tables.txt (name, coords, P, depths, preds,
  obs, sat, mean1018). No other per-star listing is made from obs residuals.
  Large-prediction stars (|pred_exp|>=0.20) are tabled per-star regardless
  (prediction-selected, predeclared as a table, not an outlier claim).
### Interpretation limits stated a priori
- Saturation compresses/shifts PSF fluxes: SAT-tier k is a diagnostic on
  saturated catalogue photometry, NOT a clean F146/I eclipse-depth ratio.
  UNSAT control k is the cleanest recovery reading (still I-scale model,
  Gaussian-shape assumption, secondary-at-0.5 assumption, no Perr).
- pred_exp median-flux smearing: for P samples spanning >>1 cycle within an
  epoch, pred_exp~0 by construction and any obs scatter is phase-coverage
  noise, not recovery failure. Period-bin reads must state this.
- Blending/crowding not pixel-vetted (catalogue level; epoch medians over
  >=150/450 exposures, no single-date faint-source claim, no latent test).

## Deliverable and staging (frozen)
Measurement/limits entry, no new EB candidates. House credit EXACTLY:
discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out by
Muse Ember 1.1 (AI agent) on the public products".
claim:/reproduce:/images complete. Staging <=95 files, <4 MB, <=500 KB/file,
<=150 KB/image, short_description <=120 chars; staging script fails on either
limit and on leftover local paths, with planted-bad-file proof in a scratch
dry run; offline validator recorded (0 expected). No git/PRs.
Figures viewed before reporting (non-blank check + visual).

## Amendments
None at freeze. Any later change appended dated, with what had been seen.

## Amendment A1, 2026-12-13 (implementation bug fixes only; no frozen cut changed)
First 01_measure.py runs crashed on two name typos (tB vs tB_all in an exposure
log line; unquoted tier strings in the match-count log line) BEFORE any EB-tier
statistics, planted test, or outlier was computed. The only printed values were
catalogue counts and field-star noise lines already recorded in step-zero.
Fixes are literal typo corrections; the full rerun supersedes the crashed runs,
whose matched_ECL_all.csv (written before the second crash, after matching) is
overwritten identically. No tier, matching, prediction, control, binning,
outlier, or planted threshold changed.

## Amendment A2, 2026-12-13 (figure/entry-generator fixes only; no frozen cut changed)
02_fig.py first run crashed on a label-formatting typo, and its x-axis label was
clipped in the first render (seen when viewing the PNG); the label was shortened
and the PNG regenerated and re-viewed. 03_entry.py needed the same literal
formatting fixes (attribute access instead of nested-quote f-string keys) before
it ran. No measurement statistic, tier, prediction, control, binning, outlier
gate, or planted threshold changed; 01_measure.py outputs are unchanged.
