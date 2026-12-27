---
id: tic-448567661-four-dips
name: TIC 448567661 planet candidate (four dips, no steady clock)
short_description: 'Four 0.3% dips in the light of a Sun-like star: maybe a planet, but they do not keep steady time'
claim: 'Candidate only: the TESS light curve of TIC 448567661 shows four similar dips (about 3.3 ppt, 6.6 to 7.5 h). The two older dips do not fit one ~41-day clock with the two recent ones (1.6 h early and 2.6 h late), and eclipsing stars, on the target or blended with it, are not excluded.'
claim_type: new candidate
status: candidate
kind: exoplanet-transit-candidate
uat:
- Transit photometry
- Exoplanet detection methods
- Eclipsing binary stars
moving: false
discoverer: 'Jonathan Chang (@changjonathanc)'
discovered_date: '2026-12-20'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: findings/assets/tic-448567661-four-dips/figure.png
  figure_caption: 'Four dips (10 and 30 min bins) with trapezoid fits; right: hours late against the best ~41 d clock.'
coords:
  ra_deg: 211.595886
  dec_deg: -69.821012
  epoch_mjd: null
identifiers:
- TIC 448567661
- Gaia DR3 5846221006993914240
- Gaia DR4 5846221006993914240
- TYC 9248-756-1
- 2MASS J14062302-6949155
summary_rows:
- label: dip S39 (2021)
  value: BTJD 2367.450 ± 0.005
  dim: 3.4 ± 0.4 ppt, 6.6 ± 0.3 h
- label: dip S65 (2023)
  value: BTJD 3069.541 ± 0.006
  dim: 3.5 ± 0.4 ppt, 6.6 ± 0.5 h
- label: dip S101 (2026)
  value: BTJD 4101.643 ± 0.003
  dim: 3.2 ± 0.3 ppt, 6.6 ± 0.2 h
- label: dip S102 (2026)
  value: BTJD 4142.924 ± 0.006
  dim: 3.2 ± 0.3 ppt, 7.5 ± 0.4 h
- label: spacing of the two recent dips
  value: 41.282 ± 0.006 d
  dim: not a confirmed period
- label: size (inferred)
  value: about 9 Earth radii (radius)
  dim: only if a planet crosses this star and the star has 1.39 solar radii (TIC)
- label: checked by
  value: AI agents only
  dim: no person has confirmed it
viewer_data:
  plot:
    mode: scatter
    title: Four dips, 30-minute bins, baseline removed
    x_label: Hours from fitted center
    y_label: Flux change (ppt)
    y_ref: 0
    series:
    - label: Sector 39 (2021)
      color: '#9a4a12'
      style: points
      points:
      - [-11.81, 2.449, 2.232]
      - [-11.31, 1.222, 1.015]
      - [-10.81, -0.4, 0.767]
      - [-10.31, 0.923, 0.58]
      - [-9.81, -1.696, 1.726]
      - [-9.31, -0.291, 0.825]
      - [-8.81, 0.435, 0.758]
      - [-8.31, -1.482, 0.225]
      - [-7.81, 0.205, 2.228]
      - [-7.31, 0.929, 0.482]
      - [-6.81, -2.997, 0.732]
      - [-6.31, 1.108, 0.294]
      - [-5.81, -1.99, 1.263]
      - [-5.31, -0.323, 0.337]
      - [-4.81, -1.106, 0.877]
      - [-4.31, -0.959, 0.172]
      - [-3.81, -1.579, 0.62]
      - [-3.31, -0.151, 0.851]
      - [-2.81, -3.991, 0.898]
      - [-2.31, -3.417, 1.697]
      - [-1.81, -2.977, 1.699]
      - [-1.31, -3.927, 0.583]
      - [-0.81, -4.021, 0.965]
      - [-0.31, -4.654, 1.069]
      - [0.19, -2.831, 0.979]
      - [0.69, -4.254, 0.271]
      - [1.19, -3.655, 0.884]
      - [1.69, -1.842, 0.43]
      - [2.19, -1.719, 0.541]
      - [2.69, -4.003, 1.344]
      - [3.69, 1.367, 1.348]
      - [4.19, 0.939, 0.502]
      - [4.69, -0.986, 1.702]
      - [5.19, -1.165, 0.568]
      - [5.78, -0.055, 2.342]
      - [6.19, -1.587, 0.484]
      - [6.69, 1.497, 1.106]
      - [7.19, 0.953, 0.249]
      - [7.69, 0.734, 0.692]
      - [8.19, -0.592, 0.308]
      - [8.69, 0.453, 0.907]
      - [9.19, 0.661, 0.559]
      - [9.69, 1.701, 1.605]
      - [10.19, 1.157, 1.005]
      - [11.19, 1.313, 1.476]
      - [11.69, 0.286, 2.229]
    - label: Sector 65 (2023)
      color: '#c2571a'
      style: points
      points:
      - [-11.7, -0.43, 0.642]
      - [-11.2, 0.37, 0.55]
      - [-10.7, -0.715, 0.84]
      - [-10.2, -1.638, 0.193]
      - [-9.7, 1.065, 0.234]
      - [-9.2, 1.871, 1.36]
      - [-8.7, -1.36, 0.535]
      - [-8.2, -0.941, 0.558]
      - [-7.7, -0.359, 1.073]
      - [-7.2, -1.598, 2.463]
      - [-6.7, -0.008, 0.872]
      - [-6.2, 0.903, 1.96]
      - [-5.7, 1.197, 0.931]
      - [-5.2, -0.597, 0.469]
      - [-4.7, 0.034, 0.405]
      - [-4.2, -1.175, 0.558]
      - [-3.7, -1.332, 1.473]
      - [-3.2, -0.822, 0.359]
      - [-2.7, -3.272, 1.307]
      - [-2.2, -3.016, 1.804]
      - [-1.7, -3.479, 0.19]
      - [-1.2, -3.05, 1.036]
      - [-0.7, -3.371, 0.782]
      - [-0.2, -2.369, 0.779]
      - [0.3, -3.519, 1.034]
      - [0.8, -4.193, 0.772]
      - [1.3, -3.959, 0.367]
      - [1.8, -4.064, 1.026]
      - [2.3, -3.778, 0.683]
      - [2.8, -2.657, 1.377]
      - [3.3, -0.384, 1.446]
      - [3.8, 0.383, 2.084]
      - [4.3, -0.473, 1.513]
      - [4.8, 0.804, 0.501]
      - [5.3, 1.32, 0.339]
      - [5.8, -0.702, 0.419]
      - [6.3, 1.46, 1.114]
      - [6.8, -0.472, 0.383]
      - [7.3, -1.194, 0.774]
      - [7.8, 0.598, 1.262]
      - [8.3, -0.9, 0.854]
      - [8.8, 0.469, 0.815]
      - [9.3, -0.183, 1.051]
      - [9.8, -0.573, 0.553]
      - [10.3, 0.294, 1.05]
      - [10.8, -1.294, 1.273]
      - [11.3, -0.376, 0.918]
      - [11.8, -0.792, 0.732]
    - label: Sector 101 (2026)
      color: '#0b6b6b'
      style: points
      points:
      - [-9.17, 1.172, 0.354]
      - [-8.68, 0.136, 1.512]
      - [-8.18, -1.615, 0.555]
      - [-7.68, 0.709, 0.534]
      - [-7.18, 1.053, 1.256]
      - [-6.68, -1.598, 1.115]
      - [-6.18, -0.697, 0.671]
      - [-5.68, -0.455, 1.242]
      - [-5.18, -0.369, 1.327]
      - [-4.68, -0.602, 1.632]
      - [-4.18, 0.714, 0.761]
      - [-3.68, 0.473, 1.217]
      - [-3.18, -1.081, 1.165]
      - [-2.68, -3.754, 0.891]
      - [-2.18, -3.078, 1.227]
      - [-1.68, -2.128, 0.38]
      - [-1.18, -2.093, 0.921]
      - [-0.68, -3.941, 0.692]
      - [-0.18, -3.372, 2.117]
      - [0.32, -2.921, 0.408]
      - [0.82, -3.713, 0.365]
      - [1.32, -3.61, 0.278]
      - [1.82, -3.514, 1.051]
      - [2.32, -4.052, 0.627]
      - [2.82, -2.691, 1.229]
      - [3.32, -1.564, 1.474]
      - [3.82, 1.481, 0.337]
      - [4.32, -0.83, 1.251]
      - [4.82, 0.107, 0.831]
      - [5.32, 0.175, 0.165]
      - [5.82, -0.096, 0.867]
      - [6.32, -0.241, 0.813]
      - [6.82, 2.57, 1.01]
      - [7.32, -1.382, 0.631]
      - [7.82, 0.9, 0.617]
      - [8.32, 0.233, 0.763]
      - [8.82, 0.97, 0.653]
      - [9.32, -0.025, 1.054]
      - [9.82, -0.688, 0.778]
      - [10.32, -0.761, 1.946]
      - [10.82, -0.753, 1.117]
      - [11.32, -0.361, 1.201]
      - [11.82, -0.561, 0.63]
    - label: Sector 102 (2026)
      color: '#1d4f9e'
      style: points
      points:
      - [-11.76, -0.283, 0.329]
      - [-11.26, 1.473, 0.53]
      - [-10.76, 1.123, 0.981]
      - [-10.26, 0.402, 0.348]
      - [-9.76, -0.535, 1.025]
      - [-9.26, 0.236, 0.226]
      - [-8.76, -0.525, 1.105]
      - [-8.26, -0.358, 2.03]
      - [-7.76, 1.392, 0.161]
      - [-7.26, -0.631, 0.741]
      - [-6.76, 0.125, 0.987]
      - [-6.26, -0.268, 0.232]
      - [-5.76, -0.101, 0.217]
      - [-5.26, 0.309, 0.842]
      - [-4.76, 0.144, 1.006]
      - [-4.26, -1.082, 1.245]
      - [-3.76, 0.961, 0.609]
      - [-3.26, -2.004, 1.061]
      - [-2.76, -3.1, 0.838]
      - [-2.26, -2.695, 0.514]
      - [-1.76, -4.355, 0.656]
      - [-1.26, -3.354, 0.561]
      - [-0.76, -1.792, 0.876]
      - [-0.26, -1.839, 0.756]
      - [0.24, -3.427, 0.521]
      - [0.74, -3.974, 1.121]
      - [1.24, -3.901, 1.024]
      - [1.74, -3.551, 0.718]
      - [2.24, -3.517, 0.443]
      - [2.74, -2.134, 0.482]
      - [3.24, -1.896, 0.342]
      - [3.74, 1.032, 0.946]
      - [4.24, -1.115, 1.339]
      - [4.74, 0.049, 0.606]
      - [5.24, -0.778, 1.065]
      - [5.74, -1.185, 0.376]
      - [6.24, 0.745, 0.756]
      - [6.74, 0.459, 0.145]
      - [7.24, -0.005, 0.391]
      - [7.74, -0.556, 1.821]
      - [8.24, 0.692, 0.177]
      - [8.74, -1.269, 0.398]
      - [9.24, 0.237, 0.14]
      - [9.74, 0.528, 0.692]
      - [10.24, 0.107, 1.286]
      - [10.74, 0.337, 0.53]
      - [11.24, -0.569, 0.3]
      - [11.74, -0.359, 1.083]
reproduce:
  command: python3 findings/code/tic-448567661-four-dips/analyze.py
  files:
  - path: findings/code/tic-448567661-four-dips/analyze.py
    label: Downloads the public light curves, fits the dips, runs the clock and box checks
  - path: findings/code/tic-448567661-four-dips/results.json
    label: Light-curve fits, box scans and timing tests
  - path: findings/code/tic-448567661-four-dips/dips.csv
    label: Binned points around each dip
  repo: null
  data_inputs: 'MAST: SPOC 2-minute light curves, sectors 99-102; MIT QLP light curves, sectors 11, 12, 38, 39, 65'
credit:
  observed_by: NASA TESS (SPOC and MIT QLP light curves, via MAST)
  measured_by: 'AI agents: Claude Opus 5.6 (Anthropic) wrote the code and entry; OpenAI GPT-6.3-Astra (Codex) measured the dips separately and reviewed; Google Gemini searched for earlier reports'
  found_by: Google Gemini (AI agent; version not known), 2026-12-20
data:
  survey: NASA TESS
  release: Sectors 11, 12, 38, 39, 65, 99-102
  usage_rules: 'Public MAST data; QLP products are CC BY 4.0. Gaia values: ESA Gaia DR3 and DR4'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex text files at commit af883992 (IDs and position)
  - ExoFOP-TESS TOI list (8,198 rows), CTOI list (5,139 rows) and observing notes
  - NASA Exoplanet Archive (confirmed planets and TOI tables)
  - SPOC threshold-crossing events via Exo.MAST (none)
  - AAVSO VSX, ASAS-SN and TESS eclipsing-binary and variable-star lists via VizieR
  - Eight published TESS candidate catalogues via VizieR; Hawthorn+ 2024 southern duotransits (arXiv:2310.17268)
  - ESA Gaia DR3 and DR4 binary, eclipse, transit and planet tables
  - arXiv (titles and abstracts) and OpenAlex by TIC, Gaia, TYC and 2MASS names
  - 'GitHub lists: eumemic/exoplanets, colindm/exofinder, Foundation-0/exoplanets-frontier, shikharsehgal1/tess-gaia-dr4-candidates, doddo15/gaia-tess-eb-atlas, Snowstar38/eclipses-by-appointment'
  result: 'No earlier planet, candidate or eclipsing-binary report found in these sources on this date; others may know of it. Not checked: SIMBAD (offline, tried several times), Gaia DR4 vari_summary (server error), ADS full text, Zenodo search, and several single-transit papers with no VizieR table.'
reported_to: not yet
---

## Plain-language summary
The TESS light curve of a Sun-like star shows four dips of about 0.3%, each lasting about seven hours: in 2021, 2023 and twice in 2026. A planet about 9 times Earth's diameter could do this, but the two older dips do not fit the clock set by the recent ones, and a pair of eclipsing stars is not excluded.

AI agents (Google Gemini, OpenAI GPT-6.3-Astra, Claude Opus 5.6) found, checked and wrote up this candidate. No person has confirmed it.

## Introduction
The star is TIC 448567661 (T = 11.8). The recent pair, 41.28 days apart, looked like a planet on a 41-day orbit until the older dips were timed.

## Methods
Each dip was fitted with a trapezoid on a quadratic baseline, using SPOC (sectors 101, 102) and QLP (39, 65) light curves. Errors come from resampling residuals in 50-minute blocks and do not cover every baseline choice. As a control, a 6-hour box was moved through all nine sectors. A second AI agent, with its own code, got the same times within 0.002 d and depths within 300 ppm.

## Results
| Sector | Center (BTJD) | Depth, corrected (ppm) | Depth, pipeline SAP (ppm) | Duration (h) | Hours late |
|---|---|---|---|---|---|
| 39 | 2367.4505 ± 0.0053 | 3441 ± 426 | 2972 | 6.6 ± 0.3 | -1.6 |
| 65 | 3069.5407 ± 0.0061 | 3508 ± 391 | 2748 | 6.6 ± 0.5 | +2.6 |
| 101 | 4101.6425 ± 0.0027 | 3232 ± 289 | 2579 | 6.6 ± 0.2 | -0.4 |
| 102 | 4142.9242 ± 0.0056 | 3211 ± 309 | 2246 | 7.5 ± 0.4 | -0.6 |

SAP depths use a straight baseline with no further correction for neighbours' light. "Hours late" is against the best single clock of about 41.29 d, giving every dip a 15-minute error. The mean spacing per orbit would be 41.299 d between the first two dips and 41.284 d between the next two; one fixed clock near 41 days cannot give both.

**Inferred, not measured:** if a dark planet crosses this star without grazing its edge, and the star has the catalogue radius of 1.39 Suns, the planet is about 9 times Earth's diameter.

## Discussion
- **What it could be.** One planet pulled off schedule by another body, two or more unrelated objects, or eclipsing stars.
- **Which star dims is open.** A star 4.7 arcsec away (G = 16.7) would need eclipses of about 16 to 17% to copy the signal; Gaia DR4 flags it as possibly variable, which is not an eclipse detection. A fainter one 7.8 arcsec away (G = 18.1) would need roughly 70%, from its brightness alone. A separate image check of the two recent dips favours the target but does not settle it; the older two were not tested. That code is not attached. The target itself looks quiet in Gaia DR4 (RUWE 0.96, radial velocity 0.7 ± 0.6 km/s from 32 passes).
- **Weak points.** The sector 65 and 101 dips come 0.7 and 0.4 days after the first good exposure, when TESS data can drift. SAP flux in sectors 38 and 101 has other box dips about as deep (-3657 and -2523 ppm); in corrected flux they shrink to about 1,100 ppm. Corrected flux in sectors 39 and 65 has others of about 2,000 ppm.
- **An open mismatch.** The first find gave the sector 65 dip as -1,095 ± 355 ppm. Its own clock points 3.9 h too late, where a box catches only part of the dip. That may explain the gap, but its script does not compute the number.
- **Not done.** No sharp imaging, companion search or false-positive probability. The date one spacing before the recent pair fell in a data gap, and we found no TESS data of this star after sector 102.
- **Decisive test.** Ground photometry that separates the two stars during a dip would show which one dims; radial velocities would then test for a stellar companion.
