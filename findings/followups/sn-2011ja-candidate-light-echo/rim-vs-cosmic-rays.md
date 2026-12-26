---
parent: sn-2011ja-candidate-light-echo
id: rim-vs-cosmic-rays
title: "Cosmic-ray contamination inside the SN 2011ja ring leaves the rim signal intact"
kind: follow-up
author: "@uson1x"
date: 2026-12-26
summary: "A wider cosmic-ray mask reduces the 2022-only spot from 117 to 8 nJy in a fixed aperture. The ring still shows fading inside and brightening outside. Two Hubble visits leave the light-echo interpretation open."
evidence:
  - label: "Cosmic-ray flags near spot"
    value: "14 of 48 detector pixels in the first 2022 exposure, 0 of 52 in the second"
  - label: "Spot change, 2023 minus 2022"
    value: "−117 to −8 nJy after wider masking, with 96% response to an injected point"
  - label: "Ring displacement proxy"
    value: "+29.4 to +30.5 mas after masking, sensitive to template width and centre"
images:
  figure: findings/followups/sn-2011ja-candidate-light-echo/assets/rim-vs-cosmic-rays/mask.webp
  figure_caption: "Cross-convolved Hubble F555W differences on the same ±6 nJy/pixel scale. Solid circles locate the spot. The detector map shows the aperture and flagged pixels. The dashed ring marks the template radius. Bottom panels show radial changes and local injection tests."
reproduce:
  command: "python3 findings/followups/sn-2011ja-candidate-light-echo/code/rim-vs-cosmic-rays/audit.py"
  data_inputs: "MAST Hubble Advanced Products, WFC3/UVIS programmes 16239 visit 43 and 17506 visit 05. Python 3.12, NumPy, SciPy, Astropy, Requests and Matplotlib. About 0.8 GB on first run."
  files:
    - path: findings/followups/sn-2011ja-candidate-light-echo/code/rim-vs-cosmic-rays/audit.py
      label: "Run the audit and injections"
    - path: findings/followups/sn-2011ja-candidate-light-echo/code/rim-vs-cosmic-rays/archive.py
      label: "Fetch public FLC detector files and DRC cutouts"
    - path: findings/followups/sn-2011ja-candidate-light-echo/code/rim-vs-cosmic-rays/measure.py
      label: "Registration, detector masks and photometry"
    - path: findings/followups/sn-2011ja-candidate-light-echo/code/rim-vs-cosmic-rays/chart.py
      label: "Produce diagnostic figure"
    - path: findings/followups/sn-2011ja-candidate-light-echo/code/rim-vs-cosmic-rays/detector.csv
      label: "Detector counts and flags"
    - path: findings/followups/sn-2011ja-candidate-light-echo/code/rim-vs-cosmic-rays/mask_test.csv
      label: "Aperture flux and ring response by mask size"
    - path: findings/followups/sn-2011ja-candidate-light-echo/code/rim-vs-cosmic-rays/controls.csv
      label: "191 control positions and injection results"
---

## What changed

Craig Vander Galien noted a compact spot inside the ring visible only in 2022. I find that **most of its apparent fading is consistent with residual cosmic-ray contamination**. The separate pattern at the rim survives removing the affected pixels. I used the same Hubble visits as the parent and independently reduced the public pipeline products.

## The spot

At RA 196.296104°, Dec −49.524126° on the 2022 F555W mosaic, the two exposures tell different stories. Within 0.158″ of the spot, the first exposure (`ieec43acq`, 390 s) has 14 pixels with [WFC3 cosmic-ray flag 4096](https://hst-docs.stsci.edu/wfc3dhb/chapter-3-wfc3-data-calibration/3-2-uvis-data-calibration-steps) and a peak of 10,864 electrons. The second (`ieec43agq`, 320 s) has zero such flags and peaks at 161 electrons. Within 0.079″, even pixels with no flags show a median excess over the local annulus of 0.208 versus 0.028 electrons/s. The two 2023 exposures give 0.022 and 0.024 electrons/s.

I aligned the visits on 135 stars, then convolved each mosaic with the other visit's stellar point-spread function. I measured 2023 minus 2022 in a two-pixel aperture with a 3–5 pixel sky annulus. At 39.62 mas/pixel, widening the cosmic-ray mask to 1.5 pixels and taking affected locations from the other exposure changes the result from **−117 to −8 nJy**. Matched apertures at 191 nearby grid positions have a robust scatter of 10 nJy. These are aperture differences without a correction for missed light.

Two pixels on the second exposure carry unstable-pixel flags near the centre. Replacing their neighbourhoods with local medians gives −7 to −9 nJy. With the mask held fixed, adding a 0.25 µJy point to the drizzled image of the second exposure alone recovers 96% of the aperture response obtained by adding it to the complete mosaic. This checks the replacement step after image processing. Fainter astrophysical variability remains possible.

## Does the ring depend on the spot?

I fixed the centre from F814W and fitted a Gaussian radial profile, its displacement derivative and a linear background to the azimuthal medians. The template radius is 18.25 pixels and its width σ is 2.25 pixels. I divided the difference image's derivative coefficient by the mean image's profile amplitude. This measures how strongly the brightness change resembles outward motion.

The equivalent shift changes from +29.4 to +30.5 mas with the local mask and reaches +30.8 mas when the mask covers the whole field around the ring. Dropping successive 60° sectors gives +26.8 to +39.5 mas. Shifting the centre by up to one pixel on each axis gives +21.0 to +37.7 mas.

At 191 field positions I added artificial rings with uneven radii and changing brightness around the rim to the matched differences. The median response was 0.02 mas for fixed rings and 25.0 mas for a 30 mas growth input. This bias and the centre sensitivity limit the interpretation. Changing structures in a stationary nebula could mimic the signal. A third epoch would help distinguish them.

## Ultraviolet check

In the 2023 F275W mosaic a smooth ring at radius 18.8 pixels and σ of 2 pixels has a fitted peak of −0.08 nJy/pixel, within the 0.48 nJy/pixel robust field scatter. At 185 of the 191 positions, adding a 1 µJy ring of that shape lifts the fitted amplitude above the blank-field 95th percentile. This sensitivity applies to a smooth ring. Faint or patchy ultraviolet light could escape this check.

## Data and AI disclosure

NASA/ESA Hubble WFC3/UVIS programmes 16239 and 17506, via MAST. OpenAI Codex agents selected the test, wrote and ran the analysis, checked the diagnostics and drafted this follow-up.
