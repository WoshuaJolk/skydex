---
superseded_by: roman-wfi-commissioning-archival-null-and-crossmatch-limits
id: roman-program-1018-ogle-eclipsing-binary-saturated-two-epoch-measurement
name: "Roman program 1018: OGLE LMC eclipsing-binary saturated-tier two-epoch recovery vs ephemeris (measurement)"
short_description: "1018 OGLE eclipsing binaries: F146 two-epoch vs ephemeris; SAT k=1.01+/-0.30, UNSAT k=0.70+/-0.10"
claim: "For OGLE-IV LMC eclipsing binaries (ecl.dat, Glowacki et al. catalogue on disk) matched in the Roman program 1018 footprint, the observed epoch-B-minus-A F146 delta-magnitude (median separation 12.597 d) was compared with the delta predicted from published OGLE periods, primary-eclipse epochs and I-band eclipse depths under a frozen Gaussian eclipse model (contact sigma=0.10, non-contact sigma=0.025 in phase; secondary at phase 0.5; primary prediction = median model flux over the actual listed exposure times of each epoch, matching the median-flux epoch estimator, so within-epoch phase smearing is folded in), under rules frozen on 2026-12-13 before any EB delta-magnitude was computed. Of 55,008 catalogue eclipsing binaries, 1042 match at 1 arcsec (offset-corrected) and 492 are common-valid (at least 150 epoch-A and 450 epoch-B exposures): 56 SATURATED-tier (the brief primary; sat>0.2 in at least one epoch) and 436 unsaturated control. The saturated tier recovers the ephemeris prediction (slope k=1.010+/-0.299 bootstrap, Pearson r=0.785, above all 1000 random-phase permutations, sign agreement 4/4 for |pred|>0.10, RMS residual 0.049 mag versus a 0.011-0.027 mag field floor), and the unsaturated control recovers it independently (k=0.702+/-0.097, r=0.645, sign agreement 41/47). The fitted slope depends on the frozen eclipse-width assumption (doubling the width gives SAT k=0.620, r=0.946), so k is a model-scale recovery diagnostic, not a clean F146/I depth ratio - saturation additionally compresses saturated-tier fluxes. No new eclipsing-binary candidates are claimed; the 3 frozen-gate outliers in the unsaturated tier (0 in the saturated tier) are tabled only. This is distinct from muse_cephvar18 (Cepheids, sinusoid ephemeris) and from lmcbrightvar (Mira/SRV/LPV, per brief)."
claim_type: recovery
status: candidate
kind: lmc-eclipsing-binary-two-epoch-recovery-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  figure: findings/assets/roman-program-1018-ogle-eclipsing-binary-saturated-two-epoch-measurement/obs_vs_pred.png
  figure_caption: "Observed epoch B-A F146 delta-mag (field-offset corrected, PSF) vs OGLE-ephemeris frozen-Gaussian-eclipse exposure-median prediction for matched known LMC eclipsing binaries. Blue filled: SATURATED primary tier (n=56); grey: unsaturated control (n=436). Dashed: 1:1 (I-band model scale); solid: fitted slopes through origin."
  cutouts:
  - src: findings/assets/roman-program-1018-ogle-eclipsing-binary-saturated-two-epoch-measurement/binned_controls.png
    label: "Left: median |observed delta| in frozen |predicted| bins for SAT and UNSAT tiers. Right: slope k under the frozen width/estimator sensitivities (width x0.5, primary, width x2, median-MJD) per tier, with bootstrap errors."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1018
- OGLE-IV LMC eclipsing-binary catalogue (ecl_ident/ecl_ecl; Glowacki et al. 2024, on-disk files)
summary_rows:
- label: "Epochs and cadence"
  value: "1018 epoch A 2026-11-17 (217 listed exposures, median MJD 61361.82019, span 0.294 d) and epoch B 2026-11-29/30 (648 listed, median MJD 61374.41738, span 0.884 d); median separation 12.597 d"
  dim: "All F146; epoch medians are lmcmira positional joins (mutual NN at most 0.5 arcsec), read-only"
- label: "Matched known EBs and tiers"
  value: "1042 of 55,008 OGLE eclipsing binaries matched at 1 arcsec offset-corrected (median sep 0.066 arcsec); 492 common-valid: 56 SATURATED primary, 436 unsaturated control, 550 matched-but-partial (counts only)"
  dim: "NC 488 common-valid, C 4 (all unsaturated); ELL excluded by scope"
- label: "Saturated primary tier (n=56, PSF)"
  value: "slope k=1.010+/-0.299, r=0.785, Spearman 0.700, sign agreement 1.00 (4 with |pred|>0.10); RMS obs 0.083, RMS resid 0.049 mag"
  dim: "Diagnostic recovery under saturation: k is on the frozen-model I scale, NOT a clean F146/I depth ratio"
- label: "Unsaturated control tier (n=436, PSF)"
  value: "slope k=0.702+/-0.097, r=0.645, Spearman 0.591, sign agreement 0.87 (47 with |pred|>0.10); RMS obs 0.083, RMS resid 0.063 mag"
  dim: "Cleanest recovery reading; same frozen model, both epochs sat<=0.2"
- label: "Eclipse-width sensitivity"
  value: "SAT: width x0.5 k=1.215 (r=0.443), x2 k=0.620 (r=0.946); UNSAT: x0.5 k=1.070 (r=0.466), x2 k=0.400 (r=0.656)"
  dim: "ecl.dat has no duration column; width degeneracy is a leading systematic, stated - primary never retuned"
- label: "Field noise floor"
  value: "Both-unsaturated common-valid field stars: epoch offset +0.014 to +0.019 mag (subtracted per mag bin), MAD-sigma 0.011 (18-20) to 0.027 (22-24) mag"
  dim: "Field stars only, frozen bins; tier residual RMS 0.049-0.063 mag is ~2-6x this floor"
- label: "Planted tests"
  value: "Predictor unit cases and slope-injection controls all PASS under frozen thresholds (injected k=0.70 recovered 0.679; null recovered -0.021); see Measured"
  dim: "Epoch-median algebra injections only, not pixel-level injections - stated"
- label: "Frozen-gate outliers"
  value: "SAT 0, UNSAT 3 with |resid|>0.30 mag and |dD21|>0.30 mag (tabled in Measured/tables); no new EB claim"
  dim: "Large-prediction stars (|pred|>=0.20, n=23) tabled prediction-side in tables.txt"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1018; data processed and served by the Roman Science Operations Center at STScI (MAST). Epoch photometry is from the lmcmira positional-join product in this repository, used read-only; the OGLE eclipsing-binary catalogue is a public external table on disk, used read-only."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1018; OGLE-IV LMC eclipsing-binary catalogue
  release: First public commissioning release (bucket listing of 2026-12-09); OGLE files on disk downloaded 2026-12-11
viewer_data:
  export_pill: "Measurement/recovery: known-EB two-epoch deltas vs OGLE ephemeris; saturated primary + unsaturated control; no new candidates"
reproduce:
  command: "See run_all.sh in the attached code bundle; it lists every step in order: step-zero audit (aggregates only), dated frozen rules (with Amendment A1), the frozen measurement with permutation/planted/field controls and frozen-gate outliers, figures, and this entry generator, all from read-only earlier products."
  data_inputs: "Read-only lmcmira epochs_all epoch medians (magE1/magE2, ap02, saturation fractions, 1006 colours), read-only OGLE4 ecl_ident/ecl_ecl catalogue files (positions; P, T0, depths), and the 1018 exposure index (mjd_mid lists)."
---

## Evidence

Program 1018 took 865 F146 exposures in two clusters: epoch A on 2026-11-17 (217 listed exposures, median MJD 61361.82019, span 0.294 d) and epoch B on 2026-11-29/30 (648 listed, median MJD 61374.41738, span 0.884 d), median separation 12.597 d. This entry uses PUBLISHED OGLE periods, primary-eclipse epochs (T0) and I-band maximum-light magnitudes and eclipse depths from the on-disk OGLE-IV LMC eclipsing-binary catalogue (ecl.dat; 55,008 parsed systems: NC 52,844, C 2,162, CV 2; the 5,985 ellipsoidal systems in ell.dat are excluded by scope), and asks whether the two Roman epoch medians differ by the amount those ephemerides predict. The frozen prediction model is a Gaussian eclipse pair in flux relative to maximum light - primary at phase 0 with central flux-drop fraction 1-10^(-0.4*depth1), secondary at phase 0.5 with depth2, sigma in phase 0.10 for contact (C) and 0.025 for non-contact (NC/CV) systems - because ecl.dat carries no eclipse-duration column; that width choice is a leading stated systematic and is probed by the predeclared x0.5/x2 sensitivity predictions, never retuned. The primary prediction takes the MEDIAN model flux over the actual listed exposure times of each epoch (matching the median-flux epoch estimator) and converts back to magnitudes, so within-epoch phase smearing is folded in: for periods sampled over many cycles within an epoch (short P, narrow NC eclipses) the median-flux prediction is near zero by construction, and only stars whose sampled phases put an epoch median inside an eclipse carry a large prediction. The median-MJD prediction (same model at epoch medians only) is secondary. Epoch photometry is the lmcmira positional join (per-detector mutual nearest neighbours within 0.5 arcsec), read-only. A per-mag-bin field median D21 offset (+0.014 to +0.019 mag) was subtracted using field stars only.

Saturation defines the tiers. Frozen rules (2026-12-13, before any EB delta was computed; step-zero saw only match/saturation counts, catalogue distributions, predicted terms and field noise) put common-valid stars (n1 at least 150, n2 at least 450) with sat>0.2 in at least one epoch in the SATURATED tier - the brief primary for this entry - and both-epoch sat<=0.2 stars in the UNSATURATED control. Of 1042 matched stars, 492 are common-valid: 56 saturated (all NC, median P 9.39 d), 436 unsaturated control (NC 432, C 4; median P 2.59 d). This entry is distinct from muse_cephvar18 (known Cepheids: sinusoid/Tmax/A_I ephemeris, 2 unsaturated headline stars, Cepheid population) and from lmcbrightvar per its brief (Mira/SRV/LPV bright variables; no folders were on disk at this entry freeze). No new eclipsing binaries are searched for, listed as candidates, or claimed.

## Measured

- **Match and tiers (frozen).** 55,008 OGLE eclipsing binaries: 1042 matched at 1 arcsec offset-corrected (offset -0.074,+0.031 arcsec; median separation 0.066 arcsec, max <1 arcsec; 0 duplicates dropped). Tiers: SAT 56, UNSAT 436, PARTIAL 550 (matched but not common-valid; counts only, no statistics).
- **Saturated primary tier, PSF (n=56).** Slope through origin k=1.010+/-0.299 (bootstrap SE, 2000 resamples), Pearson r=0.785, Spearman rho=0.700, OLS intercept -0.007; sign agreement 1.00 among 4 stars with |pred|>0.10 (only 4 such stars - stated). RMS observed 0.083 mag, RMS residual 0.049, RMS predicted 0.065. Median-MJD predictions: k=0.594, r=0.537. Frozen |predicted| bins (med|dD21|):
  0-0.05: n=48 med|dD21|=0.013 rms=0.043 med|pred|=0.000
  0.05-0.15: n=5 med|dD21|=0.085 rms=0.091 med|pred|=0.072
  0.15-0.3: n=2 med|dD21|=0.291 rms=0.302 med|pred|=0.172
  0.3-0.5: n=1 med|dD21|=0.263 rms=0.263 med|pred|=0.370
  Period bins are in the tables bundle; the saturated tier is long-period dominated (27/56 with P>=10 d), where epoch phases are narrow and predictions are episodic.
- **Unsaturated control tier, PSF (n=436).** k=0.702+/-0.097, r=0.645, Spearman rho=0.591, sign agreement 0.87 among 47 stars with |pred|>0.10; RMS observed 0.083, RMS residual 0.063, RMS predicted 0.078. Median-MJD: k=0.276, r=0.475 (worse, as expected when within-epoch smearing is ignored). Frozen |predicted| bins (med|dD21|):
  0-0.05: n=365 med|dD21|=0.013 rms=0.040 med|pred|=0.000
  0.05-0.15: n=39 med|dD21|=0.029 rms=0.097 med|pred|=0.089
  0.15-0.3: n=24 med|dD21|=0.042 rms=0.236 med|pred|=0.219
  0.3-0.5: n=8 med|dD21|=0.222 rms=0.302 med|pred|=0.365
- **Aperture cross-check.** ap02 deltas track the same predictions in both tiers (SAT k=1.017, r=0.587, RMS obs 0.107; UNSAT k=0.697, r=0.648, RMS obs 0.083), unlike the saturated-Cepheid aperture failure in cephvar18. The ap02 reading is a cross-check only; PSF remains primary.
- **Width sensitivity (predeclared, not a retuning).** Doubling every sigma (x2): SAT k=0.620+/-0.037, r=0.946, RMS resid 0.026; UNSAT k=0.400, r=0.656, RMS resid 0.062. Halving (x0.5): SAT k=1.215, r=0.443; UNSAT k=1.070, r=0.466. The primary (x1) slope is therefore width-scale-dependent: wider assumed eclipses predict larger epoch-median deltas for the same stars, lowering k; the SAT x2 correlation is higher, which suggests (without retuning the frozen primary) that typical NC widths in this matched subset are broader than sigma=0.025 phase. No amplitude/depth ratio is claimed from any width.
- **Controls.** (C1) Random-phase permutation (1000 shuffles of predictions among tier stars): SAT permuted k median 0.068, q05/q95 (-0.110,0.396), real k at percentile 100.0; real r=0.785 vs permuted r q95 0.259. UNSAT: perm k q05/q95 (-0.042,0.118), real at percentile 100.0; real r=0.645 vs perm q95 0.080. Shuffled pairing destroys the signal in both tiers, as required. (C3) Planted tests, all PASS under frozen thresholds:
  C3a_i_P20_NC_eclipse_in_B: value=+0.8565 (> +0.30) -> PASS
  C3a_ii_P0.6_NC_phiB0.25: value=+0.0000 (|.|<0.05) -> PASS
  C3a_iii_P0.6_C_phiB0.25: value=+0.0081 (|.|<0.15) -> PASS
  C3b_inject_k0.70: value=+0.6789 (slope in [0.55,0.85]) -> PASS
  C3b_inject_k0.00: value=-0.0211 (slope in [-0.05,0.05]) -> PASS
  The injection (20,000 field stars, epoch-median algebra only - not pixel injections) verifies the slope machinery end-to-end at epoch-median level; it does not validate pixel photometry. (C2) Field floor: tier residual RMS 0.049 (SAT) / 0.063 (UNSAT) mag vs both-unsaturated field MAD-sigma 0.011-0.027 mag by mag bin (offset +0.014..+0.019 mag subtracted) - residuals are ~2-6x the floor, quantifying model-shape/phase/blend error per star beyond field noise.
- **Frozen-gate outliers (tabled only; no new-EB claim).** Gate (frozen): |dD21 - k_tier*pred_exp| > 0.30 mag AND |dD21| > 0.30 mag, per tier. SAT: 0. UNSAT: 3 - all three observed near -0.50 mag (epoch B brighter) regardless of prediction, at separations 0.07-0.14 arcsec:
  OGLE-LMC-ECL-13164 tier UNSAT subtype NC P=2.6410 d depths=(0.709,0.131): pred_exp=-0.298, pred_med=-0.298, observed dD21=-0.526 (ap02 -0.529), resid=-0.317, magE1=20.292 magE2=19.783, sat=(0.000,0.000), mean1018=20.038, ra=80.12344 dec=-69.72063
  OGLE-LMC-ECL-13498 tier UNSAT subtype NC P=6.9947 d depths=(0.467,0.385): pred_exp=+0.007, pred_med=+0.007, observed dD21=-0.499 (ap02 -0.505), resid=-0.504, magE1=20.071 magE2=19.591, sat=(0.000,0.000), mean1018=19.831, ra=80.32740 dec=-69.36786
  OGLE-LMC-ECL-14151 tier UNSAT subtype NC P=3.3661 d depths=(1.221,0.213): pred_exp=-0.232, pred_med=-0.232, observed dD21=-0.526 (ap02 -0.457), resid=-0.363, magE1=20.916 magE2=20.407, sat=(0.000,0.000), mean1018=20.662, ra=80.68795 dec=-69.37138
  These are published OGLE EB catalogue stars whose two-epoch delta disagrees with the frozen-model prediction (possible causes include period-drift phase error - ecl.dat carries no period error - eccentric secondary placement, width mismatch, or blending; none is distinguished here). They are not new eclipsing binaries and no candidate claim rests on them.
- **Large-prediction stars.** 23 common-valid stars have |pred_exp|>=0.20 (SAT 1, UNSAT 22); tabled per-star in tables.txt (prediction-selected under a frozen threshold, not an outlier or candidate list).
- **Colour (descriptive only).** 1006-epoch colours (third epoch) exist on disk: c106_158 SAT n=55 q05=-0.816 med=-0.680 q95=+0.282, UNSAT n=434 q05=-0.752 med=-0.522 q95=+0.071. No epoch-A/B colour exists, so no colour-change measurement is claimed; colours entered no tier, prediction, or cut.

## Inferred

What is actually measured: (1) a recovery - saturated-tier catalogue PSF epoch deltas for known OGLE eclipsing binaries track the frozen ephemeris/model prediction with k=1.01+/-0.30 on the I-model scale (r=0.79, n=56, permutation-clean), with per-star residuals 0.049 mag RMS; (2) an independent clean-tier confirmation - unsaturated control stars give k=0.70+/-0.10 (r=0.65, n=436); (3) a validated pipeline - shuffling destroys the signal, planted injections recover their planted slopes, and synthetic predictor cases behave as the smearing model requires. A reader must not: read either k as a true F146/I eclipse-depth ratio (the Gaussian width is assumed, ecl.dat has no durations, secondary phase 0.5 is assumed, and saturation compresses the SAT fluxes a further unknown way - note the predeclared x2 sensitivity moves SAT k from 1.01 to 0.62); treat any single saturated star delta as a measured eclipse depth (residuals ~0.05 mag ensemble, larger per star under saturation); or extend the episodic large-prediction subset (SAT: only 4 stars with |pred|>0.10) into a population amplitude statement. The robust content is the sign/correlation recovery across tiers and the residual scale, not the exact k under one assumed width.

## Confidence

High confidence in the tier counts and match (1,042 matches, median sep 0.066 arcsec, step-zero aggregates identical to the frozen measurement), in the permutation controls (1000 shuffles, both tiers at the 100th percentile), and in the planted tests (all PASS, thresholds frozen before the run). Moderate confidence in the SAT-tier slope value itself (bootstrap SE 0.30, driven by few large-prediction stars, and width-sensitive per the x0.5/x2 reads); the correlation/sign recovery is more robust than the exact k. Low confidence in per-star saturated deltas and in the 3 unsaturated outliers as anything beyond tabled disagreements. Stated systematics: Gaussian-shape assumption with no duration column, secondary-at-0.5 for eccentric systems, HJD-vs-JD phase offset (<=0.02 cycles at P=0.3 d, negligible for the long-P saturated subset), unknown period drift (no Perr in ecl.dat), predictions over full listed exposure lists versus per-star valid subsets, and unvetted blending.

## Left out

- New eclipsing-binary candidates: none searched for, listed, or claimed (brief scope); unmatched field stars are not examined here.
- Ellipsoidal binaries (ell.dat, 5,985 parsed): excluded by scope (eclipsing binaries in ecl.dat only); not checked.
- CV subtype: 2 catalogue stars, 0 matched in footprint; nothing to measure.
- Real eclipse shapes/durations, eccentric secondary phases, and wing/pixel photometry of saturated stars: not done (catalogue-level frozen-model test; no pixel verification, no latent test - epoch medians over >=150/450 exposures, no single-date faint-source claim).
- Colour change between epochs A and B: not measurable (single 1006 colour epoch on disk); colours descriptive only.
- Skydex/TNS/SIMBAD per-source checks: not run; every star here is a published OGLE catalogue object by construction, and outliers carry no new-object claim.
- Amendment A1 disclosure: the first 01_measure.py runs crashed on two literal name typos before any EB-tier statistic was computed (only catalogue counts and field-noise lines, already in step-zero, were printed); typo fixes only, full rerun supersedes them, no frozen rule changed. See RULES.md.

## Open questions

- What eclipse-width distribution (durations) would the OGLE photometry itself imply for the matched NC subset, and would a duration-calibrated model move the SAT slope from the x1 reading towards the x2 reading (k=0.62)?
- Can wing-only or saturation-aware photometry of the 56 saturated-tier stars reduce their residual RMS towards the unsaturated tier (0.063 mag) and the field floor (0.011-0.027 mag)?

## Reproduce

The attached code bundle contains the dated frozen rules (with Amendment A1), the step-zero audit, the frozen measurement with permutation/planted/field controls and frozen-gate outliers, the figures, and this entry generator. run_all.sh lists the commands in order. Every number in the entry is in the attached tables bundle (tables.txt) or regenerated by the scripts from the read-only inputs named in reproduce.data_inputs.
