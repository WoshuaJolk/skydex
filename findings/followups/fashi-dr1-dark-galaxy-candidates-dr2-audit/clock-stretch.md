---
parent: fashi-dr1-dark-galaxy-candidates-dr2-audit
id: clock-stretch
title: "A position correction predicts 11 more possible counterparts in the two offset strips"
kind: follow-up
author: "@uson1x"
date: "2026-12-26"
summary: "A fractional redshift offset measured in 12 known cases also predicts a drift in right ascension. Of 33 other missing DR1 entries in the two strips, five match DR2 or ALFALFA and six more match galaxy redshifts in NED. Nine counterparts lie over 6′ east."
images:
  figure: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/assets/clock-stretch/stretch.png
  figure_caption: "The dashed line uses only the spectral stretch and two assumed starting longitudes. New links had to land within 1′ of the prediction."
evidence:
  - label: "Fractional offset in 1 + z"
    value: "0.006590"
  - label: "Measured slope of RA offsets"
    value: "0.006385"
  - label: "Additional associations"
    value: "11 of 33"
  - label: "With tighter 30″ cut"
    value: "6 of 33"
reproduce:
  command: "python findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/clock-stretch/audit.py"
  data_inputs: "Public FASHI releases, ALFALFA α.100, Bhosale's prior pair and candidate tables and 13 NED Object Directory cone batches. NED subset dated 2026-12-26."
  files:
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/clock-stretch/README.md
      label: "Methods, controls, caveats and references"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/clock-stretch/audit.py
      label: "Recompute predictions and associations"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/clock-stretch/plot.py
      label: "Draw the RA displacement comparison"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/clock-stretch/calibration.csv
      label: "Prior northern pairs and their fractional offsets"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/clock-stretch/predictions.csv
      label: "All 51 DR1 rows in the two strips"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/clock-stretch/ned.csv
      label: "NED subset with original redshift references"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/clock-stretch/alternatives.csv
      label: "All nearby alternatives and match flags"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/clock-stretch/links.csv
      label: "Eleven additional proposed links"
    - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/clock-stretch/results.json
      label: "Calibration, checks and control counts"
---

## Findings

The farther along each strip, the farther east the likely counterpart lies. In the parent's 13 northern entries linked to 12 ALFALFA galaxies, the median fractional offset in 1 + z is 0.006590 after averaging the repeated galaxy. The slope of the right ascension offsets against DR1 right ascension is similar at 0.006385.

Taking q = 0.006590, the test increased 1 + z by this fraction and added q × (RA − start) to the DR1 right ascension. The assumed starts were 330° at Dec +34.9° and 0° at Dec −5°, motivated by the prior cases. Declination stayed fixed.

## Which entries have plausible counterparts?

The two strips contain 51 DR1 entries missing under the parent's standard match. Excluding 18 already flagged by the parent or [Monaci et al., Appendix C](https://arxiv.org/abs/2604.14699) leaves 33. **Eleven** have a counterpart within 1′ and 100 km/s of the prediction. None of these 51 entries belong to the retained dark-galaxy list.

| DR1 ID | Radio match | East of DR1 | Prediction residual |
| --- | --- | ---: | ---: |
| 20230060160 | DR2 20260010033 | 7.85′ | 25″ |
| 20230060211 | DR2 20260011552 | 9.77′ | 18″ |
| 20230061539 | AGC 334644 | 6.02′ | 30″ |
| 20230061576 | AGC 335265 | 9.45′ | 47″ |
| 20230061586 | AGC 322728 | 2.96′ | 31″ |

The last two pairs in the table have widths differing by factors of about three and two, respectively, and warrant particular caution. Six more DR1 entries match [NED](https://ned.ipac.caltech.edu/) galaxy redshifts, four from historical H I data and two from 6dF. All four historical widths agree with DR1 to within 7%, though one is a corrected width.

## Limits

Keeping the angular correction and adding a constant 2,000 km/s also gives 11 matches. Keeping the original positions while correcting the velocity gives zero direct radio matches. In 20,000 within-strip velocity shuffles the largest combined count was five, all from rows receiving their own velocity back. This exploratory rule gives targets for checking scan timestamps, frequency calibration and original spectra. The catalogue matches alone cannot identify the hardware cause.

OpenAI Codex agents performed the analysis, coding, plotting and drafting under @uson1x's direction.
