---
id: toi-3185-toi-2526-two-giants-weighed
name: "TOI-3185.01 and TOI-2526.01"
short_description: "Two hot giant planet candidates weighed: one like Jupiter, one a little lighter than Saturn"
claim: "Public HARPS spectra give masses for two transiting giant planet candidates: TOI-3185.01 (P = 3.5601 d) has 300 (279 to 321) Earth masses, about Jupiter's, and TOI-2526.01 (P = 8.0114 d) has 87 (77 to 97), a little below Saturn's. We found no earlier mass for either."
claim_type: characterization
kind: exoplanet
uat:
  - Exoplanets
  - Hot Jupiters
  - Radial velocity
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-01"
batch_count: 2
status: candidate
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 200.003551
  dec_deg: -47.707564
identifiers:
  - "TOI-3185"
  - "TIC 363661031"
  - "Gaia DR4 6083648143443890560"
  - "TYC 8252-1071-1"
  - "HATS700-028"
  - "TOI-2526"
  - "TIC 380836882"
  - "Gaia DR4 6629580646162393984"
  - "TYC 9063-510-1"
summary_rows:
  - label: TOI-3185.01 mass
    value: "300 M⊕"
    dim: "279 to 321"
  - label: TOI-3185.01 radius
    value: "17.6 R⊕"
    dim: "±0.6"
  - label: TOI-3185.01 swing (K)
    value: "95.4 m/s"
    dim: "±4.3"
  - label: TOI-2526.01 mass
    value: "87 M⊕"
    dim: "77 to 97"
  - label: TOI-2526.01 radius
    value: "11.9 R⊕"
    dim: "±0.6"
  - label: TOI-2526.01 swing (K)
    value: "27.5 m/s"
    dim: "±2.5"
reproduce:
  command: "python3 weighed/masses.py"
  files:
    - path: findings/code/toi-3185-toi-2526-two-giants-weighed/giants.csv
      label: The numbers in the chart
    - path: findings/code/toi-3185-toi-2526-two-giants-weighed/spectra.csv
      label: Velocity, line shape and line width from each of the 41 HARPS spectra
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/874c29b8fc1d1b94d8fd840f069c93586fb22700"
  data_inputs: "HARPS Phase 3 spectra (ESO Science Archive); TESS period, dip time and size (TOI list); star from TIC and Gaia"
credit:
  observed_by: "ESO La Silla (HARPS) programmes 094.C-0428(A) (Brahm, HATSouth), 108.22LR.001 and 112.25YE.001 (Psaridi), 105.20GX.001 and 108.22A8.001 (Brahm, WINE); NASA TESS"
  measured_by: "Mrigank with AI models, from the public spectra"
  found_by: "Dips: NASA TESS; TOI-3185 was observed by HATSouth as HATS700-028, and TOI-2526.01 was also listed by R. Brahm (WINE) and rated a likely planet by Lafarga et al. 2026. Masses: Mrigank, with Claude and GPT models"
data:
  survey: "ESO archive (HARPS), TESS"
  release: "24 and 17 public HARPS spectra; TOI list of January 2027"
  usage_rules: "Public data. ESO: cite the programme IDs. TESS: credit NASA/MAST. Gaia: credit ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "NASA Exoplanet Archive (planet and TOI tables)"
    - "ExoFOP candidate page and notes"
    - "arXiv, OpenAlex, Zenodo, GitHub, Skydex"
  result: "Both are listed as unconfirmed planet candidates. No published mass was found for either. A 2026 occurrence-rate study (arXiv:2609.37517) includes TOI-3185.01 with a radius and no mass. The teams that took the spectra may have masses in preparation."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-3185-toi-2526-two-giants-weighed/giants.csv", "x": "phase", "y": ["toi3185", "toi2526"], "line": ["toi3185_orbit", "toi2526_orbit"], "err": "toi3185_error"}
    mode: "scatter"
    x_label: "Fraction of an orbit after the dip"
    y_label: "Star velocity (m/s)"
    series:
      - label: "TOI-3185"
        style: points
        points:
          [[-0.4899, 7.9, 13.7], [-0.4514, 36, 13.4], [-0.3905, 54.4, 13.6], [-0.3887, 17.4, 25], [-0.3231, 85.4, 13.8], [-0.3225, 92.7, 13.5], [-0.2573, 108.6, 13.7], [-0.2509, 92.5, 13.2],
           [-0.2373, 70.9, 22.3], [-0.096, 56.4, 14.3], [-0.0508, 5.8, 13.7], [0, 43.4, 16.3], [0.0538, -3.4, 30.3], [0.0829, -53.1, 13.7], [0.0832, -62.4, 15.1], [0.1661, -106.5, 13.4],
           [0.2425, -72.8, 13.5], [0.2446, -101.9, 13.9], [0.2953, -107, 14.3], [0.323, -40.8, 26.6], [0.372, -68.9, 13.9], [0.4391, -24.7, 13.4], [0.4738, 44.4, 28.4], [0.485, -38.3, 24.4]]
      - label: "TOI-2526 (drawn 190 m/s lower)"
        style: points
        points:
          [[-0.442, -175.2], [-0.3944, -125], [-0.2871, -157.6], [-0.2654, -165.4], [-0.1449, -184.6], [-0.1439, -163.1], [-0.0294, -199.4], [-0.0127, -188.9],
           [0.0862, -189.8], [0.1096, -214], [0.1834, -206.6], [0.2168, -228.6], [0.2294, -217.2], [0.333, -210.4], [0.3528, -211.4], [0.4588, -200.9],
           [0.4821, -192.2]]
      - label: "Orbit, 3.56 days"
        style: line
        points:
          [[-0.5, 0], [-0.4599, 23.8], [-0.4398, 35.2], [-0.4197, 46.1], [-0.3997, 56.2], [-0.3796, 65.5], [-0.3595, 73.7], [-0.3395, 80.7],
           [-0.3194, 86.5], [-0.2993, 90.9], [-0.2793, 93.8], [-0.2592, 95.3], [-0.2391, 95.2], [-0.2191, 93.6], [-0.199, 90.6], [-0.1789, 86.1],
           [-0.1589, 80.2], [-0.1388, 73.1], [-0.1187, 64.8], [-0.0987, 55.4], [-0.0786, 45.2], [-0.0585, 34.3], [-0.0385, 22.8], [-0.0184, 11],
           [0.0217, -13], [0.0418, -24.8], [0.0619, -36.2], [0.0819, -47], [0.102, -57.1], [0.1221, -66.2], [0.1421, -74.3], [0.1622, -81.3],
           [0.1823, -86.9], [0.2023, -91.2], [0.2224, -94], [0.2425, -95.3], [0.2625, -95.1], [0.2826, -93.4], [0.3027, -90.2], [0.3227, -85.6],
           [0.3428, -79.7], [0.3629, -72.4], [0.3829, -64], [0.403, -54.6], [0.4231, -44.3], [0.4431, -33.4], [0.4632, -21.9], [0.4833, -10]]
      - label: "Orbit, 8.01 days"
        style: line
        points:
          [[-0.5, -184.9], [-0.4799, -181.1], [-0.4599, -177.6], [-0.4398, -174.4], [-0.4197, -171.6], [-0.3997, -169.3], [-0.3796, -167.4], [-0.3595, -165.9],
           [-0.3395, -164.8], [-0.3194, -164.2], [-0.2993, -163.9], [-0.2793, -164], [-0.2592, -164.5], [-0.2391, -165.3], [-0.2191, -166.3], [-0.199, -167.7],
           [-0.1789, -169.3], [-0.1589, -171.2], [-0.1388, -173.2], [-0.1187, -175.4], [-0.0987, -177.8], [-0.0786, -180.4], [-0.0585, -183.1], [-0.0385, -185.8],
           [-0.0184, -188.7], [0.0619, -200.4], [0.0819, -203.3], [0.102, -206.1], [0.1221, -208.7], [0.1421, -211.1], [0.1622, -213.3], [0.1823, -215.2],
           [0.2023, -216.8], [0.2224, -218], [0.2425, -218.7], [0.2625, -218.8], [0.2826, -218.5], [0.3027, -217.5], [0.3227, -216], [0.3428, -213.9],
           [0.3629, -211.2], [0.3829, -208.1], [0.403, -204.5], [0.4231, -200.6], [0.4431, -196.5], [0.4833, -188.2]]
---

## Plain-language summary
Two stars dim regularly as if giant planets cross them. The wobble of the stars shows that one of these planets weighs about as much as Jupiter and the other a little less than Saturn.

## Introduction
Brown dwarfs and small stars can be as wide as giant planets, so a giant candidate is not safe until it has been weighed. The masses here are planetary, by a wide margin.

## Methods
These are two of the clearest signals so far in a survey of 100 TESS candidates that is still running. We compared each public HARPS spectrum with the average of all spectra of the same star, and fixed the period and dip time to the TESS values. The detection rule was posted before we downloaded these spectra: the swing K must be at least 5 times its error, and at most 1 in 1,000 wrong periods may fit as well. Early in the survey we changed the velocity method, so a detection must now also agree with the line-list method that we had posted. As a control we ran the same code on eight signals with published masses. Six agree, such as TOI-883 with 11.6 ± 0.8 m/s (published 11.9). The two weakest, at 2.5 and 1.6 m/s, failed the rule and came out too large. On 640 made-up stars without a planet, the posted code reported one false detection.

## Results
None of 10,000 wrong periods fits as well as the TESS period for either star, and the line shapes do not follow the velocity.

| | TOI-3185.01 | TOI-2526.01 |
|---|---|---|
| HARPS spectra | 24 | 17 |
| Density (g/cm³) | 0.30 (0.27 to 0.35) | 0.28 (0.24 to 0.34) |
| K from a second method (m/s) | 96.7 ± 7.3 | 26.2 ± 3.4 |
| Best period when TESS is ignored (days) | 3.56, as in TESS | 0.888, an alias of 8.01 |
| Second AI model, blind (m/s) | 93.7 ± 4.9 | 25.5 ± 2.3, at the alias |

## Discussion
TOI-2526.01 is the weaker case. Its 17 spectra were taken at nearly the same hour of the night, so on their own they cannot tell 8.01 days from 0.888 days. The TESS dips can. A few more spectra at other hours would remove the doubt. For TOI-3185, catalogues disagree about the star's size (1.9 to 2.3 Suns). We now use 2.20 ± 0.06, from the Gaia DR4 distance of 641 parsecs. A 2026 study (arXiv:2609.37517) gives the planet a radius of 12.4 Earths, but that would need a star only about 1.55 Suns wide, which does not fit this distance. The radius of TOI-2526.01 is the public TESS value, and Avi Agola's follow-up confirms it. No astronomer has reviewed this yet.

## Corrections
- 2027-01-01: The radius of TOI-3185.01 is now 17.6 Earths instead of 15.4, and its density 0.30 instead of 0.45 g/cm³. The masses are unchanged. Avi Agola (@Phytonking) found this in a follow-up: Gaia DR4 puts the star at 641 parsecs instead of 555, so the star and its planet are bigger. Our own fit of six TESS sectors agrees (17.9, from 17.3 to 18.6). The fits are in `size-check/` in our repository.
