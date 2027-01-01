---
id: toi-1036-b-mass
name: "TOI-1036 b"
short_description: "A known planet gets a mass: 29 Earths, which makes it a little less dense than Saturn"
claim: "The validated transiting planet TOI-1036 b (P = 3.7795 d) has a mass of 28.6 ± 2.7 Earth masses, from 23 public HARPS velocities (K = 11.3 ± 1.0 m/s). With a radius of 6.3 ± 0.3 Earth radii, its density is 0.62 g/cm³ (0.52 to 0.75). We found no earlier measured mass."
claim_type: characterization
kind: exoplanet
uat:
  - Exoplanets
  - Hot Neptunes
  - Radial velocity
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 157.867112
  dec_deg: -42.240448
identifiers:
  - "TOI-1036 b"
  - "TIC 146172354"
  - "Gaia DR3 5368266433430785280"
summary_rows:
  - label: planet mass
    value: "28.6 M⊕"
    dim: "±2.7"
  - label: planet radius
    value: "6.3 R⊕"
    dim: "±0.3"
  - label: density
    value: "0.62 g/cm³"
    dim: "0.52 to 0.75"
  - label: period
    value: "3.779521 d"
  - label: eccentricity
    value: "below 0.10"
    dim: "95%"
  - label: velocity swing (K)
    value: "11.3 m/s"
    dim: "±1.0"
reproduce:
  command: "python3 toi-1036b/fit.py"
  files:
    - path: findings/code/toi-1036-b-mass/toi1036.csv
      label: The numbers in the chart
    - path: findings/code/toi-1036-b-mass/harps_velocities.csv
      label: The 23 public HARPS velocities used (HARPS RVBank)
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/874c29b8fc1d1b94d8fd840f069c93586fb22700"
  data_inputs: "HARPS RVBank velocities; period and transit time from Lafarga et al. 2026; star from PASTA III (Sun et al. 2026)"
credit:
  observed_by: "ESO La Silla (HARPS) programmes 106.216H and 108.21YY; NASA TESS"
  measured_by: "HARPS RVBank (velocities); Mrigank with AI models (mass)"
  found_by: "Planet: NASA TESS, validated by Lafarga et al. 2026 (arXiv:2603.22597). Mass: Mrigank, with Claude and GPT models"
data:
  survey: "ESO archive (HARPS), TESS"
  release: "HARPS RVBank; spectra from December 2020 onward"
  usage_rules: "Public data. ESO: cite the programme IDs. TESS: credit NASA/MAST. Gaia: credit ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "NASA Exoplanet Archive (planet and TOI tables)"
    - "ExoFOP candidate page and notes"
    - "arXiv, OpenAlex, Zenodo, GitHub, Skydex"
    - "Full text of 14 papers that mention the star"
    - "SIMBAD and VizieR did not answer and were not checked"
  result: "A validated planet with no measured mass that we could find; NASA's archive gives only an estimate from the radius (32.5 Earths). Three PASTA papers study the star but give no planet mass. The teams that took the HARPS and PFS spectra may have a mass in preparation."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-1036-b-mass/toi1036.csv", "x": "phase", "y": ["harps"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Fraction of an orbit after the transit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "HARPS, 23 nights"
        style: points
        points:
          [[0.1573, -8.83, 3.63], [-0.3155, 10.12, 3.78], [0.2062, -14.44, 3.63], [-0.4801, 5.4, 3.6], [-0.2524, 18.08, 3.66], [0.2732, -7.92, 3.64], [-0.4626, 0.32, 3.55], [0.3384, -9.37, 3.75],
           [0.13, -7.02, 3.59], [0.3568, -4.99, 3.66], [-0.0781, 9.89, 3.68], [0.1676, -5.76, 3.42], [-0.2844, 7.93, 3.57], [-0.0257, -0.77, 3.61], [0.2468, -11.48, 3.57], [-0.4294, 4.93, 3.75],
           [-0.3876, 5.29, 3.65], [0.4553, -8.53, 3.72], [-0.2886, 10.67, 3.66], [-0.0241, -7.22, 3.99], [0.2676, -15.3, 3.79], [-0.4723, 2.66, 3.4], [-0.2038, 11.8, 3.49]]
      - label: "Best orbit, 3.78 days"
        style: line
        points:
          [[-0.5, 0], [-0.475, 1.77], [-0.45, 3.5], [-0.4375, 4.34], [-0.4125, 5.92], [-0.4, 6.66], [-0.3875, 7.36], [-0.375, 8.01],
           [-0.3625, 8.62], [-0.35, 9.17], [-0.3375, 9.66], [-0.325, 10.09], [-0.3125, 10.47], [-0.3, 10.78], [-0.2875, 11.02], [-0.275, 11.19],
           [-0.2625, 11.29], [-0.25, 11.33], [-0.2375, 11.29], [-0.225, 11.19], [-0.2125, 11.02], [-0.2, 10.78], [-0.1875, 10.47], [-0.175, 10.09],
           [-0.1625, 9.66], [-0.15, 9.17], [-0.1375, 8.62], [-0.125, 8.01], [-0.1125, 7.36], [-0.1, 6.66], [-0.0875, 5.92], [-0.075, 5.14],
           [-0.0625, 4.34], [-0.05, 3.5], [-0.025, 1.77], [0.025, -1.77], [0.05, -3.5], [0.0625, -4.34], [0.0875, -5.92], [0.1, -6.66],
           [0.1125, -7.36], [0.125, -8.01], [0.1375, -8.62], [0.15, -9.17], [0.1625, -9.66], [0.175, -10.09], [0.1875, -10.47], [0.2, -10.78],
           [0.2125, -11.02], [0.225, -11.19], [0.2375, -11.29], [0.25, -11.33], [0.2625, -11.29], [0.275, -11.19], [0.2875, -11.02], [0.3, -10.78],
           [0.3125, -10.47], [0.325, -10.09], [0.3375, -9.66], [0.35, -9.17], [0.3625, -8.62], [0.375, -8.01], [0.3875, -7.36], [0.4, -6.66],
           [0.4125, -5.92], [0.425, -5.14], [0.4375, -4.34], [0.45, -3.5], [0.475, -1.77], [0.5, 0]]
---

## Plain-language summary
TOI-1036 b was known to be a real planet, but we could not find a published weight for it. The tiny wobble of its star shows that it weighs about 29 Earths, which makes it lighter than water for its size.

## Introduction
A planet's size comes from how much starlight it blocks, and its mass from how hard it pulls the star. Both are needed to tell what it is made of. Planets between Neptune and Saturn in size are uncommon this close to a star like the Sun.

## Methods
We used 23 nightly velocities from the public HARPS RVBank (Trifonov et al. 2020; Perdelwitz et al. 2024). The period and transit time were fixed to the TESS values, so the velocities could only set the size of the swing and the shape of the orbit. The detection rule was written before any velocity was read. The same search recovered WASP-18 b, WASP-30 b and HD 89345 b as controls.

## Results
The star swings by 11.3 ± 1.0 m/s in step with the transits.

| Check | Result |
|---|---|
| 10,000 fits at wrong periods | none fits as well |
| Blind period search, 1.3 to 60 days | 3.7791 days, the TESS period |
| ESO's own velocities instead | 11.1 ± 1.1 m/s |
| Our own velocities from the spectra | 11.7 ± 1.3 m/s |
| Leaving out any one night | 10.7 to 11.6 m/s |
| Second AI model, separate code | 28.1 ± 3.7 Earths |

Line shape, line width and activity do not follow the velocity (all p > 0.1).

## Discussion
The star's radius is the weak point: published values run from 1.08 to 1.18 Suns. The length of the dips favours the larger one, so we use 1.176 ± 0.059. With 1.08 the density would be about 0.8 g/cm³. What is left after removing the orbit shows a weak link with the colour of the signal (p = 0.01, one of 10 such tests), so star spots may add a little noise. An unrelated star 2.1 magnitudes fainter lies 5.6″ away. It is outside the HARPS fibre, but TESS blends the two. The ratio of planet to star width used here (0.0494) is corrected for that light. The 23 nights cannot rule out more planets. ExoFOP lists PFS velocities from 2025, and those would be the best independent test. No astronomer has reviewed this yet.

## Corrections
- 2027-01-01: The radius is now 6.3 Earths instead of 6.0, and the density 0.62 instead of 0.72 g/cm³. The mass is unchanged. Avi Agola (@Phytonking) found this in a follow-up (6.35 ± 0.34 Earths). Our own fit of five TESS sectors agrees (6.3 ± 0.3). The cause was the star: we had used a width of 1.13 Suns, between two published values, and the dips last too long for a star that small. The fits are in `size-check/` in our repository.
