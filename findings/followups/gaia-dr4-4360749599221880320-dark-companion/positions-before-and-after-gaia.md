---
parent: gaia-dr4-4360749599221880320-dark-companion
id: positions-before-and-after-gaia
title: "New positions from 2010 to 2025 favour the orbit: companion about 41 solar masses, probably a black hole"
kind: follow-up
author: James Guillochon (@guillochon)
date: 2027-01-01
summary: "Unused VISTA (2010) and DECam (2013-2025) images fit an orbit far better than a sudden change of motion. The companion is about 41 solar masses (28-64). Normal stars and a lens fail. The star still has no measured velocity."
reproduce:
  command: python3 findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/fitall.py
  files:
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/chart_positions.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/fitall.py
      label: Compares straight path, curves, sudden change and orbit (a few seconds)
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/variants.py
      label: Companion mass, and the same with data left out or errors enlarged
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/injections.py
      label: Simulated companions with the same epochs and errors
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/tie.py
      label: Ties each image to nearby Gaia stars
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/download.py
      label: Fetches the public inputs; lists the order of the scripts
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/prediction_frozen.csv
      label: Predictions from Gaia alone, fixed before the images were measured
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/target_epochs.csv
      label: Epoch means of the star, with errors from the control stars
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/epochs.csv
      label: The same epoch means for every control star
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/image_list.csv
      label: Every exposure used or looked at, with archive names
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/holdout.csv
      label: How well each model predicts the new positions from Gaia alone
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/variants.csv
      label: All mass variants
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/mass_ladder.csv
      label: Chi-squared with the companion held at a given mass
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/injections.csv
      label: Simulated companions and the masses recovered
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/comparison_gaia.csv
      label: The same Gaia fits for 60 comparison stars
    - path: findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/velocity_forecast.csv
      label: Predicted change of velocity from March 2027
  data_inputs: "Gaia DR4 epoch astrometry and source table (ESA); Pan-STARRS1 DR2 detections (MAST); DECam images (NOIRLab); VISTA Hemisphere Survey images (ESO)"
evidence:
  - label: Companion mass
    value: "about 41 solar masses (68%: 28-64); 97.5% above 19, or above 12 if the star is 0.5 mag fainter than assumed"
  - label: Orbit against sudden change of motion
    value: "chi-squared 59 against 133, with Gaia, VISTA and DECam only"
  - label: VISTA position, August 2010
    value: "16 +/- 5 mas west; Gaia alone predicted 6 west (16 west to 4 east) for the orbit, 22 east for a sudden change"
  - label: Simulated companions of 10 solar masses or less
    value: "0 of 284 give a lower limit as high as this star's (17); the highest is 14"
  - label: Normal stars as the companion
    value: "ruled out: even three equal dwarfs give an orbit about 4 times too small"
  - label: Best velocity test
    value: "two spectra a year apart from March 2027; about 8 km/s expected (3-33)"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-4360749599221880320-dark-companion/code/positions-before-and-after-gaia/chart_positions.csv", "x": "year", "y": ["offset_east_mas"], "line": ["sudden_change", "orbit_low", "orbit_high"], "err": "error_mas"}
    mode: "scatter"
    x_label: "Year"
    y_label: "East of Gaia's straight path (mas)"
    series:
      - label: "Measured (Pan-STARRS1, VISTA, DECam)"
        style: points
        points:
          [[2010.37, -12.1, 5.1], [2010.6, -16.4, 4.5], [2011.16, -9.5, 11.7], [2012.21, -9.5, 5.9], [2013.35, -4, 6.8], [2013.38, -4.8, 4.4], [2013.66, 12.6, 13.9], [2015.17, -3.5, 6.7],
           [2019.41, 8.2, 5.2], [2019.64, 9, 6.4], [2021.31, 10.9, 4], [2023.54, 37.9, 8.5], [2024.08, 41.4, 12.6], [2024.64, 29.9, 4.2], [2025.08, 34.3, 13.1], [2025.39, 27.9, 7]]
      - label: "Sudden change, predicted from Gaia"
        style: line
        points:
          [[2010, 23.9], [2010.2, 23], [2010.6, 21.8], [2010.8, 21.1], [2011, 20.1], [2011.2, 19.2], [2011.6, 18], [2011.8, 17.2],
           [2012, 16.2], [2012.2, 15.4], [2012.4, 14.7], [2012.6, 14.1], [2012.8, 13.4], [2013, 12.4], [2013.2, 11.5], [2013.6, 10.3],
           [2013.8, 9.5], [2014.2, 7.7], [2014.6, 6.5], [2014.8, 5.7], [2015, 4.7], [2015.2, 3.9], [2015.4, 3.2], [2015.6, 2.6],
           [2015.8, 1.9], [2016, 0.9], [2016.2, 0], [2016.6, -1.2], [2016.8, -2], [2017, -3], [2017.2, -3.8], [2017.4, -4],
           [2017.6, -3.2], [2017.8, -2.5], [2018.2, -1.5], [2018.4, -0.6], [2018.6, 0.2], [2018.8, 0.9], [2019, 1.4], [2019.2, 2],
           [2019.6, 3.6], [2019.8, 4.3], [2020, 4.8], [2020.2, 5.4], [2020.6, 7], [2020.8, 7.7], [2021, 8.2], [2021.2, 8.8],
           [2021.6, 10.4], [2021.8, 11.1], [2022, 11.6], [2022.2, 12.2], [2022.6, 13.8], [2022.8, 14.5], [2023, 15], [2023.2, 15.6],
           [2023.4, 16.4], [2023.6, 17.3], [2023.8, 17.9], [2024, 18.4], [2024.2, 19], [2024.4, 19.8], [2024.6, 20.7], [2024.8, 21.3],
           [2025, 21.8], [2025.2, 22.4], [2025.4, 23.2], [2025.6, 24.1], [2025.8, 24.7], [2026, 25.2]]
      - label: "Orbit predicted from Gaia, low end (68%)"
        style: line
        points:
          [[2010, -18.4], [2010.2, -17.7], [2010.4, -16.8], [2010.6, -16], [2011, -14.2], [2011.2, -13.4], [2011.4, -12.4], [2011.6, -11.5],
           [2011.8, -10.5], [2012.2, -8.7], [2012.4, -7.7], [2012.6, -6.8], [2012.8, -5.8], [2013.4, -3.1], [2013.6, -2.1], [2013.8, -1.2],
           [2014, -0.2], [2014.2, 0.7], [2014.6, 2.3], [2014.8, 2.8], [2015, 3.1], [2015.2, 3.2], [2015.4, 3], [2015.6, 2.4],
           [2015.8, 1.6], [2016.2, -0.2], [2016.4, -1], [2016.6, -1.9], [2016.8, -2.6], [2017, -3.1], [2017.2, -3.4], [2017.6, -3.2],
           [2017.8, -2.9], [2018, -2.5], [2018.2, -2], [2018.4, -1.4], [2018.6, -0.7], [2019.2, 1.7], [2019.4, 2.6], [2019.6, 3.4],
           [2019.8, 4.1], [2020, 4.7], [2020.2, 5.2], [2020.4, 5.8], [2020.6, 6.2], [2020.8, 6.5], [2021, 6.6], [2021.2, 6.6],
           [2021.4, 6.5], [2021.6, 6.3], [2021.8, 6], [2022, 5.3], [2022.4, 3.7], [2022.6, 3], [2022.8, 2.2], [2023, 1.7],
           [2023.2, 1.4], [2023.4, 1.4], [2023.8, 1.8], [2024, 2.1], [2024.2, 2.3], [2024.8, 3.5], [2025, 3.8], [2025.2, 4],
           [2025.8, 4.9], [2026, 5]]
      - label: "Orbit predicted from Gaia, high end (68%)"
        style: line
        points:
          [[2010, 3.4], [2010.4, 3.8], [2011.2, 5], [2011.4, 5.4], [2011.6, 5.7], [2011.8, 5.9], [2012, 6.2], [2012.2, 6.4],
           [2012.4, 6.7], [2013, 7], [2013.6, 7], [2013.8, 6.8], [2014, 6.7], [2014.4, 6.1], [2014.8, 5.3], [2015, 4.7],
           [2015.4, 3.7], [2015.6, 3.1], [2015.8, 2.4], [2016.2, 0.4], [2016.4, -0.5], [2016.6, -1.3], [2016.8, -1.9], [2017, -2.4],
           [2017.2, -2.7], [2017.4, -2.7], [2017.6, -2.6], [2017.8, -2.3], [2018, -1.9], [2018.2, -1.4], [2018.8, 0.7], [2019.2, 2.3],
           [2019.4, 3.2], [2019.6, 4.2], [2019.8, 5.3], [2020, 6.3], [2020.2, 7.5], [2020.4, 8.6], [2020.6, 9.9], [2021.2, 13.5],
           [2021.4, 14.8], [2021.8, 17.2], [2022, 18.5], [2022.4, 20.9], [2022.6, 22.2], [2023, 24.4], [2023.2, 25.6], [2023.4, 26.7],
           [2023.6, 27.9], [2024, 30.1], [2024.2, 31.1], [2024.4, 32], [2024.8, 34.2], [2025.2, 36], [2025.8, 39], [2026, 39.9]]
---

## Findings

The black-hole candidate passes a new test. I measured the star on images the finding did not use, from VISTA in 2010 and DECam in 2013–2025. They favour an orbit and count strongly against the main rival, one sudden change of motion in 2017. There is still no velocity, so this stays a candidate.

### The new positions

I tied 8 VISTA exposures, the usable DECam exposures and the Pan-STARRS1 detections to nearby Gaia stars. Up to 181 control stars of similar brightness and colour were measured the same way. Their scatter sets the errors.

I fixed the predictions from Gaia alone before measuring any image.

| East offset from Gaia's straight path (mas) | Orbit, predicted | Sudden change, predicted | Measured |
|---|---|---|---|
| VISTA, August 2010 | −6 (−16 to +4) | +22 | −16 ± 5 |
| DECam, April 2021 | +11 (7 to 15) | +10 | +11 ± 4 |
| DECam, August 2024 | +16 (3 to 34) | +21 | +30 ± 4 |

A sudden change would put the VISTA position 38 mas off. None of 66 control stars is off by that much.

The χ² of each model fitted to the positions:

| Data | Straight | Steady acceleration | Sudden change | Orbit |
|---|---|---|---|---|
| Gaia, 44 transits | 377 | 51 | 40 | 32 |
| Gaia + VISTA + DECam, 70 values | 486 | 262 | 133 | 59 |
| The same + my Pan-STARRS1 tie, 82 values | 503 | 334 | 179 | 73 |

Smooth curves with about as many free numbers as the orbit reach 104–107 in the last row.

### Companion mass

| Fit | Median mass | 97.5% lower limit |
|---|---|---|
| Gaia + all new positions | 41 | 19 |
| The same, the finding's sampler | 37 | 17 |
| Gaia alone | 27 | 10 |
| Without DECam | 29 | 12 |
| Scan-angle and colour terms left free | 36 | 15 |
| Without the first six Gaia transits | 45 | 19 |
| Odd / even transits only | 31 / 46 | 13 / 20 |
| First / last 22 transits only | 91 / 25 | 21 / 3 |
| Star 0.5 mag fainter than assumed | 24 | 12 |

Masses are in solar masses, with a prior flat in the logarithm of the mass. If heavy companions are rarer (mass to the power −2.3), the median is 33. Holding the companion at 5 raises χ² by 29, or by 13 if the star's expected brightness is ignored. At 10 the rise is 10, or 4. Masses above about 20 fit equally well. The period is 13 years (10–23).

I also ran 425 simulated companions through the finding's sampler, which gives a limit of 17 for the real star. None of the 284 with true masses of 1.4 to 10 gave a limit that high. The highest was 14, for a true mass of 10. But 16 of them gave a median as high as this star's, so trust the lower limit more than the median.

### Could something else cause it?

- **Normal stars:** light from the companion shrinks the motion Gaia sees. One, two or three equal dwarfs give orbits about 8, 5 and 4 times too small.
- **Gravitational lens:** it fits the positions only if the star was 13 times brighter at some Gaia visits. Gaia saw it steady. With the brightness held steady within 3%, χ² is 199.
- **Blending:** Gaia flags no blended or double-peaked transits. The star looks like a single point in every image, down to 0.8″ image quality.
- **Refraction and scan angle:** the east offsets do not depend on filter or on the direction of refraction. Gaia's `spurious_signal` table gives no significant scan-angle signal for this star.
- **A Gaia fault shared with other stars:** I fitted raw Gaia data for 60 stars of like brightness and colour within 4′. The orbit improves χ² by 9 (median) and at most 26 for them, and by 345 for this star. None shows more than 14% of its pattern. Leaving out any one Gaia visit keeps at least 276 of the 345.

### Velocity test

I found no spectrum in ESO, Keck, SDSS DR17 and DR19, DESI DR1, LAMOST, GALAH, RAVE or MAST. Gemini and the newest SDSS release could not be checked.

- **Expected change from March 2027:** 8 km/s by March 2028 (68% range 3–33) and 12 km/s by September 2028 (4–51). Its sign is not known.
- **What would count against it:** a change below 1 km/s by March 2028. The orbit allows that 2% of the time. A sudden change in 2017 would leave the velocity constant.

## Caveats

- Gaia still supplies the signal. The ground positions alone do not need a curved path (χ² 38 for a straight line, 38 values). A Gaia fault in this star alone would affect every fit.
- After 2020 the star moved further east than the middle Gaia-only orbit. The sudden change predicted those 14 values slightly better (χ² 16 against 25). The data before 2016 reject it (75 against 15 for 8 values).
- Some control stars also miss their own straight paths. The median is χ² 1.0 per value, but 5% exceed 28, and this star has 5.9. The evidence is the match to an orbit, not the miss alone.
- Pan-STARRS1 is a new reduction of data the finding already used. Only VISTA and DECam are new. Its north positions shift with the direction of refraction (2.7σ), but north carries little of the signal.
- The mass depends on the brightness assumed for the star. Without it the positions set no useful upper limit on mass or period.
- After seeing the images I raised the errors of DECam exposures with the star near a detector edge, and dropped one 2014 exposure with it 5″ from the edge. The chart leaves out three epochs with errors above 15 mas. They stay in the fits. One, from 2014, lies 2.7σ from the orbit.
- `fitall.py` reproduces the χ² table in seconds. `download.py` lists the order of the other scripts.
- Claude did the analysis and drafting under James Guillochon's direction.
