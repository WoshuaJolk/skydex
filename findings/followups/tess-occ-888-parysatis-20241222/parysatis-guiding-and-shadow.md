---
parent: tess-occ-888-parysatis-20241222
id: parysatis-guiding-and-shadow
title: "A four-second occultation would reproduce the TESS dip at Parysatis"
kind: follow-up
author: "@uson1x"
date: 2026-12-26
summary: "The predicted frame loses 1.32% of the star’s light in a 4 × 4 aperture. Injections using TESS pointing data give 1.33% for a four-second occultation and 1.70% for a nominal sphere. The star and asteroid are unresolved."
images:
  figure: findings/followups/tess-occ-888-parysatis-20241222/assets/parysatis-guiding-and-shadow/parysatis.webp
  figure_caption: "The four neighbouring exposures predict a rate 229 electrons/s above the measured value. The right panel compares the dip with simulations at a fixed spin phase, with astrometric and size uncertainties."
evidence:
  - label: "Predicted exposure"
    value: "228.9 electrons/s lost. The largest loss in 8,948 control windows was 78.2."
  - label: "Closest approach"
    value: "4.85 km at 18:41:17.48 UTC with Gaia DR4 and the MAST spacecraft trajectory"
  - label: "Detector simulation"
    value: "At nominal timing, 4.00 s gives 1.33% loss. A 44.75 km sphere gives 4.60 s and 1.70%."
  - label: "Reference-frame check"
    value: "Mixing the two barycentric origins produces a spurious 62.9 km miss."
reproduce:
  command: "python3 findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/reproduce.py --fetch"
  data_inputs: "NASA TESS S87 via MAST, TIC v8.2, Gaia DR3/DR4, JPL Horizons solution 76, TESS definitive trajectory, DAMIT 5820 and 5821. Use Python 3.12, curl, NumPy, SciPy, Astropy, Requests, SpiceyPy, Matplotlib and Pillow. See README for scratch folder usage."
  files:
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/README.md
      label: "Replay instructions, photometry and control definitions"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/reproduce.py
      label: "Run the complete analysis from a scratch directory"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/photometry.py
      label: "Measure a 4 × 4 aperture and estimate the star-only count rate"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/filters.csv
      label: "Aperture and temporal sensitivity"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/cadences.csv
      label: "Event neighbourhood and all 8,948 far control positions"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/field_check.py
      label: "Independent star field, moving source and covariance fits"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/field_tic.csv
      label: "TIC v8.2 field for the independent fit"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/FIELD_CHECK.md
      label: "Source attribution, field tests and catalogue access"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/GEOMETRY.txt
      label: "Reference frames, contact equations, uncertainties and credits"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/geometry_inputs.py
      label: "Get Gaia, JPL, MAST and DAMIT public inputs"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/geometry.py
      label: "Project the shadow, fit the contact times and generate draws"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/geometry.csv
      label: "Impact parameters, chord lengths and sensitivity tests"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/kernel_check.py
      label: "Check the mixed-origin control against JPL trajectories"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/kernel_reference.csv
      label: "One-epoch snapshot of position vectors"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/KERNEL_CHECK.txt
      label: "How to reproduce the 116 km difference of coordinate origins"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/CRM.md
      label: "TESS exposure timing and detector assumptions"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/crm.py
      label: "Read FFI headers and inject before detector trimming"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/crm.csv
      label: "Fixed-pointing timing and duration sensitivity"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/guide.py
      label: "Add guide telemetry and geometric draws to the injection"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/guide_lags.csv
      label: "Pointing check on the comparison star"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/guide_models.csv
      label: "Fixed geometry using the measured guide series"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/guide_marginal.csv
      label: "Results for 20,000 draws per geometric model"
    - path: findings/followups/tess-occ-888-parysatis-20241222/code/parysatis-guiding-and-shadow/figure.py
      label: "Generate the photometry and predicted depth figure"
---

## What the TESS image measures

Wenyao Linxi reported an occultation candidate in TESS exposure 1054002. We revisited the same frame with [a larger field](https://mast.stsci.edu/tesscut/), a direct aperture sum and simulations of the detector before its onboard cosmic-ray filter.

A 4 × 4 pixel sum falls **228.9 electrons/s** below a cubic interpolation from two exposures on each side. Attributing the whole difference to TIC 202054103 gives **1.324%** of the estimated stellar flux. Fitting the surrounding stars separately gives 1.300%. Other interpolation windows give 1.25–1.32% in the same aperture. Changing the square to two or six pixels on a side gives 1.38% or 1.11%.

The robust scatter of 8,948 good windows more than 0.35 days away is 0.106 percentage points. The parent’s second hit at row 5599 gives only 0.198% here. Among 56 nearer windows with no shared exposure, the scatter is 0.113 points. These overlapping controls measure local noise. They cannot give a false-alarm rate for the original survey.

## What a four-second shadow would do

The [definitive TESS orbit](https://archive.stsci.edu/missions/tess/models/TESS_EPH_DEF_2025002_21.bsp), JPL Horizons, Gaia DR4 and differential solar light bending give a closest approach of **4.85 km at 18:41:17.48 UTC**, 106.34 s into the frame. Formal uncertainties are 2.53 km and 0.29 s, excluding trajectory systematics.

We injected stellar losses into individual 1.98 s integrations, then rejected each pixel’s highest and lowest values per ten frames, following [TESS processing](https://heasarc.gsfc.nasa.gov/docs/tess/TESS-CosmicRayPrimer.html). At this timing a 4 s loss gives 1.25% ideally, 1.29% with photon and read noise, and 1.33% with pointing variations estimated from guide data. The last calculation approximates motion by linear changes in pixel brightness.

At the parent’s diameter of 44.75 km, a sphere predicts 4.60 s and 1.70%. Two [DAMIT](https://damit.cuni.cz/projects/damit/) shapes at their nominal phases also predict deeper dips under both scale conventions. Unknown absolute size, orientation and timing systematics limit this comparison.

## Why the geometry matters

The star and asteroid templates are nearly indistinguishable in this exposure. A fit dimming the star by 1.29% and one dimming the asteroid by 5.41% give almost identical residuals. The predicted coincidence supports the occultation interpretation. One image cannot establish a unique duration or diameter.

A calculation trap can hide this alignment. Subtracting separate barycentric vectors for Parysatis and TESS gives a false **62.9 km** miss. The 116 km vector inconsistency matches the [change of barycentre between JPL ephemerides](https://ssd.jpl.nasa.gov/announcements/an20210412a.html). Direct TESS-centred Horizons angles give 4.21 km. Combining geocentric spacecraft coordinates with Earth in the asteroid’s reference frame avoids mixing origins.

NASA TESS and MAST, ESA Gaia and DPAC, JPL and DAMIT provided the data. Under @uson1x’s direction, OpenAI Codex agents designed, ran and independently checked the analysis and prepared this text.
