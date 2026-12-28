---
parent: jwst-brown-dwarf-phosphine-census
id: ulas-j1316-exomol-test
title: ULAS J1316+0755 strengthens as a phosphine candidate with ExoMol opacities, one check narrowly missed
kind: follow-up
author: Jay Dine (@AlphaBetaGammaChi)
date: '2026-12-23'
summary: With ExoMol opacities and the published temperature and velocity, the PH3 pattern in ULAS J1316+0755 is 1.34 +- 0.09 versus 0.57 at most in 13 comparison dwarfs. The shifted-template check gives 2.9 sigma, just under the pre-set 3. Candidate only.
reproduce:
  command: python3 findings/followups/jwst-brown-dwarf-phosphine-census/code/ulas-j1316-exomol-test/ph3_exomol_test.py
  files:
  - path: findings/followups/jwst-brown-dwarf-phosphine-census/code/ulas-j1316-exomol-test/ph3_exomol_test.py
    label: Download and fit script (numpy only)
  - path: findings/followups/jwst-brown-dwarf-phosphine-census/code/ulas-j1316-exomol-test/results.csv
    label: Every fit quoted here
  data_inputs: Public JWST NIRSpec G395H x1d spectra from MAST (GO 4668, 2124, 4084, 4539, 5814); ExoMolOP R=15000 cross-sections
images:
  figure: findings/followups/jwst-brown-dwarf-phosphine-census/assets/ulas-j1316-exomol-test/figure.webp
  figure_caption: Fitted PH3 strength in the main feature (4.290-4.315 um) against the rest of 4.10-4.40 um. ULAS J1316+0755 lies between 13 comparison dwarfs and Wolf 1130C. Bars are chi-squared-scaled fit errors only.
evidence:
- label: PH3 amplitude (765 K, order 4)
  value: 1.34 +- 0.09 (1 = 1e-7 in the parent slab model); Wolf 1130C 2.47 +- 0.05
- label: Comparison dwarfs
  value: 13 late-T dwarfs, highest 0.57 (simple model) or 0.76 (flexible model)
- label: Main feature vs rest
  value: 1.37 +- 0.10 vs 1.31 +- 0.11
- label: Four exposures, two slits
  value: 1.26, 1.36, 1.30, 1.42 (each +- 0.10-0.11)
- label: Shifted-template z
  value: 2.9 (pre-set cut 3; not met). Range 2.1-5.7 over temperature, continuum order and model
---

## Findings
- **Changes from the parent census:** ExoMol cross-sections (SAlTY PH3, hot lines included) replace HITRAN. The temperature is 765 K instead of 940 K (606 and 940 K are also run), and templates are shifted by the published velocity of +24.8 km/s (arXiv:2609.28746).
- **Four of five pre-set checks pass:** the two slits agree; the amplitude exceeds all 13 comparison dwarfs; the best PH3 velocity is within 10 km/s of the object's; and the main feature and the remaining lines give the same amplitude.
- **One check narrowly fails:** the shifted-template statistic is 2.9 at 765 K with the parent's continuum order, against a cut of 3. Shifts here span 0.06-0.20 um, not the parent's 0.06-0.30 um.
- **Rough scale:** relative to Wolf 1130C (0.100 ppm, Burgasser et al. 2025), the order-4 fits at 606-940 K imply about 0.04-0.07 ppm. This is not a retrieved abundance.

## Caveats
- The single-layer model fits poorly (reduced chi-squared 14.9), so true errors exceed those quoted. Most comparison dwarfs also show a small positive amplitude.
- With the parent's settings, this code gives 1.87 for ULAS J1316+0755 (parent 2.33) and 2.38 for Wolf 1130C (parent 2.56). The line lists differ; the cause was not isolated.
- The checks were written down before fitting, but knowing the parent's result. HITRAN was unavailable, so the switch to ExoMol and the main-versus-rest check were added before any ExoMol fit, after a first test using Wolf 1130C's own spectrum as template. In that test the target showed 0.31 of Wolf 1130C's pattern, but the main feature (0.21) and the rest (0.39) disagreed.
- 13CO2 was not included. The flexible model was exploratory.
- A layered atmospheric retrieval is the next decisive test. Analysis and drafting used Claude (Anthropic).
