import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import json
import numpy as np, pandas as pd

ID = "roman-1087-kepler-static-defect-census"
H = json.load(open("work/muse_kephotpix/headline.json"))
df = pd.read_csv("work/muse_kephotpix/per_detector.csv").sort_values("det")
plant = pd.read_csv("work/muse_kephotpix/planted.csv")
inv = open("work/muse_kephotpix/inventory.txt").read().strip()
worst = df.loc[df.n_static.idxmax()]; best = df.loc[df.n_static.idxmin()]

def prow(cell):
    r = plant[plant.cell == cell]
    return r.iloc[0] if len(r) else None

ps = prow("static_strong"); pw_ = prow("static_weak"); pa = prow("epochA_only")
pm = prow("moving"); pp = prow("psf_static"); pn = prow("negative_static")
plant_s = "; ".join([f"{r.cell}: per-exposure {int(r.rec_e0)},{int(r.rec_e1)},{int(r.rec_e2)},{int(r.rec_e3)} of {int(r.n)}, static {int(r.n_static_or_invstatic)}/{int(r.n)}" for r in plant.itertuples() if r.cell != "negative_static"])
plant_s += f"; negative_static inverted-static {int(pn.n_static_or_invstatic)}/{int(pn.n)}"

claim = (
    f"Empirical-static sharp-seed defect census in 72 Roman L2 detector-exposures of program 1087 "
    f"(Kepler tile, F146, 28.46223 s; 4 exposures x 18 detectors, DQ-blind frozen seed): "
    f"{H['n_static']} pixels seed in >=3 of 4 exposures of their detector "
    f"(detector {int(best.det):02d} lowest at {int(best.n_static)}, detector {int(worst.det):02d} highest at {int(worst.n_static)}; "
    f"median {H['perdet_median_static']:.0f} per detector; {H['n4']} seed in 4/4 and {H['n3']} in exactly 3/4), "
    f"of which {H['static_hw_any']} ({H['frac_static_hw_any']*100:.1f}%) carry a DQ HOT or WARM bit in >=1 of 4 exposures and "
    f"{H['static_neither']} carry neither; inverted-static control {H['inv_static']} pixels. "
    f"{H['rtn_candidates']} epoch-flipping pixels are labelled RTN-like candidates only, not established defects."
)

lines = []
def sec(n): lines.append("### " + n)
sec("headline.json"); lines.append(json.dumps(H, indent=2))
sec("per_detector.csv"); lines.append(df.to_string(index=False))
sec("planted.csv"); lines.append(plant.to_string(index=False))
sec("inventory.txt"); lines.append(inv)
sec("main_sample.csv"); lines.append(open("work/muse_kephotpix/main_sample.csv").read())
os.makedirs("work/muse_kephotpix/results", exist_ok=True)
open("work/muse_kephotpix/results/tables.txt", "w").write("\n".join(lines) + "\n")

series = ",".join([str([int(r.det), int(r.n_static)]) for r in df.itertuples()])
md = f"""---
id: {ID}
name: "Roman program 1087 (Kepler tile) L2: empirical-static hot/warm pixel census in F146"
short_description: "Empirical-static hot/warm pixel census in program 1087 Kepler F146 detector images"
claim: '{claim}'
claim_type: measurement
status: candidate
kind: static-defect-pixel-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: data-plot
images:
  cutout: null
  cutouts:
  - src: findings/assets/{ID}/per_detector.webp
    label: "Per-detector counts in program 1087 F146 (4 exposures per detector): DQ-blind empirical-static pixels (seed in >=3 of 4 exposures, detector coordinates) beside the DQ HOT union and DQ WARM union (>=1 of 4 exposures). Log scale. The per-detector table, not a pooled total, is the primary product."
  - src: findings/assets/{ID}/epoch_stability.webp
    label: "Persistence grades per detector: pixels seeding in 4/4 exposures, exactly 3/4, and RTN-like candidates only (seeded 2/2 in one epoch and 0/2 in the other), with the inverted-static control marked. Log scale."
  crosshair: false
  fov_arcsec: null
  scale_label: "Detector-pixel census; no sky field of view"
  figure: findings/assets/{ID}/per_detector.webp
  figure_caption: "Empirical-static pixel counts against DQ HOT/WARM unions per WFI detector in the 4-exposure program 1087 F146 sample. DQ recovery fractions per detector are in the attached tables."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1087
summary_rows:
- label: "1087 F146 (72 det-exp): empirical-static pixels (>=3/4 DQ-blind seeds)"
  value: "{H['n_static']} pixels ({H['n4']} in 4/4, {H['n3']} in exactly 3/4)"
  dim: "per detector {H['perdet_min_static']} to {H['perdet_max_static']}, median {H['perdet_median_static']:.0f}; strong tier (median seed sig>=20) {H['n_strong']}, weak tier {H['n_weak']}"
- label: "DQ HOT/WARM recovery of empirical-static pixels"
  value: "{H['static_hw_any']} of {H['n_static']} ({H['frac_static_hw_any']*100:.1f}%) HOT|WARM in >=1/4"
  dim: "HOT any {H['static_hot_any']}, WARM any {H['static_warm_any']}, neither {H['static_neither']}; majority (>=3/4) HOT {H['static_hot_maj']}, WARM {H['static_warm_maj']}"
- label: "RTN-like candidates only (2/2 in one epoch, 0/2 in the other)"
  value: "{H['rtn_candidates']} candidate pixels"
  dim: "labelled candidates only, not established defects; contrast (1,1) repeat pattern {H['pat_11']} pixels"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087 (Kepler-field mega-tile, F146; L2 calibrated detector images roman/data SCI, roman/err, roman/dq); data processed by the Roman Science Operations Center at STScI (MAST)."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087 (L2 _cal.asdf detector images)
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "1087 F146 empirical-static pixels: {H['n_static']} total, {H['frac_static_hw_any']*100:.1f}% DQ HOT/WARM recovered"
  plot:
    mode: scatter
    x_label: WFI detector number
    y_label: Empirical-static pixels (>=3/4 seeds)
    series: [{{"label":"1087 F146 empirical-static","points":[{series}]}}]
reproduce:
  command: "See attached code bundle and run_all.sh. Inventory re-lists the public 1087 L2 bucket and confirms the 4 frozen exposures from wcs headers; planted validation and census fetch each _cal.asdf by ASDF range reads (full-download fallback, file deleted after parsing), gate on machine load (wait at >=40, never start at >=48), 1 worker, and rebuild the per-detector npz tables, which are not attached because the scripts rebuild them from the public products."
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
    label: attached tables bundle (headline, per-detector, planted, inventory and main-sample tables)
---

## What was measured

This entry is a detector-pixel census, not a sky-source claim. It mirrors the frozen DQ-blind sharp-seed empirical-static definition of the hotpix deep-fields census (PR1055; the same seed statistic the PR923 deep-fields cosmic-ray census uses as a static exclusion) and applies it only to program 1087 (Kepler-field mega-tile), F146, 28.46223 s. A seed pixel is a valid pixel (finite SCI and ERR, ERR>0, 2 px border excluded) that is a 3x3 local maximum with (SCI - median of its 8 neighbours)/ERR >= 10. No DQ bit plays any part in forming seeds or the static set; DQ is read afterwards. An empirical-static pixel seeds in at least 3 of the 4 exposures of its detector, in detector coordinates. Secondary tiers frozen in RULES.md before counting split the static set by median seed significance over its seeded exposures (strong tier >=20, weak tier 10-20) and by epoch pattern. Pixels seeding 2/2 in one epoch and 0/2 in the other are reported as RTN-like candidates only; that label is a candidate classification from a 4-exposure pattern, not an established defect identification.

Scope: 4 exposures x 18 detectors = 72 detector-exposures, every detector exactly 4 times. Epoch A (2026-10-09): r0108701001001001001_0001/_0002. Epoch B (2026-11-03): r0108702029001001012_0001/_0002, the closest other-date tile to epoch A (about 3 degrees away; no same-tile revisit exists in the release). Program 1087 contains 988 F146 exposures in the release (17784 _cal.asdf files); this census searched 4 of them and claims no full-tile or full-release count. Epoch comparisons are detector-repeat comparisons across two different sky tiles, which is the discriminant against sky sources: a sky source falls on different detector pixels in the two tiles.

## Per-detector empirical-static counts and DQ recovery

Pooled over 18 detectors: {H['n_static']} empirical-static pixels ({H['n4']} seeding in 4/4 exposures, {H['n3']} in exactly 3/4), of which {H['n_strong']} are strong tier and {H['n_weak']} weak tier. Per detector the counts run from detector {int(best.det):02d} at {int(best.n_static)} to detector {int(worst.det):02d} at {int(worst.n_static)} (median {H['perdet_median_static']:.0f} per detector; full table attached). Detector-to-detector scatter is large compared with any pooled reading, so the per-detector table is the product for a single-detector number.

DQ recovery (HOT bit 2048, WARM bit 4096, read after blind selection): {H['static_hw_any']} of {H['n_static']} empirical-static pixels ({H['frac_static_hw_any']*100:.1f}%) carry HOT or WARM in at least 1 of their detector's 4 exposures (HOT any {H['static_hot_any']}, WARM any {H['static_warm_any']}); {H['static_neither']} carry neither bit in any exposure. At the stricter majority level (bit in >=3/4 exposures): HOT {H['static_hot_maj']}, WARM {H['static_warm_maj']} (here equal to the any-level counts: no empirical-static pixel carries either bit in only 1-2 of its 4 exposures). Conversely, of the {H['hot_union']} pixels ever flagged HOT in their detector's 4 exposures, {H['hot_union_static']} ({H['frac_hotunion_static']*100:.1f}%) are empirical-static; of {H['warm_union']} ever-WARM pixels, {H['warm_union_static']} ({H['frac_warmunion_static']*100:.1f}%) are empirical-static. The two directions answer different questions (does the DQ map already know about the empirical repeaters, and does the repeat statistic find the DQ-flagged pixels), and both confusion counts are in the attached table per detector. The inverted-image control through the identical repeat logic gives {H['inv_static']} inverted-static pixels ({H['inv_n4']} in 4/4), the symmetric-noise expectation against which the real static count should be read.

## Comparison with PR1055 (labelled, not pooled)

PR1055 (`roman-wfi-static-defect-pixel-census`, deep fields 1084 F158 294 s x3 dates + 1049 F158 60 s x3 dates, 108 detector-exposures, 6 exposures per detector) reported, in its published claim: 6,045 pixels seed-positive in >=5 of 6 exposures (4,293 HOT-tier median sig>=20, 1,752 WARM-tier sig 10-20), 0.002% of detector pixels; DQ static HOT/WARM recovery of empirical-static pixels 94.3% (any of HOT/WARM/DNU static 99.9%), and 99.6% of static DQ HOT/WARM pixels not empirical-static at the same sig>=10 sharp-seed definition. Those numbers use >=5-of-6 persistence, F158 deep-field exposures of 60-294 s, and PR1055's own DQ-static definitions; they are quoted here only as the published deep-field reference. The present entry uses the proportionate >=3-of-4 rule on 4 exposures of a disjoint program (1087 F146 28.46223 s) and claims no pooled rate or count with PR1055.

## Epoch stability

Seeded 2/2 in both epochs (equivalently 4/4): {H['n4']} pixels. Seeded 2/2 in epoch A: {H['epochA_2of2']}; 2/2 in epoch B: {H['epochB_2of2']}; the 2/2 epoch-overlap Jaccard index is {H['jaccard_epoch2']:.3f}. Empirical-static pixels (k>=3) necessarily have at least one seed in each epoch, so cross-epoch presence alone is not the stability product; the informative split is 4/4 versus exactly-3/4 ({H['n4']} versus {H['n3']}), given per detector in the table. The remaining repeat patterns are: split (1,1) {H['pat_11']} pixels, and the epoch-flipping (2,0)/(0,2) patterns totalling {H['rtn_candidates']} pixels. Those epoch-flipping pixels are RTN-like candidates only: with two exposures per epoch, a (2,0) pattern can also be produced by a near-repeat sky or flat feature inside one epoch pair, and no defect claim is made for any individual candidate. Their coordinates and DQ counts are rebuilt by 12_analyze.py and are not attached as a row dump.

## Planted validation

On wfi01 real frames (all 4 exposures, 40 quiet positions per cell chosen seed-free and HOT/WARM-free in every baseline frame): {plant_s}. In words: a static single pixel at sig 30 is recovered as a seed in every planted exposure and classified empirical-static {int(ps.n_static_or_invstatic)}/40; at sig 12 the same holds for {int(pw_.n_static_or_invstatic)}/40 (the seed floor is sig 10, so the weak tier is threshold-sensitive by construction); a pixel planted only in epoch A is classified RTN-like-pattern {int(pa.n_rtn_like)}/40 and static {int(pa.n_static_or_invstatic)}/40, as designed; a pixel moving (+5,+5) px per exposure is static at its nominal pixel {int(pm.n_static_or_invstatic)}/40; a static Moffat PSF (FWHM 1.7 px, peak sig 30) seeds/static outcome is {int(pp.n_static_or_invstatic)}/40 static (reported as measured; a PSF core that seeds at the same detector pixel in >=3 exposures would enter the static set, which bounds the star-core contamination channel for same-pixel repeats); negative static pixels appear in the inverted arm only ({int(pn.n_static_or_invstatic)}/40 inverted-static, {int(pn.rec_e0)} real seeds in exposure A1). Planted recovery is reported separately and is not folded into any census count.

## Limitations and what was not done

- Empirical-static is a repeat statistic under frozen cuts, not a physical defect catalogue. Pixels seeding below sig 10, broadband warm pixels without a sharp neighbour excess, and defects present in only one epoch are missed by construction; the weak tier (median sig 10-20) is the threshold-sensitive part of the count.
- Star-core contamination: a bright source whose core pixel seeds in >=3 exposures at the same detector pixel would enter the static set. Epoch A/B are different tiles about 3 degrees apart, so a genuine sky source does not repeat at one detector pixel across epochs except by chance alignment; the epoch-flipping RTN-like candidates have no such protection within a single epoch pair and are labelled candidates only for that reason. No per-pixel sky veto was applied, by the frozen DQ-blind design.
- Only 4 exposures (2 epochs, 25 days apart) of 988 in program 1087, one filter and exposure time (F146, 28.46223 s). No full-release static-defect rate, no other program, filter or readout is claimed, and no count is pooled with PR1055 (deep fields) or any other program.
- The cm-scale reading is not used: counts per detector and per 10^6 valid pixels are the products; exposure time does not enter a repeat count.
- Latent-image (persistence) test for single-date sky sources is not applicable: no sky source is claimed. Skydex position matching and known-object checks are likewise not applicable to detector coordinates; deduplication against PR1055 is by program scope as stated above.
- Not checked: behaviour in the remaining 984 program-1087 exposures, any time evolution beyond the two epochs, and sub-threshold (sig<10) telegraph behaviour. RTN-like candidates were not followed up pixel-by-pixel beyond the frozen pattern and DQ counts.

## Attachments

run_all.sh lists every step in order. seedlib.py is the frozen DQ-blind seed detector (real and inverted arms). 00_inventory.py re-lists the public bucket and confirms the frozen sample from wcs headers. 07_planted.py is the injection test. 11_census.py fetches L2 arrays by ASDF range reads, gates on load, and writes per-detector-exposure seed/DQ-bit tables. 12_analyze.py builds the per-detector static sets, DQ confusion counts, epoch patterns and candidate lists. 15_figs.py makes the figures. 16_make_entry.py regenerates this entry and tables.txt from the csv/json products (this file). tables.txt bundles the headline, per-detector, planted, inventory and main-sample tables with ### headers; bulky per-pixel row dumps (static pixels, RTN-like candidates) are rebuilt by 12_analyze.py and are not attached.
"""
os.makedirs(f"skydex/muse_kephotpix/{ID}", exist_ok=True)
open(f"skydex/muse_kephotpix/{ID}/{ID}.md", "w").write(md)
import shutil; shutil.copy("work/muse_kephotpix/results/tables.txt", f"skydex/muse_kephotpix/{ID}/tables.txt")
print("entry written", len(md)); print(claim)
