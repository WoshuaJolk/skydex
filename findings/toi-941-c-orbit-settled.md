---
id: toi-941-c-orbit-settled
name: "TOI-941 c"
short_description: "TESS saw this giant planet cross its star only twice. Public HARPS speeds pick one of 44 possible orbits: 50.584 days"
claim: "HARPS velocities settle the orbit of TOI-941.02, a transit candidate with two TESS events 2,579.79 days apart and 44 possible periods. The period is 50.5841 days, favoured over the next allowed value by a factor above ten million. The masses are 0.72 ± 0.04 Jupiters for TOI-941 c and 31 ± 4 Earths for TOI-941 b. The next transit is centred near 16:59 UTC on 5 February 2027."
claim_type: confirmation
kind: exoplanet
uat:
  - Exoplanets
  - Radial velocity
  - Transit photometry
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 78.300527
  dec_deg: 6.545910
identifiers:
  - "TOI-941"
  - "TIC 408137826"
  - "TYC 0111-01915-1"
  - "Gaia DR4 3240852617846876416"
summary_rows:
  - label: period of planet c
    value: "50.5841 days"
    dim: "±0.0001"
  - label: mass of planet c
    value: "0.72 MJup"
    dim: "±0.04"
  - label: mass of planet b (8.51 days)
    value: "31 Earths"
    dim: "±4"
  - label: next transit of c, middle
    value: "5 Feb 2027, 16:59 UTC"
    dim: "allow an hour"
  - label: depth and length of the transit
    value: "0.7%, 7.4 hours"
  - label: distance from Earth
    value: "830 light-years"
reproduce:
  command: "cd toi941 && python3 recheck.py"
  files:
    - path: findings/code/toi-941-c-orbit-settled/toi941.csv
      label: The numbers in the chart
    - path: findings/code/toi-941-c-orbit-settled/TOI-941_HARPS.csv
      label: 24 HARPS nights, with our own reading of 18 spectra
    - path: findings/code/toi-941-c-orbit-settled/TOI-941_TESS_30min.csv
      label: TESS brightness in 30-minute steps, sectors 5, 32 and 98
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/1d1f1fd4d8c08407b7769c830a2394ac02925d05"
  data_inputs: "HARPS velocities from DACE and public spectra from the ESO archive; TESS sectors 5, 32 and 98 from MAST"
credit:
  observed_by: "ESO La Silla (HARPS), programmes 0105.C-0095(A) and 106.216H.001; NASA TESS"
  measured_by: "HARPS velocities: DACE, University of Geneva. Period, masses and forecast: Mrigank with AI models"
  found_by: "Planet b: TESS, validated by Lafarga et al. 2026. TOI-941.02: the TESS team. Its second transit and the 44 possible periods: Andrii Zahorodnii (Sciscape, 9 November 2026). The period and both masses: Mrigank, with AI assistance (Claude, GPT and Gemini models)"
data:
  survey: "HARPS, TESS"
  release: "Public data from DACE, the ESO archive and MAST"
  usage_rules: "Public data. ESO: cite the HARPS programmes. DACE: credit the University of Geneva. TESS: credit NASA and MAST."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive, ExoFOP and exoplanet.eu"
    - "arXiv and DataCite"
    - "GitHub, Skydex, Sciscape"
  result: "TOI-941 b is a validated planet with no published mass. ExoFOP lists TOI-941.02 with no period below 2,579.8 days. Zahorodnii 2026 found the second transit and left 44 periods. We found no paper or post that gives the period or a mass. The teams that observed the star probably know them."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-941-c-orbit-settled/toi941.csv", "x": "days", "y": ["speed"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Days from the moment TESS saw the planet cross"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS, inner planet removed"
        style: points
        points:
          [[0.52, -4.14, 3.29], [1.53, -12.58, 3.25], [-12.84, 39.28, 2.48], [-11.9, 34.47, 2.79], [-8.91, 36.51, 2.89], [9.13, -40.27, 2.73], [10.09, -33.65, 2.76], [11.11, -35.43, 3.15],
           [14.09, -34.97, 3.04], [15.1, -37.81, 3.43], [17.08, -36.88, 3.91], [-14.53, 36.8, 2.88], [-12.54, 37.42, 2.96], [-11.54, 39.49, 3], [-10.55, 35.54, 2.78], [-8.5, 30.52, 2.91],
           [-7.52, 38.43, 3.03], [-6.53, 20.78, 3.77], [-4.53, 22.71, 3.18], [17.43, -29.09, 2.97], [21.42, -16.73, 3.47], [23.41, -7.16, 3.35], [-23.17, 9.59, 4.55], [-20.18, 26.07, 2.7]]
      - label: "Orbit of 50.584 days"
        style: line
        points:
          [[-25.29, 0], [-23.61, 7.98], [-22.76, 11.86], [-21.92, 15.61], [-21.08, 19.18], [-20.23, 22.55], [-19.39, 25.67], [-18.55, 28.51],
           [-17.7, 31.04], [-16.86, 33.23], [-16.02, 35.05], [-15.18, 36.49], [-14.33, 37.53], [-13.49, 38.16], [-12.65, 38.37], [-11.8, 38.16],
           [-10.96, 37.53], [-10.12, 36.49], [-9.27, 35.05], [-8.43, 33.23], [-7.59, 31.04], [-6.75, 28.51], [-5.9, 25.67], [-5.06, 22.55],
           [-4.21, 19.18], [-3.37, 15.61], [-2.53, 11.86], [-1.69, 7.98], [-0.84, 4.01], [1.69, -7.98], [2.53, -11.86], [3.37, -15.61],
           [4.21, -19.18], [5.06, -22.55], [5.9, -25.67], [6.75, -28.51], [7.59, -31.04], [8.43, -33.23], [9.27, -35.05], [10.12, -36.49],
           [10.96, -37.53], [11.8, -38.16], [12.65, -38.37], [13.49, -38.16], [14.33, -37.53], [15.18, -36.49], [16.02, -35.05], [16.86, -33.23],
           [17.7, -31.04], [18.55, -28.51], [19.39, -25.67], [20.23, -22.55], [21.08, -19.18], [21.92, -15.61], [22.76, -11.86], [23.61, -7.98],
           [25.29, 0]]
---

## Plain-language summary
TOI-941 is a star like the Sun, 830 light-years away. TESS saw something large pass in front of it twice, seven years apart. That was not enough to know how often it goes around: 44 answers were possible. The planet also pulls its star back and forth, and the HARPS telescope measured that in 2020 and 2021. These public speeds allow only one answer, 50.584 days. They also tell us what the planets weigh. Anyone with a small telescope can check this on 5 February 2027.

## Introduction
Giant planets with orbits of weeks that pass in front of a fairly bright star are rare, and they stay cool enough to study. An orbit that is known only from two transits cannot be followed up, because nobody knows when to look.

## Methods
We fitted two planets to 24 HARPS nights. For the inner planet we used its known transit times. For the outer planet we first used no transit time at all and compared the prediction with the two TESS dates. We wrote down the rule for this comparison before making it; we had already seen the 50.5-day period. Then we tried every period that fits both transits.

## Results

| | TOI-941 b | TOI-941 c |
|---|---|---|
| Period (days) | 8.5146 | 50.5841 ± 0.0001 |
| Swing of the star (m/s) | 9.6 ± 0.9 | 38.5 ± 0.9 |
| Mass | 31 ± 4 Earths | 0.72 ± 0.04 Jupiters |
| Radius (Earths, by others) | 6.5 to 7.0 | 10.6 |
| Density (water = 1) | about 0.5 | about 1.05 |

The speeds alone give 50.65 days and put the planet in front of the star within 1.3 days of the first TESS transit and 2.1 days of the second, inside the errors. Of the allowed periods, 50.584 days beats the next one (53.7 days) by a factor above ten million. With both planets in the model the speeds scatter by no more than their own errors.

The star cannot imitate this. It spins once in about two weeks or less, and the shape of its lines does not follow the speeds. Our own reading of 18 raw spectra gives the same swings, in blue and in red light.

**Next transits of planet c:** 5 February 2027 near 16:59 UTC and 28 March 2027 near 07:07 UTC. The star (magnitude 11.5) dims by 0.7% for about 7.4 hours. The formal error is 3 minutes, but other planets can shift the time, so allow an hour. In February almost the whole dip can be followed from South Asia.

## Discussion
**If there is no dip on 5 February 2027, this orbit is wrong.**

Twenty-two of the 24 nights come from one season, and all come from one telescope. That both dips come from the same planet is very likely but not proven: they have the same depth and length, and the speeds fit both dates. The inner planet crossed in the same hours both times, which makes the dips harder to measure.

Two other AI models (GPT-6.3 Astra and Gemini 4 Neon) repeated the fit with their own code and got the same period and swing. They had been told our answer, and models working on the same data are not independent confirmation. No astronomer has reviewed this yet.
