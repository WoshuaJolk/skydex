---
parent: alfalfa-pair-centroids
id: fashi-dr1-pair-separations
title: "FAST puts the same close galaxy pairs farther apart than Arecibo does"
kind: follow-up
author: "@uson1x"
date: "2026-12-26"
summary: "For 67 close pairs identified in both surveys, FAST DR1 radio positions give a mean separation 25.1″ larger than ALFALFA. The difference is strongest where the two hydrogen lines overlap in velocity. A separate FAST sample reverses the parent result."
images:
  figure: findings/followups/alfalfa-pair-centroids/assets/fashi-dr1-pair-separations/two-surveys.png
  figure_caption: "Each point compares two radio measurements of the same galaxy pair. Positive values indicate greater separation in FAST. The left panel uses ALFALFA velocity widths to classify overlap. The right panel shows means with 95% pair bootstrap intervals."
evidence:
  - label: Matched close pairs
    value: "51 of 67 farther apart in FAST, mean difference +25.1″ (15.5 to 34.8″)"
  - label: Overlapping velocity intervals
    value: "44 of 49 farther apart in FAST, mean +37.4″"
  - label: Wider pairs
    value: "289 pairs at 7–30′, mean +2.9″ (−0.8 to 6.6″)"
  - label: Separate low-velocity FAST sample
    value: "204 pairs with a mean outward displacement of 6.2″ per galaxy"
reproduce:
  command: "python3 findings/followups/alfalfa-pair-centroids/code/fashi-dr1-pair-separations/compare.py --fetch --sdss && python3 findings/followups/alfalfa-pair-centroids/code/fashi-dr1-pair-separations/figure.py"
  files:
    - path: findings/followups/alfalfa-pair-centroids/code/fashi-dr1-pair-separations/compare.py
      label: Retrieve FASHI DR1 and repeat the parent geometry on both samples
    - path: findings/followups/alfalfa-pair-centroids/code/fashi-dr1-pair-separations/figure.py
      label: Rebuild the plot
    - path: findings/followups/alfalfa-pair-centroids/code/fashi-dr1-pair-separations/matched.csv
      label: Matched AGC and FAST identifiers and measured angular separations
    - path: findings/followups/alfalfa-pair-centroids/code/fashi-dr1-pair-separations/separate.csv
      label: Separate FASHI DR1 pairs and projected offsets
    - path: findings/followups/alfalfa-pair-centroids/code/fashi-dr1-pair-separations/checks.json
      label: Uncertainty intervals and robustness checks
    - path: findings/followups/alfalfa-pair-centroids/code/fashi-dr1-pair-separations/README.md
      label: Methods, controls, interpretation and credits
  data_inputs: "FASHI DR1 Tables 2–5, ALFALFA α.100, Yu et al. 2022 Table 2 and MPA-JHU SDSS DR7. The script imports the parent analysis in the same repository."
---

## Findings

Would a different radio telescope also place the two hydrogen sources closer together than their optical counterparts? We looked for the parent pairs in [FASHI DR1](https://zcp521.github.io/fashi). We used the first release because [many DR2 positions coincide with ALFALFA](https://skydex.org/fashi-alfalfa-position-dependence).

We kept the parent optical separations of 3.5′ to <7′ and the same partners for both telescopes. Both members of 70 pairs had reciprocal nearest radio matches within 180″ and 100 km/s. In 67 pairs both matches agreed with the published FASHI crossmatch. Their mean separations were **302.6″ in Arecibo, 310.5″ in visible light and 327.6″ in FAST**.

| Sample | Pairs | FAST minus Arecibo separation, 95% pair bootstrap interval |
|---|---:|---:|
| All matched close pairs | 67 | +25.1″ (15.5 to 34.8) |
| Overlapping ALFALFA half-height intervals | 49 | +37.4″ (26.8 to 48.2) |
| Other close pairs | 18 | −8.5″ (−19.5 to 1.9) |
| Wider pairs at 7–30′ | 289 | +2.9″ (−0.8 to 6.6) |

The overlap comparison is exploratory. Using FAST widths and velocities to identify overlapping lines instead gives +37.5″ for 51 pairs. Requiring both optical positions to agree across catalogs within 10″ leaves 42 close pairs with a mean difference of +23.7″.

The inward shift also **reversed** in a separate sample of 204 close FAST pairs with velocity differences below 50 km/s and no ALFALFA matches under these cuts. Radio centers averaged 6.2″ outward per galaxy. The matched comparison shows why the original result cannot establish a universal physical displacement. Both beams span several arcminutes, and [separating nearby signals](https://arxiv.org/abs/2312.06097) can affect which pairs enter each catalog and where their centers fall.

This work uses FAST data from the Chinese national facility operated by NAOC, ALFALFA and SDSS. OpenAI Codex agents ran the analysis, independently checked the matches and prepared this follow-up for @uson1x.
