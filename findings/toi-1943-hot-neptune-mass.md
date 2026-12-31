---
id: toi-1943-hot-neptune-mass
name: "TOI-1943.01"
short_description: "A planet candidate that circles its star every 42 hours weighs about as much as Neptune"
claim: "Public HARPS spectra give the transiting candidate TOI-1943.01 (P = 1.7426 d) a mass of 15.5 (14.2 to 16.9) Earth masses (K = 8.6 ± 0.5 m/s). With a radius of 3.28 ± 0.17 Earth radii, its density is 2.4 g/cm³. It lies in the sparsely filled hot Neptune desert. We found no earlier mass."
claim_type: characterization
kind: exoplanet
uat:
  - Exoplanets
  - Hot Neptunes
  - Radial velocity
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
  ra_deg: 183.704005
  dec_deg: -63.086731
identifiers:
  - "TOI-1943"
  - "TIC 382980571"
  - "Gaia DR4 6054233458679730432"
  - "TYC 8978-5795-1"
summary_rows:
  - label: planet mass
    value: "15.5 M⊕"
    dim: "14.2 to 16.9"
  - label: planet radius
    value: "3.28 R⊕"
    dim: "±0.17"
  - label: density
    value: "2.4 g/cm³"
    dim: "2.0 to 2.9"
  - label: period
    value: "1.742573 d"
  - label: velocity swing (K)
    value: "8.6 m/s"
    dim: "±0.5"
reproduce:
  command: "python3 weighed/masses.py"
  files:
    - path: findings/code/toi-1943-hot-neptune-mass/toi1943.csv
      label: The numbers in the chart
    - path: findings/code/toi-1943-hot-neptune-mass/spectra.csv
      label: Velocity, line shape and line width from each of the 29 HARPS spectra
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/9ec66dc0d236a08198bac8c1613586a162d06978"
  data_inputs: "HARPS Phase 3 spectra (ESO Science Archive); TESS period, dip time and size (TOI list); star from TIC and Gaia"
credit:
  observed_by: "ESO La Silla (HARPS) programme 106.21TJ.001 (Gandolfi, KESPRINT); NASA TESS"
  measured_by: "Mrigank with AI models, from the public spectra"
  found_by: "Dips: NASA TESS. Mass: Mrigank, with Claude and GPT models"
data:
  survey: "ESO archive (HARPS), TESS"
  release: "29 public HARPS spectra; TOI list of January 2027"
  usage_rules: "Public data. ESO: cite the programme IDs. TESS: credit NASA/MAST. Gaia: credit ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "NASA Exoplanet Archive (planet and TOI tables)"
    - "ExoFOP candidate page and notes"
    - "arXiv, OpenAlex, Zenodo, GitHub, Skydex"
  result: "Listed as an unconfirmed planet candidate. No published mass was found. The team that took the spectra may have its own mass in preparation."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-1943-hot-neptune-mass/toi1943.csv", "x": "phase", "y": ["harps"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of an orbit after the dip"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS, 29 spectra"
        style: points
        points:
          [[-0.4809, -0.41, 2.33], [-0.4731, 1.59, 2.06], [-0.4626, 2.19, 1.72], [-0.449, 1.79, 2.24], [-0.3306, 6.19, 1.72], [-0.3276, 9.49, 3.16], [-0.2641, 12.49, 2.33], [-0.2406, 9.59, 2.06],
           [-0.2384, 8.89, 2.79], [-0.1675, 5.89, 1.8], [-0.1509, 6.59, 2.06], [-0.1332, 5.89, 1.56], [-0.0761, 4.59, 2.06], [-0.0582, 2.29, 1.56], [-0.0551, 5.19, 2.24], [-0.0185, 0.49, 1.89],
           [0.0261, -1.61, 2.24], [0.0958, -6.61, 2.06], [0.1223, -7.61, 1.89], [0.1325, -7.71, 3.35], [0.1606, -6.31, 2.06], [0.1771, -9.91, 2.88], [0.1968, -11.61, 2.06], [0.2286, -10.31, 1.89],
           [0.2502, -5.71, 2.24], [0.2764, -8.71, 2.15], [0.2967, -5.91, 1.56], [0.3609, -5.51, 1.64], [0.4636, -0.41, 1.8]]
      - label: "Best orbit, 1.74 days"
        style: line
        points:
          [[-0.5, 1.01], [-0.4799, 1.89], [-0.4599, 2.74], [-0.4398, 3.55], [-0.4197, 4.31], [-0.3997, 5.03], [-0.3796, 5.69], [-0.3595, 6.29],
           [-0.3395, 6.82], [-0.3194, 7.27], [-0.2993, 7.64], [-0.2793, 7.91], [-0.2592, 8.09], [-0.2391, 8.16], [-0.2191, 8.12], [-0.199, 7.96],
           [-0.1789, 7.67], [-0.1589, 7.25], [-0.1388, 6.69], [-0.1187, 6], [-0.0987, 5.17], [-0.0786, 4.22], [-0.0585, 3.15], [-0.0385, 1.99],
           [-0.0184, 0.75], [0.0217, -1.84], [0.0418, -3.12], [0.0619, -4.35], [0.0819, -5.48], [0.102, -6.49], [0.1221, -7.35], [0.1421, -8.04],
           [0.1622, -8.55], [0.1823, -8.87], [0.2023, -9.01], [0.2224, -8.98], [0.2425, -8.79], [0.2625, -8.45], [0.2826, -7.98], [0.3027, -7.4],
           [0.3227, -6.72], [0.3428, -5.97], [0.3629, -5.16], [0.3829, -4.3], [0.403, -3.41], [0.4231, -2.5], [0.4632, -0.65], [0.4833, 0.26]]
---

## Plain-language summary
A planet about as heavy as Neptune races around its star once every 42 hours. Planets like this are rare so close to a star, because the heat should strip their air away.

## Introduction
Few planets of Neptune's size are found on orbits of a few days, a gap known as the hot Neptune desert (Mazeh et al. 2016). NASA's archive lists 14 planets with a measured mass, a period below 2 days and a size of 2.7 to 5 Earths. Each new one helps to show how some of them keep their gas.

## Methods
This is one of the clearest signals so far in a survey of 100 TESS candidates that is still running. We compared each public HARPS spectrum with the average of all spectra of that star, and fixed the period and dip time to the TESS values. The detection rule was posted before we downloaded these spectra: the swing K must be at least 5 times its error, and at most 1 in 1,000 wrong periods may fit as well. Early in the survey we changed the velocity method, so a detection must now also agree with the line-list method that we had posted. As a control we ran the same code on eight signals with published masses. Six agree, such as TOI-883 with 11.6 ± 0.8 m/s (published 11.9). The two weakest, at 2.5 and 1.6 m/s, failed the rule and came out too large. On 640 made-up stars without a planet, the posted code reported one false detection.

## Results
The star swings by 8.6 ± 0.5 m/s in step with the dips.

| Check | Result |
|---|---|
| 10,000 wrong periods | none fits as well |
| Best period when TESS is ignored | 1.745 days, the TESS period within the data's resolution |
| Second method (line list) | 9.5 ± 0.6 m/s |
| First half and second half of the spectra | 8.3 ± 0.6 and 8.9 ± 0.7 m/s |
| Line shape and width against velocity | no link (p = 0.43 and 0.30) |
| Second AI model, blind, no period given | 1.7435 days, 9.1 ± 0.6 m/s |

A density of 2.4 g/cm³ is above Neptune's 1.6 and well below rock, so the planet probably still holds a layer of gas or a lot of water.

## Discussion
The mass error comes mostly from the star's mass (0.95 ± 0.09 Suns), which is a catalogue value. The radius is the public TESS value, not our own fit. A companion star 3.6″ away is too far to enter the HARPS fibre. All 29 spectra come from one season of 143 days, so slower planets would have been missed. No astronomer has reviewed this yet.
