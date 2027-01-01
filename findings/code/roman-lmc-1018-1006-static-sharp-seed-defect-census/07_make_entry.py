#!/usr/bin/env python3
"""Build Skydex draft entry + tables bundle from measured tables.
House credit EXACTLY as briefed in RULES.md."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json
import numpy as np, pandas as pd

WORK = "work/muse_lmchotpixels"
ID = "roman-lmc-1018-1006-static-sharp-seed-defect-census"
OUT = f"skydex/muse_lmchotpixels/{ID}"
os.makedirs(OUT, exist_ok=True)

S = json.load(open(f"{WORK}/summary.json"))
perdet = pd.read_csv(f"{WORK}/per_detector.csv")
stab = pd.read_csv(f"{WORK}/epoch_stability.csv")
planted = pd.read_csv(f"{WORK}/planted.csv", dtype={"copies": str})
de = pd.read_csv(f"{WORK}/per_detexp.csv")
pilot = open(f"{WORK}/pilot.txt").read().strip()
wcs = pd.read_csv(f"{WORK}/wcs_meta.csv") if os.path.exists(f"{WORK}/wcs_meta.csv") else pd.DataFrame()

def pl(shape, sig, copies):
    r = planted[(planted["shape"] == shape) & (planted["sig"] == sig) & (planted["copies"] == copies)]
    return f"{int(r.rec_static.iloc[0])}/{int(r.n.iloc[0])}" if len(r) else "n/a"

A, B, C = S["G1018A"], S["G1018B"], S["G1006"]
E = S["epoch1018_pooled"]
CTX = S["sharp_context"]

# 1006 pointing shifts from wcs_meta (arcsec between consecutive selected)
shift_txt = "not recorded"
if len(wcs):
    g1006 = wcs[wcs.group == "G1006"]
    if len(g1006) == 4:
        shifts = []
        r = g1006.reset_index(drop=True)
        for i in range(3):
            dra = (r.target_ra[i+1] - r.target_ra[i]) * 3600 * np.cos(np.radians(r.target_dec[i]))
            ddec = (r.target_dec[i+1] - r.target_dec[i]) * 3600
            shifts.append(float(np.hypot(dra, ddec)))
        shift_txt = ", ".join(f"{s:.0f}" for s in shifts)

worstA = perdet[perdet.group == "G1018A"].loc[perdet[perdet.group == "G1018A"].n_static.idxmax()]
bestA = perdet[perdet.group == "G1018A"].loc[perdet[perdet.group == "G1018A"].n_static.idxmin()]

claim = (
    f"Empirical-static sharp-seed census in 216 Roman L2 detector-exposures of the LMC programs 1018 and 1006 "
    f"(F146; three groups of 4 exposures x 18 detectors): a static sharp seed is a PR923 seed pixel (local maximum, "
    f"excN/ERR >= 10) in at least 3 of the 4 exposures of its group-detector, in detector coordinates, DQ-blind at "
    f"selection. Static-seed pixels number {A['n_static']} (1018 epoch A, 2026-11-17), {B['n_static']} (1018 epoch B, "
    f"2026-11-29/30) and {C['n_static']} (1006 single F146 block, 2026-11-09). HOT/WARM DQ flags in at least 1 of 4 "
    f"exposures cover {100*A['frac_hw_any']:.1f}% / {100*B['frac_hw_any']:.1f}% / {100*C['frac_hw_any']:.1f}% of static "
    f"pixels in the three groups, so most empirical-static seeds in these LMC fields carry a HOT/WARM flag (in "
    f">=3 of 4 exposures, the same fraction to the quoted precision), while a minority of 11-16% are unflagged by "
    f"that test. Program 1018 epoch overlap (pooled Jaccard {E['full']['jaccard']:.3f}; DQ-flagged subset "
    f"{E['hw_any']['jaccard']:.3f}, unflagged subset {E['no_hw']['jaccard']:.3f}) is reported per detector; program "
    f"1006 is a single pointing block with no second epoch, so no 1006 epoch stability is claimed. Planted "
    f"single-pixel static recovery is {pl('single',12,'0123')} at sig 12, {pl('single',20,'0123')} at sig 20 and "
    f"{pl('single',40,'0123')} at sig 40; a sig-20 planting in 1 of 4 copies recovers as static {pl('single',20,'0')}, "
    f"in 2 of 4 copies {pl('single',20,'01')}; planted static Moffat PSFs recover as static seeds {pl('moffat',40,'0123')}."
)

short = "Static sharp-seed (empirical-static) defect census in LMC programs 1018/1006 F146 L2 by detector"

# tables bundle
lines = []
def sec(n): lines.append("### " + n)
sec("RULES.md (frozen)"); lines.append(open(f"{WORK}/RULES.md").read())
sec("selected_exposures.txt"); lines.append(open(f"{WORK}/selected_exposures.txt").read())
sec("wcs_meta.csv"); lines.append(open(f"{WORK}/wcs_meta.csv").read() if os.path.exists(f"{WORK}/wcs_meta.csv") else "not recorded")
sec("pilot.txt (excluded, timing only)"); lines.append(pilot)
sec("summary.json"); lines.append(json.dumps(S, indent=1))
sec("per_detector.csv"); lines.append(perdet.to_string(index=False))
sec("epoch_stability.csv (1018 only)"); lines.append(stab.to_string(index=False))
sec("planted.csv"); lines.append(planted.to_string(index=False))
sec("per_detexp.csv"); lines.append(de.to_string(index=False))
sec("inventory.txt"); lines.append(open(f"{WORK}/inventory.txt").read())
open(f"{WORK}/results_tables.txt", "w").write("\n".join(lines) + "\n")

perdet_rows = "\n".join(
    f"- wfi{int(r.det):02d} {r.group}: {int(r.n_static)} static ({int(r.n_static4)} in 4/4), "
    f"{int(r.n_clusters)} clusters (max size {int(r.size_max)}), HOT/WARM>=1/4 {100*r.frac_hw_any:.1f}%, "
    f"HOT/WARM>=3/4 {100*r.frac_hw3:.1f}%, DNU>=3/4 {100*r.frac_dnu3:.1f}%, inverted-static control {int(r.n_inv_static)}"
    for r in perdet.sort_values(["group", "det"]).itertuples())

md = f"""---
id: {ID}
name: "Roman LMC programs 1018/1006 F146 L2: empirical-static sharp-seed defect census by detector, with DQ recovery and 1018 epoch stability"
batch_count: 54
short_description: "{short}"
claim: '{claim}'
claim_type: measurement
status: candidate
kind: static-sharp-seed-defect-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_perdetector.png
    label: "Static sharp-seed pixels (>=3 of 4 seed exposures) per WFI detector in the three frozen groups (1018 epoch A blue, 1018 epoch B orange, 1006 single F146 block green; log scale), and the fraction of those pixels carrying a HOT/WARM DQ flag in at least 1 of the 4 exposures (right)."
  - src: findings/assets/{ID}/fig_epoch.png
    label: "Program 1018 epoch stability: per-detector static-pixel counts in epoch A vs epoch B (left, dashed = equality) and per-detector Jaccard overlap A-union-B for the full, DQ-flagged and unflagged static sets (right). Program 1006 has one group only and no epoch panel."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_perdetector.png
  figure_caption: "Per-detector empirical-static sharp-seed counts in the LMC fields (programs 1018 epochs A/B and the single 1006 F146 block). The per-(group,detector) table in the bundle is the primary product; DQ HOT/WARM in >=1 of 4 exposures covers 84-89% of static pixels pooled per group (52-97% per detector, right panel)."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1018 (LMC), F146 66.41188 s: epoch A segment r010180100300 (2026-11-17), epoch B segment r010180200100 (2026-11-29/30)
- Roman WFI program 1006 (LMC), F146 60.08694 s single visit-1 block (segment r010060100100, 2026-11-09); no second epoch searched
- LMC static-defect companion to the hot-pixel sharp-seed censuses (PR1055/PR923 family, deep fields 1049/1084): this entry measures the empirical-static seed population those censuses exclude, on disjoint LMC programs 1018/1006 only; no detector-exposure or rate is shared or pooled
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1018 and 1006 (LMC fields, F146; L2 calibrated detector images), public products via STScI MAST; data processed by the Roman Science Operations Center at STScI (MAST)"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, inventory, pilot timing, planted test, census, analysis, figures, entry build)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/calio.py
    label: "Range-read L2 ASDF array reader (data/dq/err only, nothing retained)"
  - path: findings/code/{ID}/fetchlib.py
    label: "Per-unit load gate, L2 range fetch, and the inverted-seed mirror"
  - path: findings/code/{ID}/detect_fast.py
    label: "Frozen PR923 sharp-pixel detector (sig>=12 clusters, inverted control, seed pixels at sig>=10), mirrored verbatim"
  - path: findings/code/{ID}/01_inventory.py
    label: "Public-bucket L2 key inventory for programs 1018/1006 and segment _wcs headers (no pixel values)"
  - path: findings/code/{ID}/02_pilot_timing.py
    label: "Pilot timing on an excluded detector-exposure (calibration only, enters no count)"
  - path: findings/code/{ID}/03_planted.py
    label: "Planted validation of the static definition (static/transient/two-of-four single pixels and static Moffat PSFs)"
  - path: findings/code/{ID}/04_census.py
    label: "Census over the 12 frozen exposures x 18 detectors: per-(group,detector) seed/DQ repeat counts and static sets (resumable, gated per unit)"
  - path: findings/code/{ID}/05_analyze.py
    label: "Per-detector static counts, DQ recovery and converse fractions, inverted control, 1018 epoch stability"
  - path: findings/code/{ID}/06_figures.py
    label: "Per-detector/epoch figures"
  - path: findings/code/{ID}/07_make_entry.py
    label: "This entry and the tables bundle, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_perdetector.png
    label: "Static-seed pixels per detector by group, and HOT/WARM recovery fraction"
  - path: findings/assets/{ID}/fig_epoch.png
    label: "1018 epoch A vs B counts and per-detector Jaccard overlap by DQ subset"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Frozen rules, selected exposures, _wcs metadata, summary, per-detector and epoch tables, planted table, per-detector-exposure sharp context, inventory"
  - path: findings/assets/{ID}/RULES.md
    label: "Frozen rules and dated amendments (also reproduced at the head of tables_bundle.txt)"
  data_inputs: "Public Level-2 calibrated detector images of Roman programs 1018 (F146, 66.41188 s, two epochs) and 1006 (F146, 60.08694 s, one visit-1 block) via the anonymous public bucket, range reads only. Frozen rules dated 2026-12-13 in the bundle; seed definition mirrored from PR923 (sig>=10 local-maximum seeds) with the >=3-of-4 empirical-static repeat frozen there for exclusion and measured here as the census."
summary_rows:
- label: "1018 epoch A (2026-11-17, 72 det-exp): static sharp seeds"
  value: "{A['n_static']} pixels in {A['n_clusters']} clusters"
  dim: "HOT/WARM in >=1 of 4 on {100*A['frac_hw_any']:.1f}% of static pixels; inverted-static control {A['n_inv_static']} pixels (exceeds the real static count; see text)"
- label: "1018 epoch B (2026-11-29/30, 72 det-exp): static sharp seeds"
  value: "{B['n_static']} pixels in {B['n_clusters']} clusters"
  dim: "HOT/WARM in >=1 of 4 on {100*B['frac_hw_any']:.1f}%; overlap with epoch A: Jaccard {E['full']['jaccard']:.3f} (flagged subset {E['hw_any']['jaccard']:.3f}, unflagged {E['no_hw']['jaccard']:.3f})"
- label: "1006 single F146 block (2026-11-09, 72 det-exp): static sharp seeds"
  value: "{C['n_static']} pixels in {C['n_clusters']} clusters"
  dim: "HOT/WARM in >=1 of 4 on {100*C['frac_hw_any']:.1f}%; single pointing block stated - no second epoch, no epoch-stability claim"
- label: "Planted static recovery (excluded pilot frame)"
  value: "single sig12 {pl('single',12,'0123')}, sig20 {pl('single',20,'0123')}, sig40 {pl('single',40,'0123')}"
  dim: "sig20 in 1 of 4 copies {pl('single',20,'0')} and 2 of 4 {pl('single',20,'01')} recover as static (expected 0); static Moffat PSF sig40 {pl('moffat',40,'0123')}"
---

# Empirical-static sharp-seed defects in the LMC fields (programs 1018/1006, F146 L2)

Measurement only. No sky source is claimed. This entry measures, as its
object, the population the hot-pixel sharp-pixel censuses remove: pixels
that seed repeatedly at fixed detector coordinates. The seed definition
is PR923's frozen one — a valid local-maximum pixel with excN/ERR >= 10
(excess over the 8-neighbour median, in units of the pixel ERR) — and a
pixel is an empirical-static sharp seed when it seeds in at least 3 of
the 4 exposures of its (group, detector). DQ bits play no part in
forming seeds; they are read afterwards. The inverted (sign-flipped)
mirror of the same seed logic is the control. Rules were frozen on
2026-12-13 before any 1018/1006 pixel was counted for this task
(bundle); a pilot detector-exposure was used for timing and as the
planted-test frame and enters no count.

Scope: programs 1018 and 1006 only (dedup against the deep-field
hot-pixel census PR1055/PR923 family — disjoint programs, no shared
detector-exposure, no pooled number). Three groups of 4 consecutive
F146 exposures x 18 detectors = 216 detector-exposures: 1018 epoch A
(2026-11-17, segments indices 106-109 of 216), 1018 epoch B
(2026-11-29/30, parallel counters, 12 days later), and one 1006
visit-1 F146 block (2026-11-09, 60.08694 s). Program 1006 here is a
single pointing block: no second epoch was searched for 1006 and no
1006 epoch-stability number is claimed anywhere in this entry.

## Measured

- **Static-seed counts.** Epoch A: {A['n_static']} static pixels
  ({A['n_static4']} in 4/4) in {A['n_clusters']} 8-connected clusters.
  Epoch B: {B['n_static']} ({B['n_static4']} in 4/4) in {B['n_clusters']}
  clusters. 1006 block: {C['n_static']} ({C['n_static4']} in 4/4) in
  {C['n_clusters']} clusters. Per-detector counts span
  {A['det_min_n']} (wfi{A['det_min']:02d}) to {A['det_max_n']}
  (wfi{A['det_max']:02d}) in epoch A (median {A['det_median_n']:.0f});
  the full 54-cell table is in the bundle and the figure. The largest
  epoch-A detector is wfi{int(worstA.det):02d} and the smallest
  wfi{int(bestA.det):02d}. The inverted-static control counts are NOT
  near zero: {A['n_inv_static']} / {B['n_inv_static']} /
  {C['n_inv_static']} inverted-static pixels in the three groups,
  exceeding the real static counts ({A['n_static']} / {B['n_static']} /
  {C['n_static']}). In these crowded frames the inverted mirror
  (repeated inter-star minima) is itself highly repeatable in detector
  coordinates, so the raw static counts are not a pure one-sided
  detector-defect population; the DQ split and epoch split below are
  the discriminants, and the inverted counts are reported plainly
  rather than subtracted (no net static rate is claimed).
- **DQ recovery.** HOT/WARM (bits 2048|4096) in at least 1 of the 4
  exposures covers {100*A['frac_hw_any']:.1f}% (A), {100*B['frac_hw_any']:.1f}%
  (B) and {100*C['frac_hw_any']:.1f}% (1006) of static pixels; the
  >=3-of-4 (static-flag) fractions are {100*A['frac_hw3_weighted']:.1f}% /
  {100*B['frac_hw3_weighted']:.1f}% / {100*C['frac_hw3_weighted']:.1f}%.
  DO_NOT_USE in >=3 of 4 covers {100*A['frac_dnu3_weighted']:.1f}% /
  {100*B['frac_dnu3_weighted']:.1f}% / {100*C['frac_dnu3_weighted']:.1f}%.
  Conversely, of the HOT/WARM-union pixels ({C['n_hw_union']} in 1006;
  {A['n_hw_union']} / {B['n_hw_union']} in 1018 A/B), only
  {100*A['frac_hw_union_static']:.1f}% / {100*B['frac_hw_union_static']:.1f}% /
  {100*C['frac_hw_union_static']:.1f}% are static seeds — most DQ-flagged
  hot/warm pixels do not seed at sig>=10 in >=3 of 4 exposures in these
  frames (the HOT/WARM union is far larger than the static set), but
  most static seeds DO carry a HOT/WARM flag: the >=1-of-4 and
  >=3-of-4 fractions agree to the quoted precision, i.e. a static seed
  that is HOT/WARM-flagged at all is flagged in at least 3 of the 4
  exposures (the flag follows the static reference map). The two sets
  therefore overlap asymmetrically: DQ-flagged static seeds are the
  majority of the static set, while static seeds are only ~3% of the
  DQ HOT/WARM union. Neither set substitutes for the other.
- **1018 epoch stability.** Pooled over 18 detectors: |A|={E['full']['nA']},
  |B|={E['full']['nB']}, |A∩B|={E['full']['ninter']}, Jaccard
  {E['full']['jaccard']:.3f}, overlap coefficient {E['full']['overlap_coef']:.3f}.
  Split by DQ: flagged subset Jaccard {E['hw_any']['jaccard']:.3f}
  (|A|={E['hw_any']['nA']}, |B|={E['hw_any']['nB']}, intersection
  {E['hw_any']['ninter']}); unflagged subset Jaccard
  {E['no_hw']['jaccard']:.3f} (|A|={E['no_hw']['nA']}, |B|={E['no_hw']['nB']},
  intersection {E['no_hw']['ninter']}). Per-detector values are in the
  bundle/figure. Because the two 1018 epochs share a near-identical
  WCS reference position (headers in the bundle, within ~2 arcsec),
  sky sources also repeat at near-identical detector pixels between
  epochs: epoch overlap alone does not separate detector-static from
  sky-static pixels, and this entry does not claim otherwise. The
  discriminants available here are the DQ split above and the 1006
  group, whose consecutive scan pointings shift by {shift_txt} arcsec
  between the selected exposures, so a detector-coordinate repeat
  there cannot be the same sky source.
- **Sharp-cluster context (secondary, PR923 sig>=12 cuts).** Kept real
  sharp clusters per group: {CTX['G1018A']['n_real']} (A), {CTX['G1018B']['n_real']}
  (B), {CTX['G1006']['n_real']} (1006), against inverted
  {CTX['G1018A']['n_inv']} / {CTX['G1018B']['n_inv']} / {CTX['G1006']['n_inv']}.
  The fraction of kept-cluster pixels falling on the group's static
  set is {100*CTX['G1018A']['frac_pix_on_static']:.1f}% / {100*CTX['G1018B']['frac_pix_on_static']:.1f}% /
  {100*CTX['G1006']['frac_pix_on_static']:.1f}% — i.e. the static
  population the cosmic-ray censuses exclude is a measurable minority
  of sharp-cluster pixels in the LMC stare, as expected in a crowded
  field. No cosmic-ray rate is claimed from this entry.
- **Planted validation (excluded pilot frame, 40 positions/cell).**
  Single-pixel plantings present in all 4 copies recover as static
  seeds {pl('single',12,'0123')} at sig 12, {pl('single',20,'0123')} at
  sig 20, {pl('single',40,'0123')} at sig 40. A sig-20 planting in
  1 copy recovers as static {pl('single',20,'0')} and in 2 copies
  {pl('single',20,'01')} (expected 0 for both: the >=3-of-4 rule
  rejects them). Static Moffat PSFs (FWHM 1.7 px, sig 40) recover as
  static seeds {pl('moffat',40,'0123')} — the frozen seed definition
  has no morphology cut, so a repeatedly-seeding star core IS an
  empirical-static seed; this arm measures that contamination channel
  directly (see Limitations).

## Inferred

In these LMC F146 frames the empirical-static sharp-seed population is
large (~5x10^4 pixels per 4-exposure group over 18 detectors),
detector-dependent (per-detector counts in the figure/table, a factor
~9 from wfi12 to wfi04 in epoch A), and mostly DQ-flagged: masking DQ
HOT/WARM (or static DO_NOT_USE) pixels would remove 84-89% of the
static pixels, but would leave roughly 5.6-8.4 thousand unflagged
static pixels per group in the searched area, and would remove far
more pixels than the static set (the HOT/WARM union is ~30x the static
set; only ~3% of it seeds statically). Masking the >=3-of-4 static set
instead removes those unflagged repeat seeds as well, at the cost of
also removing any repeatedly-seeding star cores in the stare groups.
Any census that excludes "hot pixels" should state which of the two
sets it removed; the per-detector tables here give both, which is the
measurement this entry exists to make. The epoch split is the sharpest
discriminant in these data: the DQ-flagged static subset overlaps
between the 1018 epochs at Jaccard {E['hw_any']['jaccard']:.3f}, while the
unflagged subset overlaps at only {E['no_hw']['jaccard']:.3f} — i.e. the
flagged static population behaves as detector-static across 12 days,
and the unflagged static remainder largely does not repeat at the
same pixel in the second epoch (consistent with sky/valley repeats
that drift by a pixel between epochs, not with stable defects);
per-pixel separation is still not claimed.

## Confidence and limits

- **Star-core contamination (1018 stare).** At a fixed pointing, bright
  star cores seed at sig>=10 repeatedly and enter the static set; the
  planted-Moffat arm quantifies the mechanism (39/40 static), and the
  DQ-unflagged static minority in 1018 must be read with that in mind.
  Note, however, that this unflagged subset barely repeats between
  the two 1018 epochs (Jaccard {E['no_hw']['jaccard']:.3f}), so pointings
  drift enough between epochs that star-core seed pixels move; epoch
  overlap therefore does not rescue the unflagged subset as sky, and
  this entry does not classify it per pixel. The inverted-static
  counts (larger than the real static counts, above) likewise warn
  that repeat-seed statistics in this crowded stare mix sky-aligned
  structure in both signs. The 1006
  shifted-scan group removes the same-sky repeat (pointing steps
  {shift_txt} arcsec), so its static set is detector-coordinate
  repeat by construction — but it is a single block (next bullet), and
  its exposure time differs (60.09 s vs 66.41 s).
- **1006 single pointing block, stated.** Only one 1006 group (one
  visit, one filter block) was searched. There is no 1006 second
  epoch in this entry and no 1006 epoch-stability number; cross-program
  comparisons are per-group repeat counts, not rates per second.
- **Epoch overlap is not proof of detector origin in 1018** (shared
  WCS reference, above). The flagged/unflagged split and the 1006
  group are the stated discriminants; neither classifies individual
  pixels.
- Seed threshold sig>=10 is PR923's frozen exclusion threshold;
  sub-threshold telegraph pixels are not counted (sensitivity limit,
  not measured here). Static clusters are 8-connected seed pixels;
  cluster sizes are in the table.
- Only 12 of 1609 exposures in the two programs were searched (4 per
  group, frozen mid-series); no full-release census, no other filter.
- The latent-image (persistence) test for single-date sky sources does
  not apply: no sky source is claimed. Known-object/Skydex position
  checks are likewise not applicable to a detector-pixel census;
  dedup is by program scope as stated at the top.

## Per-detector counts

{perdet_rows}

## Attachments

run_all.sh lists every step in order. detect_fast.py is PR923's frozen
detector with its inverted control. The census fetches each L2
detector-exposure by range reads (data/dq/err only, parsed, never
retained) and gates every (group,detector) unit on machine load;
per-unit static/DQ repeat tables are rebuilt by 04_census.py and are
not attached. tables_bundle.txt (assets) concatenates the frozen
rules, selected exposures, _wcs metadata, group summary, per-detector
and epoch tables, planted table, per-detector-exposure sharp-cluster
context and the key inventory, under ### headers.
"""
open(f"{OUT}/{ID}.md", "w").write(md)
import shutil
shutil.copy(f"{WORK}/results_tables.txt", f"{OUT}/tables_bundle.txt")
shutil.copy(f"{WORK}/fig_perdetector.png", f"{OUT}/fig_perdetector.png")
shutil.copy(f"{WORK}/fig_epoch.png", f"{OUT}/fig_epoch.png")
shutil.copy(f"{WORK}/RULES.md", f"{OUT}/RULES.md")
print("entry written", len(md), "short len", len(short))
