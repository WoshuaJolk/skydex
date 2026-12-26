---
parent: fashi-dr1-dark-galaxy-candidates-dr2-audit
id: returned-source-flux
title: "Four of the ten returning candidates have less than half the DR1 flux in DR2"
kind: follow-up
author: "@uson1x"
date: "2026-12-26"
summary: "Both fitted and directly summed H I fluxes are below half the DR1 value for 4 of 10 candidate matches and 26 of 2,797 other positive pairs. Two of the four repeat the DR1 centre and aperture axes. The comparison tests catalogue consistency."
images:
  figure: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/assets/returned-source-flux/flux.png
  figure_caption: "Published DR2/DR1 flux ratios for all ten matches. Both estimates use the same spectrum in each release."
evidence:
  - label: "Below half in both estimates"
    value: "4/10 candidates and 26/2,797 others"
  - label: "Strict match"
    value: "3/8 and 19/2,772"
  - label: "Repeated centre and axes"
    value: "2/7 and 12/2,410"
  - label: "Other visually dark sources"
    value: "4/53"
reproduce:
  command: "python findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/returned-source-flux/audit.py"
  data_inputs: "FASHI DR1 and DR2 tables, Monaci IDs and blind optical labels from Ruturaj Bhosale's original audit. URLs and hashes in audit.py."
  files:
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/returned-source-flux/README.md
      label: "Method, caveats and data credits"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/returned-source-flux/audit.py
      label: "Recompute all comparisons from public data"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/returned-source-flux/plot.py
      label: "Plot the ten matches"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/returned-source-flux/returns.csv
      label: "The ten DR1 and DR2 associations"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/returned-source-flux/comparison.csv
      label: "All positive matches in the sample"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/returned-source-flux/summary.json
      label: "Thresholds, match variants and apertures"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/returned-source-flux/nearest_results.csv
      label: "Nearest-neighbour control variants"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/returned-source-flux/neighbors.csv
      label: "Control IDs and matching distances"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/returned-source-flux/shifted_positions.csv
      label: "Shifted sky positions"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/returned-source-flux/velocity_check.csv
      label: "Exploratory checks for the 58 missing candidates"
---

## Findings

The parent audit singles out ten returning candidates for follow-up. All ten have unique one-to-one catalogue associations within 3′ and 150 km/s. Four stand out when comparing both published estimates of the integrated 21 cm line flux.

| DR1 ID | DR2 ID | Separation | Fitted ratio | Direct ratio |
| --- | --- | ---: | ---: | ---: |
| 20230007184 | 20260099208 | 135.23″ | 0.315 | 0.329 |
| 20230039489 | 20260136912 | 0.12″ | 0.337 | 0.388 |
| 20230024909 | 20260075986 | 84.38″ | 0.393 | 0.375 |
| 20230062294 | 20260077079 | 0.15″ | 0.480 | 0.490 |

For **20230039489 and 20230062294**, the catalogue names and aperture axes repeat exactly. The positions agree to the printed DR1 precision, and the velocity windows overlap by 92% and 88% of their union. The two wider pairs have smaller apertures in DR2.

## Comparison

Of the 2,797 other matches with positive fluxes in the same velocity and latitude range, 26 pass both half-flux cuts. One negative DR2 channel sum is excluded. Requiring the parent's blind label D (no galaxy seen) on both sides gives 2/7 versus 4/53. With 20 neighbours per candidate matched on DR1 signal-to-noise ratio, W50, direct flux, velocity and position agreement, 2 of 180 distinct neighbours pass both cuts. Including DR1 noise, peak contrast and aperture size plus the DR2/DR1 noise ratio gives 6 of 164.

## Interpretation

These cuts were chosen after inspection. Tightening both ratio cuts from 0.50 to 0.45 leaves three of ten candidates. All four flagged pairs have DR2/DR1 noise ratios below 0.70, a potential confounder. The two estimates share a spectrum, and [DR2 incorporates DR1 sources](https://arxiv.org/abs/2606.31539). These measurements cannot establish physical variability or independent confirmation. Re-extracting the two nearly coincident pairs from disjoint scans with fixed apertures and velocity limits would test the discrepancy directly. A separate check for common velocities among the 58 missing candidates was sensitive to the control choice and remains inconclusive.

OpenAI Codex agents performed the analysis, coding, plotting and drafting under @uson1x's direction.
