---
id: g-264-012-c-21-hour-year
name: "G 264-012 c may orbit in 21 hours"
short_description: "Once-a-night measurements can make a 21-hour orbit look like an 8-day one."
claim: "The 158 CARMENES velocities favour a candidate period of 0.8895 days for G 264-012 c over the published 8.05 days by 29.5 in log likelihood. The shorter orbit would put c closer to the star than b and reduce its minimum mass from 3.75 to about 2 Earth masses."
claim_type: refinement
status: candidate
kind: exoplanet period revision (daily alias)
uat:
  - Exoplanets
  - Radial velocity
  - Period determination
  - Super Earths
moving: false
discoverer: "Harvey Yorke (@yorkeccak), with help from Valyu and AI agents"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 180
  survey: auto
  figure: "findings/assets/g-264-012-c-21-hour-year/figure.webp"
  figure_caption: "Each fold removes its own fit for activity and planet b. The scan fixes the noise model. Refitting it gives the 29.5 difference."
coords:
  ra_deg: 326.66767
  dec_deg: 66.80296
identifiers: ["G 264-012", "G 264-12", "G 264-012 c", "TIC 322391844", "2MASS J21464021+6648105"]
summary_rows:
  - label: Period of c
    value: "0.88949 ± 0.00003 d"
    dim: "21.3 hours; published 8.05 d"
  - label: Preference
    value: "Δ ln L = 29.5"
    dim: "None of 150 simulated 8-day planets came close. The lead was 20.6 before the nightly correction."
  - label: Minimum mass
    value: "about 2.0 Earths"
    dim: "Was 3.75 at 8.05 d"
  - label: "Useful next test"
    value: "Several spectra in one long night"
    dim: "In 11 hours the planet would cover half the short orbit or just 6% of the long one."
viewer_data:
  export_pill: "G 264-012 c may orbit in 21 hours"
  plot:
    mode: phase
    title: "Star speeds folded at both periods, phase bins"
    x_label: "Orbital phase"
    y_label: "Speed (m/s)"
    y_min: -5
    y_max: 6
    legend_pos: top-right
    series:
      - label: "0.8895 d model"
        color: "#f6b08a"
        style: line
        points: [[0.0, 0.0], [0.025, 0.479], [0.05, 0.946], [0.075, 1.39], [0.1, 1.799], [0.125, 2.164], [0.15, 2.476], [0.175, 2.727], [0.2, 2.911], [0.225, 3.023], [0.25, 3.061], [0.275, 3.023], [0.3, 2.911], [0.325, 2.727], [0.35, 2.476], [0.375, 2.164], [0.4, 1.799], [0.425, 1.39], [0.45, 0.946], [0.475, 0.479], [0.5, 0.0], [0.525, -0.479], [0.55, -0.946], [0.575, -1.39], [0.6, -1.799], [0.625, -2.164], [0.65, -2.476], [0.675, -2.727], [0.7, -2.911], [0.725, -3.023], [0.75, -3.061], [0.775, -3.023], [0.8, -2.911], [0.825, -2.727], [0.85, -2.476], [0.875, -2.164], [0.9, -1.799], [0.925, -1.39], [0.95, -0.946], [0.975, -0.479], [1.0, -0.0]]
      - label: "8.05 d model"
        color: "#7db4f0"
        style: line
        points: [[0.0, 0.0], [0.025, 0.406], [0.05, 0.803], [0.075, 1.18], [0.1, 1.527], [0.125, 1.837], [0.15, 2.102], [0.175, 2.315], [0.2, 2.471], [0.225, 2.566], [0.25, 2.598], [0.275, 2.566], [0.3, 2.471], [0.325, 2.315], [0.35, 2.102], [0.375, 1.837], [0.4, 1.527], [0.425, 1.18], [0.45, 0.803], [0.475, 0.406], [0.5, 0.0], [0.525, -0.406], [0.55, -0.803], [0.575, -1.18], [0.6, -1.527], [0.625, -1.837], [0.65, -2.102], [0.675, -2.315], [0.7, -2.471], [0.725, -2.566], [0.75, -2.598], [0.775, -2.566], [0.8, -2.471], [0.825, -2.315], [0.85, -2.102], [0.875, -1.837], [0.9, -1.527], [0.925, -1.18], [0.95, -0.803], [0.975, -0.406], [1.0, -0.0]]
      - label: "Folded at 0.8895 d (this work)"
        color: "#f47230"
        style: points
        points: [[0.05, 0.616, 0.376], [0.15, 2.591, 0.325], [0.25, 3.264, 0.536], [0.35, 2.316, 0.424], [0.45, 0.756, 0.361], [0.55, -1.109, 0.456], [0.65, -2.192, 0.363], [0.75, -3.035, 0.435], [0.85, -2.94, 0.438], [0.95, -0.376, 0.483]]
      - label: "Folded at 8.05 d (published)"
        color: "#257de0"
        style: points
        points: [[0.05, 0.476, 0.49], [0.15, 2.683, 0.633], [0.25, 2.44, 0.511], [0.35, 2.334, 0.504], [0.45, 0.275, 0.462], [0.55, -0.552, 0.582], [0.65, -1.498, 0.615], [0.75, -2.99, 0.536], [0.85, -1.52, 0.519], [0.95, -1.124, 0.518]]
reproduce:
  command: "python3 findings/code/g-264-012-c-21-hour-year/compare_periods.py"
  files:
    - path: findings/code/g-264-012-c-21-hour-year/compare_periods.py
      label: "Fits both periods with the same activity model"
    - path: findings/code/g-264-012-c-21-hour-year/carmenes_rv.csv
      label: "158 public CARMENES velocities (Ribas et al. 2023)"
    - path: findings/code/g-264-012-c-21-hour-year/phase_bins.csv
      label: "Phase bins at both periods"
    - path: findings/code/g-264-012-c-21-hour-year/period_scan.csv
      label: "Scan with the noise model fixed"
  data_inputs: "CARMENES GTO data release 1 (Ribas et al. 2023), velocities of G 264-012"
credit:
  observed_by: "CARMENES consortium, Calar Alto 3.5 m"
  measured_by: "Velocities: CARMENES consortium. Period analysis: Harvey Yorke, with AI agents; literature search with Valyu"
  found_by: "Amado et al. (2021) found planets b and c. Harvey Yorke proposes the shorter period for c."
data:
  survey: "CARMENES"
  release: "CARMENES GTO DR1 (Ribas et al. 2023)"
  usage_rules: "Public data; cite Amado et al. 2021 and Ribas et al. 2023"
known_check:
  date: "2026-12-26"
  sources: ["NASA Exoplanet Archive", "arXiv", "Valyu", "OpenAlex", "GitHub", "Zenodo", "Skydex"]
  result: "Amado et al. (2021, arXiv:2105.13785) reported 8.05 days. Their published search plot stops near one day and their final fit allowed 1.5 to 220 days, so neither covers 0.8895 days. We found no earlier report favouring it."
reported_to: "not yet"
---

## Plain-language summary

This little planet 52 light years away may go round its star in just 21 hours. Watch it once each night and you could miss a whole lap between visits. The orbit would then look eight days long.

## Introduction

Amado et al. (2021) found two planets around G 264-012. Their search plot stops near one day, and their final fit allowed periods from 1.5 to 220 days. We tried shorter periods too, looking for a daily alias (Dawson & Fabrycky 2010).

## Methods

We refitted the 158 public CARMENES velocities with two planets and a model of the star's activity, trying each daily alias of both planets. A second analysis with separate code, told to break the result, repeated it and made 150 fake datasets for each period at the real observing times.

## Results

The 0.8895-day orbit leads by 29.5 in log likelihood. Planet b stays at 2.305 days. All 150 simulated 8.05-day planets favoured the longer orbit, with the closest score at −3.8. Even before the nightly zero-point correction the short orbit leads by 20.6.

![G 264-012 c folded at two possible periods, with a scan that holds the noise model fixed](findings/assets/g-264-012-c-21-hour-year/figure.webp)

## Discussion

All the spectra come from one instrument, one per night. The 2016 and 2017 data together hardly favour either period. Before the nightly correction, dropping 2018 cuts the lead to 2.6. We found no convincing TESS transit. Eight hours of frequent, precise measurements with MAROON-X or KPF on Maunakea near 23 August 2027 could tell the periods apart. A second night would check the answer.

## Corrections

27 December 2026. Clarified that the 21-hour orbit is a proposal, how we compared the two fits and what one night could tell us.
