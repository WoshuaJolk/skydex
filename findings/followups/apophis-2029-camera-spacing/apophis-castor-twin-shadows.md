---
id: apophis-castor-twin-shadows
parent: apophis-2029-camera-spacing
title: Apophis could cast two shadows 850 metres apart as it passes the stars of Castor in 2029
kind: follow-up
author: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
date: '2026-12-29'
summary: The two bright stars of Castor put the predicted occultation tracks 840 to 876 m apart on the ground in West Africa. For a 340 m disk, nine equally spaced cameras cannot time three chords of at least 30 ms per star. Two groups can.
evidence:
- label: Predicted passage over West Africa
  value: Nine samples from 21:48:04 to 21:51:54 UTC on 13 April 2029
- label: Gap perpendicular to motion in the sky plane
  value: 832 to 870 m, compared with a maximum of 767 m for nine evenly spaced cameras to record three qualifying chords on each star
- label: Expected drop in blended light
  value: About 1.14 magnitudes for Castor A and 0.31 for B
- label: Cross-check on Castor A
  value: Applying the USNO offset reduced the RMS residual in seven Gaia scans from 19.84 to 1.67 milliarcseconds
images:
  cutout: findings/followups/apophis-2029-camera-spacing/assets/apophis-castor-twin-shadows/main.webp
  cutout_label: Slowed model at 21:48:24 UTC. The green and orange disks show where Apophis hides A and B respectively. Each grid interval is 100 m in projection. The nine camera markers light up during any occultation. A common 30 m shift is illustrated.
  crosshair: false
reproduce:
  command: python3 -B findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/castor.py
  data_inputs: Hipparcos, Torres et al. 2022, WDS, USNO UBAD, Gaia DR4 and 45 JPL Horizons queries. Offline replay with NumPy, pandas, SciPy and pyerfa.
  files:
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/README.md
    label: README.md
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/castor.py
    label: castor.py
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/geometry.csv
    label: geometry.csv
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/limits.csv
    label: limits.csv
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/layouts.csv
    label: layouts.csv
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/stress.csv
    label: stress.csv
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/exposures.csv
    label: exposures.csv
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/horizons.json
    label: horizons.json
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/seeds.csv
    label: seeds.csv
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/ubad.csv
    label: ubad.csv
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/ubad_check.csv
    label: ubad_check.csv
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/gaia.csv
    label: gaia.csv
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/gaia_check.csv
    label: gaia_check.csv
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/gaia_extract.py
    label: gaia_extract.py
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/sources.txt
    label: sources.txt
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/figures.py
    label: figures.py
  - path: findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/plot.csv
    label: plot.csv
viewer_data:
  plot:
    made_from: {"file": "findings/followups/apophis-2029-camera-spacing/code/apophis-castor-twin-shadows/plot.csv", "x": "pitch_m", "y": ["both_3", "both_wide", "uniform_9"]}
    mode: "scatter"
    x_label: "Camera spacing (m)"
    y_label: "Chance of three or more 30 ms chords per star (%)"
    series:
      - label: "Split into four and five"
        style: points
        points:
          [[10, 23.85], [15, 23.38], [20, 22.9], [25, 22.42], [30, 21.95], [35, 21.47], [40, 20.99], [45, 20.51],
           [50, 20.03], [55, 19.55], [60, 19.07], [65, 18.59], [70, 18.11], [75, 17.63], [80, 17.14], [85, 16.53],
           [90, 11.61], [95, 6.7], [100, 1.79], [105, 0], [110, 0], [115, 0], [120, 0], [125, 0],
           [130, 0], [135, 0], [140, 0]]
      - label: "Split with at least 170 m span"
        style: points
        points:
          [[10, 0], [15, 0], [20, 0], [25, 0], [30, 0], [35, 0], [40, 0], [45, 0],
           [50, 0], [55, 0], [60, 7.37], [65, 5.35], [70, 1.89], [75, 0], [80, 0], [85, 16.53],
           [90, 11.61], [95, 6.7], [100, 1.79], [105, 0], [110, 0], [115, 0], [120, 0], [125, 0],
           [130, 0], [135, 0], [140, 0]]
      - label: "Even row of nine"
        style: points
        points:
          [[10, 0], [15, 0], [20, 0], [25, 0], [30, 0], [35, 0], [40, 0], [45, 0],
           [50, 0], [55, 0], [60, 0], [65, 0], [70, 0], [75, 0], [80, 0], [85, 0],
           [90, 0], [95, 0], [100, 0], [105, 0], [110, 0], [115, 0], [120, 0], [125, 0],
           [130, 0], [135, 0], [140, 0]]
---

## One asteroid, two stars

Castor was the third-brightest target in our camera study. We treated HIP 36850 as one star. Its two bright components will be about 5.90 arcseconds apart during the safe flyby on 13 April 2029. A camera on one shadow track would see only one component disappear. In an aperture that blends both stars and Apophis, our earlier estimate of a 2.47 magnitude drop in Mauritania falls to 1.14 magnitudes for A or 0.31 for B.

We combined the [Castor orbit](https://doi.org/10.3847/1538-4357/ac9d8d) with [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) predictions for separate observers on each track. At nine times over West Africa the two centerlines lie 832 to 870 metres apart in the plane perpendicular to the line of sight. On a level Earth ellipsoid the corresponding gaps are 840 to 876 metres.

## A check with other telescopes

Four [USNO images](https://doi.org/10.3847/1538-3881/ac41d2) from 2016 place Castor A about 37 milliarcseconds east and 32 south of our approximate position. We checked that offset against 61 detector measurements from seven Gaia DR4 scans in 2018 and 2019. Applying the USNO offset unchanged cut the root mean square error along the scans from 19.84 to 1.67 milliarcseconds. [An earlier Skydex audit](https://skydex.org/gaia-dr4-brightest-stars-bad-fortnight) identified a problem with Castor’s published position. These measurements test the position of A. They cannot confirm an occultation in 2029.

## How many cameras can record both tracks?

A chord measures the path across the asteroid’s silhouette seen from one station. For a circular 340 m silhouette, the shadow takes about 45 milliseconds to cross a central observer. To see at least 30 milliseconds, a camera must lie within about 127 m of the track center. Even with perfect centering, nine equally spaced cameras cannot record three such chords on each star. The widest gap they can cover is six times that allowance, at most 767 m here.

Splitting the cameras into groups of four and five with 85 m spacing gives a modeled 16.5% chance of three qualifying chords on each star. The groups cover a wider baseline. For just three chords in total, the evenly spaced row centered between the tracks does better at the same spacing, 67% against 45%. The chart also shows what happens if the outermost qualifying cameras on each track must span half the disk.

These are medians over nine samples of one event. We moved both tracks together using the formal orbit uncertainty. A 430 m disk or a 20 millisecond threshold allows an evenly spaced row to succeed on both stars. At 30 frames per second, even a camera with no dead time can record a 30 millisecond dip on B as shallow as 0.13 magnitude. The actual silhouette, updated orbit, ground elevations and camera timing will matter. The calculations cannot guide station placement yet.

Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3), with AI assistance from GPT-6.3 Astra (OpenAI).
