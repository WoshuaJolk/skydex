---
id: toi-2673-dense-planet-second-signal
name: "TOI-2673.01"
short_description: "A dense planet of 14.5 Earths on a 46-hour orbit, and signs of a heavier second planet"
claim: "Public HARPS spectra give the transiting candidate TOI-2673.01 (P = 1.9127 d) a mass of 14.5 (13.2 to 15.9) Earth masses and a density of 6.4 g/cm³. A second signal at 10.863 ± 0.013 d fits a non-transiting planet candidate of at least 24.1 ± 2.4 Earth masses. Neither had been published, as far as we can find."
claim_type: characterization
kind: exoplanet
uat:
  - Exoplanets
  - Radial velocity
  - Exoplanet systems
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-01"
status: candidate
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 130.93215
  dec_deg: -26.98083
identifiers:
  - "TOI-2673"
  - "TIC 1018843"
  - "Gaia DR4 5646258122946138496"
  - "TYC 6579-1434-1"
summary_rows:
  - label: mass, 1.91 d planet
    value: "14.5 M⊕"
    dim: "13.2 to 15.9"
  - label: radius, 1.91 d planet
    value: "2.32 R⊕"
    dim: "±0.10"
  - label: density
    value: "6.4 g/cm³"
    dim: "5.4 to 7.5"
  - label: second period
    value: "10.863 d"
    dim: "±0.013"
  - label: second mass, minimum
    value: "24.1 M⊕"
    dim: "±2.4"
  - label: swings (K)
    value: "7.6 and 7.1 m/s"
    dim: "±0.6 each"
reproduce:
  command: "python3 weighed/masses.py"
  files:
    - path: findings/code/toi-2673-dense-planet-second-signal/toi2673.csv
      label: The numbers in the chart
    - path: findings/code/toi-2673-dense-planet-second-signal/spectra.csv
      label: Velocity, line shape and line width from each of the 86 HARPS spectra
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/9ec66dc0d236a08198bac8c1613586a162d06978"
  data_inputs: "HARPS Phase 3 spectra (ESO Science Archive); TESS period, dip time and size (TOI list); star from TIC and Gaia"
credit:
  observed_by: "ESO La Silla (HARPS) programmes 106.21TJ and 1102.C-0923 (Gandolfi, KESPRINT); NASA TESS"
  measured_by: "Mrigank with AI models, from the public spectra"
  found_by: "Dips: NASA TESS. Mass and second signal: Mrigank, with Claude and GPT models"
data:
  survey: "ESO archive (HARPS), TESS"
  release: "86 public HARPS spectra from February 2022 onward; TOI list of January 2027"
  usage_rules: "Public data. ESO: cite the programme IDs. TESS: credit NASA/MAST. Gaia: credit ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "NASA Exoplanet Archive (planet and TOI tables)"
    - "ExoFOP candidate page and notes"
    - "arXiv, OpenAlex, Zenodo, GitHub, Skydex"
  result: "Listed as an unconfirmed planet candidate. No published mass and no mention of a 10.86 day signal was found. The team that took the 86 spectra very likely has its own analysis in preparation."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-2673-dense-planet-second-signal/toi2673.csv", "x": "phase", "y": ["inner", "second"], "line": ["inner_orbit", "second_orbit"], "err": "inner_error"}
    mode: "scatter"
    x_label: "Fraction of an orbit after the dip"
    y_label: "Star velocity (m/s)"
    series:
      - label: "1.91 day planet"
        style: points
        points:
          [[-0.472, 5.68, 4.24], [-0.4443, 7.95, 4.24], [-0.4038, 7.37, 4.27], [-0.4032, 10.09, 4.18], [-0.3909, 13.11, 4.21], [-0.3856, 9.37, 4.39], [-0.3756, 9.48, 4.21], [-0.3751, 7.4, 4.21],
           [-0.3385, 6.01, 4.15], [-0.337, 13.35, 4.21], [-0.3254, -4.49, 4.47], [-0.3103, 14.56, 4.31], [-0.3094, 10.21, 4.21], [-0.3053, 0.67, 4.21], [-0.3048, 7.38, 4.21], [-0.3032, 5.94, 4.21],
           [-0.2997, 5.77, 4.47], [-0.2803, 8.2, 4.35], [-0.2618, 7.02, 4.15], [-0.2592, 5.45, 4.21], [-0.2398, 9.61, 4.27], [-0.2396, 7.59, 4.24], [-0.2103, 3.45, 4.24], [-0.2017, 6.69, 4.31],
           [-0.1989, 6.46, 4.15], [-0.1871, 8.35, 4.18], [-0.1783, 3.57, 4.24], [-0.1708, 7.61, 4.15], [-0.1667, -0.7, 4.39], [-0.163, 6.16, 4.31], [-0.1591, -1.16, 4.31], [-0.1297, 8.81, 4.27],
           [-0.1288, 3.41, 4.18], [-0.1157, -6.63, 4.43], [-0.1013, 3.98, 4.27], [-0.0859, -3.46, 4.21], [-0.0841, 5.43, 4.31], [-0.0839, 3.51, 4.21], [-0.0715, 2.14, 4.35], [-0.0513, 1.19, 4.24],
           [-0.0502, -7.76, 4.52], [-0.0381, -1.71, 4.27], [-0.0307, 3.33, 4.21], [-0.0238, 4.41, 4.21], [-0.0101, 0.2, 4.18], [0.0053, 4.63, 4.27], [0.0293, 6.22, 4.31], [0.0427, 0.86, 4.21],
           [0.0509, -1.26, 4.21], [0.0532, 3.11, 4.15], [0.0538, -2.85, 4.21], [0.0769, 2.96, 4.24], [0.0894, 1.67, 4.31], [0.0939, -5.6, 4.24], [0.1083, -2.94, 4.27], [0.1135, -2.28, 4.27],
           [0.1182, -4.37, 4.18], [0.1268, -9.57, 4.52], [0.1506, -2.5, 4.27], [0.157, -2.44, 4.18], [0.157, -13.72, 5.06], [0.189, -10.33, 4.24], [0.1943, -6.74, 4.24], [0.2027, -7.07, 4.18],
           [0.2062, -1.72, 4.21], [0.217, -10.16, 4.21], [0.2199, -4.54, 4.39], [0.2329, -14.06, 4.31], [0.2334, -9.6, 4.27], [0.2674, -9.01, 4.24], [0.2696, -13.06, 4.31], [0.2731, -16.16, 4.39],
           [0.2897, -8.83, 4.27], [0.3185, -14.55, 4.35], [0.3225, -11.07, 4.31], [0.3296, -3.35, 4.18], [0.3546, -6.23, 4.27], [0.3583, -3.73, 4.15], [0.3757, -4.06, 4.24], [0.3915, -5.05, 4.15],
           [0.41, -4.97, 4.24], [0.4115, -3.37, 4.24], [0.4366, -2.52, 4.27], [0.45, -9.93, 4.39], [0.4858, 4.87, 4.24], [0.4984, 2.99, 4.21]]
      - label: "10.86 day signal (drawn 35 m/s lower)"
        style: points
        points:
          [[-0.4977, -42.22], [-0.4964, -36.12], [-0.4949, -38.08], [-0.4891, -35.12], [-0.4749, -30.83], [-0.4589, -34.42], [-0.4393, -24.9], [-0.4148, -27.28],
           [-0.4088, -30.72], [-0.4019, -32.9], [-0.3973, -29.42], [-0.396, -32.11], [-0.3908, -27.24], [-0.3857, -25.44], [-0.3601, -32.23], [-0.346, -26.2],
           [-0.3126, -30.63], [-0.3092, -28.42], [-0.3078, -40.08], [-0.3025, -28.89], [-0.3011, -22.72], [-0.2937, -23.84], [-0.2756, -28.29], [-0.2701, -29.47],
           [-0.2599, -20.3], [-0.2508, -25.93], [-0.2368, -29.12], [-0.2195, -33.52], [-0.2185, -28.29], [-0.216, -29.5], [-0.2102, -32.34], [-0.2016, -27.1],
           [-0.1672, -23.52], [-0.1265, -37.33], [-0.1259, -30.75], [-0.121, -29.22], [-0.1122, -41.7], [-0.0955, -30.3], [-0.0905, -38.53], [-0.0754, -25.25],
           [-0.0345, -33.04], [-0.0329, -30.2], [-0.0278, -31.56], [-0.018, -35.55], [0.0183, -27.54], [0.0516, -37.63], [0.0559, -47.57], [0.0625, -39.83],
           [0.0936, -38.7], [0.097, -37.75], [0.1028, -33.53], [0.1452, -41.09], [0.1476, -40.85], [0.1576, -40.27], [0.1616, -38.3], [0.1833, -38.44],
           [0.1953, -37.33], [0.2007, -42.07], [0.2142, -36.3], [0.2305, -40.16], [0.2325, -50.64], [0.2381, -45.32], [0.2828, -49.53], [0.2883, -41.69],
           [0.2908, -37.93], [0.3099, -35.87], [0.3115, -38.68], [0.3234, -45.3], [0.3271, -47.78], [0.3334, -42.01], [0.3367, -39.2], [0.3393, -37.3],
           [0.3405, -48.54], [0.3799, -33.03], [0.3983, -43.34], [0.4096, -35.56], [0.4165, -46.16], [0.4219, -44.81], [0.4225, -38.64], [0.4306, -41.51],
           [0.4513, -36.33], [0.4642, -37.14], [0.4721, -34.65], [0.4755, -30.45], [0.4909, -33.4], [0.4976, -32.02]]
      - label: "Orbit, 1.91 days"
        style: line
        points:
          [[-0.5, 0], [-0.4599, 1.91], [-0.4398, 2.82], [-0.4197, 3.69], [-0.3997, 4.5], [-0.3796, 5.24], [-0.3595, 5.9], [-0.3395, 6.46],
           [-0.3194, 6.92], [-0.2993, 7.28], [-0.2793, 7.51], [-0.2592, 7.63], [-0.2391, 7.62], [-0.2191, 7.5], [-0.199, 7.25], [-0.1789, 6.89],
           [-0.1589, 6.42], [-0.1388, 5.85], [-0.1187, 5.19], [-0.0987, 4.44], [-0.0786, 3.62], [-0.0585, 2.75], [-0.0385, 1.83], [-0.0184, 0.88],
           [0.0217, -1.04], [0.0418, -1.98], [0.0619, -2.9], [0.0819, -3.76], [0.102, -4.57], [0.1221, -5.3], [0.1421, -5.95], [0.1622, -6.51],
           [0.1823, -6.96], [0.2023, -7.3], [0.2224, -7.53], [0.2425, -7.63], [0.2625, -7.62], [0.2826, -7.48], [0.3027, -7.23], [0.3227, -6.86],
           [0.3428, -6.38], [0.3629, -5.8], [0.3829, -5.13], [0.403, -4.37], [0.4231, -3.55], [0.4431, -2.67], [0.4632, -1.75], [0.4833, -0.8]]
      - label: "Orbit, 10.86 days"
        style: line
        points:
          [[-0.5, -35], [-0.4599, -33.23], [-0.4398, -32.38], [-0.4197, -31.57], [-0.3997, -30.82], [-0.3796, -30.13], [-0.3595, -29.53], [-0.3395, -29],
           [-0.3194, -28.58], [-0.2993, -28.25], [-0.2793, -28.03], [-0.2592, -27.92], [-0.2391, -27.93], [-0.2191, -28.05], [-0.199, -28.27], [-0.1789, -28.61],
           [-0.1589, -29.04], [-0.1388, -29.57], [-0.1187, -30.19], [-0.0987, -30.88], [-0.0786, -31.64], [-0.0585, -32.45], [-0.0385, -33.3], [0.0017, -35.07],
           [0.0217, -35.97], [0.0418, -36.84], [0.0619, -37.69], [0.0819, -38.49], [0.102, -39.24], [0.1221, -39.92], [0.1421, -40.52], [0.1622, -41.04],
           [0.1823, -41.46], [0.2023, -41.77], [0.2224, -41.98], [0.2425, -42.08], [0.2625, -42.07], [0.2826, -41.94], [0.3027, -41.7], [0.3227, -41.36],
           [0.3428, -40.92], [0.3629, -40.38], [0.3829, -39.76], [0.403, -39.06], [0.4231, -38.29], [0.4431, -37.48], [0.4632, -36.62], [0.4833, -35.74]]
---

## Plain-language summary
A planet a little over twice as wide as Earth circles a nearby Sun-like star in 46 hours, and it weighs 14.5 times as much as Earth. The star also wobbles every 10.9 days, which may be a second, heavier planet that never crosses the star.

## Introduction
Most planets of this size are light and have thick gas layers. NASA's archive lists no planet of 2.0 to 2.7 Earth radii with a measured mass above 10.5 Earths and a period this short. The nearest is K2-370 b, at 2.14 days.

## Methods
This is one of the clearest signals so far in a survey of 100 TESS candidates that is still running. We compared each public HARPS spectrum with the average of all spectra of that star, and fixed the period and dip time to the TESS values. The detection rule was posted before we downloaded these spectra: the swing K must be at least 5 times its error, and at most 1 in 1,000 wrong periods may fit as well. Early in the survey we changed the velocity method, so a detection must now also agree with the line-list method that we had posted. We then looked for more signals, which was not part of the posted rule, and fitted both together. As a control we ran the same code on eight signals with published masses. Six agree, such as TOI-883 with 11.6 ± 0.8 m/s (published 11.9). The two weakest, at 2.5 and 1.6 m/s, failed the rule and came out too large. On 640 made-up stars without a planet, the posted code reported one false detection.

## Results
None of 10,000 wrong periods fits as well as 1.9127 days. The second signal raises the log-likelihood by 37.5. It is absent from the line width, the line shape and the line depth. A second AI model got the spectra without any periods and found both signals on its own, each with a false-alarm chance of about 1 in 1,000.

| | This work | Blind second model |
|---|---|---|
| Inner period (days) | 1.91266 (from TESS) | 1.91265 |
| Inner K (m/s) | 7.6 ± 0.6 | 8.3 ± 0.7 |
| Second period (days) | 10.863 ± 0.013 | 10.857 ± 0.014 |
| Second K (m/s) | 7.1 ± 0.6 | 7.4 ± 0.7 |

## Discussion
A companion star 1.06″ away, about 25 times fainter or more, also enters the HARPS fibre. If it caused the 1.91 day signal, the swing would be about twice as strong in red light as in blue, but the two are equal (8.5 ± 1.1 and 8.1 ± 1.1 m/s). We have not shown which of the two stars has the dips. The 10.86 day signal has a one-day alias at 1.098 days and could still come from the star itself. TESS shows no dip deeper than about 60 parts per million there. More HARPS nights over a longer time would settle the second planet. The radius is the TESS value, rescaled and corrected for the companion's light. No astronomer has reviewed this yet.
