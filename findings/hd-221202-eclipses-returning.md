---
id: hd-221202-eclipses-returning
name: "HD 221202: eclipses that faded, and the hidden star behind it"
short_description: "Its eclipses faded and are coming back. Gaia's speeds show a third star pulling the pair every 67 days."
claim: "The primary eclipse of HD 221202 (TIC 407584737), a known 5.65-day binary, fell from 6.5% of the light in 2020 to 0.81% in 2025 and rose to 1.29% by spring 2026. Gaia DR4 speeds show the pair swinging by 14.2 ± 0.6 km/s every 67.4 days, close to the 12.7 km/s and the date foretold from the eclipses alone. An unseen third star of about 0.36 solar masses in a joint fit (0.33 to 0.40), or up to about 0.5 from the speed swing alone, explains both."
claim_type: new discovery
status: candidate
kind: eclipsing binary with changing eclipse depth
uat:
  - Eclipsing binary stars
  - Trinary stars
  - Eclipsing binary minima timing method
moving: false
discoverer: "Harvey Yorke (@yorkeccak), with help from Valyu and AI agents"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 180
  survey: dss2
  figure: "findings/assets/hd-221202-eclipses-returning/figure.webp"
  figure_caption: "Top: main eclipse depth since 1999. Bottom: the pair's speed over 67.43 days, 16 Gaia visits against the forecast."
coords:
  ra_deg: 352.77454
  dec_deg: -74.13444
identifiers: ["HD 221202", "TIC 407584737", "Gaia DR4 6378204662819276416"]
summary_rows:
  - label: Eclipse depth
    value: "6.5% → 0.81% → 1.29%"
    dim: "2020, 2025, spring 2026; share of all light"
  - label: Speed of the pair
    value: "14.2 ± 0.6 km/s each way, every 67.4 d"
    dim: "Gaia DR4, 16 visits; 12.7 km/s foretold from the eclipses. A correction was added after a first test."
  - label: "Third star, by its pull"
    value: "about 0.36 Msun"
    dim: "0.33 to 0.40 in the joint fit; the speed swing alone would allow up to about 0.5. Not seen directly."
  - label: Forecast
    value: "2.45% on 3 January, 3.57% in mid-2027"
    dim: "Ranges 2.1 to 2.8 and 3.2 to 4.0, widened after a test on past years. Printed before: about 2.3, and 3.0 to 3.5."
viewer_data:
  export_pill: "HD 221202: eclipses that faded, and the hidden star behind it"
  plot:
    mode: timeseries
    title: "Main eclipse depth"
    x_label: "Year"
    y_label: "Eclipse depth (% of all light)"
    x_min: 2000
    x_max: 2031
    y_min: -1
    y_max: 10.5
    legend_pos: top-right
    series:
      - label: "First three-star model, TESS only"
        color: "#7db4f0"
        style: line
        points: [[1999.0, 6.453], [1999.3, 6.474], [1999.6, 6.453], [1999.9, 6.441], [2000.2, 6.366], [2000.5, 6.29], [2000.8, 6.133], [2001.1, 5.727], [2001.4, 5.154], [2001.7, 4.522], [2002.0, 3.8], [2002.3, 3.088], [2002.6, 2.556], [2002.9, 1.972], [2003.2, 1.519], [2003.5, 1.236], [2003.8, 1.046], [2004.1, 0.901], [2004.4, 0.828], [2004.7, 0.906], [2005.0, 1.048], [2005.3, 1.196], [2005.6, 1.501], [2005.9, 2.006], [2006.2, 2.481], [2006.5, 3.029], [2006.8, 3.759], [2007.1, 4.464], [2007.4, 5.093], [2007.7, 5.682], [2008.0, 6.121], [2008.3, 6.28], [2008.6, 6.364], [2008.9, 6.444], [2009.2, 6.454], [2009.5, 6.463], [2009.8, 6.455], [2010.1, 6.459], [2010.4, 6.435], [2010.7, 6.365], [2011.0, 6.273], [2011.3, 6.107], [2011.6, 5.631], [2011.9, 5.014], [2012.2, 4.385], [2012.5, 3.695], [2012.8, 2.956], [2013.1, 2.405], [2013.4, 1.949], [2013.7, 1.505], [2014.0, 1.168], [2014.3, 1.016], [2014.6, 0.926], [2014.9, 0.852], [2015.2, 0.889], [2015.5, 1.086], [2015.8, 1.317], [2016.1, 1.597], [2016.4, 2.031], [2016.7, 2.636], [2017.0, 3.224], [2017.3, 3.825], [2017.6, 4.585], [2017.9, 5.269], [2018.2, 5.784], [2018.5, 6.164], [2018.8, 6.306], [2019.1, 6.383], [2019.4, 6.432], [2019.7, 6.453], [2020.0, 6.496], [2020.3, 6.455], [2020.6, 6.441], [2020.9, 6.408], [2021.2, 6.338], [2021.5, 6.229], [2021.8, 6.016], [2022.1, 5.539], [2022.4, 4.877], [2022.7, 4.176], [2023.0, 3.535], [2023.3, 2.886], [2023.6, 2.223], [2023.9, 1.773], [2024.2, 1.45], [2024.5, 1.115], [2024.8, 0.906], [2025.1, 0.873], [2025.4, 0.857], [2025.7, 0.894], [2026.0, 1.036], [2026.3, 1.326], [2026.6, 1.683], [2026.9, 2.078], [2027.2, 2.65], [2027.5, 3.364], [2027.8, 3.982], [2028.1, 4.691], [2028.4, 5.352], [2028.7, 5.901], [2029.0, 6.185], [2029.3, 6.322], [2029.6, 6.399], [2029.9, 6.429], [2030.2, 6.456], [2030.5, 6.498], [2030.8, 6.457]]
      - label: "Joint fit with Gaia speeds"
        color: "#ffd27a"
        style: line
        points: [[2026.3, 1.353], [2026.4, 1.473], [2026.5, 1.602], [2026.6, 1.748], [2026.7, 1.907], [2026.8, 2.084], [2026.9, 2.266], [2027.0, 2.456], [2027.1, 2.665], [2027.2, 2.884], [2027.3, 3.109], [2027.4, 3.345], [2027.5, 3.586], [2027.6, 3.83], [2027.7, 4.08], [2027.8, 4.328], [2027.9, 4.579], [2028.0, 4.825], [2028.1, 5.066], [2028.2, 5.299], [2028.3, 5.52], [2028.4, 5.722], [2028.5, 5.904], [2028.6, 6.051], [2028.7, 6.157], [2028.8, 6.227], [2028.9, 6.279], [2029.0, 6.322], [2029.1, 6.357], [2029.2, 6.387], [2029.3, 6.411], [2029.4, 6.431], [2029.5, 6.447], [2029.6, 6.461], [2029.7, 6.472], [2029.8, 6.481], [2029.9, 6.487], [2030.0, 6.492], [2030.1, 6.496], [2030.2, 6.498], [2030.3, 6.499], [2030.4, 6.5], [2030.5, 6.499]]
      - label: "TESS"
        color: "#f47230"
        style: points
        points: [[2018.604, 6.3, 0.014], [2019.505, 6.418, 0.014], [2020.543, 6.41, 0.01], [2020.614, 6.482, 0.009], [2023.534, 2.421, 0.008], [2023.61, 2.296, 0.007], [2025.527, 0.811, 0.007], [2025.598, 0.814, 0.008], [2026.268, 1.253, 0.012], [2026.338, 1.287, 0.009]]
      - label: "ASAS, not used in the fit"
        color: "#8a8f98"
        style: points
        points: [[2001.5, 8.2, 1.7], [2002.75, 0.0, 0.6], [2003.9, 0.8, 1.4], [2005.45, 0.8, 0.7], [2007.15, 5.6, 0.8], [2008.4, 5.8, 0.7], [2009.45, 3.5, 0.7]]
reproduce:
  command: "python3 findings/code/hd-221202-eclipses-returning/verify.py"
  files:
    - path: findings/code/hd-221202-eclipses-returning/verify.py
      label: "Recomputes the depths, timing scatter, slitless shift, speed swing, rhythm search and what the weights imply."
    - path: findings/code/hd-221202-eclipses-returning/tess_depths.csv
      label: "Depth of both eclipses in ten TESS sectors"
    - path: findings/code/hd-221202-eclipses-returning/eclipse_times.csv
      label: "84 eclipse times, before and after the light travel correction, with the model"
    - path: findings/code/hd-221202-eclipses-returning/model_depth.csv
      label: "First model depth, 1999 to 2037, from the uncorrected times"
    - path: findings/code/hd-221202-eclipses-returning/asas_depths.csv
      label: "ASAS depths by season"
    - path: findings/code/hd-221202-eclipses-returning/gaia_speeds.csv
      label: "Sixteen Gaia DR4 visits: both speeds and the offset along the scan"
    - path: findings/code/hd-221202-eclipses-returning/speed_forecast.csv
      label: "Speed of the pair as first foretold, from the uncorrected eclipse times"
    - path: findings/code/hd-221202-eclipses-returning/joint_fit.csv
      label: "Weights from the joint fit, and Gaia's orbit for star A"
    - path: findings/code/hd-221202-eclipses-returning/joint_model_depth.csv
      label: "Main eclipse depth in the joint fit, 2017 to 2030"
    - path: findings/code/hd-221202-eclipses-returning/forecast_2027.csv
      label: "Forecasts for 2027, printed and new"
  data_inputs: "TESS full-frame images (TESScut), sectors 1, 13, 27, 28, 67, 68, 94, 95, 102, 103; ASAS-3 V light; Gaia DR4 epoch radial velocities and scan angles"
credit:
  observed_by: "NASA TESS; ASAS; ESA Gaia and Hipparcos"
  measured_by: "Harvey Yorke, with AI agents; literature search with Valyu"
  found_by: "Eclipses recorded by zoo3hans on Planet Hunters Talk using Mark Omohundro’s files (2018), Chakraborty, Wheeler & Kipping (2020) and Prša et al. (2022). Timing changes by Esmer & Daylan (2025), whose first preprint noted a 30.9-day periodicity. Visual pair by R. T. A. Innes. The 1,562-day orbit of star A is from Gaia DR4. Harvey Yorke reports the fading and return and the third star's pull in the eclipses and Gaia speeds."
data:
  survey: "TESS; ASAS; Gaia"
  release: "TESS sectors 1 to 103; ASAS-3; Gaia DR4"
  usage_rules: "Public data; credit NASA TESS, MAST, ASAS and ESA Gaia/DPAC"
known_check:
  date: "2026-12-27"
  sources: ["arXiv", "Valyu", "Gaia DR4 orbit tables", "Zenodo", "VSX (CfA copy)", "GitHub", "Skydex"]
  result: "Known as eclipsing by 2018 and in the literature by 2020 (arXiv:2009.10232). Esmer & Daylan (2025, arXiv:2503.20900) reported opposite timing shifts consistent with apsidal motion. We searched 43 papers on multiple stars, five of them not readable whole, and the Gaia DR4 orbit tables. None lists this third star. Gaia DR4 lists a 1,562-day orbit for the brighter neighbour, star A. SIMBAD and ADS were not searched."
reported_to: "not yet"
---

## Plain-language summary

Two stars hide each other every 5.65 days. Their eclipses almost vanished in 2025 and are returning. A third star, shown by its pull, not seen, swings the pair to and fro every 67 days.

## Introduction

The eclipses were on [Planet Hunters Talk in 2018](https://talk.planethunters.org/boards/BPH0000008/discussions/DPH0001l8z/) and in [a 2020 paper](https://arxiv.org/abs/2009.10232). Esmer & Daylan (2025) timed them. [Version 1](https://arxiv.org/abs/2503.20900v1) noted "an ambiguous periodicity of 30.9 days", blamed on light changes outside eclipse. [Version 2](https://arxiv.org/abs/2503.20900v2) found shifts "consistent with apsidal motion", a slowly turning orbit. We see it too.

## Methods

We measured ten TESS sectors and fitted three stars under gravity. Without speeds, that fit foretold how the pair should move. We then checked Gaia DR4’s speeds.

That forecast used our old eclipse times. NASA’s cutouts time light to the chip’s centre, not the star, so times were up to 0.6 minutes off. Correcting them barely moves the foretold swing.

Our first test could not tell until we allowed for the slitless shift. Gaia’s spectrograph has no slit, so a star to one side shows a false speed. We added this after seeing the speeds. The instrument alone gives 145 km/s per arcsecond, the data 146.

## Results

The main eclipse took 6.5% of light in 2020, 0.81% in 2025, 1.29% in spring 2026.

| The pair’s swing | Foretold | Gaia, 16 visits |
|---|---|---|
| Speed each way | 12.7 km/s | 14.2 ± 0.6 km/s |
| Rhythm | 67.4 days | 67.4 days |
| Fastest away | 12 October 2017 | about a day earlier |

![Eclipse depth, and the pair’s speed against forecast](findings/assets/hd-221202-eclipses-returning/figure.webp)

One fit to eclipses and speeds gives the third star about 0.36 Suns (0.33 to 0.40) and the pair 0.91 and 0.53. It swings by about 13 km/s. Gaia’s swing alone allows up to 0.5.

## Discussion

| Main eclipse | Printed 26 December | With speeds, 27 December |
|---|---|---|
| 3 January 2027 | 2.3 to 2.4%, 22:11 UTC | 2.45% (2.1 to 2.8), 22:12 UTC |
| Mid-2027 | 3.0 to 3.5% | 3.57% (3.2 to 4.0) |

Foretelling 2025 and 2026 from earlier data gave main eclipses too deep, by up to twice our error, so we widened these ranges. Allow several minutes either way, and less depth in green light. Under 2.5% or over 4.0% in mid-2027 would count against us.

Sixteen visits are few, and one needs its two spectral lines named correctly. A 1991 Hipparcos point misses by 3 sigma.

Star A, the brighter neighbour 0.7 arcseconds away, has a 1,562-day orbit in Gaia DR4. Its speeds agree. Its unseen companion would weigh about 0.13 Suns. If A and the pair belong together, as Gaia lists them, that makes at least five stars.

## Corrections

27 December 2026. Corrected the eclipse times for light travel to the star’s own place. Credited the 2018 and 2020 eclipse reports. Added Gaia’s speeds, new weights, wider forecasts, the 30.9-day note and star A’s orbit.
