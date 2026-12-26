---
parent: tic-167692429-eclipses-ending
id: unequal-radii-grazing-return
title: "TIC 167692429 has unequal stellar radii and may have skipped one eclipse before a final graze"
kind: follow-up
author: "@uson1x"
date: 2026-12-26
summary: "Thirteen central eclipses give a stellar radius ratio near 0.77. A three-body fit predicts a miss on 3 August 2026 followed by a brief return below one millimagnitude. No observation of that return is claimed."
evidence:
  - label: TESS aperture data
    value: "1,485 ten-minute QLP samples across 13 eclipses in sectors 36–39"
  - label: Radius ratio B/A
    value: "0.761–0.787 across separate event fits, 0.776 in the nominal dynamical fit"
  - label: Withheld main eclipses
    value: "Nine events after July 2025, maximum timing error 0.88 min, mean absolute depth error 0.66 mmag"
  - label: Predicted main eclipse
    value: "23 August 2026, 0.59–0.91 mmag across 23 fits, unconfirmed"
images:
  figure: findings/followups/tic-167692429-eclipses-ending/assets/unequal-radii-grazing-return/figure.webp
  figure_caption: "Left, the flat floor of a 2021 secondary eclipse favors unequal radii. Right, each point represents a modeled conjunction. The shaded envelope spans 23 fits. Negative overlap means the disks miss."
reproduce:
  command: python3 findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/run.py
  data_inputs: "MIT QLP at MAST, parent TESS and ATLAS tables, Borkovits et al. (2020) Table 4. The supplied aperture samples and secondary-window summaries allow offline reproduction."
  files:
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/README.md
      label: "Methods, input hashes, caveats and archive retrieval"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/run.py
      label: "Reproduce all fits, checks and figure offline"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/aperture.py
      label: "Extract the aperture samples and fit each eclipse separately"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/coverage.csv
      label: "All 16 candidate windows and accepted cadence counts"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/qlp.csv
      label: "The 1,485 ten-minute TESS QLP samples"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/radii.csv
      label: "Single-event radius fits and equal-radius comparisons"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/crosscheck.py
      label: "Independent integration with general monotone quadratic limb darkening"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/crosscheck.csv
      label: "Profile residuals for 43 ratios across 13 events"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/eclipses.py
      label: "Three-body integration, light time and disk overlap"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/solve.py
      label: "Orbital elements, sector calibration and optimization"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/analyse.py
      label: "Fit variants, holdout and predictions"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/solutions.csv
      label: "The 23 fitted parameter sets and residual diagnostics"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/holdout.csv
      label: "Prediction errors in the nine withheld main eclipses"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/forecast.csv
      label: "46 main conjunctions per solution through April 2027"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/secondary.csv
      label: "Model peaks and published secondary averages"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/grazing.py
      label: "Independent QLP secondary-window measurements"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/grazing.csv
      label: "Fainter secondary-eclipse calibration test"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/offsets.csv
      label: "Neighboring off-event windows from the same sectors"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/verify.py
      label: "Summary statistics and direct integration checks"
    - path: findings/followups/tic-167692429-eclipses-ending/code/unequal-radii-grazing-return/figure.py
      label: "Regenerate the diagnostic figure"
---

## What the flat eclipses measure

When the smaller star passes behind the larger one, its light can disappear completely for part of an eclipse. [Borkovits (2022), Fig. 5](https://arxiv.org/abs/2201.01243), identified these central eclipses in TIC 167692429. They offer a test of the nearly equal radii listed in both earlier [stellar models (Table 4)](https://arxiv.org/abs/2002.06902).

I fitted 13 well-covered eclipses separately using [MIT QLP](https://doi.org/10.17909/t9-r086-e880) aperture photometry. The fitted radius of star B, hidden at secondary eclipse, spans **76–79% of A’s radius**. A separate calculation lets every event have its own duration, impact parameter, brightness scale and monotone quadratic limb darkening. Its pooled residual is 0.69 parts per thousand at a radius ratio of 0.775, versus 2.17 at equal radii.

## Did the main eclipse briefly return?

I fitted a three-body orbit to Josh Ludan’s 158 TESS midpoints and 9,815 brightness samples. A retrospective test using only measurements through July 2025 recovered all nine later main eclipses within 0.88 minutes. The mean absolute depth error was 0.66 millimagnitudes (mmag).

The model predicts **5.65 mmag on 23 July 2026**, then a miss on 3 August. As the third star swings past, the projected separation at conjunction shrinks again by 2.1% of the combined radii. All 23 fits predict renewed overlap on 13 August, peaking at **0.59–0.91 mmag on 23 August**. They disagree about 23 September. All predict a miss by 3 October and again at barycentric MJD 61409.117 on 4 January 2027.

These are model ranges. Even a 0.6% change in the effective combined radius could erase the nominal August gap. Ten predicted secondary-eclipse windows in a separate QLP check gave a mean absolute error of 0.39 mmag. The proposed return remains unobserved here. A clear January eclipse would challenge the model.

**AI disclosure.** OpenAI Codex wrote and ran the calculations, including a separate implementation of the eclipse geometry, and drafted this follow-up.
