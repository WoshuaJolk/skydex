---
id: hd-103559-b-planet-tests
name: "HD 103559 b"
short_description: "Tests of a 3.7-day signal left open by its finder: spots, hidden stars and a tilted heavy companion do not explain it"
claim: "The 3.679-day velocity signal of HD 103559, published by A. Kadam with its origin left open, is strongly supported as a hot giant planet of at least 0.45 ± 0.02 Jupiter masses. Its swing is equal in blue and red light (ratio 0.991 ± 0.028), TESS shows less than 0.034% at this period, and Gaia DR4 positions keep a dark companion below about 24 Jupiter masses (95%). Not confirmed: one telescope."
claim_type: confirmation
kind: exoplanet
uat:
  - Exoplanets
  - Radial velocity
  - Hot Jupiters
moving: false
discoverer: "Mrigank (@mrigankswork)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 178.815155
  dec_deg: -66.409469
identifiers:
  - "HD 103559"
  - "HIP 58121"
  - "TIC 297060174"
  - "Gaia DR4 5236196498362394112"
summary_rows:
  - label: minimum mass
    value: "0.45 MJup"
    dim: "±0.02"
  - label: period
    value: "3.67913 days"
    dim: "±0.00006"
  - label: velocity semi-amplitude K
    value: "61.6 m/s"
    dim: "±2.7"
  - label: swing in blue / red light
    value: "0.991"
    dim: "±0.028"
  - label: largest mass at any tilt (dark companion)
    value: "24 MJup"
    dim: "95%"
  - label: distance from Earth
    value: "144 light-years"
reproduce:
  command: "cd hd103559 && python3 recheck.py"
  files:
    - path: findings/code/hd-103559-b-planet-tests/hd103559.csv
      label: The numbers in the chart
    - path: findings/code/hd-103559-b-planet-tests/HD103559_nights.csv
      label: 218 CORALIE nights, all light, blue and red
    - path: findings/code/hd-103559-b-planet-tests/HD103559_tess_6h.csv
      label: TESS brightness in 6-hour means
  repo: "https://github.com/mrigankswork/gaia-dr4-hidden-companions/tree/789c4712e773d627278b5af8308077562fd588a5"
  data_inputs: "CORALIE reduced spectra (ESO archive, public since 6 November 2026); TESS sectors 11, 37, 38, 64, 65 and 99; Gaia DR4 epoch astrometry; Gaia DR3 stellar parameters"
credit:
  observed_by: "Geneva Observatory (CORALIE, Euler telescope, La Silla); NASA TESS; ESA Gaia"
  measured_by: "Mrigank with AI models, from the public files"
  found_by: "Aayush Kadam (Zenodo, doi:10.5281/zenodo.24685239, 30 November 2026) published the signal. The tests reported here: Mrigank, with AI assistance (Claude, GPT and Gemini models)"
data:
  survey: "ESO archive, TESS, Gaia DR4"
  release: "CORALIE data release of 6 November 2026; Gaia DR4"
  usage_rules: "Public data. ESO: cite the CORALIE data release. TESS: credit NASA and MAST. Gaia: credit ESA."
known_check:
  date: "2027-01-02"
  sources:
    - "NASA Exoplanet Archive, ExoFOP and exoplanet.eu"
    - "arXiv, OpenAlex and DataCite"
    - "GitHub, Skydex, Sciscape"
    - "The full text of Kadam's later versions could not be read, only the abstracts"
  result: "Kadam 2026 found the signal and wrote that the evidence leaves both the orbital period and the planetary origin unresolved. exoplanet.eu lists HD 103559 b as a candidate. We found no later paper that settles it."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-103559-b-planet-tests/hd103559.csv", "x": "phase", "y": ["blue", "red"], "line": ["orbit"], "err": "error"}
    mode: "scatter"
    x_label: "Part of the 3.679-day orbit"
    y_label: "Star velocity (m/s)"
    series:
      - label: "Blue light"
        style: points
        points:
          [[0.05, 67.52, 9.49], [0.15, 25.2, 6.46], [0.25, 16.12, 6.62], [0.35, -40.74, 7.85], [0.45, -62.01, 7.56], [0.55, -50.09, 8.16], [0.65, -42.64, 6.08], [0.75, 5.57, 7.49],
           [0.85, 30.29, 6.51], [0.95, 47.53, 6.29]]
      - label: "Red light"
        style: points
        points:
          [[0.05, 59.47], [0.15, 31.05], [0.25, 10.27], [0.35, -41.47], [0.45, -63.03], [0.55, -49.66], [0.65, -39.5], [0.75, 2.98],
           [0.85, 32.42], [0.95, 53.28]]
      - label: "Circular orbit, 61.3 m/s"
        style: line
        points:
          [[0, 61.3], [0.025, 60.55], [0.05, 58.3], [0.075, 54.62], [0.1, 49.59], [0.125, 43.35], [0.15, 36.03], [0.175, 27.83],
           [0.2, 18.94], [0.225, 9.59], [0.275, -9.59], [0.3, -18.94], [0.325, -27.83], [0.35, -36.03], [0.375, -43.35], [0.4, -49.59],
           [0.425, -54.62], [0.45, -58.3], [0.475, -60.55], [0.5, -61.3], [0.525, -60.55], [0.55, -58.3], [0.575, -54.62], [0.6, -49.59],
           [0.625, -43.35], [0.65, -36.03], [0.675, -27.83], [0.7, -18.94], [0.725, -9.59], [0.775, 9.59], [0.8, 18.94], [0.825, 27.83],
           [0.85, 36.03], [0.875, 43.35], [0.9, 49.59], [0.925, 54.62], [0.95, 58.3], [0.975, 60.55], [1, 61.3]]
---

## Plain-language summary
HD 103559 is a star a little lighter than the Sun, 144 light-years away. It moves toward us and away from us every 3.7 days. Aayush Kadam found this in November 2026 and could not say whether a planet does it. We tried to explain it in other ways: dark spots on the star, a second star hidden in its light, or a heavy object whose orbit we see from above. Each explanation that we could test fails or is very unlikely. A hot giant planet with about half the mass of Jupiter, or a little more, fits everything.

## Introduction
Spots, hidden stars and tilted orbits can all imitate a planet. We met the signal in a blind search of the CORALIE archive and learned then that Kadam had published it first.

## Methods
We wrote a rule before opening each new data set: first for the swing in blue and red light (all 234 spectra, split into two halves by color), then for the brightness in six TESS sectors. The rules were kept on our computer, so their date cannot be checked from outside. The position test used all usable Gaia DR4 visits (88) and had no rule written first.

## Results

| Other explanation | Test | Result |
|---|---|---|
| Star spots | Blue against red swing | 0.991 ± 0.028. A planet gives 1 |
| Star spots | TESS brightness | The star turns once in 9.1 days. At 3.679 days there is less than 0.034% (95%); the spots that could pass the color test would give about 3% |
| Hidden star | Line shapes, color, Gaia | It would need nearly the same temperature and speed. Two such stars would be 0.6 magnitudes brighter than this star is |
| Heavy companion seen from above | Gaia DR4 positions | The star's circle at this period is below 24 micro-arcseconds (95%): a dark companion is below about 24 Jupiter masses |
| A signal that fades or drifts | 22 years of velocities | One steady wave fits twelve blocks of nights (chance 0.78) |

There is no transit: nothing above about 0.01% near the expected time, where a planet as large as Jupiter would give 1.2%.

## Discussion
**What we could not settle.** By the rule that we wrote, the brightness test is undecided. It also asked for no wave at 7.36 days, and the 9.1-day spin leaks in there. With the spin in the model that wave is below 0.11%, but we did this after seeing the data. Spot patterns that cancel in brightness are possible on paper. They would need a star that turns in 3.7 or 7.4 days. Blocked convection that leaves the brightness unchanged is not formally excluded.

**The color test alone is weak.** A second AI model planted a very dark spot in the data and it passed. That is why we added the brightness test.

**All velocities come from one telescope.** Eight to twelve nights with HARPS or ESPRESSO and one sharp image would settle the question. Until then we call the planet strongly supported, not confirmed.

Two other AI models (GPT-6.3 Astra and Gemini 4 Neon) repeated the color and brightness tests with their own code and said "supported but not settled". Gemini 4 Neon later repeated the position test with its own code and got the same limit. Models working on the same data are not independent confirmation. No astronomer has reviewed this yet.
