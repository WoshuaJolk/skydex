---
id: lroc-nac-skylight-upper-limit-2026
name: "A search for lunar skylights in 18 stereo terrain models"
short_description: "Three known pits ranked first in their fields. Seven other leads resolved into craters or likely stereo artifacts."
claim: "Across 4,554.8 km² of mapped lunar terrain, no additional skylight survived review. Outside the three control fields the conditional 95% Poisson upper limit is 7.89 × 10⁻⁴ per km² at full detection efficiency."
claim_type: null-result
kind: lunar surface survey
uat:
  - Lunar surface
  - Lunar craters
  - Lunar maria
  - Planetary geology
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-30"
coords: null
identifiers:
  - NAC_DTM_MARIUSPIT01
  - NAC_DTM_TRANQPIT1
  - NAC_DTM_INGENIIPIT
  - NAC_DTM_MARIUS
  - NAC_DTM_INACALDER2M
  - NAC_DTM_APOLLO15
  - NAC_DTM_APOLLO16
  - NAC_DTM_APOLLO17_2M
  - NAC_DTM_SOSIRILLE
  - NAC_DTM_RIMASHARP3
  - NAC_DTM_MARIUSVOLC1
  - NAC_DTM_MARIUS6
  - NAC_DTM_CRISIUMVOLC
  - NAC_DTM_SULPICIUS
  - NAC_DTM_HORTENSIUS5
  - NAC_DTM_ARISTARCHU2
  - NAC_DTM_RUMKERDOME1
  - NAC_DTM_REINER_2M
  - Marius Hills Pit
  - Mare Tranquillitatis Pit
  - Mare Ingenii Pit
viewer: data-plot
images:
  crosshair: true
  scale_label: "North up, east right · widths in meters · NASA/GSFC/ASU, LROC"
  cutouts:
    - src: findings/assets/lroc-nac-skylight-upper-limit-2026/tranqpit1.webp
      label: "Mare Tranquillitatis Pit · known pit · NAC · 432 m across"
    - src: findings/assets/lroc-nac-skylight-upper-limit-2026/mariuspit01.webp
      label: "Marius Hills Pit · known pit · NAC · 319 m across"
    - src: findings/assets/lroc-nac-skylight-upper-limit-2026/ingeniipit.webp
      label: "Mare Ingenii Pit · known pit · NAC · 414.4 m across"
    - src: findings/assets/lroc-nac-skylight-upper-limit-2026/reiner-2m-01.webp
      label: "Reiner · impact bowl · NAC · 432 m across"
    - src: findings/assets/lroc-nac-skylight-upper-limit-2026/sulpicius-01.webp
      label: "Sulpicius · impact bowl · NAC · 432 m across"
    - src: findings/assets/lroc-nac-skylight-upper-limit-2026/apollo17-2m-01.webp
      label: "Apollo 17 · impact bowl · NAC · 512 m across"
    - src: findings/assets/lroc-nac-skylight-upper-limit-2026/rumkerdome1-01.webp
      label: "Rümker · impact bowl · NAC · 264 m across"
    - src: findings/assets/lroc-nac-skylight-upper-limit-2026/ingeniipit-01.webp
      label: "Ingenii north 1 · likely stereo spike · NAC · 320.6 m across"
    - src: findings/assets/lroc-nac-skylight-upper-limit-2026/ingeniipit-02.webp
      label: "Ingenii north 2 · likely stereo spike · NAC · 320.6 m across"
    - src: findings/assets/lroc-nac-skylight-upper-limit-2026/ingeniipit-03.webp
      label: "Ingenii north 3 · likely stereo spike · NAC · 320.6 m across"
summary_rows:
  - label: mapped area
    value: "4,554.8 km² in 18 fields"
    dim: "1,054,341,118 valid elevation pixels"
  - label: confidence filter
    value: "55/65 peaks rejected (84.6%)"
    dim: "10 passed, including 3 known pits"
  - label: optical review
    value: "4 impact bowls and 3 likely stereo spikes"
    dim: "No additional skylight confirmed"
  - label: conditional 95% upper limit
    value: "7.89 × 10⁻⁴ per km²"
    dim: "3,794.93 km² outside control fields, assuming full sensitivity"
reproduce:
  command: "python3 findings/code/lroc-nac-skylight-upper-limit-2026/reproduce.py"
  files:
    - path: findings/code/lroc-nac-skylight-upper-limit-2026/reproduce.py
      label: "Recalculate the rankings, confidence decisions and Poisson bounds"
    - path: findings/code/lroc-nac-skylight-upper-limit-2026/README.md
      label: "Data sources, definitions and visual review"
    - path: findings/code/lroc-nac-skylight-upper-limit-2026/fields.csv
      label: "Terrain grids, mapped areas and per-field counts"
    - path: findings/code/lroc-nac-skylight-upper-limit-2026/sites.csv
      label: "All ten survivors and four veto examples plotted here"
    - path: findings/code/lroc-nac-skylight-upper-limit-2026/atlas.csv
      label: "LROC Pits Atlas positions and record numbers"
    - path: findings/code/lroc-nac-skylight-upper-limit-2026/confidence.json
      label: "Rim and floor confidence histograms"
    - path: findings/code/lroc-nac-skylight-upper-limit-2026/profiles.csv
      label: "Two height profiles per survivor with confidence codes"
    - path: findings/code/lroc-nac-skylight-upper-limit-2026/frames.csv
      label: "Optical products, scales and valid pixel counts"
    - path: findings/code/lroc-nac-skylight-upper-limit-2026/scores.csv
      label: "Individual calibration scores"
    - path: findings/code/lroc-nac-skylight-upper-limit-2026/survey.json
      label: "Survey totals, selection cuts and calibration summaries"
    - path: findings/code/lroc-nac-skylight-upper-limit-2026/SHA256SUMS.txt
      label: "Integrity checks for the data and images"
  data_inputs: "LRO-L-LROC-5-RDR-V1.0, volume LROLRC_2001, NAC_DTM terrain, confidence and orthoimage products. LROC Pits Atlas positions on 2026-12-30."
credit:
  observed_by: "NASA/GSFC/ASU, Lunar Reconnaissance Orbiter Camera team"
  measured_by: "Brian Jordan (@bcjordan), with AI-assisted analysis and verification"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Lunar Reconnaissance Orbiter Camera (LROC) Narrow Angle Camera (NAC)"
  release: "NASA Planetary Data System, LRO-L-LROC-5-RDR-V1.0, doi:10.17189/1520341"
  usage_rules: "Public-domain PDS data. Derived displays credit NASA/GSFC/ASU, LROC. Current LROC Science Operations Center credit is NASA/GSFC/Intuitive Machines."
known_check:
  date: "2026-12-30"
  sources:
    - "LROC Pits Atlas, Wagner and Robinson, https://www.lroc.asu.edu/atlases/pits/list"
    - "Skydex findings and follow-ups at a35df2ba659b13895b9dc37e142413a5addddc2b"
  result: "Matching within 250 m on the lunar surface identified three known pits among ten survivors. No equivalent field audit was found in the checked Skydex records."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/lroc-nac-skylight-upper-limit-2026/sites.csv", "x": "rim_good_pct", "y": ["floor_bad_pct"], "by": "review"}
    mode: "scatter"
    x_label: "High-confidence rim pixels (%)"
    y_label: "Flagged interior pixels (%)"
    series:
      - label: "Known pit"
        style: points
        points:
          [[95.74, 26.74], [94.81, 10.93], [89.8, 13.22]]
      - label: "Impact bowl"
        style: points
        points:
          [[97.26, 36.11], [94.61, 38.3], [96.31, 35.56], [92.33, 40.44]]
      - label: "Likely stereo spike"
        style: points
        points:
          [[96, 23.81], [93, 42.86], [95, 33.33]]
      - label: "Veto sample"
        style: points
        points:
          [[40, 76.19], [92, 80.95], [57.67, 46.22], [62.93, 78.67]]
---

## Plain-language summary

A hole in a lunar height map can mark a real opening where the cameras could not measure the floor. In this search, all three gaps that passed the surrounding terrain checks were known pits. The other seven leads had measurable floors, and none showed convincing evidence of a new skylight.

## Introduction

Shadows can hide steep walls from one camera view, leaving gaps when two views are combined to estimate height. Can the terrain around a gap distinguish a pit from a failed stereo measurement?

## Methods

I searched 18 [LROC stereo terrain models](https://doi.org/10.17189/1520341) for steep depressions with measured floors and for compact gaps with inward slopes around at least 14 of 16 sectors. I used each model’s `*_CONF.IMG` confidence map to check the surrounding terrain, then compared the surviving peaks with 278 [LROC Pits Atlas](https://www.lroc.asu.edu/atlases/pits/list) positions within 250 m. The score used no catalog positions, although inspection of the known pits informed the gap search.

## Results

The confidence filter removed **55 of 65 peaks (84.6%)**. All three known pits ranked first by score among survivors in their own fields.

| Known pit | Atlas offset | Score | Rank |
|---|---:|---:|---:|
| Marius Hills Pit | 7.5 m | 2.9559 | 1/1 |
| Mare Tranquillitatis Pit | 3.2 m | 3.1795 | 1/1 |
| Mare Ingenii Pit | 4.9 m | 62.2889 | 1/4 |

I reviewed all 7 unmatched peaks in 2 m relief and optical images sampled at 0.60–2.0 m per pixel. Four showed bright rims and simple bowls consistent with fresh impacts. Three narrow depressions near Mare Ingenii lacked corresponding openings in two orbital views, suggesting stereo errors. The plot includes four examples that failed the confidence filter.

On a high-quality Marius patch, score AUROC was 0.99740 against simulated bowls and 0.99795 against selected terrain peaks. Before confidence filtering, the shape cuts passed 100/100 simulated steep pits and 19/100 simulated bowls.

## Discussion

With zero new detections, a uniform Poisson model gives a one-sided 95% upper limit of **7.89 × 10⁻⁴ per km²** over 3,794.93 km² outside the three control fields, assuming complete detection. Including those fields gives 6.58 × 10⁻⁴ per km² over 4,554.77 km² under the same assumption. The fields were selected, and the injections tested only one branch of the search. Measuring the true sensitive area requires injecting pits across terrain types and carrying them through stereo reconstruction, confidence filtering and optical review.
