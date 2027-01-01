#!/usr/bin/env python3
"""Build the Skydex draft entry + tables bundle from measured tables.
House credit exactly as briefed (RULES.md)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import pandas as pd

WORK = "work/muse_m13cosmic"
ID = "roman-m13-1055-cosmic-ray-sharp-pixel-rate"
OUT = f"skydex/muse_m13cosmic/{ID}"
os.makedirs(OUT, exist_ok=True)

df = pd.read_csv(f"{WORK}/per_detexp.csv")
rates = pd.read_csv(f"{WORK}/rates.csv")
planted = pd.read_csv(f"{WORK}/planted.csv")
catr = pd.read_csv(f"{WORK}/catrows.csv")
unions = pd.read_csv(f"{WORK}/static_unions.csv")


def daterow(date):
    g = df[df.date == date]
    r = rates[(rates.date == date) & rates.det.isna()].iloc[0]
    return g, r


g0, r0 = daterow(0)
g1, r1 = daterow(1)
pl = {(row.shape, int(row.sig)): (int(row.rec), int(row.n)) for row in planted.itertuples()}


def catline(date):
    g = catr[catr.date == date]
    n = int(g.n_rows.sum())
    return (f"date {date}: {int(g.within2.sum())} of {n} rows ({100*g.within2.sum()/n:.2f}%) within 2 px, "
            f"{int(g.within5.sum())} ({100*g.within5.sum()/n:.2f}%) within 5 px; "
            f"shifted (+50,+50 px) control {int(g.shift2.sum())} rows ({100*g.shift2.sum()/n:.3f}%) within 2 px")


sel_lines = [l.strip() for l in open(f"{WORK}/selected_exposures.txt") if l.strip()]
sel = [l for l in sel_lines if not l.startswith("pilot")]

def sigbins(g):
    import numpy as np
    rb = np.array([list(map(int, s.split(";"))) for s in g.sig_bins]).sum(axis=0)
    ib = np.array([list(map(int, s.split(";"))) for s in g.inv_sig_bins]).sum(axis=0)
    return rb, ib


rb0, ib0 = sigbins(g0); rb1, ib1 = sigbins(g1)
perdet = rates[rates.det.notna()].sort_values(["date", "det"])
# extreme detectors per date (by net rate)
ext = {}
for date in (0, 1):
    sub = perdet[perdet.date == date]
    ext[date] = (sub.loc[sub.net_rate.idxmax()], sub.loc[sub.net_rate.idxmin()])

# date0 excluding the core detector 2 (crowding-dominated; see Measured)
import numpy as _np
_r0all = rates[(rates.date == 0) & rates.det.isna()].iloc[0]
_d2 = rates[(rates.date == 0) & (rates.det == 2)].iloc[0]
A_ex2 = float(_r0all.A_pixs - _d2.A_pixs)
ex2_net = int(_r0all.net - _d2.net)
ex2_rate = ex2_net / A_ex2 * 1e6
ex2_err = float(_np.sqrt((_r0all.N - _d2.N) + (_r0all.I - _d2.I))) / A_ex2 * 1e6
ex2_N = int(_r0all.N - _d2.N); ex2_I = int(_r0all.I - _d2.I)

claim = (
    f"Sharp single-pixel excess census in 216 Roman L2 detector-exposures of program 1055 (M13, F146, "
    f"66.41 s staring exposures, 6 consecutive exposures per date x 18 detectors x 2 visits), using the "
    f"frozen PR923 detector definition with static-seed exclusion from the staring repeats (seed in >=3 of 6 "
    f"exposures per date-detector). Net (real minus inverted) rates are {r0.net_rate:.4f} +- {r0.err_rate:.4f} "
    f"(date 0, 2026-10-02) and {r1.net_rate:.4f} +- {r1.err_rate:.4f} (date 1, 2026-11-04) kept events per "
    f"10^6 pixel-seconds, quoted per date and not pooled; JUMP_DET recovery on kept real events is "
    f"{100*g0.jump_any.sum()/max(g0.n_real_clean.sum(),1):.1f}% (date 0) and "
    f"{100*g1.jump_any.sum()/max(g1.n_real_clean.sum(),1):.1f}% (date 1). Planted single-pixel recovery is "
    f"{pl[('single',12)][0]}/40 at sig 12, {pl[('single',20)][0]}/40 at sig 20 and {pl[('single',40)][0]}/40 "
    f"at sig 40; equal-brightness pairs and triples recover 0/40 at all sig. The date-0 pooled rate is dominated by detector 2 (the cluster-core detector in visit 01: net rate {_d2.net_rate:.3f} per 10^6 pixel-s on 0.5% JUMP-flagged events); excluding detector 2 the date-0 rate is {ex2_rate:.4f} +- {ex2_err:.4f}. M13 is a crowded cluster field: "
    f"per-detector rates carry a stated crowding limit quantified by the catalogue-row test."
)

short = "Sharp single-pixel (cosmic-ray-like) rate census in M13 (1055) F146 L2 staring data, by date and detector"

entry = f'''---
id: {ID}
name: "Roman program 1055 (M13) F146 L2: sharp single-pixel excess (cosmic-ray-like) rate by date and detector"
batch_count: 36
short_description: "{short}"
claim: '{claim}'
claim_type: measurement
status: candidate
kind: cosmic-ray-sharp-pixel-rate-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_perdetector.png
    label: "Net (real minus inverted) kept sharp single-pixel events per 10^6 pixel-seconds by WFI detector, M13 program 1055 F146 staring (blue date 0, 2026-10-02; orange date 1, 2026-11-04). Errors are Poisson sqrt(N_real+N_inv). Each point pools the 6 consecutive exposures of its date."
  - src: findings/assets/{ID}/fig_sigbins.png
    label: "Kept clean clusters by peak significance bin (108 detector-exposures per date): real vs inverted control, log counts. The sig>=12 census is dominated by the lowest bin in both dates."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_perdetector.png
  figure_caption: "Per-detector net sharp-event rates for M13 (program 1055, F146, 66.41 s). Rates are quoted per date; per-detector scatter is reported in the table and is not smoothed into a single number, and core detectors in this crowded field carry the crowding limit stated in the text."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1055 (M13 globular cluster), F146 staring visits 01 (2026-10-02) and 02 (2026-11-04)
- M13 companion to roman-commissioning-cosmic-ray-sharp-pixel-rate (PR923; programs 1049 and 1084 only, F158 60 s and 294 s; program 1055 does not occur there)
- Same frozen detector-pixel definition as PR923 (sig>=12 sharp single-pixel cuts, inverted control, DQ read afterwards); static-seed exclusion adapted to the 6-exposure staring repeats of this program as frozen in the attached rules
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1055 (M13), public products via STScI MAST; L2 calibrated detector images fetched by this pipeline from the public bucket (full-file fallback, parsed and deleted; no calibrated file retained)"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, inventory, pilot timing, planted test, census, analysis, catalogue-row test, figures, entry build)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/fetchlib.py
    label: "Per-detector-exposure load gate and L2 fetch (ASDF range read with full-file fallback, deleted after parse)"
  - path: findings/code/{ID}/detect_fast.py
    label: "Frozen PR923 sharp-pixel detector (sig>=12 cuts, inverted control, seed pixels), mirrored verbatim"
  - path: findings/code/{ID}/01_inventory.py
    label: "Public bucket L2 key inventory for program 1055 and the frozen staring-exposure selection"
  - path: findings/code/{ID}/02_pilot_timing.py
    label: "Pilot timing on an excluded detector-exposure (calibration only, enters no rate)"
  - path: findings/code/{ID}/03_planted.py
    label: "Planted single/pair/triple recovery on the pilot frame at sig 12/20/40"
  - path: findings/code/{ID}/04_census.py
    label: "Census over the 12 frozen exposures x 18 detectors: per-detector-exposure cluster/seed tables (resumable, gated per fetch)"
  - path: findings/code/{ID}/05_analyze.py
    label: "Static unions (HOT/WARM, static-DNU and persistent-seed, >=3 of 6 per date-detector), clean counts, net rates by date/detector/exposure, DQ recovery"
  - path: findings/code/{ID}/06_catrows.py
    label: "Catalogue-row test on the first selected exposure per date (rows within 2/5 px of a kept event, shifted control)"
  - path: findings/code/{ID}/07_figures.py
    label: "Per-detector net-rate figure and significance-bin figure"
  - path: findings/code/{ID}/08_make_entry.py
    label: "This entry and the tables bundle, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_perdetector.png
    label: "Net sharp-event rates per detector and date with Poisson errors"
  - path: findings/assets/{ID}/fig_sigbins.png
    label: "Kept clusters by peak significance, real vs inverted, per date"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Frozen rules, selected exposures, static-union sizes, per-detector-exposure counts, rates, DQ recovery, significance bins, planted and catalogue-row tables"
  data_inputs: "Public Level-2 calibrated detector images of Roman program 1055 (F146 staring, effective exposure time 66.41188 s) and Level-4 catalogues (x_psf/y_psf columns only, first selected exposure per date) via the anonymous public bucket. Frozen rules dated 2026-12-13 in the bundle; detector definition mirrored from PR923 with the static-seed window adapted to 6 staring repeats (>=3 of 6) as frozen there."
summary_rows:
- label: "Date 0 (2026-10-02, 108 det-exp): kept sharp events"
  value: "{int(r0.N)} real, {int(r0.I)} inverted, net {int(r0.net)}"
  dim: "net rate {r0.net_rate:.4f} +- {r0.err_rate:.4f} per 10^6 pixel-s; JUMP-flagged {100*g0.jump_any.sum()/max(g0.n_real_clean.sum(),1):.1f}% of real kept"
- label: "Date 1 (2026-11-04, 108 det-exp): kept sharp events"
  value: "{int(r1.N)} real, {int(r1.I)} inverted, net {int(r1.net)}"
  dim: "net rate {r1.net_rate:.4f} +- {r1.err_rate:.4f} per 10^6 pixel-s; JUMP-flagged {100*g1.jump_any.sum()/max(g1.n_real_clean.sum(),1):.1f}% of real kept"
- label: "Catalogue rows with a kept event within 2 px (first selected exposure per date)"
  value: "date 0: {100*catr[catr.date==0].within2.sum()/catr[catr.date==0].n_rows.sum():.2f}%; date 1: {100*catr[catr.date==1].within2.sum()/catr[catr.date==1].n_rows.sum():.2f}%"
  dim: "shifted (+50,+50 px) control: {100*catr[catr.date==0].shift2.sum()/catr[catr.date==0].n_rows.sum():.3f}% and {100*catr[catr.date==1].shift2.sum()/catr[catr.date==1].n_rows.sum():.3f}%"
- label: "Planted single-pixel recovery (pilot frame, excluded)"
  value: "sig 12: {pl[('single',12)][0]}/40; sig 20: {pl[('single',20)][0]}/40; sig 40: {pl[('single',40)][0]}/40"
  dim: "equal-brightness pair and triple plantings: 0/40 at all sig (rejected by the sharpness cuts, see Limitations)"
---

# Cosmic-ray-like sharp-pixel rates in M13 (program 1055, F146 staring L2 data)

Measurement only. No sky source is claimed. This entry is the M13
(program 1055) companion to PR923 (`roman-commissioning-cosmic-ray-sharp-pixel-rate`,
programs 1049 and 1084, F158): the same frozen detector-pixel definition
applied to a third configuration — F146, 66.41 s staring exposures of the
dense M13 cluster field — with rates per date (two visits) and per
detector, and static-seed exclusion built from this program's rich
staring repeats. Program 1055 does not occur in PR923; no
detector-exposure here appears there.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1055 L2 pixel was
counted for this task (bundle). The detector is PR923's verbatim: in L2
SCI a local-maximum pixel at least 12 sigma above both its 8-neighbour
median and its 128-pixel block median, with neighbour-maximum ratio at
most 0.35, 3x3-sum ratio at most 1.90 and 5x5-sum ratio at most 2.40;
clusters are 8-connected kept pixels of size 1-6. DQ bits play no part in
selecting peaks; they are read afterwards for flag recovery. The inverted
(sign-flipped) control runs the identical mirrored cuts on the same
frames.

Static-seed exclusion is the adaptation this program affords: per
(date, detector), over 6 consecutive staring exposures, a pixel is
removed from searched area if it is HOT/WARM in the date union, carries
DO_NOT_USE in at least 3 of the 6 exposures, or is a significance seed
(local maximum, excN/ERR >= 10) in at least 3 of the 6 exposures. A
cluster is excluded if any of its pixels is so removed. Per-exposure
DO_NOT_USE without static repetition stays searchable (PR923 amendment
A1 rationale). Exposures were selected procedurally before counting:
sorted staring exposure ids (mosaic series excluded), indices 360-365 per
date — 6 consecutive exposures from visit 01 (2026-10-02) and 6 from
visit 02 (2026-11-04), all 18 detectors, 216 detector-exposures. A pilot
detector-exposure (date-0 index 0, wfi01) was used only for timing and as
the planted-test frame, and enters no rate. Rates are per 10^6
pixel-seconds (searched pixels x 66.41188 s); net rates subtract the
inverted counts with Poisson error sqrt(N_real + N_inv). Rates are quoted
per date, not pooled (PR923 precedent).

## Measured

- **Date 0 (2026-10-02; 108 detector-exposures):** {int(r0.N)} real kept, {int(r0.I)} inverted kept, net {int(r0.net)}; net rate {r0.net_rate:.4f} +- {r0.err_rate:.4f} per 10^6 pixel-s (raw {r0.raw_rate:.4f}). JUMP_DET on {100*g0.jump_any.sum()/max(g0.n_real_clean.sum(),1):.1f}% of real kept events (peak-pixel {100*g0.jump_peak.sum()/max(g0.n_real_clean.sum(),1):.1f}%), DO_NOT_USE on the peak pixel {100*g0.dnu_peak.sum()/max(g0.n_real_clean.sum(),1):.1f}%.
- **Date 1 (2026-11-04; 108 detector-exposures):** {int(r1.N)} real kept, {int(r1.I)} inverted kept, net {int(r1.net)}; net rate {r1.net_rate:.4f} +- {r1.err_rate:.4f} per 10^6 pixel-s (raw {r1.raw_rate:.4f}). JUMP_DET on {100*g1.jump_any.sum()/max(g1.n_real_clean.sum(),1):.1f}% of real kept events (peak-pixel {100*g1.jump_peak.sum()/max(g1.n_real_clean.sum(),1):.1f}%), DO_NOT_USE on the peak pixel {100*g1.dnu_peak.sum()/max(g1.n_real_clean.sum(),1):.1f}%.
- **The date-0 pooled rate is one core detector.** Detector 2 on date 0 (the detector covering the cluster core in this visit) contributes {int(_d2.N)} of the {int(r0.N)} real kept events and {int(_d2.net)} of the {int(r0.net)} net, at { _d2.net_rate:.4f} +- {_d2.err_rate:.4f} per 10^6 pixel-s with only {100*df[(df.date==0)&(df.det==2)].jump_any.sum()/max(int(_d2.N),1):.1f}% JUMP-flagged. Excluding detector 2, date 0 is {ex2_N} real, {ex2_I} inverted, net {ex2_net}, rate {ex2_rate:.4f} +- {ex2_err:.4f} per 10^6 pixel-s — the same order as date 1. The pooled date-0 number {r0.net_rate:.4f} must not be quoted without this sentence: it is a crowded-core-detector population (faint star cores seeding in fewer than 3 of 6 exposures, or drifting between them), not a focal-plane cosmic-ray rate.
- **By significance (real minus inverted):** date 0 nets { (rb0-ib0).tolist() } in sig bins 12-20, 20-40, 40-100, >100; date 1 nets { (rb1-ib1).tolist() }. The date-0 high-significance bins are carried by the detector-2 core population above; date 1 nets are confined to the 12-20 bin.
- **Per detector:** net rates scatter beyond Poisson errors (figure and bundle). The largest net rate on date 0 is detector {int(ext[0][0].det):02d} ({ext[0][0].net_rate:.4f} +- {ext[0][0].err_rate:.4f}) and the smallest is detector {int(ext[0][1].det):02d} ({ext[0][1].net_rate:.4f} +- {ext[0][1].err_rate:.4f}); on date 1 the largest is detector {int(ext[1][0].det):02d} ({ext[1][0].net_rate:.4f} +- {ext[1][0].err_rate:.4f}) and the smallest detector {int(ext[1][1].det):02d} ({ext[1][1].net_rate:.4f} +- {ext[1][1].err_rate:.4f}). No detector-independent single number is claimed; the per-(date,detector) table is the primary product.
- **Catalogue-row test:** {catline(0)}; {catline(1)}. Most kept events sit on or beside catalogue rows, as in PR923; in this crowded field that fraction also bounds how much of the kept population is associated with faint-star cores rather than isolated hits (see Limitations).
- **Planted recovery (pilot frame):** single-pixel {pl[('single',12)][0]}/40 at sig 12, {pl[('single',20)][0]}/40 at sig 20, {pl[('single',40)][0]}/40 at sig 40; horizontal pairs and L triples 0/40 at every sig, rejected by the neighbour-maximum cut by construction. The headline rate is therefore the rate of single-pixel-dominated sharp events above sig 12, near-complete only above about sig 20, as in PR923.

## Inferred

At the PR923 frozen threshold, the F146 66.4 s staring configuration of
program 1055 carries a net sharp single-pixel residual rate of the order
quoted per date above ({ex2_rate:.4f} +- {ex2_err:.4f} per 10^6 pixel-s on
date 0 excluding the core detector 2, {r1.net_rate:.4f} +- {r1.err_rate:.4f}
on date 1), with JUMP_DET flagging {100*g1.jump_any.sum()/max(g1.n_real_clean.sum(),1):.1f}%
of kept events on date 1 (compare PR923: 70.9% in the 60 s 1049
configuration, 5.8% in the 294 s 1084 configuration). The date-0 detector-2
population is the crowded-field failure mode PR923 rejected in program 1018,
seen here confined to the one core detector; it is reported, not hidden in
the pooled date-0 mean. As in PR923 these are residual slope excesses
after ramp fitting in one exposure-time/read-pattern configuration, not
the incident cosmic-ray flux, and the two dates are quoted separately
rather than averaged into one M13 number.

## Confidence and limits

- **Crowded field (the main limit here).** M13 is a dense globular
  cluster; PR923 rejected the crowded 1018 pilot as a headline field
  because faint PSF-like sources dominated its candidate list. Here the
  static-seed exclusion over 6 consecutive staring exposures removes
  pixels that seed repeatedly (star cores and hot pixels at fixed
  detector coordinates within a visit), and the inverted control removes
  symmetric fluctuations, but faint cores that seed in fewer than 3 of 6
  exposures, or drift by a pixel between them, can still enter the kept
  sample. Per-detector rates — above all for the detectors covering the
  cluster core — must therefore be read as sharp-pixel rates in this
  field, with the catalogue-row fractions beside them, not as a clean
  incident cosmic-ray flux. No core/non-core split is claimed beyond the
  per-detector table.
- **Not the incident cosmic-ray rate.** The pipeline jump step removes
  most hit charge before L2 slope products exist (PR923 pilots carry
  10^5-class JUMP-flagged pixels per detector-exposure); this census
  counts sig>=12 sharp residuals only, in the searched configuration.
- **Morphology:** equal-brightness multi-pixel tracks recover 0/40 in
  plantings by construction; the rate is a lower bound for all
  cosmic-ray morphologies. No pair-window bound is measured per detector
  here (not done).
- **Per-detector heterogeneity** beyond Poisson errors is reported per
  detector, not smoothed. Static-union sizes per (date, detector) are in
  the bundle.
- Only 12 of the 1448 staring exposures were searched (6 consecutive per
  date, frozen mid-series); no full-release rate is claimed. Only F146
  at 66.41 s; no other filter, exposure time or resultant pattern.
- The latent-image (persistence) test for single-date sky sources does
  not apply: no sky source is claimed and static-seed exclusion was
  applied at detector-pixel level. Known-object and Skydex position
  checks are likewise not applicable to a detector census.
- Catalogue matching uses (x_psf, y_psf) only, Euclidean distance;
  aperture-footprint contamination beyond 5 px is not counted.

## Attachments

run_all.sh lists every step in order. detect_fast.py is PR923's frozen
detector with its inverted control. The census fetches each L2
detector-exposure by ASDF read (full-file fallback here, parsed and
deleted), gated per fetch on 1-min load, and saves per-detector-exposure
cluster/seed tables (rebuilt by run_all.sh, not attached). tables.txt
bundles the frozen rules, selected exposures, static-union sizes,
per-detector-exposure counts, per-(date,detector) rates, DQ recovery,
significance bins, planted results and the catalogue-row test.
'''

with open(f"{OUT}/{ID}.md", "w") as fh:
    fh.write(entry)

# tables bundle
parts = []
parts.append("### RULES.md\n" + open(f"{WORK}/RULES.md").read())
parts.append("### selected_exposures.txt\n" + "\n".join(sel) + "\n")
parts.append("### inventory.txt\n" + open(f"{WORK}/inventory.txt").read())
parts.append("### pilot_timing.txt\n" + open(f"{WORK}/pilot_timing.txt").read())
parts.append("### planted.csv\n" + open(f"{WORK}/planted.csv").read())
parts.append("### static_unions.csv\n" + open(f"{WORK}/static_unions.csv").read())
parts.append("### per_detexp.csv\n" + open(f"{WORK}/per_detexp.csv").read())
parts.append("### rates.csv (per date and per date-detector)\n" + open(f"{WORK}/rates.csv").read())
parts.append("### catrows.csv\n" + open(f"{WORK}/catrows.csv").read())
with open(f"{OUT}/tables_bundle.txt", "w") as fh:
    fh.write("\n".join(parts))
print("entry bytes", os.path.getsize(f"{OUT}/{ID}.md"), "bundle", os.path.getsize(f"{OUT}/tables_bundle.txt"))
print("MAKE_ENTRY_DONE")
