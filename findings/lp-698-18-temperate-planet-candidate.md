---
id: lp-698-18-temperate-planet-candidate
name: "LP 698-18"
short_description: "Possible planet 1.7 times as wide as Earth, with Earth's sunlight, around a red dwarf 91 light-years away"
claim: "TESS images of the M5.5 dwarf LP 698-18 (TIC 269155329) from 2022 to 2025 show transit-like dips of 1.24 ± 0.15% every 6.859 days, and two Gaia DR4 readings agree: an unconfirmed planet candidate of 1.72 ± 0.16 Earth radii that receives 1.03 ± 0.08 times Earth's insolation."
claim_type: candidate detection
status: candidate
kind: exoplanet-candidate
uat:
  - Exoplanets
  - Habitable zone
  - M dwarf stars
  - Transit photometry
moving: false
discoverer: "Franco Ranzoni (@francoranzoni-web)"
discovered_date: "2026-12-28"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: ["dss2", "ps1"]
coords:
  ra_deg: 324.323999
  dec_deg: -5.46203
  epoch_mjd: null
identifiers:
  - "LP 698-18"
  - "TIC 269155329"
  - "Gaia DR3 2671286009606028672"
  - "2MASS J21371732-0527443"
summary_rows:
  - label: Period
    value: "6.85885 ± 0.00004 d"
    dim: "TESS sectors 55, 82 and 92; 9 of 12 transits used"
  - label: Mid-transit
    value: "BJD_TDB 2460419.6858 ± 0.0021"
    dim: "Reference epoch of the script's clock"
  - label: Depth
    value: "1.24 ± 0.15%"
    dim: "Mean loss of light within 0.45 h of mid-transit; a transit lasts about 1.05 h"
  - label: Radius
    value: "1.72 ± 0.16 Earth radii"
    dim: "Transit fit to our own light curve, for a star of 0.141 solar radii; not part of the script"
  - label: Insolation
    value: "1.03 ± 0.08 times Earth's"
    dim: "Habitable zone of a 2,860 K star: 0.23 to 0.92 (conservative), 0.21 to 1.48 (optimistic); Kopparapu et al. 2014"
  - label: Signal strength
    value: "8.2 sigma"
    dim: "Nine transits together; 7.8 in the blind search"
  - label: False-positive probability
    value: "Not computed"
    dim: "Our judgment: about 8 in 10 that it is a planet"
  - label: Host star
    value: "M5.5, T = 14.35, 2,860 K, 0.141 solar radii, 0.115 solar masses, 27.9 pc"
    dim: "Gaia DR3 parallax; Mann et al. 2015 and 2019"
viewer_data:
  plot:
    mode: phase
    x_label: "Hours from mid-transit"
    y_label: "Light change (%)"
    y_ref: 0
    series:
      - label: "Transits, 9 added up (15-minute steps)"
        points: [[-4, 0.22, 0.25], [-3.75, 0.14, 0.26], [-3.5, -0.10, 0.25], [-3.25, -0.26, 0.26], [-3, -0.33, 0.25], [-2.75, -0.05, 0.26], [-2.5, 0.19, 0.25], [-2.25, 0.40, 0.26], [-2, -0.48, 0.25], [-1.75, 0.07, 0.26], [-1.5, -0.07, 0.25], [-1.25, 0.32, 0.26], [-1, 0.04, 0.25], [-0.75, -0.18, 0.26], [-0.5, 0.03, 0.25], [-0.25, -1.40, 0.26], [0, -1.18, 0.25], [0.25, -1.63, 0.26], [0.5, 0.19, 0.25], [0.75, -0.55, 0.26], [1, -0.16, 0.25], [1.25, 0.23, 0.26], [1.5, 0.26, 0.25], [1.75, -0.06, 0.26], [2, 0.51, 0.25], [2.25, -0.46, 0.26], [2.5, -0.05, 0.25], [2.75, 0.09, 0.26], [3, -0.12, 0.25], [3.25, 0.46, 0.26], [3.5, 0.16, 0.25], [3.75, 0.41, 0.26], [4, 0.18, 0.25]]
      - label: "Halfway between transits, 8 added up"
        points: [[-4, 0.27, 0.29], [-3.75, 0.46, 0.23], [-3.5, -0.51, 0.29], [-3.25, -0.15, 0.23], [-3, -0.07, 0.29], [-2.75, 0.44, 0.23], [-2.5, 0.72, 0.29], [-2.25, -0.07, 0.23], [-2, -0.14, 0.29], [-1.75, -0.33, 0.23], [-1.5, -0.17, 0.29], [-1.25, 0.22, 0.23], [-1, -0.06, 0.29], [-0.75, -0.05, 0.23], [-0.5, -0.22, 0.29], [-0.25, -0.20, 0.23], [0, -0.31, 0.29], [0.25, -0.39, 0.23], [0.5, -0.06, 0.29], [0.75, -0.22, 0.23], [1, -0.03, 0.29], [1.25, -0.23, 0.23], [1.5, -0.04, 0.29], [1.75, -0.02, 0.23], [2, 0.22, 0.29], [2.25, -0.18, 0.23], [2.5, -0.63, 0.29], [2.75, -0.20, 0.23], [3, 0.44, 0.29], [3.25, 0.38, 0.23], [3.5, 0.05, 0.29], [3.75, 0.02, 0.23], [4, 0.31, 0.29]]
reproduce:
  command: "python3 findings/code/lp-698-18-temperate-planet-candidate/check_lp698_18.py"
  files:
    - path: findings/code/lp-698-18-temperate-planet-candidate/check_lp698_18.py
      label: Measurement from the raw TESS images, blind search and controls
    - path: findings/code/lp-698-18-temperate-planet-candidate/gaia_looks.csv
      label: The star's 86 Gaia DR4 G-band readings
    - path: findings/code/lp-698-18-temperate-planet-candidate/phase_fold.csv
      label: Points of the graph
    - path: findings/code/lp-698-18-temperate-planet-candidate/results.json
      label: Every number that the script prints
  repo: null
  data_inputs: "TESScut images (13 x 13 pixels) of TIC 269155329, sectors 55, 82 and 92 (MAST), downloaded by the script"
credit:
  observed_by: "NASA TESS; ESA Gaia"
  measured_by: "Franco Ranzoni, with Claude (Anthropic), from TESS full-frame images and Gaia DR4 epoch photometry"
  found_by: "Franco Ranzoni, with Claude (Anthropic) used for the search, measurements and write-up"
data:
  survey: "TESS; Gaia"
  release: "TESS full-frame images (sectors 55, 82, 92); Gaia DR4 epoch photometry; Gaia DR3; TESS Input Catalog v8"
  usage_rules: "TESS data are public through the Mikulski Archive for Space Telescopes (MAST). Gaia data are free to use with credit to ESA/Gaia/DPAC. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium)."
known_check:
  date: "2026-12-28"
  sources: ["NASA Exoplanet Archive", "ExoFOP-TESS", "721 TESS observing programmes", "Gaia DR4 lists of planet candidates and double stars", "VizieR", "1,094 planet-hunt deposits on Zenodo, June 2025 to 28 December 2026", "Marion Survey and other GitHub hunts", "Skydex", "ESO archive", "arXiv and web search"]
  result: "No earlier report of this signal or of a planet candidate was found for this star. One search (Zenodo 24881625, 6 December 2026) recorded a different period, 5.57 d, from sector 82 and did not list it as a candidate. The star is on the target list of SPECULOOS (Sebastian et al. 2021, programme 2), so that team may hold data that are not public; the ESO archive has no SPECULOOS image of it but does not list that team's own targets. Not checked: SIMBAD (its home site is offline after a cybersecurity incident, and the copies at Harvard and in South Africa did not answer)."
reported_to: "not yet"
---

## Plain-language summary

A small red star 91 light-years away dims by about 1% for an hour every 6.86 days, as if a planet 1.7 times as wide as Earth passed in front of it. If the planet is real it gets almost exactly as much sunlight as Earth, but size and warmth alone cannot tell whether it is rocky or wrapped in gas, or whether anything could live there.

## Introduction

A planet blocks a large share of the light of a star this small, but one TESS visit to such a faint star holds only a few noisy transits. We folded up to eight years of TESS images of 35,000 nearby red dwarfs on one clock for each star, and this is the best signal that we could not find in any list.

## Methods

The attached script shares no code with that search. In the raw images of sectors 55, 82 and 92 it measures how far the light falls below a straight line through the hours before and after each moment, and then tries every period from 1 to 13.5 days, also with the readings turned upside down. It compares the transits with the moments halfway between them, with 627 other start times and with 86 Gaia DR4 readings from 2014 to 2019.

## Results

The search puts 6.859 days first at 7.8 sigma, against 5.7 for the best signal upside down. All nine transits used show a dip. Gaia looked once in the middle of a predicted transit (7 October 2016, 1.20 ± 0.20% faint) and once near the end of another (2 July 2017, 0.92 ± 0.11% faint); its readings normally scatter by 0.45%.

| Test | Result |
|---|---|
| Halfway between transits, 8 readings | 0.37 ± 0.15% (transits deeper by 4.0 sigma) |
| Strongest of 627 other start times | 3.2 sigma |
| Half the period, 3.4294 d | 7.5 sigma; level with 6.859 d if only 3 × 3 pixels are used |
| Odd and even transits | 1.27 ± 0.19% and 1.05 ± 0.23% (0.75 sigma apart) |
| Place of the dimming | at the star's pixels; best position 7" away, 2.4 sigma off, where Gaia has no star |
| NASA's TESS-SPOC light curve, asteroid night left out | 6.3 sigma |
| 160 other stars on the same detectors | none dims at these times |
| The one close neighbour (4.8"), 8 ZTF readings during transits | 99.8 ± 2.5% of its normal light |
| The star's present place on photographs of 1954 to 1994 | empty |
| Stellar density from the transit length | 40 (16 to 67) times the Sun's; 41 expected |

## Discussion

By strength alone, one or two noise signals like this are expected among 35,000 light curves. None of the 39 strongest holds up in the raw images once its best transit is left out (at most 6.7 sigma, against 7.5 for LP 698-18). We computed no false-positive probability and have no radial velocities; "about 8 in 10" is a judgment.

A faint bound pair of eclipsing companions is not excluded. Half the period, which would mean 2.6 times Earth's insolation, is disfavoured only by the shallow halfway dips, by 4.0 sigma. Twice the period (13.72 d) is close to the 13.7-day orbit of TESS, and the star may rotate at nearly the period found. One Gaia reading far from any transit is 3.3% too faint, unexplained, and two transits in May 2025 were lost in stray light.

The decisive test is one transit seen by another telescope, for example on 22 June 2027 at 07:52 UTC (Chile) or 23 August 2027 at 01:19 UTC (Chile, South Africa, Tenerife, Morocco), each ± 0.2 h. TESS should record four more between 14 April and 5 May 2027 (sector 116).

## Correction, 29 December 2026

The first version of this note used ten transits (1.31 ± 0.14%, 9.2 sigma). During one of them, on 27 August 2024, the asteroid 6989 Hoshinosato (V = 16.9) was 61" from the star, two to three TESS pixels, and spoiled the measurement. That night is now left out, and our estimate is about 8 in 10 instead of about 9 in 10. The radius does not change, because its fit never used that night.
