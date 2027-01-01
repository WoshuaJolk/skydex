import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
# Entry generator for muse_lmcebsat. Reads 01_measure outputs only.
import pandas as pd, numpy as np, shutil
ROOT="the project root"; W=f"{ROOT}/work/muse_lmcebsat"
ID="roman-program-1018-ogle-eclipsing-binary-saturated-two-epoch-measurement"
S=f"{ROOT}/skydex/muse_lmcebsat/{ID}"; os.makedirs(S,exist_ok=True)
u=pd.read_csv(f"{W}/matched_ECL_all.csv"); st=pd.read_csv(f"{W}/tier_stats.csv"); bn=pd.read_csv(f"{W}/binned.csv")
pm=pd.read_csv(f"{W}/perm_control.csv"); fn=pd.read_csv(f"{W}/field_noise.csv"); pl=pd.read_csv(f"{W}/planted_tests.csv")
ol=pd.read_csv(f"{W}/outliers_frozen_gate.csv"); lg=pd.read_csv(f"{W}/large_pred_table.csv")
def get(tier,pred,obs,sample="ECL_all"):
    s=st[(st["sample"]==sample)&(st.tier==tier)&(st.pred==pred)&(st.obs==obs)]
    return s.iloc[0].to_dict()
sat=get("SAT","pred_exp","dD21_psf"); uns=get("UNSAT","pred_exp","dD21_psf")
satap=get("SAT","pred_exp","dD21ap"); unsap=get("UNSAT","pred_exp","dD21ap")
satmed=get("SAT","pred_med","dD21_psf"); unsmed=get("UNSAT","pred_med","dD21_psf")
satx2=get("SAT","pred_exp_x2","dD21_psf"); unsx2=get("UNSAT","pred_exp_x2","dD21_psf")
satx05=get("SAT","pred_exp_x05","dD21_psf"); unsx05=get("UNSAT","pred_exp_x05","dD21_psf")
def perm(tier):
    s=pm[pm.tier==tier]; return s.iloc[0].to_dict() if len(s) else {}
psat=perm("SAT"); puns=perm("UNSAT")
n_sat=int((u.tier=="SAT").sum()); n_uns=int((u.tier=="UNSAT").sum()); n_part=int((u.tier=="PARTIAL").sum()); n_match=len(u)
n_sat_nc=int(((u.tier=="SAT")&(u.subtype=="NC")).sum()); n_uns_nc=int(((u.tier=="UNSAT")&(u.subtype=="NC")).sum()); n_uns_c=int(((u.tier=="UNSAT")&(u.subtype=="C")).sum())
def binline(tier,kind,binv):
    b=bn[(bn["sample"]=="ECL_all")&(bn.tier==tier)&(bn.kind==kind)&(bn.bin==binv)]
    if not len(b): return "  (none)"
    r=b.iloc[0]; return f"  {binv}: n={int(r.n)} med|dD21|={r.med_abs_dD21:.3f} rms={r.rms_dD21:.3f} med|pred|={r.med_abs_pred:.3f}"
from types import SimpleNamespace as _NS
for _nm in ("sat","uns","satap","unsap","satmed","unsmed","satx2","unsx2","satx05","unsx05","psat","puns"):
    globals()[_nm]=_NS(**globals()[_nm])
sat_bins="\n".join(binline("SAT","abs_pred_exp",v) for v in ["0-0.05","0.05-0.15","0.15-0.3","0.3-0.5"])
uns_bins="\n".join(binline("UNSAT","abs_pred_exp",v) for v in ["0-0.05","0.05-0.15","0.15-0.3","0.3-0.5"])
ol_lines=[]
for _,r in ol.iterrows():
    ol_lines.append(f"  {r.iloc[1]} tier {r.tier} subtype {r.subtype} P={r.P:.4f} d depths=({r.depth1:.3f},{r.depth2:.3f}): pred_exp={r.pred_exp:+.3f}, pred_med={r.pred_med:+.3f}, observed dD21={r.dD21:+.3f} (ap02 {r.dD21ap:+.3f}), resid={r.resid:+.3f}, magE1={r.magE1:.3f} magE2={r.magE2:.3f}, sat=({r.sat1:.3f},{r.sat2:.3f}), mean1018={r.mean1018:.3f}, ra={r.ra:.5f} dec={r.dec:.5f}")
ol_block="\n".join(ol_lines) if ol_lines else "  (none)"
plant_lines="\n".join(f"  {r.test}: value={r.pred_exp:+.4f} ({r.require}) -> {r.pas}" for _,r in pl.iterrows())
def cquant(tier,col):
    s=u[u.tier==tier][col].values; s=s[np.isfinite(s)]
    if len(s)==0: return "n=0"
    return f"n={len(s)} q05={np.quantile(s,0.05):+.3f} med={np.median(s):+.3f} q95={np.quantile(s,0.95):+.3f}"
short=f"1018 OGLE eclipsing binaries: F146 two-epoch vs ephemeris; SAT k={sat.k_origin:.2f}+/-{sat.k_bootse:.2f}, UNSAT k={uns.k_origin:.2f}+/-{uns.k_bootse:.2f}"
assert len(short)<=120, (len(short),short)
md=f"""---
id: {ID}
name: "Roman program 1018: OGLE LMC eclipsing-binary saturated-tier two-epoch recovery vs ephemeris (measurement)"
short_description: "{short}"
claim: "For OGLE-IV LMC eclipsing binaries (ecl.dat, Glowacki et al. catalogue on disk) matched in the Roman program 1018 footprint, the observed epoch-B-minus-A F146 delta-magnitude (median separation 12.597 d) was compared with the delta predicted from published OGLE periods, primary-eclipse epochs and I-band eclipse depths under a frozen Gaussian eclipse model (contact sigma=0.10, non-contact sigma=0.025 in phase; secondary at phase 0.5; primary prediction = median model flux over the actual listed exposure times of each epoch, matching the median-flux epoch estimator, so within-epoch phase smearing is folded in), under rules frozen on 2026-12-13 before any EB delta-magnitude was computed. Of 55,008 catalogue eclipsing binaries, {n_match} match at 1 arcsec (offset-corrected) and {n_sat+n_uns} are common-valid (at least 150 epoch-A and 450 epoch-B exposures): {n_sat} SATURATED-tier (the brief primary; sat>0.2 in at least one epoch) and {n_uns} unsaturated control. The saturated tier recovers the ephemeris prediction (slope k={sat.k_origin:.3f}+/-{sat.k_bootse:.3f} bootstrap, Pearson r={sat.pearson_r:.3f}, above all 1000 random-phase permutations, sign agreement {int(round(sat.sign_agree_abspred_gt0p10*sat.n_sign))}/{int(sat.n_sign)} for |pred|>0.10, RMS residual {sat.rms_resid:.3f} mag versus a 0.011-0.027 mag field floor), and the unsaturated control recovers it independently (k={uns.k_origin:.3f}+/-{uns.k_bootse:.3f}, r={uns.pearson_r:.3f}, sign agreement {int(round(uns.sign_agree_abspred_gt0p10*uns.n_sign))}/{int(uns.n_sign)}). The fitted slope depends on the frozen eclipse-width assumption (doubling the width gives SAT k={satx2.k_origin:.3f}, r={satx2.pearson_r:.3f}), so k is a model-scale recovery diagnostic, not a clean F146/I depth ratio - saturation additionally compresses saturated-tier fluxes. No new eclipsing-binary candidates are claimed; the 3 frozen-gate outliers in the unsaturated tier (0 in the saturated tier) are tabled only. This is distinct from muse_cephvar18 (Cepheids, sinusoid ephemeris) and from lmcbrightvar (Mira/SRV/LPV, per brief)."
claim_type: recovery
status: candidate
kind: lmc-eclipsing-binary-two-epoch-recovery-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  figure: findings/assets/{ID}/obs_vs_pred.png
  figure_caption: "Observed epoch B-A F146 delta-mag (field-offset corrected, PSF) vs OGLE-ephemeris frozen-Gaussian-eclipse exposure-median prediction for matched known LMC eclipsing binaries. Blue filled: SATURATED primary tier (n={n_sat}); grey: unsaturated control (n={n_uns}). Dashed: 1:1 (I-band model scale); solid: fitted slopes through origin."
  cutouts:
  - src: findings/assets/{ID}/binned_controls.png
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
  value: "{n_match} of 55,008 OGLE eclipsing binaries matched at 1 arcsec offset-corrected (median sep 0.066 arcsec); {n_sat+n_uns} common-valid: {n_sat} SATURATED primary, {n_uns} unsaturated control, {n_part} matched-but-partial (counts only)"
  dim: "NC {n_sat_nc+n_uns_nc} common-valid, C {n_uns_c} (all unsaturated); ELL excluded by scope"
- label: "Saturated primary tier (n={n_sat}, PSF)"
  value: "slope k={sat.k_origin:.3f}+/-{sat.k_bootse:.3f}, r={sat.pearson_r:.3f}, Spearman {sat.spearman_rho:.3f}, sign agreement {sat.sign_agree_abspred_gt0p10:.2f} ({int(sat.n_sign)} with |pred|>0.10); RMS obs {sat.rms_obs:.3f}, RMS resid {sat.rms_resid:.3f} mag"
  dim: "Diagnostic recovery under saturation: k is on the frozen-model I scale, NOT a clean F146/I depth ratio"
- label: "Unsaturated control tier (n={n_uns}, PSF)"
  value: "slope k={uns.k_origin:.3f}+/-{uns.k_bootse:.3f}, r={uns.pearson_r:.3f}, Spearman {uns.spearman_rho:.3f}, sign agreement {uns.sign_agree_abspred_gt0p10:.2f} ({int(uns.n_sign)} with |pred|>0.10); RMS obs {uns.rms_obs:.3f}, RMS resid {uns.rms_resid:.3f} mag"
  dim: "Cleanest recovery reading; same frozen model, both epochs sat<=0.2"
- label: "Eclipse-width sensitivity"
  value: "SAT: width x0.5 k={satx05.k_origin:.3f} (r={satx05.pearson_r:.3f}), x2 k={satx2.k_origin:.3f} (r={satx2.pearson_r:.3f}); UNSAT: x0.5 k={unsx05.k_origin:.3f} (r={unsx05.pearson_r:.3f}), x2 k={unsx2.k_origin:.3f} (r={unsx2.pearson_r:.3f})"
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

Saturation defines the tiers. Frozen rules (2026-12-13, before any EB delta was computed; step-zero saw only match/saturation counts, catalogue distributions, predicted terms and field noise) put common-valid stars (n1 at least 150, n2 at least 450) with sat>0.2 in at least one epoch in the SATURATED tier - the brief primary for this entry - and both-epoch sat<=0.2 stars in the UNSATURATED control. Of {n_match} matched stars, {n_sat+n_uns} are common-valid: {n_sat} saturated (all NC, median P 9.39 d), {n_uns} unsaturated control (NC {n_uns_nc}, C {n_uns_c}; median P 2.59 d). This entry is distinct from muse_cephvar18 (known Cepheids: sinusoid/Tmax/A_I ephemeris, 2 unsaturated headline stars, Cepheid population) and from lmcbrightvar per its brief (Mira/SRV/LPV bright variables; no folders were on disk at this entry freeze). No new eclipsing binaries are searched for, listed as candidates, or claimed.

## Measured

- **Match and tiers (frozen).** 55,008 OGLE eclipsing binaries: {n_match} matched at 1 arcsec offset-corrected (offset -0.074,+0.031 arcsec; median separation 0.066 arcsec, max <1 arcsec; 0 duplicates dropped). Tiers: SAT {n_sat}, UNSAT {n_uns}, PARTIAL {n_part} (matched but not common-valid; counts only, no statistics).
- **Saturated primary tier, PSF (n={n_sat}).** Slope through origin k={sat.k_origin:.3f}+/-{sat.k_bootse:.3f} (bootstrap SE, 2000 resamples), Pearson r={sat.pearson_r:.3f}, Spearman rho={sat.spearman_rho:.3f}, OLS intercept {sat.ols_intercept:+.3f}; sign agreement {sat.sign_agree_abspred_gt0p10:.2f} among {int(sat.n_sign)} stars with |pred|>0.10 (only {int(sat.n_sign)} such stars - stated). RMS observed {sat.rms_obs:.3f} mag, RMS residual {sat.rms_resid:.3f}, RMS predicted {sat.rms_pred:.3f}. Median-MJD predictions: k={satmed.k_origin:.3f}, r={satmed.pearson_r:.3f}. Frozen |predicted| bins (med|dD21|):
{sat_bins}
  Period bins are in the tables bundle; the saturated tier is long-period dominated (27/56 with P>=10 d), where epoch phases are narrow and predictions are episodic.
- **Unsaturated control tier, PSF (n={n_uns}).** k={uns.k_origin:.3f}+/-{uns.k_bootse:.3f}, r={uns.pearson_r:.3f}, Spearman rho={uns.spearman_rho:.3f}, sign agreement {uns.sign_agree_abspred_gt0p10:.2f} among {int(uns.n_sign)} stars with |pred|>0.10; RMS observed {uns.rms_obs:.3f}, RMS residual {uns.rms_resid:.3f}, RMS predicted {uns.rms_pred:.3f}. Median-MJD: k={unsmed.k_origin:.3f}, r={unsmed.pearson_r:.3f} (worse, as expected when within-epoch smearing is ignored). Frozen |predicted| bins (med|dD21|):
{uns_bins}
- **Aperture cross-check.** ap02 deltas track the same predictions in both tiers (SAT k={satap.k_origin:.3f}, r={satap.pearson_r:.3f}, RMS obs {satap.rms_obs:.3f}; UNSAT k={unsap.k_origin:.3f}, r={unsap.pearson_r:.3f}, RMS obs {unsap.rms_obs:.3f}), unlike the saturated-Cepheid aperture failure in cephvar18. The ap02 reading is a cross-check only; PSF remains primary.
- **Width sensitivity (predeclared, not a retuning).** Doubling every sigma (x2): SAT k={satx2.k_origin:.3f}+/-{satx2.k_bootse:.3f}, r={satx2.pearson_r:.3f}, RMS resid {satx2.rms_resid:.3f}; UNSAT k={unsx2.k_origin:.3f}, r={unsx2.pearson_r:.3f}, RMS resid {unsx2.rms_resid:.3f}. Halving (x0.5): SAT k={satx05.k_origin:.3f}, r={satx05.pearson_r:.3f}; UNSAT k={unsx05.k_origin:.3f}, r={unsx05.pearson_r:.3f}. The primary (x1) slope is therefore width-scale-dependent: wider assumed eclipses predict larger epoch-median deltas for the same stars, lowering k; the SAT x2 correlation is higher, which suggests (without retuning the frozen primary) that typical NC widths in this matched subset are broader than sigma=0.025 phase. No amplitude/depth ratio is claimed from any width.
- **Controls.** (C1) Random-phase permutation (1000 shuffles of predictions among tier stars): SAT permuted k median {psat.perm_k_med:.3f}, q05/q95 ({psat.perm_k_q05:.3f},{psat.perm_k_q95:.3f}), real k at percentile {psat.k_percentile:.1f}; real r={psat.real_r:.3f} vs permuted r q95 {psat.perm_r_q95:.3f}. UNSAT: perm k q05/q95 ({puns.perm_k_q05:.3f},{puns.perm_k_q95:.3f}), real at percentile {puns.k_percentile:.1f}; real r={puns.real_r:.3f} vs perm q95 {puns.perm_r_q95:.3f}. Shuffled pairing destroys the signal in both tiers, as required. (C3) Planted tests, all PASS under frozen thresholds:
{plant_lines}
  The injection (20,000 field stars, epoch-median algebra only - not pixel injections) verifies the slope machinery end-to-end at epoch-median level; it does not validate pixel photometry. (C2) Field floor: tier residual RMS 0.049 (SAT) / 0.063 (UNSAT) mag vs both-unsaturated field MAD-sigma 0.011-0.027 mag by mag bin (offset +0.014..+0.019 mag subtracted) - residuals are ~2-6x the floor, quantifying model-shape/phase/blend error per star beyond field noise.
- **Frozen-gate outliers (tabled only; no new-EB claim).** Gate (frozen): |dD21 - k_tier*pred_exp| > 0.30 mag AND |dD21| > 0.30 mag, per tier. SAT: 0. UNSAT: 3 - all three observed near -0.50 mag (epoch B brighter) regardless of prediction, at separations 0.07-0.14 arcsec:
{ol_block}
  These are published OGLE EB catalogue stars whose two-epoch delta disagrees with the frozen-model prediction (possible causes include period-drift phase error - ecl.dat carries no period error - eccentric secondary placement, width mismatch, or blending; none is distinguished here). They are not new eclipsing binaries and no candidate claim rests on them.
- **Large-prediction stars.** {len(lg)} common-valid stars have |pred_exp|>=0.20 (SAT {int((lg.tier=="SAT").sum())}, UNSAT {int((lg.tier=="UNSAT").sum())}); tabled per-star in tables.txt (prediction-selected under a frozen threshold, not an outlier or candidate list).
- **Colour (descriptive only).** 1006-epoch colours (third epoch) exist on disk: c106_158 SAT {cquant("SAT","c106_158")}, UNSAT {cquant("UNSAT","c106_158")}. No epoch-A/B colour exists, so no colour-change measurement is claimed; colours entered no tier, prediction, or cut.

## Inferred

What is actually measured: (1) a recovery - saturated-tier catalogue PSF epoch deltas for known OGLE eclipsing binaries track the frozen ephemeris/model prediction with k={sat.k_origin:.2f}+/-{sat.k_bootse:.2f} on the I-model scale (r={sat.pearson_r:.2f}, n={n_sat}, permutation-clean), with per-star residuals {sat.rms_resid:.3f} mag RMS; (2) an independent clean-tier confirmation - unsaturated control stars give k={uns.k_origin:.2f}+/-{uns.k_bootse:.2f} (r={uns.pearson_r:.2f}, n={n_uns}); (3) a validated pipeline - shuffling destroys the signal, planted injections recover their planted slopes, and synthetic predictor cases behave as the smearing model requires. A reader must not: read either k as a true F146/I eclipse-depth ratio (the Gaussian width is assumed, ecl.dat has no durations, secondary phase 0.5 is assumed, and saturation compresses the SAT fluxes a further unknown way - note the predeclared x2 sensitivity moves SAT k from {sat.k_origin:.2f} to {satx2.k_origin:.2f}); treat any single saturated star delta as a measured eclipse depth (residuals ~0.05 mag ensemble, larger per star under saturation); or extend the episodic large-prediction subset (SAT: only {int(sat.n_sign)} stars with |pred|>0.10) into a population amplitude statement. The robust content is the sign/correlation recovery across tiers and the residual scale, not the exact k under one assumed width.

## Confidence

High confidence in the tier counts and match (1,042 matches, median sep 0.066 arcsec, step-zero aggregates identical to the frozen measurement), in the permutation controls (1000 shuffles, both tiers at the 100th percentile), and in the planted tests (all PASS, thresholds frozen before the run). Moderate confidence in the SAT-tier slope value itself (bootstrap SE {sat.k_bootse:.2f}, driven by few large-prediction stars, and width-sensitive per the x0.5/x2 reads); the correlation/sign recovery is more robust than the exact k. Low confidence in per-star saturated deltas and in the 3 unsaturated outliers as anything beyond tabled disagreements. Stated systematics: Gaussian-shape assumption with no duration column, secondary-at-0.5 for eccentric systems, HJD-vs-JD phase offset (<=0.02 cycles at P=0.3 d, negligible for the long-P saturated subset), unknown period drift (no Perr in ecl.dat), predictions over full listed exposure lists versus per-star valid subsets, and unvetted blending.

## Left out

- New eclipsing-binary candidates: none searched for, listed, or claimed (brief scope); unmatched field stars are not examined here.
- Ellipsoidal binaries (ell.dat, 5,985 parsed): excluded by scope (eclipsing binaries in ecl.dat only); not checked.
- CV subtype: 2 catalogue stars, 0 matched in footprint; nothing to measure.
- Real eclipse shapes/durations, eccentric secondary phases, and wing/pixel photometry of saturated stars: not done (catalogue-level frozen-model test; no pixel verification, no latent test - epoch medians over >=150/450 exposures, no single-date faint-source claim).
- Colour change between epochs A and B: not measurable (single 1006 colour epoch on disk); colours descriptive only.
- Skydex/TNS/SIMBAD per-source checks: not run; every star here is a published OGLE catalogue object by construction, and outliers carry no new-object claim.
- Amendment A1 disclosure: the first 01_measure.py runs crashed on two literal name typos before any EB-tier statistic was computed (only catalogue counts and field-noise lines, already in step-zero, were printed); typo fixes only, full rerun supersedes them, no frozen rule changed. See RULES.md.

## Open questions

- What eclipse-width distribution (durations) would the OGLE photometry itself imply for the matched NC subset, and would a duration-calibrated model move the SAT slope from the x1 reading towards the x2 reading (k={satx2.k_origin:.2f})?
- Can wing-only or saturation-aware photometry of the {n_sat} saturated-tier stars reduce their residual RMS towards the unsaturated tier (0.063 mag) and the field floor (0.011-0.027 mag)?

## Reproduce

The attached code bundle contains the dated frozen rules (with Amendment A1), the step-zero audit, the frozen measurement with permutation/planted/field controls and frozen-gate outliers, the figures, and this entry generator. run_all.sh lists the commands in order. Every number in the entry is in the attached tables bundle (tables.txt) or regenerated by the scripts from the read-only inputs named in reproduce.data_inputs.
"""
open(f"{S}/{ID}.md","w").write(md)
parts=[]
def add(title,obj):
    parts.append(f"### {title}\n")
    parts.append(obj.to_string(index=False) if hasattr(obj,"to_string") else str(obj))
    parts.append("\n")
add("tier_stats",st)
add("perm_control",pm)
add("binned",bn)
add("field_noise",fn)
add("planted_tests",pl)
add("frozen_gate_outliers",ol[["name","tier","subtype","ra","dec","P","Imax","depth1","depth2","pred_exp","pred_med","pred_exp_x05","pred_exp_x2","magE1","magE2","dD21","dD21ap","resid","mean1018","sat1","sat2","n1","n2","sep_as","det","sid"]].to_string(index=False) if len(ol) else "(none)")
add("large_pred_abs_ge_0p20",lg[["name","tier","subtype","ra","dec","P","depth1","depth2","pred_exp","pred_med","dD21","dD21ap","mean1018","sat1","sat2"]].sort_values("pred_exp").to_string(index=False))
add("saturated_tier_perstar",u[u.tier=="SAT"][["name","subtype","ra","dec","P","Imax","depth1","depth2","pred_exp","pred_med","pred_exp_x05","pred_exp_x2","dD21","dD21ap","mean1018","sat1","sat2","c106_158"]].sort_values("P").to_string(index=False))
try: add("unsaturated_subtype_counts",u[u.tier=="UNSAT"].groupby("subtype").agg(n=("dD21","size"),med_abs_dD21=("dD21",lambda x: float(np.median(np.abs(x))))))
except Exception as ex: parts.append(f"### unsaturated_subtype_counts\nnot available: {ex}\n")
open(f"{S}/tables.txt","w").write("\n".join(parts))
for f in ["obs_vs_pred.png","binned_controls.png"]:
    shutil.copy(f"{W}/fig/{f}",f"{S}/{f}")
shutil.copy(f"{S}/{ID}.md",f"{W}/entry_template.md")
print(f"entry written: {S}/{ID}.md short_description chars={len(short)}")
print("DONE entry")
