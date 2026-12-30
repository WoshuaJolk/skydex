---
id: toi-3908-eclipses-tilting-into-view
name: "TOI-3908: a planet candidate whose dips have deepened since 2019 is most likely a close pair of stars tilting into view"
short_description: "TESS and ATLAS independently saw the dips of planet candidate TOI-3908 deepen: likely a star pair tilting into view"
claim: "TESS and ATLAS independently show the dips of planet candidate TOI-3908 deepening: from 0.23 ± 0.05 percent (2019) to 4.00 ± 0.02 (2024) in TESS, and from 0.43 ± 0.22 (2016 to 2021) to 4.64 ± 0.48 (2024 to 2026) in ATLAS, at the times that TESS predicts. The likely cause is not a planet but a hidden pair of small stars, whose orbit is slowly tilted by the bright star that Gaia finds on a 248-day orbit; if the tilt stays steady, the eclipses are deepest about 2028 and end in the late 2030s."
claim_type: characterization
kind: eclipsing pair in a triple star
uat:
  - Eclipsing binary stars
  - Trinary stars
  - Transit photometry
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-29"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/toi-3908-eclipses-tilting-into-view/figure.webp"
  figure_caption: "Top left: the average TESS dip in four years; lines are the model of two equal stars whose tilt changes steadily. Top right: ATLAS light at the times that TESS predicts. Bottom: depth of the dips. The line is the model fitted to TESS alone, dashed where it is a forecast; ATLAS sees bluer light than TESS, in which the pair counts for less. Bars are 1 standard error."
coords:
  ra_deg: 206.782929
  dec_deg: 42.736035
  epoch_mjd: null
identifiers:
  - "TOI-3908"
  - "TIC 165412561"
  - "Gaia DR4 1500746446072739200"
  - "Gaia DR3 1500746446072739200"
  - "2MASS J13470791+4244099"
summary_rows:
  - label: Depth in TESS
    value: "0.23 → 4.00 percent"
    dim: "2019 to 2024, six sectors"
  - label: Depth in ATLAS
    value: "0.4 → 1.8 → 4.6 percent"
    dim: "2016–21, 2022–23, 2024–26"
  - label: Third star
    value: "248-day orbit"
    dim: "Gaia DR4; companion of 1.2 solar masses, 11 percent of the light"
  - label: Tilt of the pair
    value: "0.79 ± 0.02 degrees a year"
    dim: "The third star can cause up to 1.2"
  - label: Forecast
    value: "deepest about 2028"
    dim: "About 8 percent in TESS light; over in the late 2030s"
reproduce:
  command: "python3 findings/code/toi-3908-eclipses-tilting-into-view/verify.py"
  files:
    - path: findings/code/toi-3908-eclipses-tilting-into-view/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/verify.py
      label: "Recomputes the main numbers in seconds (Python alone)"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/check_all.py
      label: "Recomputes all numbers, with the fits (numpy, scipy)"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/stars.csv
      label: "Name, position, period and time of the dips"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/dips.csv
      label: "Depth, length and time of the dips by TESS sector"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/dips_toi3908.csv
      label: "TESS light around the dips"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/atlas_toi3908.csv
      label: "ATLAS light in 978 images"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/gaia_photometry.csv
      label: "Gaia DR4 light, single passages"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/velocities.csv
      label: "Gaia DR4 single velocities"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/gaia_orbits.csv
      label: "Gaia DR4 orbits used"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/dip_positions.csv
      label: "Where in the TESS pixels the light is lost"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/brightness.csv
      label: "Light in the measured TESS pixels by sector"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/neighbours.csv
      label: "Gaia stars within 63 arcsec"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/cutouts.csv
      label: "Addresses of the TESS image cutouts"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/tess_photometry.py
      label: "TESS images to light"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/fit_dips.py
      label: "TESS light to depths"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/dip_positions.py
      label: "Place of the lost light"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/atlas_photometry.py
      label: "ATLAS images to light"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/second_survey.py
      label: "Depth in ATLAS and Gaia at the times from TESS"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/even_odd.py
      label: "Compares every second dip"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/halfway.csv
      label: "TESS light halfway between the dips"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/halfway.py
      label: "Looks for a second eclipse halfway between the dips"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/velocities.py
      label: "Gaia velocities against the dips"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/whose_dips.py
      label: "Arrival times against the 248-day orbit"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/eclipse_model.py
      label: "Model of two equal stars that eclipse each other"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/forecast.py
      label: "Steady tilt, pull of the third star, forecast"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/make_figure.py
      label: "Draws the figure"
    - path: findings/code/toi-3908-eclipses-tilting-into-view/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "TESS full-frame images, sectors 16, 23, 49, 50, 76 and 77 (MAST, TESScut); 978 ATLAS images, 2016 to 2026 (NASA PDS Small Bodies Node); Gaia DR4 orbits, epoch velocities and epoch photometry (ESA)"
credit:
  observed_by: "NASA TESS; ATLAS; ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public TESS and ATLAS images and Gaia DR4 tables"
  found_by: "The candidate: the TESS planet search teams. The suspicion of a triple star: TESS follow-up notes (2022) and arXiv:2610.42009. The 248-day orbit: Gaia DR4. The growth of the dips: Josh Ludan, with AI agents (Claude)"
data:
  survey: "TESS; ATLAS; Gaia"
  release: "TESS sectors 16 to 77; ATLAS images at the PDS up to November 2026; Gaia DR4"
  usage_rules: "Public data. Cite NASA/MIT/TESS and MAST, ATLAS and the NASA PDS Small Bodies Node, ESA/Gaia/DPAC"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "arXiv", "ExoFOP notes", "Zenodo", "VizieR (VSX and the TESS eclipsing binary catalogue)", "Skydex"]
  result: "No report of deepening dips was found. Known: the public TESS follow-up notes (ExoFOP, August 2022) retired the planet, report a drift in velocity and suspect a binary in a hierarchical triple. arXiv:2610.42009 rejects the planet, because the dips of April 2022 are 0.57 percent deep in blue (g) and 1.49 in red light (z), and names the companion that disturbs Gaia's positions as the plausible cause. The 248-day orbit is Gaia DR4's; the Skydex entry gaia-dr4-active-tois-multiplicity-triage and Zenodo 25640079 list it with a companion of 1.1 solar masses. VSX has a rotating variable. The star is not in the TESS catalogue of eclipsing binaries (arXiv:2110.13382) nor among the 74 changing pairs of Zenodo 25590811. Full log: findings/code/toi-3908-eclipses-tilting-into-view/searches.json."
reported_to: "not yet"
---

## Plain-language summary

TOI-3908 was listed as a possible planet because its light dips a little every 1.47 days. Since 2019 the dips have grown far deeper, most likely because two small stars that eclipse each other are slowly tilting into our line of sight.

## Introduction

A third star can tilt the orbit of a close pair, so that its eclipses begin, deepen and end (arXiv:2611.41608 shows an end). In 2022 the public TESS follow-up notes retired TOI-3908 as a planet and suspected a pair in a triple star. The growing dips show the beginning, and Gaia has measured the third star's orbit.

## Methods

We measured the dips in public TESS images (2019 to 2024) and 978 ATLAS images (2016 to 2026). For ATLAS their times and lengths come from TESS; only the depth was fitted. A model of two equal stars with steadily changing tilt was fitted to TESS alone.

## Results

| Depth (percent) | 2016–19 | 2020–21 | 2022 | 2023 | 2024 | 2025–26 |
|---|---|---|---|---|---|---|
| TESS | 0.23 ± 0.05 (2019) | 0.40 ± 0.06 (2020) | 1.88 ± 0.02 | – | 4.00 ± 0.02 | – |
| ATLAS | 0.44 ± 0.34 | 0.42 ± 0.32 | 1.44 ± 0.32 | 2.8 ± 1.0 | 3.1 ± 0.5 | 5.3 ± 0.6 |

ATLAS alone excludes a constant depth (chi-square 65 for 2). Its depths follow the TESS model at 0.80 ± 0.07 of the size (chi-square 3.2 for 6), as expected for a red pair beside a bluer star. Gaia saw no dip in 2014 to 2018 (0.2 ± 0.4 percent).

**What eclipses.** The bright star circles a companion of 1.2 solar masses that gives only 11 percent of the light: probably two stars of 0.6 solar masses. The dips most likely belong to this companion: the bright star's velocity does not swing with them (below 2 km/s), and they are shallower in blue light (arXiv:2610.42009). Probably two alike stars take turns, and the true period is 2.936 days: each then has 0.57 solar radii, right for its mass, and TESS sees no second eclipse halfway between the dips (−0.01 ± 0.02 percent in 2024). Every second dip was deeper in 2024 (by 0.25 ± 0.04 percent), but not in 2022 (0.03 ± 0.02).

**Why the dips grow.** The dips also grew longer, from 1.1 to 2.3 hours, which a changing blend cannot do; Gaia's nearest neighbour is 32 arcsec away, 7 magnitudes fainter. In the model the pair's tilt from edge-on fell from 6.6 degrees in 2019 to 3.0 in 2024, by 0.79 ± 0.02 degrees a year. The third star can cause this rate if the two orbits are inclined to each other by 20 to 70 degrees.

**What comes next.** In the model the eclipses began in early 2019. With a steady tilt they reach about 8 percent in TESS light around 2028, then fade and end around 2037 (fit errors 0.3 and 0.6 years).

## Discussion

**Limits.** The pair's two stars have not been seen separately. Equal sizes and a steady tilt are assumptions; a slow change of the rate would move the end by one or two years. In ATLAS the star reaches saturation in about 40 percent of the orange images; the others show the same growth. In green light ZTF and ASAS-SN are too noisy for the shallower dips (1.2 ± 0.5 percent in 2022 to 2025, 1.1 ± 0.6 in 2024 to 2026).

**What would settle it:** near-infrared spectra over three days, showing two faint stars that move in opposite directions at about 80 km/s, and one dip in red light in 2027, nearly 8 percent deep.
