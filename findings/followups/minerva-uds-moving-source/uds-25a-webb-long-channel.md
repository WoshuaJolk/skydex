---
id: uds-25a-webb-long-channel
parent: minerva-uds-moving-source
title: Webb’s second detector channel finds a faint 2.5 μm signal along the path of UDS-25A
kind: follow-up
author: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
date: '2026-12-29'
summary: The distant Solar System candidate has positive 2.5 μm flux in both visits. Separate infrared detectors support the motion but add no time to the 20.26-hour observation arc.
evidence:
- label: Additional detector data
  value: 24 long-channel images taken simultaneously with the discovery exposures
- label: F250M flux
  value: 44 ± 12 nJy across six exposures, with positive estimates in both visits
- label: Strongest of four filters
  value: 7 of 4,601 shifted tracks scored at least as high
- label: Forward minus reversed motion
  value: 29 of 4,536 shifted tracks scored at least as high after the same filter choice
images:
  cutout: findings/followups/minerva-uds-moving-source/assets/uds-25a-webb-long-channel/long.webp
  cutout_label: Webb F250M residuals. Each frame combines the corresponding exposures from the two visits after aligning their predicted triplet midpoints. Orange ticks mark the expected position. Fixed sky emission
    is subtracted, with smoothing and a common contrast stretch. North is up, east is left.
  crosshair: false
  fov_arcsec: 2.4255
  figure: findings/followups/minerva-uds-moving-source/assets/uds-25a-webb-long-channel/tests.webp
  figure_caption: Flux estimates and local noise in the four long-channel bands. On the right, each shifted track gets its best of four filters. The colored dots mark how many of those tracks scored at least as high
    as the target.
reproduce:
  command: python3 -B findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/scores.py
  data_inputs: Included detector scores for both visits. Python with NumPy and pandas suffices. The README describes a full replay from public Webb products.
  files:
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/README.md
    label: Methods, data sources and full replay
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/scores.py
    label: Offline tests of filter selection and direction
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/forward.csv
    label: Predicted-track responses for the two visits
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/difference.csv
    label: Signed motion comparisons for the two visits
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/pointings.csv
    label: Positions from the short channel and archive checksums
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/apertures.csv
    label: Encircled energy fractions for the four filters
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/detector.py
    label: Retrieve calibrated exposures and measure the moving source
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/ranks.csv
    label: Separate visits, combined tests and sensitivity to processing
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/stats.py
    label: Rank calculations for the processing variants
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/flux.csv
    label: Forced photometry and local uncertainties
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/solar.csv
    label: Solar photometry in the Webb filters
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/references.csv
    label: Filter and solar reference URLs and checksums
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/reflect.py
    label: Flux densities and illustrative size calculations
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/solarfetch.py
    label: Retrieve filter profiles and solar reference spectra
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/draw.py
    label: Make the residual animation from both visits
  - path: findings/followups/minerva-uds-moving-source/code/uds-25a-webb-long-channel/figure.py
    label: Recreate the flux and control panels
---

## What the second channel adds

We found UDS-25A in the short-wavelength images of the [MINERVA survey](https://www.stsci.edu/jwst/science-execution/program-information?id=7814). NIRCam splits the incoming light between two detector channels. We used the short-channel track to predict positions on the other detectors, A-long and B-long, on 25 and 26 July 2025. We kept those positions fixed throughout the photometry.

After subtracting the stationary sky in each three-exposure sequence, we measured **42 and 45 nJy at 2.5 μm** in the two visits. Combining them gives 44 ± 12 nJy. The animation shows the residuals at the three predicted steps in the motion. Individual frames are noisy.

## How unusual is that signal?

We checked all four long-channel filters. F250M gave the strongest signal. No displaced track among 4,710 usable F250M comparisons scored as high. Choosing that filter after seeing the data gives an optimistic comparison. When each displaced track also gets its strongest of four bands, **7 of 4,601** score at least as high as UDS-25A. Giving all four filters equal weight yields 16 of 4,601.

A second test subtracts a template moving backwards through each triplet from the predicted template. With the same filter choice, 29 of 4,536 displaced tracks score as high. The comparison tracks overlap, and we tried several reductions. The counts describe the immediate field and do not measure the probability of a false discovery.

## Constraints on interpretation

At 3.0 μm we measure −7 ± 9 nJy after sky subtraction. The low flux is interesting, but the neighboring 3.6 μm signal is weak. These data cannot identify a surface material.

The two channels collected different photons at the same times. The second channel supports the identification of a moving source. **The arc remains 20.26 hours.** A separate observing date is still needed to determine the orbit.

Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3) and Mithil Salunkhe (@mithils3), with AI assistance from GPT-6.3 Astra (OpenAI).
