---
id: toi-2000-kepler-91-outer-giants
name: TOI-2000 outer giant (+ Kepler-91)
batch_count: 2
short_description: Gaia sees the wobble of a 3-Jupiter-mass planet beyond a hot Saturn and its small inner neighbour
claim: >-
  The velocity shift of TOI-2000 between 2021 and 2024, left open by its observers as star activity or a planet, comes with a
  matching wobble in Gaia DR4 positions: a candidate giant planet of 3.1 Jupiter masses (2.5 to 3.8) about 2.9 au from the star.
  Kepler-91, a red giant with a hot Jupiter, also has a candidate outer companion of roughly 3 to 11 Jupiter masses.
claim_type: confirmation
kind: exoplanet
uat:
  - Hot Jupiters
  - Radial velocity
  - Astrometry
  - Exoplanet migration
moving: false
hunt: hot-jupiter-outer-giant-companions
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  survey: auto
  fov_arcsec: 60
  figure: null
  figure_caption: null
coords:
  ra_deg: 146.397063
  dec_deg: -66.686631
  epoch_mjd: null
identifiers:
  - TOI-2000
  - TIC 371188886
  - Gaia DR4 5244434756689177088
  - Kepler-91
  - KOI-2133
  - TIC 352011875
  - Gaia DR4 2105909326647414400
summary_rows:
  - label: TOI-2000 outer planet, mass
    value: 3.1 Jupiter masses
    dim: "2.5 to 3.8; true mass, not a lower limit"
  - label: period
    value: 4.8 years
    dim: "4.4 to 5.4; up to about 13 if star spots share the drift"
  - label: distance from the star
    value: 2.9 au
    dim: "2.75 to 3.15; oval orbit, e = 0.43 (0.31 to 0.77)"
  - label: Gaia test
    value: 1 of 366 comparison stars does better
    dim: "that star has a much larger wobble of its own; 0 of 3,000 noise trials"
  - label: planet against star spots
    value: about 4,000 to 1
    dim: "velocities and Gaia together; velocities alone cannot tell"
  - label: Kepler-91 companion
    value: about 5 Jupiter masses
    dim: "2.8 to 11; period 6.6 to 18 years; seen in velocities only"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-2000-kepler-91-outer-giants/toi2000_nights.csv", "x": "year", "y": ["HARPS", "CHIRON", "FEROS"], "line": ["orbit"], "err": "harps_error"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Star's velocity, known planets removed (m/s)"
    series:
      - label: "HARPS"
        style: points
        points:
          [[2021.032, 36.62, 6.63], [2021.043, 27.42, 6.75], [2021.059, 41.14, 7.29], [2021.062, 30.9, 7.14], [2021.067, 41.3, 6.64], [2021.078, 36.71, 6.56], [2021.086, 34.49, 6.76], [2021.1, 29.44, 6.58],
           [2021.103, 24.51, 6.72], [2021.111, 29.23, 6.62], [2021.122, 29.06, 6.64], [2021.127, 21.42, 7.77], [2021.141, 18.78, 6.86], [2021.174, 31.2, 6.82], [2021.209, 15.75, 4.68], [2021.217, 8.27, 7.07],
           [2021.22, 9.1, 4.71], [2021.223, 11.04, 4.73], [2021.226, 13.72, 4.62], [2021.392, 11.46, 4.66], [2021.395, 16.98, 4.65], [2021.398, 17.1, 4.65], [2021.4, 16.23, 4.66], [2021.42, 9.14, 6.62],
           [2021.422, 2.74, 6.5], [2021.425, 0.69, 4.93], [2021.428, -2.33, 4.62], [2021.431, -3.93, 6.57], [2023.953, -22.18, 6.83], [2023.958, -13.63, 6.87], [2023.961, -20.06, 6.77], [2023.964, -20.56, 6.97],
           [2023.967, -13.28, 7.16], [2023.969, -19.56, 4.99], [2023.972, -19.36, 6.96], [2023.975, -12.68, 6.85], [2023.977, -11.93, 7.12], [2023.98, -12.56, 7.01], [2024.043, -19.22, 6.84], [2024.046, -28.5, 6.88],
           [2024.049, -20.33, 6.69], [2024.052, -20.05, 7.12], [2024.054, -28.14, 7.28], [2024.057, -19.36, 4.85], [2024.09, -17.52, 7.41], [2024.092, -19.38, 8.24], [2024.098, -18.45, 7.15], [2024.103, -18.71, 6.87],
           [2024.153, -11.38, 7.25], [2024.161, -21, 7.15], [2024.185, -14.46, 7.32], [2024.188, -14.91, 6.83], [2024.194, -8.56, 6.72], [2024.199, -12.88, 6.77], [2024.205, -9.67, 6.97], [2024.21, -10.67, 6.86],
           [2024.213, -8.65, 6.75], [2024.218, -21.6, 7.06], [2024.221, -15.4, 6.65], [2024.229, -14.69, 6.91], [2024.232, -11.43, 6.69]]
      - label: "CHIRON"
        style: points
        points:
          [[2020.98, 20.52], [2020.988, 27.08], [2020.993, 20.87], [2021.015, 39.65], [2021.026, 43.43], [2021.048, 32.44], [2021.064, 35.24], [2021.07, 34.2],
           [2021.078, 44.29], [2021.086, 25.31], [2021.097, 26.95], [2021.103, 31.77], [2021.105, 39.92], [2021.108, 18.57], [2021.111, 19.3]]
      - label: "FEROS"
        style: points
        points:
          [[2020.169, 49.09], [2020.193, -1.26], [2020.204, 35.56], [2020.928, 51.32], [2020.933, 30.4], [2020.938, 43.29], [2020.944, 45.28], [2020.947, 38.2],
           [2020.949, 17.71], [2020.977, 33.2], [2020.993, 22.6], [2020.999, 58.01], [2021.007, 34.64], [2021.015, 48.62]]
      - label: "One good orbit"
        style: line
        points:
          [[2020, 9.23], [2020.04, 12.14], [2020.08, 15.26], [2020.12, 18.62], [2020.14, 20.38], [2020.169, 23.04], [2020.204, 26.42], [2020.24, 30.01],
           [2020.28, 34.18], [2020.36, 42.71], [2020.4, 46.86], [2020.44, 50.76], [2020.46, 52.55], [2020.48, 54.22], [2020.5, 55.73], [2020.52, 57.07],
           [2020.54, 58.22], [2020.56, 59.16], [2020.58, 59.87], [2020.6, 60.35], [2020.62, 60.6], [2020.64, 60.61], [2020.66, 60.38], [2020.68, 59.94],
           [2020.7, 59.27], [2020.72, 58.42], [2020.74, 57.38], [2020.76, 56.18], [2020.78, 54.84], [2020.8, 53.39], [2020.82, 51.83], [2020.86, 48.48],
           [2020.9, 44.95], [2021.007, 35.33], [2021.064, 30.38], [2021.103, 27.24], [2021.127, 25.29], [2021.18, 21.34], [2021.217, 18.72], [2021.26, 15.88],
           [2021.32, 12.2], [2021.36, 9.92], [2021.398, 7.9], [2021.431, 6.23], [2021.48, 3.89], [2021.52, 2.11], [2021.58, -0.35], [2021.62, -1.88],
           [2021.68, -4.01], [2021.72, -5.32], [2021.78, -7.16], [2021.82, -8.3], [2021.88, -9.89], [2021.94, -11.35], [2022, -12.7], [2022.06, -13.93],
           [2022.12, -15.07], [2022.18, -16.12], [2022.24, -17.08], [2022.3, -17.97], [2022.4, -19.28], [2022.48, -20.19], [2022.58, -21.18], [2022.7, -22.15],
           [2022.78, -22.68], [2022.88, -23.21], [2022.98, -23.6], [2023.04, -23.77], [2023.14, -23.94], [2023.22, -23.97], [2023.32, -23.88], [2023.42, -23.64],
           [2023.54, -23.14], [2023.62, -22.66], [2023.72, -21.89], [2023.8, -21.12], [2023.88, -20.19], [2023.94, -19.39], [2024.02, -18.15], [2024.08, -17.08],
           [2024.161, -15.42], [2024.221, -14.03], [2024.28, -12.47], [2024.34, -10.71], [2024.4, -8.74], [2024.46, -6.52], [2024.5, -4.89], [2024.54, -3.13],
           [2024.6, -0.21], [2024.64, 1.93], [2024.68, 4.25], [2024.7, 5.48], [2024.74, 8.09], [2024.78, 10.9]]
reproduce:
  command: python3 findings/code/toi-2000-kepler-91-outer-giants/orbit.py gaia toi2000
  files:
    - path: findings/code/toi-2000-kepler-91-outer-giants/toi2000_nights.csv
      label: The numbers in the chart
    - path: findings/code/toi-2000-kepler-91-outer-giants/README.md
      label: What each file holds and how to rerun
    - path: findings/code/toi-2000-kepler-91-outer-giants/orbit.py
      label: Drift, Gaia test, joint orbit and star-spot rival
    - path: findings/code/toi-2000-kepler-91-outer-giants/search.py
      label: Search for slow velocity changes
    - path: findings/code/toi-2000-kepler-91-outer-giants/toi2000_velocities.csv
      label: Velocities of TOI-2000
    - path: findings/code/toi-2000-kepler-91-outer-giants/toi2000_gaia_transits.csv
      label: Gaia positions of TOI-2000, one per passage
    - path: findings/code/toi-2000-kepler-91-outer-giants/kepler91_velocities.csv
      label: Velocities of Kepler-91
    - path: findings/code/toi-2000-kepler-91-outer-giants/neighbour_test.csv
      label: The Gaia test on comparison stars
    - path: findings/code/toi-2000-kepler-91-outer-giants/host_search.csv
      label: Search results, 193 planet hosts
    - path: findings/code/toi-2000-kepler-91-outer-giants/control_search.csv
      label: Search results, 240 ordinary stars
  repo: null
  data_inputs: >-
    HARPS pipeline spectra from the ESO archive (programme 112.25WB for 2023-24), HARPS-N from the TNG archive, CHIRON and FEROS
    velocities from arXiv:2209.14396, Subaru velocities from arXiv:1501.05415, HET velocities from arXiv:1408.3149, Gaia DR4
    EPOCH_ASTROMETRY and EPOCH_PHOTOMETRY
credit:
  observed_by: "HARPS programme 112.25WB (PI C. X. Huang) and Sha et al. 2023 for TOI-2000; Sato et al. 2015, Barclay et al. 2015 and the HARPS-N observers for Kepler-91; ESA Gaia (DPAC)"
  measured_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
  found_by: "TOI-2000: shift first noted by Sha et al. (2026) and listed as a candidate planet by Caterina Guerra (Padua thesis, 2024); Gaia detection, true mass and orbit by Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic). Kepler-91: trend first noted by Sato et al. (2015)."
data:
  survey: Gaia, HARPS, HARPS-N, CHIRON, FEROS, Subaru HDS, HET
  release: Gaia DR4 (December 2026)
  usage_rules: Public data. Cite the Gaia mission and the papers and programmes above when reusing.
known_check:
  date: "2026-12-29"
  sources:
    - "NASA Exoplanet Archive: no outer planet listed for either star"
    - "arXiv, OpenAlex full text, Zenodo and web search, by name"
    - "Sha et al. 2026, arXiv:2601.13302, and L. Sha's Wisconsin thesis (full text)"
    - "Caterina Guerra, Padua thesis 2024, hdl 20.500.12608/94343 (full text)"
    - "Gaia DR4 papers on outer companions of hot Jupiters, arXiv:2612.06423 and 2612.10883 (full text)"
    - "CORALIE hot Jupiter survey, arXiv:2610.25152"
    - "Gaia DR4 exoplanet candidate list and orbit tables, by source ID"
    - "GitHub coracle-us/gaia-dr4, all branches, by name and source ID (version of 2026-12-08)"
    - "Skydex, by name"
  result: >-
    Sha et al. (2026) report an offset of about 20 m/s in the 2023-24 HARPS velocities of TOI-2000 and say it is too early to
    tell star activity from a long-period planet. Guerra (2024) lists a candidate giant beyond 1,000 days from the same spectra
    and also could not rule out activity. We found no Gaia test, true mass or orbit tilt for it; Gaia DR4's own candidate list has TOI-2000 only for its transits (Gaia-TROI-00464). Sato et al. (2015) noted a
    velocity trend in Kepler-91 and suggested an unseen companion; we found no later confirmation. The public project
    coracle-us/gaia-dr4 searched the Gaia DR4 positions of about 800 hosts of transiting giants. TOI-2000 is not among its targets,
    which start at 0.3 Jupiter masses, and it finds no companion of Kepler-91 in the positions, as we do.
reported_to: "not yet"
---

## Plain-language summary
TOI-2000 is a Sun-like star with a hot Saturn and, even closer in, a planet a few times wider than Earth. We found that Gaia sees the star wobble on the sky just as its changing velocity demands, which points to a third planet of three Jupiter masses about as far out as our asteroid belt.

## Introduction
Outer giants are the usual suspects for pushing hot Jupiters inward. The 2023-24 HARPS velocities of TOI-2000 sit well below those of 2021, but its observers could not tell star activity from a distant planet (Sha et al. 2026), nor could a 2024 thesis that listed it as a candidate (Guerra). Positions on the sky can decide, because star spots cannot fake a wobble that matches the velocities.

## Methods
We searched public velocities of 193 hot Jupiter hosts for slow changes, and ran 240 ordinary HARPS stars through the same code. Since 21% of those also passed our starting rule, we kept only much stronger signals. For TOI-2000 we fitted 102 velocities together with 72 Gaia DR4 passages. We then repeated the Gaia test on noise and on 366 comparison stars in the same part of the sky, and tried star spots as a rival.

## Results

| | TOI-2000 outer planet | Kepler-91 companion |
|---|---|---|
| Mass (Jupiters) | 3.1 (2.5 to 3.8) | 5.5 (2.8 to 11) |
| Period (years) | 4.8 (4.4 to 5.4) | 9.5 (6.6 to 18) |
| Distance (au) | 2.9 (2.75 to 3.15) | 4.9 (3.9 to 7.4) |
| Seen by | velocities and Gaia | velocities |

![TOI-2000's planets and the star's velocity](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/toi-2000-kepler-91-outer-giants/toi2000_motion.webp)

- **Gaia agrees.** The velocity orbit cuts Gaia's misfit (chi-squared) by 24.5. None of 3,000 noise trials does as well. Of 366 comparison stars, one does better, and that star has a wobble of its own about six times larger.
- **Spots do not explain it.** Velocities alone fit spots as well as a planet. With Gaia included, a planet wins by about 4,000 to 1. The star is also very quiet: its brightness varies by about 0.1% over five years.
- **The telescope was steady.** Nineteen quiet stars moved by 1 m/s between 2021 and 2024 (scatter 7), against about 36 m/s for TOI-2000.

![Gaia's view of TOI-2000 and the comparison stars](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/toi-2000-kepler-91-outer-giants/toi2000_gaia.webp)

Kepler-91 is a swollen red giant close to swallowing its hot Jupiter. Its velocity fell by 21.5 ± 3.1 m/s a year in 2013-14, then rose by about 50 m/s from 2016 to 2020.

![Kepler-91's velocity](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/toi-2000-kepler-91-outer-giants/kepler91_velocity.webp)

## Discussion
- **No violent past.** A giant thrown inward on a stretched orbit should have destroyed the small inner planet. TOI-2000's outer giant may have shaped the system, but it probably did not kick the hot Saturn in.
- **The period is less certain than the mass.** If spots cause part of the drift, the period could be 5 to 13 years, while the mass stays near 3 Jupiters. [False Gaia orbits also pile up near 4.8 years](https://skydex.org/gaia-dr4-substellar-orbits-velocity-test), which is why the comparison stars matter.
- **The orbit may be tilted** by 45° (31 to 68°) from the inner planets, but 6% of solutions are below 20°.
- **Kepler-91 is the weaker case.** It is too far away for Gaia to detect the companion, and two epochs per telescope leave the orbit loose.
- **What would settle it:** HARPS velocities from 2025 or early 2026, if anyone holds them. The orbit puts the star about 30 m/s above its early-2024 level then (17 to 52 at the start of 2026), and back down by early 2027.
