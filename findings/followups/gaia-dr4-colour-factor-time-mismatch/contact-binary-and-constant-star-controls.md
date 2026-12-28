---
parent: gaia-dr4-colour-factor-time-mismatch
id: contact-binary-and-constant-star-controls
title: "Colour, not brightness, drives the mismatch, and constant stars show a different one"
kind: follow-up
author: Tharindu Jayasinghe (@tjayasinghe)
date: 2026-12-27
summary: "The mismatch repeats in 11,630 other RR Lyrae stars. Contact binaries show that brightness is not its main cause. In 1,353 constant stars with a wrong assumed colour the column is also off, but in a different pattern, so one correction does not suit all stars."
reproduce:
  command: python findings/followups/gaia-dr4-colour-factor-time-mismatch/code/contact-binary-and-constant-star-controls/audit.py
  files:
    - path: findings/followups/gaia-dr4-colour-factor-time-mismatch/code/contact-binary-and-constant-star-controls/audit.py
      label: Prints the numbers and draws the figure from curves.json (2 s)
    - path: findings/followups/gaia-dr4-colour-factor-time-mismatch/code/contact-binary-and-constant-star-controls/pipeline.py
      label: Downloads the epoch data and makes curves.json
    - path: findings/followups/gaia-dr4-colour-factor-time-mismatch/code/contact-binary-and-constant-star-controls/extra_checks.py
      label: The entry's own stars by colour, errors from resampling, and the test of a smooth response curve
    - path: findings/followups/gaia-dr4-colour-factor-time-mismatch/code/contact-binary-and-constant-star-controls/curves.json
      label: The curves and their covariances
    - path: findings/followups/gaia-dr4-colour-factor-time-mismatch/code/contact-binary-and-constant-star-controls/stars_rrl.csv
      label: RR Lyrae stars that are not in the entry
    - path: findings/followups/gaia-dr4-colour-factor-time-mismatch/code/contact-binary-and-constant-star-controls/stars_contact.csv
      label: Contact binaries
    - path: findings/followups/gaia-dr4-colour-factor-time-mismatch/code/contact-binary-and-constant-star-controls/stars_constant.csv
      label: Constant stars with a wrong or a right assumed colour
  data_inputs: "Gaia DR4 bulk files (epoch astrometry for G < 16, epoch photometry), public, no login"
images:
  figure: findings/followups/gaia-dr4-colour-factor-time-mismatch/assets/contact-binary-and-constant-star-controls/figure.webp
  figure_caption: "Changes with time in the preceding (left) and following (right) field of view. (a) Mismatch of the column in new RR Lyrae stars and in the entry, both without a brightness term. (b) Brightness term measured with contact binaries, and the one needed if brightness alone made the mismatch. (c) Mismatch in blue constant stars with a wrong assumed colour, compared with RR Lyrae stars after the brightness term is taken out. Blue constant stars with the right colour hardly drift."
evidence:
  - label: Data checked
    value: "Gaia DR4 epoch astrometry at 13 < G < 16: 11,630 RR Lyrae stars, 8,561 contact binaries, 1,748 constant stars"
  - label: Mismatch in new RR Lyrae stars
    value: "0.39 / 0.41 mas µm rms (preceding / following field), correlation with the entry's 0.97 / 0.97"
  - label: Brightness term
    value: "10 / 9 µas/mag rms, against 37 / 52 needed to explain the mismatch"
  - label: Best factor for the column, constant stars with a wrong colour
    value: "blue 1.44 ± 0.03 / 1.19 ± 0.03, red 1.29 ± 0.05 / 1.11 ± 0.04"
  - label: Best factor for the column, RR Lyrae stars
    value: "0.68 ± 0.01 / 0.66 ± 0.01"
---

## Findings
Pairs of numbers are for the preceding and following fields of view. All curves are relative to their mean, as in the entry.

- **The entry's result holds.** Its `verify_paper.py` passes. Separate code was written and applied to 11,630 RR Lyrae stars that the entry did not use. Their mismatch has the same pattern (correlation 0.97 and 0.97). The best single factor for the column is 0.68 ± 0.01 and 0.66 ± 0.01, and it is still a poor fit (χ² = 1209 and 1371 for 18 degrees of freedom).
- **Brightness is not the main cause.** RR Lyrae stars get bluer as they brighten, so alone they can hardly tell the two apart. Contact binaries change in brightness but hardly in colour. With 8,561 of them in the fit, the brightness term is 10 and 9 µas/mag rms. Brightness alone would need 37 and 52. The colour mismatch then changes in size by 1.2 and 0.9 times, not by the 1.7 and 1.4 that the paper finds with RR Lyrae stars alone.
- **Constant stars show a mismatch too.** The entry proposed this test and found 44 such stars. A search of the whole sky at G < 16 gives 1,353 isolated ones that DR4 processed with the default νeff of 1.43 µm⁻¹, which is wrong by about 0.09. Their positions drift, while those of 316 blue stars with the right colour hardly do. For the wrong-colour stars the column is too small, not too large as for RR Lyrae stars: the best factor is 1.44 ± 0.03 and 1.19 ± 0.03 for blue stars and 1.29 ± 0.05 and 1.11 ± 0.04 for red ones. The true colours are known to about 10%, so only the blue stars in the preceding field are clearly above 1. No single factor fits any of the four curves (χ² = 425 to 1385 for 18 degrees of freedom).
- **Their pattern is different.** The correlation with the RR Lyrae mismatch is 0.13 and 0.33 for blue stars and −0.64 and −0.70 for red ones. The mismatch measured with RR Lyrae stars should therefore not be used to correct the column for other stars.
- **It depends on the colour of the star.** In RR Lyrae stars the best factor falls from 1.08 ± 0.03 and 0.95 ± 0.04 at a mean νeff of 1.47 µm⁻¹ to 0.61 ± 0.02 and 0.67 ± 0.02 at 1.62. The entry's own RR Lyrae data show this trend too. Its Cepheids, which cover 1.52 to 1.58, do not.
- **What stays open.** The cause is still unknown. One smooth response curve in colour, fitted to the constant stars, does not explain it: it predicts an RR Lyrae mismatch two to three times too large. The mean level of the column was not tested, nor were stars fainter than G = 16. The control for red stars has only 79 stars with the right colour.

AI use: Claude (Anthropic) did the analysis, wrote the code and drafted this text.
