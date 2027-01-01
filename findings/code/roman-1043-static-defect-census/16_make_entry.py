import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import json, csv, collections
import numpy as np, pandas as pd

ID = "roman-1043-static-defect-census"
H = json.load(open("work/muse_1043hotpixels/headline.json"))
df = pd.read_csv("work/muse_1043hotpixels/per_detector.csv").sort_values("det")
plant = pd.read_csv("work/muse_1043hotpixels/planted.csv")
worst = df.loc[df.n_static.idxmax()]; best = df.loc[df.n_static.idxmin()]

def prow(cell):
    r = plant[plant.cell == cell]
    return r.iloc[0] if len(r) else None

ps = prow("static_strong"); pw_ = prow("static_weak"); pa = prow("epochE0_only")
pm = prow("moving"); pp = prow("psf_static"); pn = prow("negative_static")

def rec_list(r):
    return ",".join(str(int(getattr(r, f"rec_e{k}"))) for k in range(9))

plant_s = "; ".join([f"{r.cell}: per-exposure {rec_list(r)} of {int(r.n)}, static {int(r.n_static_or_invstatic)}/{int(r.n)}" for r in plant.itertuples() if r.cell != "negative_static"])
plant_s += f"; negative_static inverted-static {int(pn.n_static_or_invstatic)}/{int(pn.n)}"

# audit summary from inventory_all.csv (compact date x filter counts, main pointing)
inv_rows = list(csv.DictReader(open("work/muse_1043hotpixels/inventory_all.csv")))
dates = sorted(set(r["start"][:10] for r in inv_rows))
main_rows = [r for r in inv_rows if abs(float(r["target_ra"]) - 294.32) < 0.05]
audit_lines = [
    f"program 1043 L2 exposures in inventory: {len(inv_rows)} on {len(dates)} dates ({dates[0]} to {dates[-1]})",
    f"exposures at the main pointing (target within 0.05 deg of RA 294.32): {len(main_rows)}; "
    f"other exposures: {len(inv_rows) - len(main_rows)} (single stray F062 pointing)",
    "exposures per date x filter at the main pointing (only dates with any F158 shown in full in inventory_all.csv):",
]
cnt = collections.Counter((r["start"][:10], r["filt"]) for r in main_rows)
filts = ["F062", "F087", "F106", "F129", "F146", "F158", "F184", "F213"]
audit_lines.append("date " + " ".join(filts))
for d in dates:
    audit_lines.append(d + " " + " ".join(str(cnt.get((d, f), 0)) for f in filts))
audit_s = "\n".join(audit_lines)

claim = (
    f"Empirical-static sharp-seed defect census in 162 Roman L2 detector-exposures of program 1043 "
    f"(main pointing, F158, 66.41188 s; 9 exposures x 18 detectors in 3 epochs of 3 undithered repeats, DQ-blind frozen seed): "
    f"{H['n_static']} pixels seed in >=7 of 9 exposures of their detector "
    f"(detector {int(best.det):02d} lowest at {int(best.n_static)}, detector {int(worst.det):02d} highest at {int(worst.n_static)}; "
    f"median {H['perdet_median_static']:.0f} per detector; {H['n9']} seed in 9/9, {H['n8']} in exactly 8/9 and {H['n7']} in exactly 7/9), "
    f"of which {H['static_hw_any']} ({H['frac_static_hw_any']*100:.1f}%) carry a DQ HOT or WARM bit in >=1 of 9 exposures and "
    f"{H['static_neither']} carry neither; inverted-static control {H['inv_static']} pixels. "
    f"{H['rtn_candidates']} one-epoch-only pixels are labelled RTN-like candidates only, not established defects."
)

lines = []
def sec(n): lines.append("### " + n)
sec("headline.json"); lines.append(json.dumps(H, indent=2))
sec("per_detector.csv"); lines.append(df.to_string(index=False))
sec("planted.csv"); lines.append(plant.to_string(index=False))
sec("audit_summary.txt"); lines.append(audit_s)
sec("main_sample.csv"); lines.append(open("work/muse_1043hotpixels/main_sample.csv").read())
os.makedirs("work/muse_1043hotpixels/results", exist_ok=True)
open("work/muse_1043hotpixels/results/tables.txt", "w").write("\n".join(lines) + "\n")

series = ",".join([str([int(r.det), int(r.n_static)]) for r in df.itertuples()])
md = f"""---
id: {ID}
name: "Roman program 1043 (main pointing) L2: empirical-static hot/warm pixel census in F158"
short_description: "Empirical-static hot/warm pixel census in program 1043 main-pointing F158 detector images"
claim: '{claim}'
claim_type: measurement
status: candidate
kind: static-defect-pixel-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: data-plot
images:
  cutout: null
  cutouts:
  - src: findings/assets/{ID}/per_detector.webp
    label: "Per-detector counts in program 1043 F158 (9 exposures per detector, 3 epochs x 3 undithered repeats): DQ-blind empirical-static pixels (seed in >=7 of 9 exposures, detector coordinates) beside the DQ HOT union and DQ WARM union (>=1 of 9 exposures). Log scale. The per-detector table, not a pooled total, is the primary product."
  - src: findings/assets/{ID}/epoch_stability.webp
    label: "Persistence grades per detector: pixels seeding in 9/9, exactly 8/9 and exactly 7/9 exposures, RTN-like candidates only (seeded in repeats of one epoch only and never in the other two), with the inverted-static control marked. Log scale."
  crosshair: false
  fov_arcsec: null
  scale_label: "Detector-pixel census; no sky field of view"
  figure: findings/assets/{ID}/per_detector.webp
  figure_caption: "Empirical-static pixel counts against DQ HOT/WARM unions per WFI detector in the 9-exposure, 3-epoch program 1043 F158 sample. DQ recovery fractions per detector are in the attached tables."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1043 main pointing
summary_rows:
- label: "1043 F158 (162 det-exp): empirical-static pixels (>=7/9 DQ-blind seeds)"
  value: "{H['n_static']} pixels ({H['n9']} in 9/9, {H['n8']} in exactly 8/9, {H['n7']} in exactly 7/9)"
  dim: "per detector {H['perdet_min_static']} to {H['perdet_max_static']}, median {H['perdet_median_static']:.0f}; strong tier (median seed sig>=20) {H['n_strong']}, weak tier {H['n_weak']}; sensitivity >=6/9 {H['n_ge6']}, >=8/9 {H['n_ge8']}"
- label: "DQ HOT/WARM recovery of empirical-static pixels"
  value: "{H['static_hw_any']} of {H['n_static']} ({H['frac_static_hw_any']*100:.1f}%) HOT|WARM in >=1/9"
  dim: "HOT any {H['static_hot_any']}, WARM any {H['static_warm_any']}, neither {H['static_neither']}; majority >=5/9 HOT {H['static_hot_maj5']}, WARM {H['static_warm_maj5']}"
- label: "RTN-like candidates only (repeats of one epoch only, absent in the other two)"
  value: "{H['rtn_candidates']} candidate pixels"
  dim: "labelled candidates only, not established defects; contrast k=2 split across epochs {H['pat_split2']} pixels"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1043 (main pointing, F158; L2 calibrated detector images roman/data SCI, roman/err, roman/dq); data processed by the Roman Science Operations Center at STScI (MAST)."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1043 main pointing (L2 _cal.asdf detector images)
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "1043 F158 empirical-static pixels: {H['n_static']} total, {H['frac_static_hw_any']*100:.1f}% DQ HOT/WARM recovered"
  plot:
    mode: scatter
    x_label: WFI detector number
    y_label: Empirical-static pixels (>=7/9 seeds)
    series: [{{"label":"1043 F158 empirical-static","points":[{series}]}}]
reproduce:
  command: "See attached code bundle and run_all.sh. Inventory re-lists the public 1043 L2 bucket (719 exposures) and reads every wfi01 _wcs.asdf header to audit the repeat structure; the frozen selection is then applied procedurally (01_select.py asserts the exact 9 exposures). Planted validation and census fetch each _cal.asdf by ASDF range reads (full-download fallback, file deleted after parsing), gate on machine load (wait at >=40, never start at >=48), 1 worker, and rebuild the per-detector npz tables, which are not attached because the scripts rebuild them from the public products."
  files:
  - path: findings/code/{ID}/run_all.sh
    label: attached file run_all.sh
  - path: findings/code/{ID}/RULES.md
    label: attached file RULES.md
  - path: findings/code/{ID}/seedlib.py
    label: attached file seedlib.py
  - path: findings/code/{ID}/00_inventory.py
    label: attached file 00_inventory.py
  - path: findings/code/{ID}/01_select.py
    label: attached file 01_select.py
  - path: findings/code/{ID}/07_planted.py
    label: attached file 07_planted.py
  - path: findings/code/{ID}/11_census.py
    label: attached file 11_census.py
  - path: findings/code/{ID}/12_analyze.py
    label: attached file 12_analyze.py
  - path: findings/code/{ID}/15_figs.py
    label: attached file 15_figs.py
  - path: findings/code/{ID}/16_make_entry.py
    label: attached file 16_make_entry.py
  - path: findings/code/{ID}/tables.txt
    label: attached tables bundle (headline, per-detector, planted, audit and main-sample tables)
---

## What was measured

This entry is a detector-pixel census, not a sky-source claim. It mirrors the frozen DQ-blind sharp-seed empirical-static definition of the hotpix deep-fields census (PR1055) as implemented for the Kepler tile (PR1410; the same seed statistic the PR923 deep-fields cosmic-ray census uses as a static exclusion) and applies it only to the program 1043 main pointing, F158, 66.41188 s. A seed pixel is a valid pixel (finite SCI and ERR, ERR>0, 2 px border excluded) that is a 3x3 local maximum with (SCI - median of its 8 neighbours)/ERR >= 10. No DQ bit plays any part in forming seeds or the static set; DQ is read afterwards. An empirical-static pixel seeds in at least 7 of the 9 sample exposures of its detector, in detector coordinates. Secondary tiers frozen in RULES.md before counting split the static set by median seed significance over its seeded exposures (strong tier >=20, weak tier 10-20) and by epoch pattern. Pixels seeding in the repeats of one epoch only and never in the other two epochs are reported as RTN-like candidates only; that label is a candidate classification from a 9-exposure pattern, not an established defect identification.

Scope and audit: program 1043 contains 719 L2 exposures on 17 dates in this release (12942 _cal.asdf files), all but one stray F062 exposure at the same main pointing (target RA 294.317-294.321, Dec +46.384-46.388). Per epoch-filter there are 4 undithered repeats: target positions within a group agree to about 0.1 arcsec, so repeats land on the same detector pixel and within-epoch repetition alone cannot separate a defect from a star. The sky discriminant is cross-epoch: the three sample epochs (2026-09-20, 2026-10-23, 2026-11-15; baselines 33.5 d and 22.4 d) have pa_v3 roll angles 276.6, 250.9 and 228.1 deg from the wfi01 headers, and the first epoch target is offset by about (15, 14) arcsec from the other two, so a sky source sits at very different detector pixels in different epochs (except near the rotation centre) while a detector defect repeats in detector coordinates. The frozen sample is F158 repeats _0002-_0004 of each epoch (9 exposures x 18 detectors = 162 detector-exposures); sequence _0001 was excluded blind in every epoch as a first exposure (first exposures of some visits are trailed in this release, and a sibling catalogue audit found the 2026-09-20 _0001 frames defective under catalogue cuts). The other 14 dates, other filters and the stray pointing are not searched, and no full-program count is claimed.

## Per-detector empirical-static counts and DQ recovery

Pooled over 18 detectors: {H['n_static']} empirical-static pixels ({H['n9']} seeding in 9/9 exposures, {H['n8']} in exactly 8/9, {H['n7']} in exactly 7/9; sensitivity counts: >=6/9 {H['n_ge6']}, >=8/9 {H['n_ge8']}), of which {H['n_strong']} are strong tier and {H['n_weak']} weak tier. Per detector the counts run from detector {int(best.det):02d} at {int(best.n_static)} to detector {int(worst.det):02d} at {int(worst.n_static)} (median {H['perdet_median_static']:.0f} per detector; full table attached). Detector-to-detector scatter is large compared with any pooled reading, so the per-detector table is the product for a single-detector number.

DQ recovery (HOT bit 2048, WARM bit 4096, read after blind selection): {H['static_hw_any']} of {H['n_static']} empirical-static pixels ({H['frac_static_hw_any']*100:.1f}%) carry HOT or WARM in at least 1 of their detector's 9 exposures (HOT any {H['static_hot_any']}, WARM any {H['static_warm_any']}); {H['static_neither']} carry neither bit in any exposure. At the majority level (bit in >=5/9 exposures): HOT {H['static_hot_maj5']}, WARM {H['static_warm_maj5']}; at >=7/9: HOT {H['static_hot_maj7']}, WARM {H['static_warm_maj7']}. Conversely, of the {H['hot_union']} pixels ever flagged HOT in their detector's 9 exposures, {H['hot_union_static']} ({H['frac_hotunion_static']*100:.1f}%) are empirical-static; of {H['warm_union']} ever-WARM pixels, {H['warm_union_static']} ({H['frac_warmunion_static']*100:.1f}%) are empirical-static. The two directions answer different questions (does the DQ map already know about the empirical repeaters, and does the repeat statistic find the DQ-flagged pixels), and both confusion counts are in the attached table per detector. The inverted-image control through the identical repeat logic gives {H['inv_static']} inverted-static pixels ({H['inv_n9']} in 9/9), the symmetric-noise expectation against which the real static count should be read.

## Comparison with PR1055 and PR1410 (labelled, not pooled)

PR1055 (`roman-wfi-static-defect-pixel-census`, deep fields 1084 F158 294 s x3 dates + 1049 F158 60 s x3 dates, 108 detector-exposures, 6 exposures per detector) reported, in its published claim: 6,045 pixels seed-positive in >=5 of 6 exposures (4,293 HOT-tier median sig>=20, 1,752 WARM-tier sig 10-20), 0.002% of detector pixels; DQ static HOT/WARM recovery of empirical-static pixels 94.3% (any of HOT/WARM/DNU static 99.9%), and 99.6% of static DQ HOT/WARM pixels not empirical-static at its sig>=10 sharp-seed definition (that definition also carries neighbour-ratio and 3x3-sum morphology cuts). PR1410 (`roman-1087-kepler-static-defect-census`, program 1087 F146 28.46223 s, 4 exposures per detector, >=3/4 rule, seed identical to the one used here) reported: 33,375 empirical-static pixels (31,698 in 4/4, 1,677 in exactly 3/4; per detector 363 to 6,152, median 1,544), of which 32,980 (98.8%) carry a DQ HOT or WARM bit in >=1/4 exposures and 395 carry neither; inverted-static control 1,659 pixels. Those numbers use their own persistence rules, filters, exposure times and programs; they are quoted here only as the published references. The present entry uses the proportionate >=7/9 rule on 9 exposures of a disjoint program (1043 main pointing, F158) and claims no pooled rate or count with PR1055 or PR1410.

## Epoch stability

Seeded in the repeats of all three epochs (at least one seed per epoch) is automatic for k>=7 (at most 3 seeds per epoch), so cross-epoch presence alone is not the stability product; the informative split is 9/9 versus exactly 8/9 versus exactly 7/9 ({H['n9']} / {H['n8']} / {H['n7']}), given per detector in the table. At the 2-of-3-repeats-per-epoch level: pixels seeding >=2/3 in epoch E0: {H['epochE0_2of3']}; E1: {H['epochE1_2of3']}; E2: {H['epochE2_2of3']}; >=2/3 in all three epochs: {H['all3_2of3']}; union: {H['union_2of3']}; all-three Jaccard {H['jaccard_2of3_all']:.3f}. The remaining repeat patterns (full (n0,n1,n2) cross-tab for k>=2 pixels rebuilt by 12_analyze.py) include the one-epoch-only patterns totalling {H['rtn_candidates']} pixels and the k=2 patterns split across two epochs totalling {H['pat_split2']} pixels. Those one-epoch-only pixels are RTN-like candidates only: with undithered repeats, a one-epoch pattern can also be produced by a star core or flat feature that sits on the same detector pixel for that epoch's three repeats (the roll change between epochs protects the cross-epoch static set, not the within-epoch patterns), and no defect claim is made for any individual candidate. Their coordinates and DQ counts are rebuilt by 12_analyze.py and are not attached as a row dump.

## Planted validation

On wfi01 real frames (all 9 exposures, 40 quiet positions per cell chosen seed-free and HOT/WARM-free in every baseline frame): {plant_s}. In words: a static single pixel at sig 30 is recovered as a seed in every planted exposure and classified empirical-static {int(ps.n_static_or_invstatic)}/40; at sig 12 the same holds for {int(pw_.n_static_or_invstatic)}/40 (the seed floor is sig 10, so the weak tier is threshold-sensitive by construction); a pixel planted only in epoch E0 is classified RTN-like-pattern {int(pa.n_rtn_like)}/40 and static {int(pa.n_static_or_invstatic)}/40, as designed; a pixel moving (+5,+5) px per exposure is static at its nominal pixel {int(pm.n_static_or_invstatic)}/40; a static Moffat PSF (FWHM 1.7 px, peak sig 30) seeds/static outcome is {int(pp.n_static_or_invstatic)}/40 static (reported as measured; a PSF core that seeds at the same detector pixel in >=7 exposures would enter the static set, which bounds the star-core contamination channel for cross-epoch repeats); negative static pixels appear in the inverted arm only ({int(pn.n_static_or_invstatic)}/{int(pn.n)} inverted-static). Planted recovery is reported separately and is not folded into any census count.

## Limitations and what was not done

- Empirical-static is a repeat statistic under frozen cuts, not a physical defect catalogue. Pixels seeding below sig 10, broadband warm pixels without a sharp neighbour excess, and defects present in only one epoch are missed by construction; the weak tier (median sig 10-20) is the threshold-sensitive part of the count.
- Undithered repeats: a star sits on the same detector pixel in all 3 repeats of an epoch. Cross-epoch static pixels (k>=7) are protected by the 23-26 deg roll changes between epochs and the epoch-E0 pointing offset, except near the rotation centre and by chance alignments; the one-epoch-only RTN-like candidates have no such protection within a single epoch and are labelled candidates only for that reason. No per-pixel sky veto was applied, by the frozen DQ-blind design.
- Only 9 exposures (3 epochs, 56 d span) of 719 in program 1043, one filter and exposure time (F158, 66.41188 s), main pointing only. No full-release static-defect rate, no other program, filter or readout is claimed, and no count is pooled with PR1055 (deep fields), PR1410 (1087) or any other program.
- Sequence _0001 repeats are excluded in every epoch (first-exposure caveat in RULES.md); defects appearing only in first exposures are not measured.
- Latent-image (persistence) test for single-date sky sources is not applicable: no sky source is claimed. Skydex position matching and known-object checks are likewise not applicable to detector coordinates; deduplication against PR1055/PR1410 is by program scope as stated above.
- Not checked: behaviour in the remaining 710 program-1043 exposures, any time evolution beyond the three epochs, and sub-threshold (sig<10) telegraph behaviour. RTN-like candidates were not followed up pixel-by-pixel beyond the frozen pattern and DQ counts.

## Attachments

run_all.sh lists every step in order. seedlib.py is the frozen DQ-blind seed detector (real and inverted arms). 00_inventory.py re-lists the public bucket and reads every wfi01 header (the repeat-structure audit). 01_select.py applies the frozen selection to that audit table and asserts the exact 9 exposures. 07_planted.py is the injection test. 11_census.py fetches L2 arrays by ASDF range reads, gates on load, and writes per-detector-exposure seed/DQ-bit tables. 12_analyze.py builds the per-detector static sets, DQ confusion counts, epoch patterns and candidate lists. 15_figs.py makes the figures. 16_make_entry.py regenerates this entry and tables.txt from the csv/json products (this file). tables.txt bundles the headline, per-detector, planted, audit-summary and main-sample tables with ### headers; bulky per-pixel row dumps (static pixels, RTN-like candidates) are rebuilt by 12_analyze.py and are not attached.
"""
os.makedirs(f"skydex/muse_1043hotpixels/{ID}", exist_ok=True)
open(f"skydex/muse_1043hotpixels/{ID}/{ID}.md", "w").write(md)
import shutil; shutil.copy("work/muse_1043hotpixels/results/tables.txt", f"skydex/muse_1043hotpixels/{ID}/tables.txt")
print("entry written", len(md)); print(claim)
