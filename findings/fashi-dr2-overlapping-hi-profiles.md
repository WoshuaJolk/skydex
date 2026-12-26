---
id: fashi-dr2-overlapping-hi-profiles
name: "Overlapping hydrogen profiles in FASHI DR2"
batch_count: 12
short_description: "Three catalogue entries may count the same gas twice in one telescope beam"
claim: "In 12 FASHI DR2 fields, a broad H I entry overlaps two narrower rows whose combined fitted flux is 0.75–1.21 times the broad flux. Archived Arecibo spectra illustrate the risk of counting the same emission twice."
claim_type: link
kind: "H I catalogue overlap candidates"
uat: ["H I line emission", "Galaxy pairs", "Radio spectroscopy"]
moving: false
discoverer: "@uson1x"
discovered_date: "2026-12-26"
viewer: figure
images:
  survey: legacy
  fov_arcsec: 390
  crosshair: false
  figure: findings/assets/fashi-dr2-overlapping-hi-profiles/kpg601.png
  figure_caption: "The Arecibo spectrum of AGC 331074 shows both peaks. Three FAST integration windows cover much of the same signal."
coords:
  ra_deg: 0.26910
  dec_deg: 4.52267
identifiers:
  - "KPG 601"
  - "IC 5374"
  - "IC 5375"
  - "AGC 331074"
  - "AGC 331073"
  - "FASHI 20260000101"
  - "FASHI 20260000105"
  - "FASHI 20260000111"
summary_rows:
  - label: "DR2 sample"
    value: "36 entries in 12 fields"
    dim: "all separations within each field ≤ 90″"
  - label: "Two narrower rows / broad"
    value: "0.96 median"
    dim: "0.94 by direct channel sums"
  - label: "IC 5374 and IC 5375"
    value: "6.58 vs 6.37 Jy km/s"
    dim: "two components together vs broad FAST fit"
  - label: "AGC 331074 spectrum"
    value: "10.88 vs 5.32 Jy km/s"
    dim: "three FAST windows vs each channel counted once"
reproduce:
  command: "python findings/code/fashi-dr2-overlapping-hi-profiles/survey.py && python findings/code/fashi-dr2-overlapping-hi-profiles/profiles.py"
  data_inputs: "FASHI DR1, DR2 Tables 2 and 3 (NADC 10.12149/103421), Cornell ALFALFA α.100 codes 1+2 and 12 Arecibo spectra from NED."
  files:
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/README.md
      label: "Selection, controls, prior work and data credits"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/survey.py
      label: "Download catalogues and reproduce all associations"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/profiles.py
      label: "Measure the archived Arecibo spectra"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/plot.py
      label: "Rebuild the IC 5374/5375 comparison"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/triplets.csv
      label: "Twelve overlapping systems"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/members.csv
      label: "All 36 FAST rows with Table 3 links and converted limits"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/parent_pool.csv
      label: "All 296 preselection combinations"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/results.json
      label: "Control counts and sensitivity results"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/alfalfa.csv
      label: "Arecibo catalogue neighbours"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/fast_near.csv
      label: "DR2 neighbourhoods"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/dr1_near.csv
      label: "DR1 neighbourhoods"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/comparisons.csv
      label: "Flux accounting by field and Table 3 association"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/controls.csv
      label: "Isolated comparison rows"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/archive.csv
      label: "NED spectrum paths and verification hashes"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/spectra.csv
      label: "Channel accounting in twelve archived spectra"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/pair.json
      label: "IC pair geometry and off-line correlation"
    - path: findings/code/fashi-dr2-overlapping-hi-profiles/plot_data.csv
      label: "Measured Arecibo profile averaged over three channels"
credit:
  observed_by: "FAST / FASHI collaboration (Zhang et al.) and Arecibo / ALFALFA team (Haynes et al.)."
  measured_by: "Survey teams published the line parameters. OpenAI Codex agents matched the rows and integrated the archived spectra."
  found_by: "OpenAI Codex agents under @uson1x's direction performed the search, analysis, verification, plotting and drafting."
data:
  survey: "FASHI, ALFALFA, NASA/IPAC NED"
  release: "FASHI DR2 with DR1 check, ALFALFA α.100"
  usage_rules: "Public surveys and NED spectra. FAST/NAOC acknowledgment, survey citations and archive references in the accompanying methods."
known_check:
  date: "2026-12-26"
  sources: ["Karachentsev pair 601", "ALFALFA α.100 and Haynes et al. 2018", "Zhang et al. DR2 and Tables 2–3", "NASA/IPAC NED", "Skydex FASHI entries", "arXiv and web searches for split profiles and example names"]
  result: "The galaxy pair and beam confusion are known. Haden Wasserbaech already highlighted the J131353 triple as possibly one line. Wentao Li established shared catalogue positions. No prior inventory of this twelve-field window and flux comparison was located."
reported_to: "not yet"
---

## Plain-language summary

The FAST radio telescope lists three hydrogen signals toward the galaxy pair IC 5374 and IC 5375. One entry spans both peaks in an older Arecibo spectrum, while the other two cover roughly one peak each, so adding all three may count much of the same gas twice.

## Introduction

[Karachentsev's pair 601](https://ned.ipac.caltech.edu/level5/Sept02/Keel/Keel_app1f.html) fits within one FAST beam. [FASHI DR2 Table 3](https://nadc.china-vo.org/res/r103421/) associates two narrower entries with separate ALFALFA sources, while Table 2 also contains a broad profile between their velocities.

## Methods

After a pilot comparison with ALFALFA, the search tested all 156,411 DR2 entries for a line at least 150 km/s wide flanked by two narrower entries, all within 90″ of each other. The narrower integration windows had to meet within 30 km/s and together span at least 70% of the broad window, with no cut on the flux ratio. For seven fields, the check applied each set of windows to archived [Arecibo spectra](https://arxiv.org/abs/1805.11499), counting channels separately in each window and then once across the union.

## Results

Twelve fields pass. The combined fitted flux of the two narrower entries divided by the broad flux ranges from 0.75 to 1.21, with median 0.96, or 0.94 using direct sums.

| DR2 ID toward IC 5374/5375 | Optical velocity ± catalogue error (km/s) | Fitted flux (Jy km/s) |
| --- | ---: | ---: |
| 20260000101 | 8,949.50 ± 1.24 | 3.745 |
| 20260000105 | 9,070.24 ± 1.28 | 6.365 |
| 20260000111 | 9,217.59 ± 4.02 | 2.834 |

In AGC 331074 the three windows yield 10.88 Jy km/s against 5.32 counting each channel once. The two Arecibo spectra share a grid and correlated noise. Across seven fields, catalogue flux totals within 270″ and 500 km/s give FAST/ALFALFA ratios of 1.77–2.41 in six and 1.33 in crowded UGC 5506.

## Discussion

The selection favours overlap, and somewhat wider triplets show similar flux agreement. [Haden Wasserbaech](https://skydex.org/fashi-dr2-hidden-oh-megamasers) already flagged one triple near J131353, and [shared catalogue coordinates](https://skydex.org/fashi-alfalfa-position-dependence) limit independent positional checks. Extended gas and distinct galaxies can contribute. Comparing the original FAST spatial and spectral masks would show exactly where measurements share emission and whether any rows should be combined.
