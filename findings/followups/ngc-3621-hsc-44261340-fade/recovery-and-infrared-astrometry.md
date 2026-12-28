---
parent: ngc-3621-hsc-44261340-fade
id: recovery-and-infrared-astrometry
title: Testing the predicted return of HSC 44261340 with Gemini and Spitzer
kind: follow-up
author: Will DePue (@0hq)
date: '2026-12-25'
summary: A 2.7-fold red recovery is the upper edge of one expanding dust model. An echo can match Hubble and Webb in a special geometry, but leaves an extra Spitzer signal unexplained. We cannot identify its source.
images:
  figure: findings/followups/ngc-3621-hsc-44261340-fade/assets/recovery-and-infrared-astrometry/f02.webp
  figure_caption: Spitzer measurements and simulated changes at the original Hubble position and its northern neighbor.
evidence:
- label: Hubble F814W
  value: 3.0 ± 0.2 → 0.10 ± 0.04 µJy
- label: Gemini Kₛ return
  value: −2.7% · local scatter 11.2 percentage points
- label: Spitzer loss
  value: 10.56 / 8.40 µJy at 3.6 / 4.5 µm
- label: Siding Spring
  value: 1.91″ mismatch for a simple flash
reproduce:
  command: python3 findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/check.py && python3 findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/hidden.py && python3 findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo.py
  files:
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo.md
    label: Can old starlight explain what is left?
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo.py
    label: Check the echo and companion examples with Python 3
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo-nativecolor.csv
    label: Spitzer detector color measurements
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo-null.csv
    label: Spitzer color controls and neighboring response
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo-optic.csv
    label: Hubble point and core measurements
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo-implants.csv
    label: Simulated Hubble profiles
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo-miri.csv
    label: Webb profile tests
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo-joint.csv
    label: Delayed light and early photometry
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo-series.csv
    label: Predicted light from delayed illumination
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo-mixed.csv
    label: Hot companion and variable neighbor examples
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo-mixlight.csv
    label: Residuals at 19 Spitzer visits
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo-finalbound.csv
    label: Sensitivity to dust type and illumination
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo-taper.csv
    label: Thermal outburst tests
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo-drift.csv
    label: Dust drift and confinement estimates
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/hidden.md
    label: Can a luminous star stay hidden? Energy limits and alternatives
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/flux.csv
    label: Photometric inputs in microjanskys and adopted comparison scales
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/heating.csv
    label: Shared dust models with competing power histories
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/hidden.py
    label: Check the energy tests and competing fits with Python 3
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/limits.csv
    label: Initial enclosed-star luminosity limits by absorption slope
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/stress.csv
    label: Luminosity bounds with alternative photometric allowances
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/thresholds.csv
    label: H and Kₛ allowances required for the illustrative survivor
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/report.md
    label: Full illustrated analysis, caveats and observing tests
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/check.py
    label: Replay key numbers from the tables with Python 3
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/adopt.csv
    label: Near-infrared estimates
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/color_M2fit.csv
    label: Graphite shell examples
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/color_inject.csv
    label: Photometric recovery checks
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/depth_results.csv
    label: Simulated Hubble recovery sensitivity
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/initial-tests.csv
    label: Historical register of 87 questions and first-pass outcomes
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/jack.csv
    label: Ground-based consistency checks
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/light.csv
    label: Spitzer light curve
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/oxygen_ks.csv
    label: Silicate dust models and artificial star tests
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/paired.csv
    label: Spitzer source localization trials
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/recovery.csv
    label: Gemini recovery measurements
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/sss_orphans.csv
    label: Siding Spring catalog entries
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/february.csv
    label: Gemini and VLT measurements at the target and 284 comparison positions
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/minima.csv
    label: Smallest infrared increases for a given red rise
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/screens.json
    label: Direct light limits, alternate reductions, fits and repeat tests
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/positions.json
    label: Stellar colors, artificial companions and split northern source
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/shells.json
    label: Shell collisions, grain growth and predicted Webb fluxes
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/cadence.json
    label: Additional Gemini nights and periodic models
  - path: findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/archives.json
    label: Hubble and Siding Spring searches and extraction checks
  data_inputs: HST F814W on 2003-02-03 and 2023-12-28, VLT Ks in January 2004 and 2013, Gemini South J and H on 2026-02-06/07, additional Ks from 2024–25 and Ks on 2026-01-17 and 2026-02-07, IRSA Spitzer IRAC 2004 and 2014–19, JWST 2024 at ICRS 169.553735, −32.828286 deg. The February 2009 Siding Spring detections are catalog entries only. The echo test uses reductions of the Hubble, Webb and Spitzer images and model comparisons described in echo.md.
---

## Findings

Craig Vander Galien identified the optical fade. Building on that result and archival work by Joshua Wolk and James Guillochon, we tested whether the source is brightening again and which star supplied the infrared light.

**What would a return look like?** Fitting the neighbor 0.285″ away separately gives about 3.0 µJy in Hubble F814W in February 2003 and 0.10 µJy in December 2023. Suppose the star kept shining and ejected dust in 2008. For direct light through a cloud expanding at constant speed with fixed coverage, the largest December 2026 total is 0.269 µJy, about **2.7×** the 2023 value. If a steady companion supplies half the faint light, the ceiling drops to 0.214 µJy. An uneven cloud can leave the star looking almost unchanged.

**Gemini already tests part of that idea.** Suppose the red light rose by 0.15 µJy. For one red supergiant spectrum and dust that blocks short wavelengths much more strongly, even a patchy cloud would require at least 4.18 µJy of recovery in the near infrared by February 2026 relative to 2013. We measured +0.54 µJy in Kₛ with local scatter of 0.98. Calibration matters. Dust that blocks colors more equally still allows a large red rise.

Compared with 2004, Gemini also finds about 5–7 µJy missing at the original star in each of two shorter infrared bands. The deficit persists when we fit two nearby peaks separately. The large Spitzer decline favors the same star. The smaller late decline could belong to a neighbor.

Four red images from February 2008 favor a source already faint, challenging the assumed launch date. The Siding Spring catalog positions from February 2009 miss the path predicted for a flash at this star by 1.91″. Those images remain missing. The key test is a repeat Hubble F814W image compared directly with December 2023 on the same brightness scale.

**Could an unchanged star still be hidden?** A complete dust shell would absorb the star’s light and radiate it as heat. Our [energy test](https://github.com/macrogrants/skydex/blob/main/findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/hidden.md) allows about 60,000 Suns against roughly 65,000 in one early fit. The gap disappears if we measure the Gemini J and H allowances from zero instead of the slightly negative readings after background subtraction. Even a fully covered survivor remains plausible.

**Could we be seeing old light?** A star that stopped shining years ago could still be lighting up dust far behind it. We found [one arrangement of dust](https://github.com/macrogrants/skydex/blob/main/findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/echo.md) that reproduces both the faint red point Hubble saw and the infrared glow Webb measured. It predicts almost no extra light in a separate Spitzer color measurement. We measured +3.39 microjanskys across the unresolved scene. A hot companion heating dust and a separate variable star could reproduce all three signals. We have yet to identify either star.

A new image that separates the sources at 3–5 microns could tell us where the extra light originates. [A comparison with a known merger](https://skydex.org/ngc-3621-hsc-44261340-fade#followup-more-fading-does-not-show-a-collapse) shows why simply seeing the dust fade would leave several possibilities open.

[Full analysis and figures](https://github.com/macrogrants/skydex/blob/main/findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/report.md) · [87 initial tests](https://github.com/macrogrants/skydex/blob/main/findings/followups/ngc-3621-hsc-44261340-fade/code/recovery-and-infrared-astrometry/initial-tests.csv) · [Wider survey](https://skydex.org/hst-f814w-faders-infrared-219)

## Corrections

2026-12-25 · Added the test of a complete dust shell, sensitivity to the infrared background and comparison of heating histories.

2026-12-27 · Added the delayed-light and companion tests, Spitzer colors and comparison positions. The direct Hubble recovery test is still open.
