---
id: tic-231295289-eclipses-switched-on
name: "TIC 231295289, a star whose eclipses switched on"
short_description: "Star with no eclipses in 2018 or 2020 now dims every 17 days, by about 40% in June 2026"
claim: "TESS shows no eclipses in TIC 231295289 (G = 14.0) in 2018 or 2020 (under 1% at any timing), then eclipses every 17.07 days that deepened from 10% in September 2025 to 39.5% in June 2026. Gaia DR4 velocities from 2014 to 2019 already show the same 17.08-day orbit. It is a candidate compact triple: a third star tilting the pair's orbit is the likely cause, but no three-body model has been fitted."
claim_type: new discovery
kind: eclipsing binary whose eclipses switched on (candidate compact triple)
uat:
  - Eclipsing binary stars
  - Trinary stars
moving: false
discoverer: "John Fish (@johnafish), with an AI agent (Claude)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/tic-231295289-eclipses-switched-on/figure.webp"
  figure_caption: "TESS brightness in half-hour averages. P: primary eclipse, S: secondary. Grey: unreliable, heavy stray light."
coords:
  ra_deg: 44.90719
  dec_deg: -48.96491
  epoch_mjd: null
identifiers:
  - "TIC 231295289"
  - "Gaia DR4 4748986643889357824"
  - "Gaia DR3 4748986643889357824"
summary_rows:
  - label: Main eclipse depth
    value: "10.3% (Sep 2025) to 39.5% (Jun 2026)"
    dim: "Four primaries in TESS sectors 97 and 105, each ±0.2 points or better; apertures differ by up to about 1 point"
  - label: Before
    value: "none in 2018 or 2020"
    dim: "Deepest 3-hour dip at any primary timing: 0.51%, 0.93% and 0.28% (sectors 3, 4 and 30)"
  - label: Period
    value: "17.07 d"
    dim: "Spacings vary by over an hour; Gaia DR4 velocities from 2014 to 2019 give 17.084 d"
  - label: Next main eclipse
    value: "2026-12-29 09:54 UTC, ±9 h"
    dim: "Then 2027-01-15 11:25 and 2027-02-01 12:57 UTC. The margin is an estimate, not a statistical error"
  - label: Cause
    value: "probably a third star; not modelled"
    dim: "Gaia DR3 lists a wider 220.75-day orbit"
viewer_data:
  export_pill: "TIC 231295289: eclipses that switched on"
  plot:
    mode: timeseries
    title: "Light lost in each eclipse"
    x_label: "Year"
    y_label: "Light lost (%)"
    x_min: 2018
    x_max: 2027
    y_min: -2
    y_max: 45
    legend_pos: top-left
    series:
      - label: "No eclipse: deepest 3-hour dip at any timing"
        color: "#16a34a"
        style: points
        points: [[2018.757, 0.51], [2018.834, 0.93], [2020.765, 0.28]]
      - label: "Main eclipse"
        color: "#257de0"
        style: points
        points: [[2025.73, 10.3, 0.1], [2025.777, 11.5, 0.1], [2025.824, 16.4, 0.2], [2026.479, 39.5, 0.2]]
      - label: "Second eclipse"
        color: "#f47230"
        style: points
        points: [[2025.747, 5.1, 0.2], [2025.793, 5.1, 0.1], [2025.84, 6.4, 0.2], [2026.495, 12.0, 0.2]]
reproduce:
  command: "cd findings/code/tic-231295289-eclipses-switched-on/code && pip install -r requirements.txt && python 1_download.py && python 2_measure.py && python 3_checks.py && python 4_figures.py"
  files:
    - path: findings/code/tic-231295289-eclipses-switched-on/README.md
      label: "What each file holds, how to run the code, and what it does not cover"
    - path: findings/code/tic-231295289-eclipses-switched-on/data/eclipses.csv
      label: "Time, depth and width of all eight eclipses, in three apertures"
    - path: findings/code/tic-231295289-eclipses-switched-on/data/lightcurve_30min.csv
      label: "TESS brightness in half-hour averages, 2018 to 2026"
    - path: findings/code/tic-231295289-eclipses-switched-on/data/missed_eclipse_test.csv
      label: "Test of whether eclipses could have been missed in 2018 and 2020"
    - path: findings/code/tic-231295289-eclipses-switched-on/data/gaia_dr4_velocities.csv
      label: "The 25 valid Gaia DR4 velocities, 2014 to 2019"
    - path: findings/code/tic-231295289-eclipses-switched-on/data/gaia_periods.csv
      label: "The five best-fitting periods for those velocities"
    - path: findings/code/tic-231295289-eclipses-switched-on/data/forecast.csv
      label: "Predicted eclipses to February 2027"
    - path: findings/code/tic-231295289-eclipses-switched-on/code/common.py
      label: "Shared settings and pixel photometry"
    - path: findings/code/tic-231295289-eclipses-switched-on/code/1_download.py
      label: "Downloads the public TESS and Gaia data (about 180 MB)"
    - path: findings/code/tic-231295289-eclipses-switched-on/code/2_measure.py
      label: "Light curves, eclipse times and depths"
    - path: findings/code/tic-231295289-eclipses-switched-on/code/3_checks.py
      label: "Missed-eclipse test, Gaia period search and forecast"
    - path: findings/code/tic-231295289-eclipses-switched-on/code/4_figures.py
      label: "Draws the figures"
    - path: findings/code/tic-231295289-eclipses-switched-on/code/requirements.txt
      label: "Package versions used"
  repo: null
  data_inputs: "TESS full-frame image cutouts from TESScut (MAST), sectors 3, 4, 30, 97, 105 and 106; Gaia DR4 epoch radial velocities (ESA Gaia Archive)"
credit:
  observed_by: "NASA TESS; ESA Gaia (DPAC)"
  measured_by: "John Fish, with an AI agent (Claude), from public data"
  found_by: "John Fish, with an AI agent (Claude)"
data:
  survey: "TESS; Gaia"
  release: "TESS sectors 3 to 106; Gaia DR4 and DR3"
  usage_rules: "Public data; credit NASA TESS, MAST and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-27"
  sources: ["VSX", "ExoFOP TESS lists", "TESS Ten Thousand catalog", "EMONT eclipsing-binary catalog", "Gaia DR3 and DR4 orbit and eclipsing-binary tables", "arXiv", "Zenodo", "Skydex"]
  result: "No report of eclipses found. The star is known: Gaia DR3 gives it a 220.75-day orbit, and Shahaf et al. (2023, MNRAS 518, 2991) include it in their study of those orbits. arXiv, Zenodo, Skydex and the live VSX were searched on 2026-12-27, the others on 2026-12-25. Not checked: SIMBAD, which was unavailable on 2026-12-27, and two restricted TESS candidate catalogs (doi:10.5281/zenodo.24233587 and doi:10.5281/zenodo.24244905)."
reported_to: "not yet"
---

## Plain-language summary

This star showed no eclipses to NASA's TESS satellite in 2018 or 2020, but by late 2025 it was dimming every 17 days, and in June 2026 it lost about 40% of its light. It is probably two stars whose shared orbit is being slowly tilted into our line of sight by a third, so that one now passes in front of the other.

## Introduction

In a tight triple, the outer star can turn the inner pair's orbit until eclipses start or stop. Skydex already lists stars that show this kind of change, such as [HD 319866](https://skydex.org/hd-319866-eclipses-on-and-off) and [TIC 134100174](https://skydex.org/gaia-dr4-tic134100174-disappearing-eclipses-quadruple).

## Methods

We measured the star's brightness in TESS image cutouts and fitted each eclipse separately, with three aperture sizes. To check that earlier eclipses were not simply missed, we slid a pair of 3-hour eclipses through every timing for periods of 17.00 to 17.15 days. We also searched 25 Gaia DR4 velocities for a period, with 150 random reshuffles as the control.

## Results

| Date | Main eclipse | Second eclipse |
|---|---|---|
| Sep-Nov 2018 | none (under 1%) | none |
| Sep-Oct 2020 | none (under 0.3%) | none |
| Sep-Nov 2025 | 10.3%, 11.5%, 16.4% | 5.1%, 5.1%, 6.4% |
| Jun 2026 | 39.5% | 12.0% |

In 2018 and 2020, no timing hides both eclipses in gaps in the data. The lost light falls within 0.8 arcseconds of the star. The Gaia velocities fit best at 17.084 days with an amplitude of about 37 km/s, and no reshuffle fits as well, so the pair was there before it began to eclipse. Eclipse spacings shift by up to about 80 minutes from one orbit to the next, which an undisturbed pair would not do.

## Discussion

**Not proven.** The third star is our inference. No three-body model has been fitted, so the masses, the tilt and its rate are unknown. The Gaia DR4 orbit tables we searched do not repeat the 220.75-day orbit in DR3. The missed-eclipse test assumes the 2025 spacing between the two eclipses. Depths are not corrected for other stars' light. TESS sector 106 was unusable.

**The next test** is the main eclipse predicted for 29 December 2026 at 09:54 UTC, give or take about 9 hours. It lasted about 4.4 hours in June. The star is at declination −49°, so Australia and New Zealand are best placed. Its depth and time would show whether the orbit is still tilting, and observations are very welcome.

**Use of AI.** Claude, an AI model made by Anthropic, did the search, the measurements and the writing. No astronomer has reviewed this.
