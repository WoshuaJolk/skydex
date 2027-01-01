import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import json
import numpy as np, pandas as pd

ID = "roman-1055-m13-static-defect-census"
H = json.load(open("work/muse_m13hotpixels/headline.json"))
df = pd.read_csv("work/muse_m13hotpixels/per_detector.csv").sort_values("det")
plant = pd.read_csv("work/muse_m13hotpixels/planted.csv")
inv = open("work/muse_m13hotpixels/inventory.txt").read().strip()
worst = df.loc[df.n_tierX.idxmax()]; best = df.loc[df.n_tierX.idxmin()]
rtn_worst = df.loc[df.n_rtn_pattern.idxmax()]
rtn_share = 100 * int(rtn_worst.n_rtn_pattern) / max(H['n_rtn_pattern'], 1)

def prow(cell):
    r = plant[plant.cell == cell]
    return r.iloc[0] if len(r) else None

ps = prow("static_strong"); pw_ = prow("static_weak"); pt = prow("transient")
pe = prow("epoch0_only"); pm = prow("moving"); pp = prow("psf_static"); pn = prow("negative_static")
plant_s = "; ".join([f"{r.cell}: TierX {int(r.n_tierX)}/{int(r.n)}, RTN-pattern {int(r.n_rtn_pattern)}/{int(r.n)}" for r in plant.itertuples()])

claim = (
    f"Empirical-static sharp-seed defect census in 216 Roman L2 detector-exposures of program 1055 "
    f"(M13 stare, F146, 66.41188 s; 12 exposures x 18 detectors, two dates 2026-10-02 and 2026-11-04, "
    f"DQ-blind PR1055 sharp seed): {H['n_tierX']} pixels are Tier-X empirical-static (sig>=10 sharp seed in "
    f">=3 of 6 exposures in EACH date, detector coordinates; per detector {H['perdet_min_tierX']} to "
    f"{H['perdet_max_tierX']}, median {H['perdet_median_tierX']:.0f}; {H['n_tierX5']} at >=5/6 in each date and "
    f"{H['n_full']} in 6/6 in both), of which {H['dqX_hw_any']} ({H['frac_dqX_hw_any']*100:.1f}%) carry a DQ HOT "
    f"or WARM bit in >=1 of 12 exposures and {H['dqX_neither']} carry neither; analytic random-repeat "
    f"expectation {H['rand_expected_tierX']:.3g} pixels pooled, and an inverted Tier-X count of "
    f"{H['n_inv_tierX']} pixels (cold/low static population, reported separately as in PR1055, not subtracted). "
    f"{H['n_rtn_pattern']} single-date pixels are labelled RTN-like candidates only, not established defects."
)

lines = []
def sec(n): lines.append("### " + n)
sec("headline.json"); lines.append(json.dumps(H, indent=2))
sec("per_detector.csv"); lines.append(df.to_string(index=False))
sec("planted.csv"); lines.append(plant.to_string(index=False))
sec("inventory.txt"); lines.append(inv)
sec("main_sample.csv"); lines.append(open("work/muse_m13hotpixels/main_sample.csv").read())
os.makedirs("work/muse_m13hotpixels/results", exist_ok=True)
open("work/muse_m13hotpixels/results/tables.txt", "w").write("\n".join(lines) + "\n")

series = ",".join([str([int(r.det), int(r.n_tierX)]) for r in df.itertuples()])
md = f"""---
id: {ID}
name: "Roman program 1055 (M13 stare) L2: empirical-static hot/warm pixel census in F146"
short_description: "Empirical-static hot/warm pixel census in program 1055 M13 F146 stare images"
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
    label: "Per-detector counts in program 1055 M13 F146 (12 exposures per detector, two dates): DQ-blind Tier-X empirical-static pixels (sharp seed in >=3 of 6 exposures in each date, detector coordinates) beside the DQ HOT union and DQ WARM union (>=1 of 12 exposures). Log scale. The per-detector table, not a pooled total, is the primary product."
  - src: findings/assets/{ID}/tiers_stability.webp
    label: "Tier grades per detector: Tier X, Tier X5 (>=5/6 in each date), FULL (6/6 in both dates), RTN-pattern candidates only (persistent in one date, absent in the other), and the inverted Tier-X control. Log scale."
  crosshair: false
  fov_arcsec: null
  scale_label: "Detector-pixel census; no sky field of view"
  figure: findings/assets/{ID}/per_detector.webp
  figure_caption: "Tier-X empirical-static pixel counts against DQ HOT/WARM unions per WFI detector in the 12-exposure program 1055 M13 F146 sample. DQ recovery fractions per detector are in the attached tables."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1055 M13 F146 static-defect census
summary_rows:
- label: "1055 F146 (216 det-exp): Tier-X empirical-static pixels (>=3/6 sharp seeds in each date)"
  value: "{H['n_tierX']} pixels ({H['n_tierX5']} at >=5/6 each date, {H['n_full']} in 6/6 both dates)"
  dim: "per detector {H['perdet_min_tierX']} to {H['perdet_max_tierX']}, median {H['perdet_median_tierX']:.0f}; strong tier (median seed sig>=20) {H['n_strong']}, weak tier {H['n_weak']}"
- label: "DQ HOT/WARM recovery of Tier-X pixels"
  value: "{H['dqX_hw_any']} of {H['n_tierX']} ({H['frac_dqX_hw_any']*100:.1f}%) HOT|WARM in >=1/12"
  dim: "HOT any {H['dqX_hot_any']}, WARM any {H['dqX_warm_any']}, neither {H['dqX_neither']}; cross-date HOT|WARM {H['dqX_hw_xdate']}, static12 (>=10/12) {H['dqX_hw_static12']}"
- label: "RTN-like candidates only (persistent in one date, absent in the other)"
  value: "{H['n_rtn_pattern']} candidate pixels"
  dim: "labelled candidates only, not established defects; frozen amplitude subset (loose sig ratio>=3) {H['n_rtn_amp']} pixels"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1055 (M13 stare, F146; L2 calibrated detector images roman/data SCI, roman/err, roman/dq); data processed by the Roman Science Operations Center at STScI (MAST)."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1055 (L2 _cal.asdf detector images)
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "1055 M13 F146 Tier-X pixels: {H['n_tierX']} total, {H['frac_dqX_hw_any']*100:.1f}% DQ HOT/WARM recovered"
  plot:
    mode: scatter
    x_label: WFI detector number
    y_label: Tier-X empirical-static pixels
    series: [{{"label":"1055 M13 F146 Tier-X","points":[{series}]}}]
reproduce:
  command: "See attached code bundle and run_all.sh. Inventory re-lists the public 1055 L2 bucket and confirms the 12 frozen exposures from wcs headers; planted validation and census fetch each _cal.asdf by ASDF range reads (full-download fallback inside the reader, nothing retained), gate on machine load (wait at >=40, never start at >=48), 1 worker, and rebuild the per-detector npz tables, which are not attached because the scripts rebuild them from the public products."
  files:
  - path: findings/code/{ID}/run_all.sh
    label: attached file run_all.sh
  - path: findings/code/{ID}/RULES.md
    label: attached file RULES.md
  - path: findings/code/{ID}/seedlib.py
    label: attached file seedlib.py
  - path: findings/code/{ID}/calio.py
    label: attached file calio.py
  - path: findings/code/{ID}/gate.py
    label: attached file gate.py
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

This entry is a detector-pixel census, not a sky-source claim. It mirrors the frozen DQ-blind sharp-seed empirical-static definition of the hotpix deep-fields census (PR1055) and applies it only to program 1055 (M13 stare), F146, 66.41188 s. A seed pixel is a valid pixel (finite SCI and ERR, ERR>0, 2 px border excluded) that is a 3x3 local maximum with (SCI - 3x3 median)/ERR >= 10, neighbour-max ratio <= 0.35, and 3x3-sum ratio <= 1.90 (the PR1055 morphology cuts, with the PR1055 NaN-fill fix for filter arithmetic only). No DQ bit plays any part in forming seeds or the static set; DQ is read afterwards.

The rich stare repeats (12 exposures per detector) use the frozen >=3-of-N tiering in RULES.md (2026-12-14, written before any 1055 pixel was counted): Tier X (headline) requires >=3 of 6 sharp seeds in EACH of the two dates; Tier X5 requires >=5 of 6 in each date (the PR1055 >=5/6 proportion, applied per date); FULL requires 6/6 in both. Amplitude tiers split Tier X by median seed significance (strong >=20, weak 10-20; empirical tier names, not DQ bits). Pixels persistent in one date and absent in the other are RTN-like candidates only.

Scope: 12 exposures x 18 detectors = 216 detector-exposures. Date 0 (2026-10-02): r0105501001001009001_0001 to _0006. Date 1 (2026-11-04): r0105502001001011001_0088 to _0091 and r0105502001001012001_0001/_0002. Within a date the pointing is a stare (wfi01 reference repeats to <0.1 arcsec); between dates the reference shifts about 0.35 deg and the roll changes from 239.001 to 206.215 deg. A sky source therefore does not stay at one detector pixel across dates, while a detector defect does: cross-date persistence, not within-date repetition alone, is the headline discriminant. Program 1055 contains 1448 staring F146 exposures in the release; this census searched 12 of them (the subsample frozen by the sibling M13 cosmic-ray census) and claims no full-stare count.

## Per-detector Tier-X counts, DQ recovery and controls

Pooled over 18 detectors: {H['n_tierX']} Tier-X pixels ({H['n_tierX5']} Tier X5, {H['n_full']} FULL), of which {H['n_strong']} are strong tier and {H['n_weak']} weak tier. Per detector the counts run from detector {int(best.det):02d} at {int(best.n_tierX)} to detector {int(worst.det):02d} at {int(worst.n_tierX)} (median {H['perdet_median_tierX']:.0f} per detector; full table attached). Single-date persistent sets are larger: {H['n_d0ge3']} pixels seed >=3/6 on date 0 and {H['n_d1ge3']} on date 1, with Tier X their intersection (pooled Jaccard {H['jaccard_d0d1_pooledSets']:.3f}); pooled sensitivities are >=6/12: {H['n_pooled_ge6']}, >=9/12: {H['n_pooled_ge9']}, >=10/12: {H['n_pooled_ge10']}, 12/12: {H['n_pooled_12']}. The inverted-image arm through the identical Tier-X logic gives {H['n_inv_tierX']} pixels, far more than the real Tier-X count. That asymmetry is expected and was also seen in PR1055 (64,227 inverted-persistent against 6,045 real): the inverted arm counts static cold/low pixels, a different and larger detector population, so it is reported separately and never subtracted. The chance-repeat control is instead the analytic Poisson-binomial expectation from the per-exposure seed10 fractions, {H['rand_expected_tierX']:.3g} pixels pooled: under independent per-exposure seeding, essentially no pixel would reach Tier X by chance.

DQ recovery (HOT bit 2048, WARM bit 4096, read after blind selection): {H['dqX_hw_any']} of {H['n_tierX']} Tier-X pixels ({H['frac_dqX_hw_any']*100:.1f}%) carry HOT or WARM in at least 1 of 12 exposures (HOT any {H['dqX_hot_any']}, WARM any {H['dqX_warm_any']}); {H['dqX_neither']} carry neither. At cross-date level (HOT|WARM in >=1 exposure of each date): {H['dqX_hw_xdate']} ({H['frac_dqX_hw_xdate']*100:.1f}%); at the PR1055-static analogue level (a bit in >=10/12 exposures): {H['dqX_hw_static12']} ({H['frac_dqX_hw_static12']*100:.1f}%), and >=5/6 in each date: {H['dqX_hw_perdate_static']}. By amplitude tier, HOT|WARM any-level recovery is {H['dqStrong_hw_any']} of {H['n_strong']} strong-tier and {H['dq_weak_hw_any']} of {H['n_weak']} weak-tier pixels. Conversely, of the {H['hw_union12']} pixels ever flagged HOT|WARM in their detector's 12 exposures, {H['hw_union12_tierX']} ({H['frac_hwunion_tierX']*100:.1f}%) are Tier X; of the {H['hw_static12']} pixels statically HOT|WARM (>=10/12), {H['hw_static12_tierX']} ({H['frac_hwstatic12_tierX']*100:.1f}%) are Tier X. Both confusion directions are in the attached per-detector table. As in PR1055, most DQ HOT/WARM pixels are not sharp sig>=10 isolated excesses under this definition; that converse fraction is definition-relative and is stated, not hidden.

## Comparison with PR1055 and PR1410 (labelled, not pooled)

PR1055 (roman-wfi-static-defect-pixel-census, deep fields 1084 F158 294 s x3 dates + 1049 F158 60 s x3 dates, 108 detector-exposures, 6 exposures per detector) reported in its published claim: 6,045 pixels seed-positive in >=5 of 6 exposures (4,293 HOT-tier median sig>=20, 1,752 WARM-tier sig 10-20), 0.002% of detector pixels; DQ static HOT/WARM recovery 94.3% (any HOT/WARM/DNU static 99.9%), and 99.6% of static DQ HOT/WARM pixels not empirical-static at sig>=10. PR1410 (1087 Kepler tile F146 28 s, 4 exposures) reported 33,375 pixels seeding in >=3 of 4 exposures, 98.8% DQ HOT/WARM recovered. Those numbers use different programs, filters, exposure times, repeat bases and DQ-static definitions; they are quoted only as published references. The present entry uses the proportionate >=3-of-6-in-each-date Tier-X rule on a disjoint program (1055 M13 F146 66.41188 s, two stare dates 33 days apart) and claims no pooled rate or count with PR1055, PR1410, or any sibling hot-pixel census (LMC and bulge siblings measure their own programs).

## Date stability and RTN-like candidates

Tier X by construction is present in both dates; the stability product is its grade split: {H['n_full']} pixels seed 6/6 in both dates, {H['n_tierX5']} seed >=5/6 in both, and the remainder of Tier X seed 3-4/6 in at least one date (per-detector table). The single-date sets ({H['n_d0ge3']} and {H['n_d1ge3']}, pooled Jaccard {H['jaccard_d0d1_pooledSets']:.3f}) show how much of the within-date persistence does not survive the pointing/roll change - the expected behaviour for star cores and flat features inside a stare, and the reason single-date persistence is not the headline. Pixels persistent (>=3/6) in exactly one date and absent (0/6) in the other total {H['n_rtn_pattern']}; the frozen PR1055-amplitude subset (loose sig>=5 max/min ratio >=3 in the active date) is {H['n_rtn_amp']}. The pattern count is concentrated in one detector: detector {int(rtn_worst.det):02d} contributes {int(rtn_worst.n_rtn_pattern)} RTN-pattern pixels ({rtn_share:.0f}% of the pooled pattern count; see the per-detector table, where its date-1 seed counts are an order of magnitude above its date-0 counts, as expected when the cluster core falls on that detector in one visit's pointing/roll). That concentration is itself evidence that most RTN-pattern pixels are single-date sky/core repeats, not telegraph-noise defects. Both are labelled RTN-like candidates only: with a stare within each date, a single-date pattern can also be a sky/flat feature that moved in detector coordinates between dates, and no individual candidate is claimed as a telegraph-noise defect. Candidate coordinates and DQ counts are rebuilt by 12_analyze.py and are not attached as a row dump.

## Planted validation

On wfi01 real frames (all 12 exposures, 40 quiet positions per cell chosen seed-free and HOT/WARM-free in every baseline frame): {plant_s}. In words: a static single pixel at sig 30 is Tier-X {int(ps.n_tierX)}/40 and at sig 12 Tier-X {int(pw_.n_tierX)}/40 (the seed floor is sig 10, so the weak tier is threshold-sensitive by construction); a sig-30 pixel planted in one exposure only is Tier-X {int(pt.n_tierX)}/40 (transient arm, as designed); a pixel planted only in the six date-0 exposures is RTN-pattern {int(pe.n_rtn_pattern)}/40 and Tier-X {int(pe.n_tierX)}/40; a pixel moving (+3,+3) px per exposure is Tier-X at its nominal pixel {int(pm.n_tierX)}/40; a static Moffat PSF (FWHM 1.7 px, peak sig 30) is sharp-seed Tier-X {int(pp.n_tierX)}/40 (the star-core contamination channel under the PR1055 morphology cuts, reported as measured); negative static pixels appear in the inverted arm only (inverted Tier-X {int(pn.n_inv_tierX)}/40). Planted recovery is reported separately and is not folded into any census count.

## Limitations and what was not done

- Empirical-static is a repeat statistic under frozen cuts, not a physical defect catalogue. Pixels seeding below sig 10, broadband warm pixels without a sharp neighbour excess, and defects present in only one date are missed by the Tier-X headline by construction; the weak tier is the threshold-sensitive part of the count.
- Crowding: M13 is a dense cluster field and each date is a stare, so a bright star core repeats at one detector pixel within a date. The PR1055 sharp morphology cuts and the cross-date Tier-X requirement are the frozen protections; no per-pixel sky veto was applied, by the frozen DQ-blind design. Residual leakage can enter single-date sets (hence RTN-pattern candidates only; detector {int(rtn_worst.det):02d} alone contributes {rtn_share:.0f}% of the pattern count) and, rarely, Tier X by chance cross-date alignment; the planted PSF arm bounds the star-core channel, but neither control eliminates leakage pixel-by-pixel. The inverted arm does not bound the hot population: its {H['n_inv_tierX']} Tier-X pixels are the static cold/low population (cf. PR1055), reported separately.
- Only 12 of 1448 staring F146 exposures (two dates), one filter and exposure time (66.41188 s). No full-stare or full-release rate is claimed, and no count is pooled with PR1055 (deep fields), PR1410 (Kepler tile), or the LMC/bulge sibling censuses.
- The latent-image (persistence) test for single-date sky sources is not applicable: no sky source is claimed. Skydex position matching and known-object checks are likewise not applicable to detector coordinates; deduplication against PR1055/PR1410 and the running LMC/bulge siblings is by program scope as stated above.
- Not checked: behaviour in the remaining 1436 staring exposures or the mosaic/other-filter 1055 exposures, any time evolution beyond the two dates, sub-threshold (sig<10) telegraph behaviour, and per-candidate pixel-by-pixel follow-up of RTN-like candidates beyond the frozen pattern, amplitude-ratio and DQ counts.

## Attachments

run_all.sh lists every step in order. seedlib.py is the frozen PR1055 DQ-blind sharp-seed detector (real loose list; inverted arm is the same code on -SCI in the census). calio.py is the ASDF range reader copied from muse_hotpix. gate.py is the load gate (wait at >=40, never start at >=48). 00_inventory.py re-lists the public bucket and confirms the frozen sample from wcs headers. 07_planted.py is the injection test (static/transient/moving/PSF/negative arms). 11_census.py fetches L2 arrays by range reads, gates on load, and writes per-detector-exposure seed/DQ-bit tables. 12_analyze.py builds the Tier-X/X5/FULL sets, amplitude tiers, DQ confusion counts, date-stability sets and RTN-candidate lists. 15_figs.py makes the figures. 16_make_entry.py regenerates this entry and tables.txt from the csv/json products. tables.txt bundles the headline, per-detector, planted, inventory and main-sample tables with ### headers; bulky per-pixel row dumps (Tier-X pixels, RTN candidates) are rebuilt by 12_analyze.py and are not attached.
"""
os.makedirs(f"skydex/muse_m13hotpixels/{ID}", exist_ok=True)
open(f"skydex/muse_m13hotpixels/{ID}/{ID}.md", "w").write(md)
import shutil; shutil.copy("work/muse_m13hotpixels/results/tables.txt", f"skydex/muse_m13hotpixels/{ID}/tables.txt")
print("entry written", len(md)); print(claim)
