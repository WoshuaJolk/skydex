#!/usr/bin/env python3
"""Build Skydex draft entry + tables bundle from measured tables. House credit exactly as briefed."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np, pandas as pd, shutil
WORK = "work/muse_1026cosmic"; ID = "roman-1026-cosmic-ray-sharp-pixel-rate"
OUT = f"skydex/muse_1026cosmic/{ID}"; os.makedirs(OUT, exist_ok=True)
df = pd.read_csv(f"{WORK}/per_detexp.csv"); rates = pd.read_csv(f"{WORK}/rates.csv")
planted = pd.read_csv(f"{WORK}/planted.csv"); catr = pd.read_csv(f"{WORK}/catrows.csv")
summary = open(f"{WORK}/summary_numbers.txt").read().strip()
sa = rates[rates.group == "detector_A"].sort_values("det"); sb = rates[rates.group == "detector_B"].sort_values("det")
poolA = rates[rates.group == "pooled_A"].iloc[0]; poolB = rates[rates.group == "pooled_B"].iloc[0]
pl = {(r.shape, int(r.sig)): (int(r.rec), int(r.n)) for r in planted.itertuples()}
exptime = float(df.exptime.iloc[0])
assert df.exptime.nunique() == 1, df.exptime.unique()
worst = sa.loc[sa.net_rate.idxmax()]; best = sa.loc[sa.net_rate.idxmin()]
negd = sa[sa.net <= 0]
neg_str = ("No detector has Tier-A net <= 0." if len(negd) == 0 else
           "CONTAMINATION: the following detectors have Tier-A inverted >= real (net <= 0) and are upper bounds, not cosmic-ray rates: "
           + "; ".join(f"wfi{int(r.det):02d} net {int(r.net)} rate {r.net_rate:.4f}" for r in negd.itertuples()) + ".")
if poolA.net <= 0:
    neg_str += " The pooled Tier-A net is also <= 0; the pooled Tier-A number is an upper bound, not a rate."
jumpA = 100 * df.jump_any_A.sum() / max(poolA.N, 1); jumpB = 100 * df.jump_any_B.sum() / max(poolB.N, 1)
rbA = np.array([list(map(int, s.split(";"))) for s in df.sig_bins_A]).sum(axis=0); ibA = np.array([list(map(int, s.split(";"))) for s in df.inv_sig_bins_A]).sum(axis=0)
rbB = np.array([list(map(int, s.split(";"))) for s in df.sig_bins_B]).sum(axis=0); ibB = np.array([list(map(int, s.split(";"))) for s in df.inv_sig_bins_B]).sum(axis=0)
nrows = int(catr.n_rows.sum())
cat_str = (f"{int(catr.within2.sum())} of {nrows} rows ({100*catr.within2.sum()/nrows:.2f}%) within 2 px, "
           f"{int(catr.within5.sum())} ({100*catr.within5.sum()/nrows:.2f}%) within 5 px; shifted (+50,+50 px) control "
           f"{int(catr.shift2.sum())} rows ({100*catr.shift2.sum()/nrows:.4f}%) within 2 px and {int(catr.shift5.sum())} ({100*catr.shift5.sum()/nrows:.4f}%) within 5 px")
det_strs = []
for r in sa.itertuples():
    rb = rates[(rates.group == "detector_B") & (rates.det == r.det)].iloc[0]
    det_strs.append(f"wfi{int(r.det):02d}: Tier-A net {int(r.net)} ({r.net_rate:.4f} +- {r.err_rate:.4f}), Tier-B net {int(rb.net)} (upper bound)")
det_bullets = "\n".join(f"- **{s}**" for s in det_strs)
psf20 = pl.get(("psf_moffat_FWHM1.7", 20), (0, 40)); psf40 = pl.get(("psf_moffat_FWHM1.7", 40), (0, 40))
claim = (f"Sharp single-pixel excess census in the 18 Roman L2 detector-exposures of the single program 1026 exposure "
         f"r0102601001001001001_0001 (2026-10-23, F146, {exptime:.2f} s, all 18 WFI detectors), using the frozen PR923 detector "
         f"with a DQ-only searched-area exclusion (Tier A primary: HOT/WARM/DO_NOT_USE pixels in this one exposure excluded, "
         f"because a single exposure allows no repeat-based empirical-static exclusion; Tier B HOT/WARM-only reported as an upper bound). "
         f"Pooled Tier-A net (real minus inverted) rate {poolA.net_rate:.4f} +- {poolA.err_rate:.4f} kept events per 10^6 pixel-seconds "
         f"(real {int(poolA.N)}, inverted {int(poolA.I)}); per-detector Tier-A net rates range from {best.net_rate:.4f} "
         f"(wfi{int(best.det):02d}) to {worst.net_rate:.4f}. Planted single-pixel recovery is {pl[('single',12)][0]}/40 at sig 12, "
         f"{pl[('single',20)][0]}/40 at sig 20 and {pl[('single',40)][0]}/40 at sig 40; pairs, triples and Moffat PSF plantings recover 0/40 at sig 20 and 40 (PSF arm).")
short = "Sharp single-pixel rate census in the single program 1026 F146 exposure, by detector"
cells_value = f"pooled Tier A {int(poolA.N)}/{int(poolA.I)} real/inverted; Tier B {int(poolB.N)}/{int(poolB.I)}"
summary_text_clean = summary.replace('"', "'")
entry = f'''---
id: {ID}
name: "Roman program 1026 L2: sharp single-pixel excess (cosmic-ray-like) rate in the single F146 exposure"
batch_count: 18
short_description: "{short}"
claim: '{claim}'
claim_type: measurement
status: candidate
kind: cosmic-ray-sharp-pixel-rate-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_perdetector.png
    label: "Tier-A net (real minus inverted) kept sharp single-pixel events per 10^6 pixel-seconds by WFI detector (all 18 detectors), program 1026 single F146 exposure. Errors are Poisson sqrt(N_real+N_inv). Dashed line is the pooled Tier-A reference average over the searched detectors."
  - src: findings/assets/{ID}/fig_sigbins.png
    label: "Kept clean clusters by peak significance bin, pooled over the 18 detectors: left Tier A (primary DQ-union exclusion), right Tier B (HOT/WARM only, labelled upper bound); real vs inverted control, log counts."
  - src: findings/assets/{ID}/fig_counts.png
    label: "Tier-A kept real vs inverted clusters per detector, program 1026 single exposure (18 detector-exposures)."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_perdetector.png
  figure_caption: "Per-detector Tier-A net sharp-event rates for the single program 1026 F146 exposure (all 18 detectors). The pooled Tier-A number is a reference average over the searched detectors only; per-detector scatter is reported, not smoothed."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1026, single exposure r0102601001001001001_0001 on 2026-10-23 (F146, {exptime:.5f} s effective exposure time in L2 meta, visit centre RA 282.325 Dec +38.284); the program has exactly one exposure, audited in the bundle before counting
- Companion to roman-commissioning-cosmic-ray-sharp-pixel-rate (PR923; programs 1049 and 1084 only, F158 60 s and 294 s; program 1026 does not occur there) and to the sibling 1087, 1007, 1055 and 1043 companion censuses (none is program 1026)
- Same frozen detector-pixel definition as PR923 (sig>=12 sharp single-pixel cuts, inverted control, DQ read afterwards); static exclusion is DQ-only because a single exposure allows no seed-repeat statistic, frozen in the attached rules before counting
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1026, public products via STScI MAST; L2 calibrated detector images fetched by this pipeline from the public bucket (ASDF reads with full-file fallback, parsed and deleted; no calibrated file retained)"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, inventory audit, pilot/planted, census, analysis, catalogue-row test, figures, entry build)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/fetchlib.py
    label: "Per-detector-exposure load gate and L2 fetch for program 1026 (ASDF read with full-file fallback, deleted after parse)"
  - path: findings/code/{ID}/detect_fast.py
    label: "Frozen PR923 sharp-pixel detector (sig>=12 cuts, inverted control, seed pixels), mirrored verbatim"
  - path: findings/code/{ID}/01_inventory.py
    label: "Single-exposure audit against the public key index and visit index (no pixel read)"
  - path: findings/code/{ID}/02_pilot_planted.py
    label: "Pilot timing and planted single/pair/triple plus Moffat PSF recovery on the pilot frame at sig 12/20/40"
  - path: findings/code/{ID}/03_census.py
    label: "Census over the single frozen exposure x 18 detectors: per-detector-exposure cluster/HOT-WARM/DNU tables (resumable, gated per fetch)"
  - path: findings/code/{ID}/04_analyze.py
    label: "DQ-only exclusions (Tier A primary HOT/WARM/DO_NOT_USE union; Tier B HOT/WARM sensitivity), clean counts, net rates, DQ recovery"
  - path: findings/code/{ID}/05_catrows.py
    label: "Catalogue-row test on the single exposure (all 18 detectors; rows within 2/5 px of a Tier-A kept event, shifted control)"
  - path: findings/code/{ID}/06_figures.py
    label: "Per-detector, significance-bin and count figures"
  - path: findings/code/{ID}/07_make_entry.py
    label: "This entry and the tables bundle, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_perdetector.png
    label: "Tier-A net sharp-event rates per detector (all 18 detectors)"
  - path: findings/assets/{ID}/fig_sigbins.png
    label: "Kept clusters by peak significance, real vs inverted: Tier A primary and Tier B sensitivity"
  - path: findings/assets/{ID}/fig_counts.png
    label: "Tier-A kept real vs inverted counts per detector"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Frozen rules, inventory audit, pilot timing, DQ union sizes, summary numbers, per-detector-exposure counts, rates, planted and catalogue-row tables"
  data_inputs: "Public Level-2 calibrated detector images of Roman program 1026 (the single exposure r0102601001001001001_0001, F146, effective exposure time from L2 meta) and Level-4 catalogues (x_psf/y_psf columns only, all 18 detectors) via the anonymous public bucket. Frozen rules dated 2026-12-14 in the bundle; detector definition mirrored from PR923."
summary_rows:
- label: "Pooled kept sharp events (18 detector-exposures, single exposure)"
  value: "{cells_value}"
  dim: "Tier A primary (DQ-union); Tier B HOT/WARM-only is an upper bound; per-detector rates in the claim and bundle tables"
- label: "Catalogue rows with a Tier-A kept event within 2 px (all 18 detectors)"
  value: "{100*catr.within2.sum()/nrows:.2f}%"
  dim: "shifted (+50,+50 px) control: {100*catr.shift2.sum()/nrows:.4f}%"
- label: "Planted single-pixel recovery (pilot frame wfi01)"
  value: "sig 12: {pl[('single',12)][0]}/40; sig 20: {pl[('single',20)][0]}/40; sig 40: {pl[('single',40)][0]}/40"
  dim: "pairs, triples and Moffat PSF (FWHM 1.7 px) plantings rejected as sharp (see Limitations)"
---

# Cosmic-ray-like sharp-pixel rates in program 1026 (single F146 exposure)

Measurement only. No sky source is claimed. This entry is the program
1026 companion to PR923 (`roman-commissioning-cosmic-ray-sharp-pixel-rate`,
programs 1049 and 1084, F158): the same frozen detector-pixel definition
applied to program 1026 only. Program 1026 has exactly one exposure in
the public release (audited from the key index and visit index before
counting, bundle inventory), so the census covers that whole exposure:
r0102601001001001001_0001, F146, 2026-10-23, all 18 detectors. No
detector-exposure here appears in PR923 or in the sibling
1087/1007/1055/1043 companion censuses.

## What was measured, and on what

Frozen rules were written on 2026-12-14 before any 1026 L2 pixel was
counted for this task (bundle). The detector is PR923 verbatim: in L2 SCI
a local-maximum pixel at least 12 sigma above both its 8-neighbour median
and its 128-pixel block median, with neighbour-maximum ratio at most
0.35, 3x3-sum ratio at most 1.90 and 5x5-sum ratio at most 2.40; clusters
are 8-connected kept pixels of size 1-6. DQ bits play no part in selecting
peaks; they are read afterwards. The inverted control runs the identical
mirrored cuts on the same frames.

Because there is only one exposure, no repeat-based empirical-static
exclusion (seed in at least 3 of 4 repeats, as in PR923 and the sibling
censuses) exists. The searched-area exclusion is therefore DQ-only,
frozen before counting in two tiers reported together. Tier A
(primary): a cluster is excluded if any pixel carries DQ
HOT|WARM|DO_NOT_USE in this exposure. Tier B (sensitivity): exclude
HOT|WARM only; Tier-B nets are labelled upper bounds because PR923
amendment A1 showed static DO_NOT_USE bad pixels otherwise swamp the
inverted control. Tier A carries the opposite stated bias: genuine
jump pixels that acquired per-exposure DO_NOT_USE are also excluded, so
Tier-A rates are biased low, and Tier-A peak-DNU fractions are 0 by
construction. A pilot detector-exposure (wfi01) was the planted-test
frame; its unplanted census count enters the census once and its
planted counts enter no rate. Rates are per 10^6 pixel-seconds using
the effective exposure time from L2 meta; net rates subtract inverted
counts with Poisson error sqrt(N_real + N_inv).

## Measured

- **Tier A primary (DQ-union):** pooled real {int(poolA.N)}, inverted {int(poolA.I)}, net {int(poolA.net)}, net rate {poolA.net_rate:.4f} +- {poolA.err_rate:.4f} per 10^6 pixel-s (raw {poolA.raw_rate:.4f}); JUMP_DET on any pixel of {jumpA:.1f}% of Tier-A real kept clusters (conditional on non-DNU pixels, see Limits), peak JUMP {int(df.jump_peak_A.sum())}, peak DO_NOT_USE {int(df.dnu_peak_A.sum())} (0 by construction), OUTLIER peak {int(df.outlier_peak_A.sum())}, PERSISTENCE peak {int(df.persistence_peak_A.sum())}.
- **Tier B sensitivity (HOT|WARM only, upper bound):** pooled real {int(poolB.N)}, inverted {int(poolB.I)}, net {int(poolB.net)}, net rate {poolB.net_rate:.4f} +- {poolB.err_rate:.4f} per 10^6 pixel-s (raw {poolB.raw_rate:.4f}); JUMP_DET any-pixel {jumpB:.1f}% of Tier-B real kept.
- **Contamination check:** {neg_str}
- **Per detector (Tier-A net; Tier-B net in the bundle tables):** range wfi{int(best.det):02d} {best.net_rate:.4f} +- {best.err_rate:.4f} to wfi{int(worst.det):02d} {worst.net_rate:.4f} +- {worst.err_rate:.4f} per 10^6 pixel-s (figure 1). No detector-independent single number is claimed beyond the labelled pooled reference average.
{det_bullets}
- **By significance (real minus inverted, pooled):** Tier A {(rbA-ibA).tolist()} and Tier B {(rbB-ibB).tolist()} in sig bins 12-20, 20-40, 40-100, >100 (figure 2; bundle tables).
- **Catalogue-row test (single exposure, all 18 detectors):** {cat_str}. Kept events on or beside catalogue rows bound how much of the kept population is associated with faint-star cores rather than isolated hits (see Limitations).
- **Planted recovery (pilot frame wfi01):** single-pixel {pl[('single',12)][0]}/40 at sig 12, {pl[('single',20)][0]}/40 at sig 20, {pl[('single',40)][0]}/40 at sig 40; horizontal pairs and L triples 0/40 at every sig; Moffat PSF-like plantings (FWHM 1.7 px) recovered as sharp {psf20[0]}/40 at sig 20 and {psf40[0]}/40 at sig 40. The headline rate is therefore the rate of single-pixel-dominated sharp events above sig 12, near-complete only above about sig 20, as in PR923.

Summary numbers file (bundle): {summary_text_clean}

## Inferred

At the PR923 frozen threshold the single searched 1026 configuration
(F146, {exptime:.2f} s, one date, 18 detectors) carries a Tier-A net
sharp single-pixel residual rate of the order quoted above, subject to
the DQ-only limits below. Compare PR923 measured elsewhere (1049 F158
60 s net 0.0357, 1084 F158 294 s net 0.0056 per 10^6 pixel-s; quoted for
scale only, not pooled). As in PR923 these are residual slope excesses
after ramp fitting in the searched configuration, not the incident
cosmic-ray flux. No exposure-time scaling is claimed from one exposure.

## Confidence and limits

- **Not the incident cosmic-ray rate.** The pipeline jump step removes
  most hit charge before L2 slope products exist; this census counts
  sig>=12 sharp residuals only.
- **Single exposure, DQ-only static exclusion (the main limit).**
  With one exposure there is no detector-coordinate repeat statistic,
  so sky-fixed faint star cores cannot be removed by repetition and
  the inverted control does not bound real-only star-core
  contamination. Tier A substitutes the single-exposure
  HOT|WARM|DO_NOT_USE union for the PR923 static-DNU set: it biases
  rates low (genuine DO_NOT_USE-accompanied jump pixels are excluded;
  Tier-A jump fractions are conditional on non-DNU pixels) while Tier B
  shows the contamination-dominated opposite bound. Read every rate
  with its catalogue-row fraction beside it. PR923 rejected the crowded
  1018 pilot as a headline field for the same star-core reason; here
  the catalogue-row test is the available bound, not a removal.
- **Morphology:** equal-brightness multi-pixel tracks and PSF-like
  sources recover ~0 in plantings by construction; the rate is a lower
  bound for all cosmic-ray morphologies.
- **Scope.** One exposure, one filter (F146), one date, all 18
  detectors. No cross-filter, exposure-time or full-release rate is
  claimed, and no time-variability or constancy test is possible.
- **Per-detector heterogeneity** beyond Poisson errors is reported per
  detector, not smoothed (chi2 diagnostic in the bundle).
- The latent-image (persistence) test for single-date sky sources does
  not apply: no sky source is claimed. Known-object and Skydex position
  checks are likewise not applicable to a detector census.

## Attachments

run_all.sh lists every step in order. detect_fast.py is the PR923 frozen
detector with its inverted control. The census fetches each L2
detector-exposure by ASDF read (full-file fallback where needed, parsed
and deleted), gated per fetch on 1-min load, and saves
per-detector-exposure cluster/DQ tables (rebuilt by run_all.sh, not
attached). tables_bundle.txt bundles the frozen rules, inventory audit,
selected exposure, pilot timing, DQ union sizes, summary numbers,
per-detector-exposure counts, rates, DQ recovery, significance bins,
planted results and the catalogue-row test.
'''
open(f"{OUT}/{ID}.md", "w").write(entry)
parts = []
parts.append("### RULES.md\n" + open(f"{WORK}/RULES.md").read())
parts.append("### inventory.txt\n" + open(f"{WORK}/inventory.txt").read())
parts.append("### selected_exposures.txt\n" + open(f"{WORK}/selected_exposures.txt").read())
parts.append("### pilot_timing.txt\n" + open(f"{WORK}/pilot_timing.txt").read().strip() + "\n")
parts.append("### planted.csv\n" + open(f"{WORK}/planted.csv").read())
parts.append("### static_unions.csv\n" + open(f"{WORK}/static_unions.csv").read())
parts.append("### summary_numbers.txt\n" + summary + "\n")
parts.append("### per_detexp.csv\n" + open(f"{WORK}/per_detexp.csv").read())
parts.append("### rates.csv (detector_A, detector_B, pooled_A, pooled_B)\n" + open(f"{WORK}/rates.csv").read())
parts.append("### catrows.csv\n" + open(f"{WORK}/catrows.csv").read())
open(f"{OUT}/tables_bundle.txt", "w").write("\n".join(parts))
for _fn in ["fig_perdetector.png", "fig_sigbins.png", "fig_counts.png"]:
    shutil.copy(f"{WORK}/{_fn}", f"{OUT}/{_fn}")
print("entry bytes", os.path.getsize(f"{OUT}/{ID}.md"), "bundle", os.path.getsize(f"{OUT}/tables_bundle.txt"))
print("short_description chars", len(short)); print("MAKE_ENTRY_DONE")
