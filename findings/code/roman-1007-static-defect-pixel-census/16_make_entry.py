import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import json
import numpy as np, pandas as pd

ID = "roman-1007-static-defect-pixel-census"
H = json.load(open("work/muse_1007hotpixels/headline.json"))
df = pd.read_csv("work/muse_1007hotpixels/per_detector.csv").sort_values("det")
perpoint = pd.read_csv("work/muse_1007hotpixels/per_pointing.csv")
perfilt = pd.read_csv("work/muse_1007hotpixels/per_filter.csv")
plant = pd.read_csv("work/muse_1007hotpixels/planted.csv")
inv = open("work/muse_1007hotpixels/inventory.txt").read().strip()
worst = df.loc[df.n_static_instances.idxmax()]; best = df.loc[df.n_static_instances.idxmin()]

def prow(cell):
    r = plant[plant.cell == cell]
    return r.iloc[0] if len(r) else None

ps = prow("static_strong"); pw_ = prow("static_weak"); pa = prow("firsthalf_only")
pm = prow("moving"); pp = prow("psf_static"); pn = prow("negative_static")
plant_s = "; ".join([f"{r.cell}: per-repeat {int(r.rec_e0)},{int(r.rec_e1)},{int(r.rec_e2)},{int(r.rec_e3)} of {int(r.n)}, static {int(r.n_static_or_invstatic)}/{int(r.n)}" for r in plant.itertuples() if r.cell != "negative_static"])
plant_s += f"; negative_static inverted-static {int(pn.n_static_or_invstatic)}/{int(pn.n)}"

pp_rows = "; ".join([f"pointing {int(r.pointing):02d}: {int(r.n_static_instances)} cell-instances, {int(r.unique_static)} unique detector pixels" for r in perpoint.itertuples()])
pf_rows = "; ".join([f"{r.filt}: {int(r.n_static_instances)} cell-instances, {int(r.unique_static)} unique detector pixels" for r in perfilt.itertuples()])
inv_rows = "; ".join([f"{r.filt}: static {int(r.n_static_instances)} against inverted-static {int(r.inv_static)}" for r in perfilt.itertuples()])

claim = (
    f"Empirical-static sharp-seed defect census in 288 Roman L2 detector-exposures of program 1007 "
    f"(Gaia23dbg field, 2026-11-14/15; 2 pointings x 2 filters x 4 subpixel repeats x 18 detectors, DQ-blind frozen seed): "
    f"{H['n_static_instances']} cell-instance pixels seed in >=3 of the 4 repeats of their (pointing, filter, detector) cell "
    f"(detector {int(best.det):02d} lowest at {int(best.n_static_instances)}, detector {int(worst.det):02d} highest at {int(worst.n_static_instances)} cell-instances; "
    f"median {H['perdet_median_instances']:.0f} per detector; {H['n4']} in 4/4 and {H['n3']} in exactly 3/4 repeats), "
    f"{H['unique_static']} unique detector pixels static in at least one cell, of which {H['unique_both_pointings']} are static at both pointings and {H['unique_both_filters']} in both filters. "
    f"Of the cell-instances, {H['static_hw_any']} ({H['frac_static_hw_any']*100:.1f}%) carry a DQ HOT or WARM bit in >=1 of their cell repeats and {H['static_neither']} carry neither; inverted-static control {H['inv_static']} cell-instances. "
    f"{H['halfpattern_candidates']} half-pattern pixels are labelled candidates only, not established defects."
)

lines = []
def sec(n): lines.append("### " + n)
sec("headline.json"); lines.append(json.dumps(H, indent=2))
sec("per_detector.csv"); lines.append(df.to_string(index=False))
sec("per_pointing.csv"); lines.append(perpoint.to_string(index=False))
sec("per_filter.csv"); lines.append(perfilt.to_string(index=False))
sec("planted.csv"); lines.append(plant.to_string(index=False))
sec("inventory.txt"); lines.append(inv)
sec("main_sample.csv"); lines.append(open("work/muse_1007hotpixels/main_sample.csv").read())
os.makedirs("work/muse_1007hotpixels/results", exist_ok=True)
open("work/muse_1007hotpixels/results/tables.txt", "w").write("\n".join(lines) + "\n")

series = ",".join([str([int(r.det), int(r.n_static_instances)]) for r in df.itertuples()])
md = f"""---
id: {ID}
name: "Roman program 1007 L2: empirical-static hot/warm pixel census (2 pointings, F062/F146)"
short_description: "Empirical-static hot/warm pixel census in program 1007 L2 detector images"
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
    label: "Per-detector counts in program 1007 (2 pointings x 2 filters, 4 repeats per cell): DQ-blind empirical-static cell-instances (seed in >=3 of the 4 repeats of a (pointing, filter, detector) cell) beside unique detector pixels static in at least one cell, with the inverted-static control marked. Log scale. The per-detector table, not a pooled total, is the primary product."
  - src: findings/assets/{ID}/per_group.webp
    label: "Persistence grades by (pointing, filter) group: cell-instances seeding in 4/4 repeats, exactly 3/4, half-pattern candidates only (seeded in repeats 1-2 only or 3-4 only), and the inverted-static control. Log scale."
  crosshair: false
  fov_arcsec: null
  scale_label: "Detector-pixel census; no sky field of view"
  figure: findings/assets/{ID}/per_detector.webp
  figure_caption: "Empirical-static pixel counts per WFI detector in the 72-cell program 1007 sample. DQ recovery fractions per detector are in the attached tables."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1007
summary_rows:
- label: "1007 (288 det-exp, 72 cells): empirical-static cell-instances (>=3/4 DQ-blind seeds)"
  value: "{H['n_static_instances']} cell-instances ({H['n4']} in 4/4, {H['n3']} in exactly 3/4)"
  dim: "per detector {H['perdet_min_instances']} to {H['perdet_max_instances']} cell-instances, median {H['perdet_median_instances']:.0f}; {H['unique_static']} unique detector pixels; strong tier (median seed sig>=20) {H['n_strong']}, weak tier {H['n_weak']}"
- label: "DQ HOT/WARM recovery of empirical-static cell-instances"
  value: "{H['static_hw_any']} of {H['n_static_instances']} ({H['frac_static_hw_any']*100:.1f}%) HOT|WARM in >=1/4 repeats"
  dim: "HOT any {H['static_hot_any']}, WARM any {H['static_warm_any']}, neither {H['static_neither']}; majority (>=3/4) HOT {H['static_hot_maj']}, WARM {H['static_warm_maj']}"
- label: "Cross-cell persistence and half-pattern candidates only"
  value: "{H['unique_both_pointings']} unique pixels static at both pointings; {H['unique_both_filters']} in both filters"
  dim: "half-pattern candidates only (k=2, repeats 1-2 only or 3-4 only): {H['halfpattern_candidates']} cell-instances, labelled candidates only, not established defects"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1007 (Gaia23dbg field, F062 and F146; L2 calibrated detector images roman/data SCI, roman/err, roman/dq); data processed by the Roman Science Operations Center at STScI (MAST)."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1007 (L2 _cal.asdf detector images)
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "1007 empirical-static pixels: {H['n_static_instances']} cell-instances, {H['frac_static_hw_any']*100:.1f}% DQ HOT/WARM recovered"
  plot:
    mode: scatter
    x_label: WFI detector number
    y_label: Empirical-static cell-instances (>=3/4 seeds)
    series: [{{"label":"1007 empirical-static cell-instances","points":[{series}]}}]
reproduce:
  command: "See attached code bundle and run_all.sh. Inventory re-lists the public 1007 L2 bucket, clusters the 136 visit centres into 17 pointings from wcs headers and applies the frozen procedural selection; planted validation and census fetch each _cal.asdf by ASDF range reads (full-download fallback, file deleted after parsing), gate on machine load (wait at >=40, never start at >=48), 1 worker, and rebuild the per-detector-exposure npz tables, which are not attached because the scripts rebuild them from the public products."
  files:
  - path: findings/code/{ID}/run_all.sh
    label: attached file run_all.sh
  - path: findings/code/{ID}/RULES.md
    label: attached file RULES.md
  - path: findings/code/{ID}/seedlib.py
    label: attached file seedlib.py
  - path: findings/code/{ID}/00_inventory.py
    label: attached file 00_inventory.py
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
    label: attached tables bundle (headline, per-detector, per-pointing, per-filter, planted, inventory and main-sample tables)
---

## What was measured

This entry is a detector-pixel census, not a sky-source claim. It mirrors the frozen DQ-blind sharp-seed empirical-static definition of the hotpix deep-fields census (PR1055; the same seed statistic the PR923 deep-fields cosmic-ray census uses as a static exclusion), as proportionately applied to 4 exposures by the program-1087 Kepler census, and applies it only to program 1007. A seed pixel is a valid pixel (finite SCI and ERR, ERR>0, 2 px border excluded) that is a 3x3 local maximum with (SCI - median of its 8 neighbours)/ERR >= 10. No DQ bit plays any part in forming seeds or the static set; DQ is read afterwards. Program 1007 has no epoch pair: each (pointing, filter) visit has 4 subpixel repeats (~80 s apart, centre offsets at most 0.126 arcsec), so the frozen repeat unit here is the cell (pointing, filter, detector), and an empirical-static pixel seeds in at least 3 of the 4 repeats of its cell, in detector coordinates. Secondary tiers frozen in RULES.md before counting split the static set by median seed significance over its seeded repeats (strong tier >=20, weak tier 10-20). Pixels seeding in exactly one half of a cell (repeats 1-2 only, or 3-4 only) are reported as half-pattern candidates only; that label is a candidate classification from a 4-repeat pattern minutes apart, not an established defect identification and not an RTN claim.

Audit before freezing (metadata only: bucket listing plus wcs headers, no SCI pixel read; RULES.md frozen 2026-12-14 before any census counting). Program 1007 contains 544 exposures (136 visits x 4 repeats, 8 filters) whose wcs-target centres cluster into 17 pointings (8 visits each). The pointing instances overlap heavily and in three distinct ways, all measured in the audit: neighbouring pointing centres are as close as 57 arcsec, so the mosaic stacks almost the same sky at detector shifts of hundreds of pixels; the same named pointing in different filters has centres spread by a median of 4.32 arcsec (max 7.75 arcsec, tens of detector pixels); and the 4 repeats inside one cell are offset by at most 0.126 arcsec (about 1 pixel). The frozen definition therefore keeps three aggregation levels separate everywhere below: cell-instances (a detector pixel static in m searched cells counts m times), unique detector pixels, and cross-cell persistence (static at both pointings, or in both filters). A sky source can plausibly seed at the same detector pixel inside one cell (repeats ~1 pixel apart; the planted PSF arm below measures that channel); it cannot plausibly do so across a 57-arcsec pointing shift or a several-arcsec filter shift, which is why cross-cell persistence is reported as its own aggregate rather than folded into the primary per-cell count. The sample is procedural, fixed before counting: pointings 0 and 16 of the sorted centroids, filters F062 (66.41188 s) and F146 (60.08694 s), all 18 detectors, repeats _0001 to _0004: 16 exposures, 288 detector-exposures, 72 cells. This claims no full-program (17 pointings x 8 filters) census.

## Per-detector, per-pointing and per-filter counts and DQ recovery

Pooled over the 72 cells: {H['n_static_instances']} empirical-static cell-instances ({H['n4']} seeding in 4/4 repeats, {H['n3']} in exactly 3/4), of which {H['n_strong']} are strong tier and {H['n_weak']} weak tier; {H['unique_static']} unique detector pixels are static in at least one cell, {H['unique_ge2cells']} in at least two cells. Per detector the cell-instance counts run from detector {int(best.det):02d} at {int(best.n_static_instances)} to detector {int(worst.det):02d} at {int(worst.n_static_instances)} (median {H['perdet_median_instances']:.0f} per detector; unique pixels per detector {H['perdet_min_unique']} to {H['perdet_max_unique']}, median {H['perdet_median_unique']:.0f}; full table attached). By pointing: {pp_rows}. By filter: {pf_rows}. Detector-to-detector scatter is the product, so the per-detector table is given in full and no pooled rate is a headline.

DQ recovery (HOT bit 2048, WARM bit 4096, read after blind selection, per cell over its 4 repeats): {H['static_hw_any']} of {H['n_static_instances']} cell-instances ({H['frac_static_hw_any']*100:.1f}%) carry HOT or WARM in at least 1 repeat (HOT any {H['static_hot_any']}, WARM any {H['static_warm_any']}); {H['static_neither']} carry neither bit in any repeat of their cell. At majority level (bit in >=3/4 repeats): HOT {H['static_hot_maj']}, WARM {H['static_warm_maj']}; DO_NOT_USE (bit 1) any {H['static_dnu_any']}, majority {H['static_dnu_maj']}. Conversely, of the {H['hot_union_instances']} cell-HOT-union pixel-instances, {H['hot_union_static']} ({H['frac_hotunion_static']*100:.1f}%) are empirical-static; of {H['warm_union_instances']} cell-WARM-union instances, {H['warm_union_static']} ({H['frac_warmunion_static']*100:.1f}%) are empirical-static. The two directions answer different questions (does the DQ map already know about the empirical repeaters, and does the repeat statistic find the DQ-flagged pixels), and both confusion counts are in the attached tables per detector and per cell. The inverted-image control through the identical repeat logic gives {H['inv_static']} inverted-static cell-instances ({H['inv_n4']} in 4/4), the symmetric-noise expectation against which the real static count should be read. By filter that control is not symmetric in this program: {inv_rows}. The F146 inverted-static excess is concentrated in particular detectors (largest in the per-cell table at detectors 07, 18 and 14, at both pointings) and its cause was not identified; no post-hoc cut was applied to remove it, and the F146 real static count must be read against its own inverted control, not against the F062 one. In F062 the real static count exceeds its inverted control fivefold; pooled over both filters the two counts are comparable, which is why per-filter tables are attached and no pooled excess is claimed.

## Cross-cell persistence and half-pattern candidates

Of the {H['unique_static']} unique static detector pixels, {H['unique_both_pointings']} are empirical-static at both searched pointings (in at least one filter at each) and {H['unique_both_filters']} are static in both filters (at at least one pointing); {H['unique_ge2cells']} are static in at least two of the four (pointing, filter) cells of their detector. Given the audit shifts (57 arcsec minimum between pointings, median 4.32 arcsec between filters at one pointing), cross-pointing persistence at one detector pixel cannot be a repeated sky source; it is the detector-fixed subset of the census, reported as a count aggregate only (per-pixel identities are rebuilt by 12_analyze.py and are not attached). Separately, {H['halfpattern_candidates']} cell-instances seed in exactly one half of their cell (k=2, repeats 1-2 only or 3-4 only), against {H['k2']} cell-instances with k=2 in any pattern. Those half-pattern pixels are candidates only: inside one cell the repeats are ~80 s apart and ~1 pixel apart, so a (12|34) pattern can also be a near-repeat sky or flat feature, and no defect claim is made for any individual candidate.

## Comparison with PR1055 (labelled, not pooled)

PR1055 (`roman-wfi-static-defect-pixel-census`, deep fields 1084 F158 294 s x3 dates + 1049 F158 60 s x3 dates, 108 detector-exposures, 6 exposures per detector) reported, in its published claim: 6,045 pixels seed-positive in >=5 of 6 exposures (4,293 HOT-tier median sig>=20, 1,752 WARM-tier sig 10-20), 0.002% of detector pixels; DQ static HOT/WARM recovery of empirical-static pixels 94.3% (any of HOT/WARM/DNU static 99.9%), and 99.6% of static DQ HOT/WARM pixels not empirical-static at the same sig>=10 sharp-seed definition. Those numbers use >=5-of-6 persistence, F158 deep-field exposures of 60-294 s, and PR1055 own DQ-static definitions; they are quoted here only as the published deep-field reference. The present entry uses the proportionate >=3-of-4 rule inside (pointing, filter, detector) cells of a disjoint program (1007 F062/F146, 60-66 s) and claims no pooled rate or count with PR1055 or with the 1087 census. Dedup note: the sibling cosmic-ray census of this same program (muse_1007cosmic) used overlapping procedural cells to measure a cosmic-ray rate with this same seed statistic as a static EXCLUSION on odd detectors; that entry does not report static counts, tiers, cross-cell persistence or DQ recovery, which are the observables here, and it did not search all 18 detectors.

## Planted validation

On wfi01 real frames of cell p00 F062 (all 4 repeats, 40 quiet positions per cell chosen seed-free and HOT/WARM-free in every baseline frame): {plant_s}. In words: a static single pixel at sig 30 is recovered as a seed in every planted repeat and classified empirical-static {int(ps.n_static_or_invstatic)}/40; at sig 12 the same holds for {int(pw_.n_static_or_invstatic)}/40 (the seed floor is sig 10, so the weak tier is threshold-sensitive by construction); a pixel planted only in repeats 1-2 is classified half-pattern {int(pa.n_halfpattern)}/40 and static {int(pa.n_static_or_invstatic)}/40, as designed; a pixel moving (+5,+5) px per repeat is static at its nominal pixel {int(pm.n_static_or_invstatic)}/40; a static Moffat PSF (FWHM 1.7 px, peak sig 30) seeds/static outcome is {int(pp.n_static_or_invstatic)}/40 static (reported as measured; a PSF core that seeds at the same detector pixel in >=3 repeats would enter the static set, which bounds the star-core contamination channel for within-cell repeats); negative static pixels appear in the inverted arm only ({int(pn.n_static_or_invstatic)}/40 inverted-static, {int(pn.rec_e0)} real seeds in repeat 1). Planted recovery is reported separately and is not folded into any census count.

## Limitations and what was not done

- Empirical-static is a repeat statistic under frozen cuts, not a physical defect catalogue. Pixels seeding below sig 10, broadband warm pixels without a sharp neighbour excess, and defects present in only one cell are missed by construction; the weak tier (median sig 10-20) is the threshold-sensitive part of the count.
- Inverted-control asymmetry: in F146 the inverted-static control exceeds the real static count (per-filter numbers in the counts section), concentrated in detectors 07, 18 and 14 at both pointings; in F062 the real count exceeds its control fivefold. The cause of the F146 inverted excess was not identified and no cut was changed because of it. The census is therefore reported as counts against filter-matched controls, not as a single pooled defect excess.
- Star-core contamination inside a cell: repeats are ~1 pixel apart, so a bright source whose core pixel seeds in >=3 repeats at the same detector pixel enters that cell static set (planted PSF arm above). The cross-pointing and cross-filter unique-pixel aggregates are the sky-discriminating subsets; the primary per-cell count has no such protection and no per-pixel sky veto was applied, by the frozen DQ-blind design. Program 1007 is a crowded Galactic-plane field, so this channel is not negligible a priori; it is bounded, not removed, by the planted PSF arm and the inverted control.
- Only 2 of 17 pointings and 2 of 8 filters (all 18 detectors), on one date (2026-11-14/15). No full-program or full-release static-defect rate, no other filter or readout is claimed, and no count is pooled with PR1055 (deep fields) or any other program. Pointing instances overlap in sky (57 arcsec nearest centres); per-pointing counts are not disjoint-sky measurements.
- Latent-image (persistence) test for single-date sky sources is not applicable: no sky source is claimed. Skydex position matching and known-object checks are likewise not applicable to detector coordinates; deduplication against PR1055 is by program scope as stated above.
- Not checked: behaviour in the remaining 15 pointings and 6 filters of program 1007, any time evolution beyond the ~13 h spanned here, and sub-threshold (sig<10) telegraph behaviour. Half-pattern candidates were not followed up pixel-by-pixel beyond the frozen pattern and DQ counts.

## Attachments

run_all.sh lists every step in order. seedlib.py is the frozen DQ-blind seed detector (real and inverted arms). 00_inventory.py re-lists the public bucket, clusters visit centres into pointings, measures the overlaps quoted above, and writes the frozen main sample. 07_planted.py is the injection test. 11_census.py fetches L2 arrays by ASDF range reads, gates on load, and writes per-detector-exposure seed/DQ-bit tables. 12_analyze.py builds the per-cell static sets, DQ confusion counts, per-detector/per-pointing/per-filter aggregates and candidate lists. 15_figs.py makes the figures. 16_make_entry.py regenerates this entry and tables.txt from the csv/json products (this file). tables.txt bundles the headline, per-detector, per-pointing, per-filter, planted, inventory and main-sample tables with ### headers; bulky per-pixel row dumps (static pixels by cell) are rebuilt by 12_analyze.py and are not attached.
"""
os.makedirs(f"skydex/muse_1007hotpixels/{ID}", exist_ok=True)
open(f"skydex/muse_1007hotpixels/{ID}/{ID}.md", "w").write(md)
import shutil; shutil.copy("work/muse_1007hotpixels/results/tables.txt", f"skydex/muse_1007hotpixels/{ID}/tables.txt")
print("entry written", len(md)); print(claim)
