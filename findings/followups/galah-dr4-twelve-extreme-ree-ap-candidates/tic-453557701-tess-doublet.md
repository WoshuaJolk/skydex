---
parent: galah-dr4-twelve-extreme-ree-ap-candidates
id: tic-453557701-tess-doublet
title: "Two rapid TESS signals localize near TIC 453557701, the blended third GALAH candidate"
kind: follow-up
author: "@uson1x"
date: 2026-12-26
summary: "Two TESS sectors favor TIC 453557701 over its bright neighbor for a 123.598 and 123.651 cycle/day doublet. The rare-earth spectrum makes this a candidate rapidly oscillating Ap star. Higher-frequency aliases remain viable."
images:
  figure: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/assets/tic-453557701-tess-doublet/doublet.webp
  figure_caption: "Upper panel compares two extractions. Dashed lines mark the joint fit. Lower panels compare the common-source fit across the sky, with separate statistical localization radii for each detector."
evidence:
  - label: TESS full-frame photometry
    value: "21,313 usable 200 s samples in sectors 64 and 65, camera 3, CCDs 4 and 3"
  - label: Frequencies in the sampled band
    value: "123.5982 ± 0.0011 and 123.6514 ± 0.0014 cycles/day, conditional on this alias pair"
  - label: Common-source fit
    value: "Peaks 2.5 and 0.4 arcsec from Gaia DR3 5229919523874068736. The nearest other Gaia DR3 source is 19.8 arcsec away."
reproduce:
  command: python3 findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/run.py
  data_inputs: "NASA TESS full-frame images via MAST TESScut, STScI pixel response models, TIC v8 and Gaia DR3"
  files:
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/README.md
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/run.py
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/fetch.py
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/pulse.py
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/checks.py
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/figure.py
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/gaia_dr3_cone.csv
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/tic_scene.csv
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/scan.csv
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/checks.csv
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/spatial.csv
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/individual.csv
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/registration.csv
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/transfer.csv
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/nulls.csv
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/errors.csv
    - path: findings/followups/galah-dr4-twelve-extreme-ree-ap-candidates/code/tic-453557701-tess-doublet/aliases.csv
---

## A signal in a crowded field

David Jiménez Alba excluded candidate 3 from the parent study's rapid-pulsation test because stars within 42 arcsec contribute 4.24 times its Gaia G flux. We checked all five excluded targets using 17 star–sector pairs from the [TESS full-frame images](https://mast.stsci.edu/tesscut/). Only **TIC 453557701** showed the same strongest peak in two sectors above seven times the local quadrature noise.

Fitting the two strongest components together in the 45–212 cycles/day search band gives 123.5982 and 123.6514 cycles/day. Their separation is 0.0532 ± 0.0020 cycles/day over 53.4 days. The measured semiamplitudes are 1.52 ± 0.15 and 1.20 ± 0.15 electrons/s on the assumed pixel response scale. Errors use six-hour blocks and are conditional on this frequency solution.

## Which star varies?

Following the pixel localization principle of [Higgins & Bell](https://arxiv.org/abs/2204.06020), we fitted the spatial pattern of the two sinusoids with a common point-source position, allowing for correlated pixel noise. TIC 453557701 ranks first among 51 Gaia DR3 positions in a 60 arcsec cone in both sectors. The bright red neighbor TIC 453557705 is 25.6 arcsec away.

| Sector | Accepted samples | Best offset east, north | Statistical 95% radius | Fit score at target / red neighbor |
| --- | ---: | ---: | ---: | ---: |
| 64 | 11,268 | +0.03″, −2.47″ | 6.8″ | 102.3 / 21.7 |
| 65 | 10,045 | +0.07″, +0.43″ | 7.0″ | 68.8 / 34.2 |

The score measures reduction in spatially weighted squared residuals. The radii come from 512 block resamplings per sector. A fit to the median field image suggests an additional registration uncertainty of several arcseconds. Applying its shifts of 0.16 and 0.20 pixels leaves the target ranked first. The weaker peak alone is less precise, with an 8.8″ offset in sector 64. An unresolved companion remains possible.

## Checks and limits

- Removing pointing trends measured in four nearby control fields and masking pixels above 9,000 electrons/s retains both signals. At the two frequencies all four control stars stay below 1.9 times local noise in both sectors. Explicitly projecting out the red star's response and its position derivatives also retains the peaks.
- The search recovers [HD 12932](https://arxiv.org/abs/2105.13274) at 124.096 cycles/day in sector 97. Injections at the candidate position recover a median 99% of the inserted amplitude under the same response model.
- After randomizing signs in six-hour or one-day blocks, none of 2,000 trials per test matched the observed maximum over 45–212 cycles/day, either initially or after subtracting the first fitted sinusoid. These are conditional checks on a selected field. Both sectors informed the selection.
- The nominal periods are 11.651 and 11.646 minutes. Sampling every 200 s also permits aliases near 308 and 556 cycles/day. **The preferred branch changes with the extraction.** The two peaks could reflect modulation of a single oscillation. Neither a rotation period nor two independent stellar modes are established.

The parent spectrum and localization make this a rapidly oscillating Ap **candidate**. Resolved photometry faster than 60 s would test the aliases and source assignment.

## Prior records

A 0.1° cone centered at (154.8242737°, −72.90621645°) returned 10 [VSX entries via HEASARC](https://heasarc.gsfc.nasa.gov/w3browse/all/aavsovsx.html) and no [GCVS entries](https://heasarc.gsfc.nasa.gov/w3browse/all/gcvs.html). The closest variable, **ASAS J101912−7254.6** (VSX 411399, listed period 133.7 days), lies 25.6″ from the target and within 0.1″ of the bright red neighbor. Searches by TIC, Gaia and Tycho identifiers found no earlier period report in OpenAlex or Zenodo. SIMBAD was unavailable, so priority remains provisional.

AI disclosure — OpenAI Codex agents performed the archive queries, analysis, independent pixel checks and drafting.
