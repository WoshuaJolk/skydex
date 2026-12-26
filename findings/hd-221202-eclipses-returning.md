---
id: hd-221202-eclipses-returning
name: "HD 221202: eclipses that faded, and are coming back"
short_description: "A bright star's eclipses shrank from 6.5% to 0.8% and are now returning, tipped by an unseen third star"
claim: "The primary eclipse of the known 5.65-day eclipsing binary HD 221202 (TIC 407584737) fell from 6.5% of total light in 2020 to 0.81% in 2025 and rose to 1.29% by spring 2026. A three-body model with an unseen third star of 0.27-0.43 Msun on a 67.4-day orbit, tilted by about 2.7 deg, reproduces the depths and 84 eclipse times and gives a 10.6-year cycle; the third star is inferred, not yet seen."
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
  figure_caption: "Top: main eclipse depth since 1999. Bottom: 84 TESS eclipse times against the three-star model."
coords:
  ra_deg: 352.77454
  dec_deg: -74.13444
identifiers: ["HD 221202", "TIC 407584737", "Gaia DR4 6378204662819276416"]
summary_rows:
  - label: Eclipse depth
    value: "6.5% → 0.81% → 1.29%"
    dim: "2020, 2025, spring 2026; share of all light"
  - label: Third star
    value: "0.27 to 0.43 Msun, 67.4 d"
    dim: "Inferred from timing and tilt; range covers the assumed masses of the pair"
  - label: Cycle
    value: "about 10.6 yr"
    dim: "ASAS light of 2001-2009, not fitted, supports the cycle before"
  - label: Forecast
    value: "3.0 to 3.5% in mid-2027"
    dim: "Below 2.5% or above 4.0% would prove this wrong"
viewer_data:
  export_pill: "HD 221202: eclipses that faded, and are coming back"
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
      - label: "Three-star model, fitted to TESS only"
        color: "#7db4f0"
        style: line
        points: [[1999.0, 6.453], [1999.3, 6.474], [1999.6, 6.453], [1999.9, 6.441], [2000.2, 6.366], [2000.5, 6.29], [2000.8, 6.133], [2001.1, 5.727], [2001.4, 5.154], [2001.7, 4.522], [2002.0, 3.8], [2002.3, 3.088], [2002.6, 2.556], [2002.9, 1.972], [2003.2, 1.519], [2003.5, 1.236], [2003.8, 1.046], [2004.1, 0.901], [2004.4, 0.828], [2004.7, 0.906], [2005.0, 1.048], [2005.3, 1.196], [2005.6, 1.501], [2005.9, 2.006], [2006.2, 2.481], [2006.5, 3.029], [2006.8, 3.759], [2007.1, 4.464], [2007.4, 5.093], [2007.7, 5.682], [2008.0, 6.121], [2008.3, 6.28], [2008.6, 6.364], [2008.9, 6.444], [2009.2, 6.454], [2009.5, 6.463], [2009.8, 6.455], [2010.1, 6.459], [2010.4, 6.435], [2010.7, 6.365], [2011.0, 6.273], [2011.3, 6.107], [2011.6, 5.631], [2011.9, 5.014], [2012.2, 4.385], [2012.5, 3.695], [2012.8, 2.956], [2013.1, 2.405], [2013.4, 1.949], [2013.7, 1.505], [2014.0, 1.168], [2014.3, 1.016], [2014.6, 0.926], [2014.9, 0.852], [2015.2, 0.889], [2015.5, 1.086], [2015.8, 1.317], [2016.1, 1.597], [2016.4, 2.031], [2016.7, 2.636], [2017.0, 3.224], [2017.3, 3.825], [2017.6, 4.585], [2017.9, 5.269], [2018.2, 5.784], [2018.5, 6.164], [2018.8, 6.306], [2019.1, 6.383], [2019.4, 6.432], [2019.7, 6.453], [2020.0, 6.496], [2020.3, 6.455], [2020.6, 6.441], [2020.9, 6.408], [2021.2, 6.338], [2021.5, 6.229], [2021.8, 6.016], [2022.1, 5.539], [2022.4, 4.877], [2022.7, 4.176], [2023.0, 3.535], [2023.3, 2.886], [2023.6, 2.223], [2023.9, 1.773], [2024.2, 1.45], [2024.5, 1.115], [2024.8, 0.906], [2025.1, 0.873], [2025.4, 0.857], [2025.7, 0.894], [2026.0, 1.036], [2026.3, 1.326], [2026.6, 1.683], [2026.9, 2.078], [2027.2, 2.65], [2027.5, 3.364], [2027.8, 3.982], [2028.1, 4.691], [2028.4, 5.352], [2028.7, 5.901], [2029.0, 6.185], [2029.3, 6.322], [2029.6, 6.399], [2029.9, 6.429], [2030.2, 6.456], [2030.5, 6.498], [2030.8, 6.457]]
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
      label: "Recomputes the quoted numbers from these tables"
    - path: findings/code/hd-221202-eclipses-returning/tess_depths.csv
      label: "Depth of both eclipses in ten TESS sectors"
    - path: findings/code/hd-221202-eclipses-returning/eclipse_times.csv
      label: "84 eclipse times with the model"
    - path: findings/code/hd-221202-eclipses-returning/model_depth.csv
      label: "Model depth, 1999 to 2037"
    - path: findings/code/hd-221202-eclipses-returning/asas_depths.csv
      label: "ASAS depths by season"
  data_inputs: "TESS full-frame images (TESScut), sectors 1, 13, 27, 28, 67, 68, 94, 95, 102, 103; ASAS-3 V light"
credit:
  observed_by: "NASA TESS; ASAS; ESA Gaia and Hipparcos"
  measured_by: "Harvey Yorke, with AI agents; literature search with Valyu"
  found_by: "Eclipses: Prsa et al. 2022. Timing changes: Esmer & Daylan 2025. Visual pair: R. T. A. Innes. Depth change and third star: Harvey Yorke"
data:
  survey: "TESS; ASAS"
  release: "TESS sectors 1 to 103; ASAS-3"
  usage_rules: "Public data; credit NASA TESS, MAST and ASAS"
known_check:
  date: "2026-12-26"
  sources: ["arXiv", "Valyu", "Zenodo", "VSX (CfA copy)", "GitHub", "Skydex"]
  result: "Known eclipsing binary (Prsa et al. 2022). Esmer & Daylan 2025 (arXiv:2503.20900) reported that its two eclipses shift in opposite senses and read this as apsidal motion. We found no report of the changing depth or of a third star. SIMBAD was offline and ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary

Every 5.65 days, two stars in this system pass in front of each other and the light dips. Those dips almost vanished by 2025 and are now growing back, because an unseen third star seems to be slowly tipping the pair in and out of our line of sight.

## Introduction

A tilted third star makes a close pair's orbit wobble like a spinning top, so eclipses can fade and return. Esmer & Daylan (2025) had already found that this star's eclipse times shift, and suggested a slowly turning orbit.

## Methods

Ten TESS sectors were re-measured from pixels and 84 eclipses timed, then fitted with a full three-body model. A second analysis with separate code, told to break the result, tested neighbour light, aperture, saturation, starspots and shuffled times. A further check compared rival explanations; it had seen our answer first.

## Results

| Year | Main eclipse |
|---|---|
| 2018 to 2020 | 6.3 to 6.5% |
| 2023 | 2.3 to 2.4% |
| 2025 | 0.81% |
| Spring 2026 | 1.25 to 1.29% |

On 85 times, a steady clock scores 3,034 (BIC, lower is better), a turning orbit alone 2,797 and the three-body model 141. A turning orbit alone also cannot fade both eclipses. Real apsidal motion is part of the three-body answer, so Esmer & Daylan saw something true.

![HD 221202: main eclipse depth since 1999, and 84 eclipse times against the three-star model](findings/assets/hd-221202-eclipses-returning/figure.webp)

## Discussion

The third star has not been seen directly, and its mass depends on assumed masses for the pair. ASAS gives only modest support for the earlier cycle, and one Hipparcos point from 1991 disagrees by about 3 sigma. **The test is simple:** the main eclipse should be 2.3 to 2.4% deep in January 2027 (for example 3 January, 22:11 UTC, from South Africa) and 3.0 to 3.5% in mid-2027.

## Corrections
