---
id: sz-lyncis-companion-gaia-dr4-mass
name: "SZ Lyncis: Gaia DR4 does not support a neutron star companion"
short_description: "The unseen partner of a pulsating star, proposed as a neutron star, is too light to be one"
claim: >-
  The companion of the delta Scuti star SZ Lyn, proposed as a neutron star candidate of 1.76 to 2.07 solar masses
  (arXiv:2407.00360), has about 0.91 solar masses. The proposal rests on an orbital tilt of 38.7 degrees; the Gaia DR4
  orbit has 85.9 +/- 0.3 degrees, and the single-visit positions exclude 38.7 degrees (chi-square about 8,500 instead
  of 50 for 62 visits).
claim_type: refutation
kind: dark-companion
uat:
  - Astrometric binary stars
  - Delta Scuti variable stars
  - Neutron stars
  - White dwarf stars
moving: false
discoverer: "Hendrik Baacke (@henba1)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 122.39886509926
  dec_deg: 44.47142594570
  epoch_mjd: null
identifiers:
  - SZ Lyn
  - HD 67390
  - TIC 192939152
  - Gaia DR4 929015208675675520
summary_rows:
  - label: orbital tilt
    value: 85.9 deg
    dim: "+/- 0.3 (DR4 orbit); published 38.7 +/- 0.3"
  - label: companion mass
    value: 0.91 solar masses
    dim: "for a pulsating star of 1.83; 0.84 to 0.96 for 1.57 to 2.0"
  - label: orbital period
    value: 1176 d
    dim: "+/- 3 (DR4 orbit)"
  - label: companion's share of the light
    value: below about 2%
    dim: "95%, Gaia G band"
viewer_data:
  plot:
    made_from: {"file": "findings/code/sz-lyncis-companion-gaia-dr4-mass/chart.csv", "x": "tilt_deg", "y": ["at_preprint_tilt", "at_dr4_tilt"], "line": ["companion_mass", "lightest_neutron_stars"]}
    mode: "scatter"
    x_label: "Tilt of the orbit (degrees, 90 = seen edge-on)"
    y_label: "Companion mass (solar masses)"
    series:
      - label: "Tilt in the preprint: 1.74"
        style: points
        points:
          [[38.67, 1.737]]
      - label: "Tilt measured by Gaia: 0.91"
        style: points
        points:
          [[85.86, 0.913]]
      - label: "Mass required by the velocities"
        style: line
        points:
          [[30, 2.451], [32, 2.234], [34, 2.054], [36, 1.903], [38, 1.775], [38.67, 1.737], [40, 1.666], [42, 1.571],
           [44, 1.489], [46, 1.417], [48, 1.354], [50, 1.298], [52, 1.248], [54, 1.204], [56, 1.165], [58, 1.13],
           [60, 1.099], [62, 1.071], [64, 1.046], [66, 1.024], [68, 1.004], [72, 0.971], [74, 0.958], [76, 0.946],
           [80, 0.928], [82, 0.922], [85.86, 0.913], [90, 0.91]]
      - label: "Lightest neutron stars: 1.17"
        style: line
        points:
          [[30, 1.17], [90, 1.17]]
reproduce:
  command: python3 findings/code/sz-lyncis-companion-gaia-dr4-mass/tilt_and_mass.py
  files:
    - path: findings/code/sz-lyncis-companion-gaia-dr4-mass/chart.csv
      label: The numbers in the chart
    - path: findings/code/sz-lyncis-companion-gaia-dr4-mass/tilt_fit.csv
      label: How well each tilt fits the Gaia positions (chi-square)
    - path: findings/code/sz-lyncis-companion-gaia-dr4-mass/tilt_and_mass.py
      label: Fits the tilt and derives the companion mass (needs NumPy and SciPy)
    - path: findings/code/sz-lyncis-companion-gaia-dr4-mass/gaia_visits.csv
      label: The 62 Gaia visits, reduced with the public OpenOrbit code
  repo: https://github.com/henba1/sz-lyncis-gaia-dr4/tree/28906991fb1588b1ac6c76df101b4c8d1cbef2c7
  data_inputs: >-
    Gaia DR4 nss_two_body_orbit, EPOCH_ASTROMETRY, EPOCH_PARAMETERS_RVS_SINGLE and EPOCH_PHOTOMETRY for source
    929015208675675520 (Gaia archive); TESS sectors 20, 47 and 60, TIC 192939152 (MAST). The attached script covers the
    tilt and the masses; the velocity, timing and light checks are in the repository.
credit:
  observed_by: "ESA Gaia (DPAC), NASA TESS; published velocities mainly from Bardin and Imbert (1984)"
  measured_by: "Hendrik Baacke, with Claude Code (Anthropic)"
  found_by: "The orbit is in Gaia DR4 and was already listed by OpenOrbit (arXiv:2612.30798) and GAMS (arXiv:2612.15890). The neutron star candidate was proposed by Li, Zhu and Liao. The comparison of the two is by Hendrik Baacke, with Claude Code (Anthropic)."
data:
  survey: Gaia, TESS
  release: Gaia DR4 (December 2026)
  usage_rules: Public data. Cite Gaia, TESS and OpenOrbit when reusing.
known_check:
  date: "2026-12-29"
  sources:
    - "arXiv, Zenodo and OpenAlex, by star name (29 December)"
    - "ADS and Crossref, by star name (up to 27 December)"
    - "Skydex, all files, by star name, HD number and Gaia identifier (29 December)"
  result: >-
    OpenOrbit lists a tilt of 85.74 +/- 0.27 degrees and GAMS a minimum mass ratio of 0.49 +/- 0.02, but neither
    discusses SZ Lyn. The neutron star preprint is unchanged since version 4 (25 March 2026). No earlier correction found.
reported_to: "not yet"
---

## Plain-language summary
SZ Lyncis is a pulsating star with a partner that nobody has seen, and a [recent preprint](https://arxiv.org/abs/2407.00360) proposed that the partner is a neutron star. Gaia shows that we see the orbit almost edge-on, so the partner needs only about 0.9 solar masses, less than any well-measured neutron star.

## Introduction
Velocities alone give only a minimum mass; the tilt of the orbit sets the rest. The preprint ([Li, Zhu and Liao, arXiv:2407.00360](https://arxiv.org/abs/2407.00360), version 4) had no Gaia positions, only predicted observing times, and inferred the tilt from velocities and Hipparcos. Its authors name Gaia DR4 as the data that can refine it; this is that check.

## Methods
We fitted an orbit to the 62 Gaia DR4 visits with our own code, first freely and then with the tilt fixed, keeping period and eccentricity within 5 sigma of the published velocity orbit. The mass follows from the published velocities and the DR4 tilt. Two checks do not use the Gaia positions to measure the size of the orbit: 27 Gaia velocities, and the light-travel delay of the pulsation in Gaia and TESS photometry.

## Results
The orange curve is the companion mass M2 that the measured velocities require at each tilt i. It solves M2^3 sin^3(i) / (M1 + M2)^2 = 0.100 solar masses, with M1 = 1.83 for the pulsating star, as in the preprint. The preprint's tilt puts the companion well above the lightest neutron stars, the tilt measured by Gaia below them.

| Quantity | Preprint | This work |
|---|---|---|
| Orbital tilt | 38.67 +/- 0.29 deg | 85.8 +/- 0.5 deg (own fit), 85.9 +/- 0.3 deg (DR4) |
| Chi-square of the 62 visits at that tilt (our fit) | about 8,500 | 50 |
| Companion mass, for a 1.83 solar-mass star | 1.76 and 2.07 | 0.91 +/- 0.01 |

The tilt changes by less than 0.5 degrees when any third of the data is left out. For a dark companion, the DR4 orbit predicts a velocity amplitude of 9.3 km/s and an orbit of 0.99 au for the pulsating star; the Gaia velocities give 9.2 +/- 0.3 km/s and the pulsation delay gives 1.01 +/- 0.02 au.

## Discussion
The mass error of 0.01 holds only for a fixed mass of the pulsating star; 1.57 to 2.0 solar masses give 0.84 to 0.96. A companion of 1.17 solar masses, among the lowest measured for neutron stars, would need a pulsating star of 2.8. The companion can be a white dwarf, a main-sequence star or a close pair of fainter stars; the light limit slightly disfavors a main-sequence star but does not exclude it. The preprint's larger timing amplitude is not fully explained, but with the DR4 tilt it gives only 1.04 solar masses, and 1.13 when raised by 3 sigma with a pulsating star of 2.0. The work was done with an AI agent under the author's direction and has not been peer reviewed. A high-resolution near-infrared spectrum could reveal a main-sequence companion.

## Corrections
2026-12-29: Replaced the chart. It now shows the companion mass at each tilt; the earlier one showed the fit quality, which is still attached as a table. No result changed.

2026-12-29: Checked again against version 4 of the preprint. Added links to it and to a repository with all data and code, and explained the curve in the chart. No result changed.
