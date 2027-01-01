---
id: toi-2357-puffy-planet-mass
name: "TOI-2357.01"
short_description: "A planet candidate a little wider than Jupiter but with less than a fifth of its mass"
claim: "Public HARPS spectra give the transiting candidate TOI-2357.01 a mass of 58 (52 to 64) Earth masses (K = 16.4 ± 1.5 m/s). With a radius of 12.9 ± 0.5 Earth radii, its density is only 0.15 g/cm³. The velocities also settle a doubt about its period: 7.0925 d is right and 14.18 d is not. We found no earlier mass."
claim_type: characterization
kind: exoplanet
uat:
  - Exoplanets
  - Extrasolar gaseous giant planets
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
  ra_deg: 197.200539
  dec_deg: -31.499465
identifiers:
  - "TOI-2357"
  - "TIC 124206468"
  - "Gaia DR4 6180846375787314304"
summary_rows:
  - label: planet mass
    value: "58 M⊕"
    dim: "52 to 64"
  - label: planet radius
    value: "12.9 R⊕"
    dim: "±0.5"
  - label: density
    value: "0.15 g/cm³"
    dim: "0.13 to 0.18"
  - label: period
    value: "7.092488 d"
  - label: velocity swing (K)
    value: "16.4 m/s"
    dim: "±1.5"
reproduce:
  command: "python3 weighed/masses.py"
  files:
    - path: findings/code/toi-2357-puffy-planet-mass/toi2357.csv
      label: The numbers in the chart
    - path: findings/code/toi-2357-puffy-planet-mass/spectra.csv
      label: Velocity, line shape and line width from each of the 30 HARPS spectra
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/874c29b8fc1d1b94d8fd840f069c93586fb22700"
  data_inputs: "HARPS Phase 3 spectra (ESO Science Archive); TESS period, dip time and size (TOI list); star from TIC and Gaia"
credit:
  observed_by: "ESO La Silla (HARPS) programmes 110.2460.001 and 112.25YE.001 (Psaridi, Bouchy, Lendl); NASA TESS"
  measured_by: "Mrigank with AI models, from the public spectra"
  found_by: "Dips: NASA TESS; also listed by Montalto and in the DTARPS catalogue, with a WASP ephemeris by C. Hellier on ExoFOP. Mass: Mrigank, with Claude and GPT models"
data:
  survey: "ESO archive (HARPS), TESS"
  release: "30 public HARPS spectra; TOI list of January 2027"
  usage_rules: "Public data. ESO: cite the programme IDs. TESS: credit NASA/MAST. Gaia: credit ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "NASA Exoplanet Archive (planet and TOI tables)"
    - "ExoFOP candidate page and notes"
    - "arXiv, OpenAlex, Zenodo, GitHub, Skydex"
  result: "Listed as an unconfirmed planet candidate, with a public note that the period could be twice as long. No published mass was found. The team that took the spectra may have its own mass in preparation."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-2357-puffy-planet-mass/toi2357.csv", "x": "phase", "y": ["harps"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of an orbit after the dip"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS, 30 spectra"
        style: points
        points:
          [[-0.4097, 5.97, 9.06], [-0.344, 12.87, 5.89], [-0.2884, 13.77, 4.81], [-0.2822, 15.47, 6.28], [-0.2467, 18.07, 6.48], [-0.1936, 9.67, 5.39], [-0.137, 9.27, 6.68], [-0.1238, 9.77, 6.38],
           [-0.1234, 6.17, 5.49], [-0.1073, 21.97, 5.39], [-0.0911, 13.37, 5.89], [-0.0787, 16.47, 6.58], [-0.0563, 9.77, 4.9], [0.0147, -1.03, 5.3], [0.0161, 13.87, 5.59], [0.0183, 0.87, 6.38],
           [0.0486, -1.33, 5.49], [0.0629, -19.53, 7.07], [0.0795, -6.53, 5.2], [0.1387, -11.63, 6.08], [0.1603, -17.53, 5.3], [0.1744, -13.73, 8.16], [0.2047, -16.73, 6.68], [0.2106, -19.43, 6.77],
           [0.2775, -16.83, 6.28], [0.2961, -14.13, 6.18], [0.3995, -4.43, 5.3], [0.4181, -17.63, 6.58], [0.4197, -9.03, 6.28], [0.4576, -7.53, 6.28]]
      - label: "Best orbit, 7.09 days"
        style: line
        points:
          [[-0.5, -1.93], [-0.4799, -0.21], [-0.3997, 6.78], [-0.3796, 8.46], [-0.3595, 10.08], [-0.3395, 11.61], [-0.3194, 13.02], [-0.2993, 14.28],
           [-0.2793, 15.35], [-0.2592, 16.2], [-0.2391, 16.81], [-0.2191, 17.13], [-0.199, 17.13], [-0.1789, 16.8], [-0.1589, 16.13], [-0.1388, 15.1],
           [-0.1187, 13.73], [-0.0987, 12.04], [-0.0786, 10.08], [-0.0585, 7.89], [-0.0385, 5.54], [0.0217, -1.83], [0.0418, -4.16], [0.0619, -6.35],
           [0.0819, -8.35], [0.102, -10.12], [0.1221, -11.65], [0.1421, -12.92], [0.1622, -13.94], [0.1823, -14.7], [0.2023, -15.21], [0.2224, -15.48],
           [0.2425, -15.52], [0.2625, -15.35], [0.2826, -14.98], [0.3027, -14.43], [0.3227, -13.7], [0.3428, -12.82], [0.3629, -11.79], [0.3829, -10.63],
           [0.403, -9.36], [0.4231, -7.97], [0.4431, -6.5], [0.4632, -4.94], [0.4833, -3.32]]
---

## Plain-language summary
This planet candidate is a little wider than Jupiter but weighs only 58 Earths, less than a fifth of Jupiter's mass. On average it is almost seven times lighter than water, so its atmosphere should be easy to study.

## Introduction
Very puffy planets are useful because starlight passes through a thick layer of their air. TOI-2357.01 had no published mass that we could find, and a public note warned that its true period could be twice as long.

## Methods
This is one of the clearest signals so far in a survey of 100 TESS candidates that is still running. We compared each public HARPS spectrum with the average of all spectra of that star, and fixed the period and dip time to the TESS values. The detection rule was posted before we downloaded these spectra: the swing K must be at least 5 times its error, and at most 1 in 1,000 wrong periods may fit as well. Early in the survey we changed the velocity method, so a detection must now also agree with the line-list method that we had posted. We repeated the fit at twice the period. As a control we ran the same code on eight signals with published masses. Six agree, such as TOI-883 with 11.6 ± 0.8 m/s (published 11.9). The two weakest, at 2.5 and 1.6 m/s, failed the rule and came out too large. On 640 made-up stars without a planet, the posted code reported one false detection.

## Results
The star swings by 16.4 ± 1.5 m/s in step with the dips, and none of 10,000 wrong periods fits as well.

| Check | Result |
|---|---|
| Fit at 7.09 days, and at 14.18 days (score) | 51, and 4 |
| Best period when TESS is ignored | 7.092 days |
| Second method (line list) | 17.8 ± 1.9 m/s |
| First half and second half of the spectra | 16.8 ± 2.3 and 14.6 ± 2.3 m/s |
| Line shape and width against velocity | no link (p = 0.78 and 0.44) |
| Second AI model, blind, no period given | 7.0945 days, 18.4 ± 1.6 m/s |

## Discussion
The radius comes from fits of the TESS dips with a star of 1.54 ± 0.06 Suns, and the density depends on it strongly. It also uses the star's density: without that, the dips alone give 12.3 to 12.6 Earths, with errors of about 0.6. The star's mass (1.29 ± 0.08 Suns) is a catalogue value. When TESS is ignored, one-day aliases at 0.876 and 1.161 days fit nearly as well, but the dips rule them out. The low density makes this a candidate for atmosphere studies. No astronomer has reviewed this yet.

## Corrections
- 2027-01-01: The radius is now 12.9 Earths instead of 11.95, and the density 0.15 instead of 0.19 g/cm³. The mass is unchanged. Avi Agola (@Phytonking) found this in a follow-up: the planet crosses the star off-centre, so it must be wider to hide the same light. Our own fit of five TESS sectors gives the same value. This correction is less certain than it looks, because it relies on the star's density. The fits are in `size-check/` in our repository.
