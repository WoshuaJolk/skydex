---
id: hip-7743-b-candidate
name: HIP 7743 b (candidate)
short_description: "Possible Jupiter-like planet around a nearby orange star, seen by two instruments"
claim: >-
  HIP 7743 (GJ 65.2), a K dwarf at 35 pc, is a candidate host of a giant planet with a 4.3 year orbit
  and a mass of 1.2 to 1.5 Jupiter masses, from archival HARPS velocities and Gaia DR4 epoch astrometry.
  Unconfirmed, and based on 21 usable HARPS nights.
claim_type: new discovery
kind: exoplanet candidate
uat:
  - Exoplanets
  - Radial velocity
  - Astrometry
moving: false

discoverer: "Swaroop (@ohrwas)"
discovered_date: "2026-12-24"

viewer: data-plot

images:
  cutout: null
  fov_arcsec: 60
  survey: auto

coords:
  ra_deg: 24.92415
  dec_deg: -46.51034

identifiers:
  - HIP 7743
  - GJ 65.2
  - GJ 9058
  - CD-47 502
  - TIC 100104021
  - TYC 8040-1092-1
  - 2MASS J01394176-4630357
  - Gaia DR3 4954335455582406528
  - Gaia DR4 4954335455582406528

summary_rows:
  - label: status
    value: "candidate"
  - label: period
    value: "4.28 to 4.36 yr"
  - label: companion mass
    value: "1.2 to 1.5 Jupiter masses"
    dim: "for a 0.73 solar-mass star"
  - label: orbit tilt
    value: "59 to 74 deg"
  - label: HARPS nights
    value: "21"

viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "HARPS velocity, fitted offsets removed (m/s)"
    series:
      - label: "HARPS 2004 to 2021, used to find it (errors include 4 m/s of assumed extra noise)"
        points:
          - [2004.796, 11.8, 4.2]
          - [2004.801, 12.1, 4.1]
          - [2012.812, 20.9, 4.1]
          - [2012.839, 33.3, 4.1]
          - [2013.721, -1.8, 4.3]
          - [2016.648, 19.8, 4.4]
          - [2018.436, -17.5, 4.2]
          - [2019.471, -15.1, 4.3]
          - [2019.684, -11.6, 5.3]
          - [2020.85, 18.3, 4.5]
          - [2020.954, 27.2, 4.2]
          - [2020.992, 24.8, 4.2]
          - [2021.803, 20.5, 4.3]
          - [2021.806, 22.4, 4.5]
          - [2021.828, 18.6, 5.9]
      - label: "HARPS 2022 to 2025, newer"
        points:
          - [2022.803, -32.7, 4.7]
          - [2022.819, -28.6, 4.9]
          - [2024.673, 6.8, 4.6]
          - [2024.749, 9.3, 4.8]
          - [2025.689, 36.2, 5.1]
          - [2025.724, 19.3, 4.9]

reproduce:
  command: "pip install -r requirements.txt && ./run_all.sh"
  files: []
  repo: https://github.com/ohrwas/hip-7743-b/tree/6f7b9e4a099a3becfb009785641adc1750562d7b
  data_inputs: "HARPS-RVBank v2 (GJ65.2), public HARPS products in the ESO archive, and ESA Gaia DR4 epoch astrometry for source 4954335455582406528"

credit:
  observed_by: "HARPS survey teams (ESO; including the volume-limited survey led by G. Lo Curto); ESA Gaia"
  measured_by: "HARPS-RVBank (Trifonov et al. 2020; Perdelwitz et al. 2024); Gaia DPAC"
  found_by: "Swaroop, with analysis run by Claude (Anthropic)"

data:
  survey: "HARPS and Gaia"
  release: "HARPS-RVBank v2; Gaia DR4"
  usage_rules: "Public archival data. Based on data obtained from the ESO Science Archive Facility under programmes 072.C-0488, 090.C-0421, 091.C-0034, 196.C-1006, 0101.C-0379, 0102.C-0558, 0103.C-0432, 106.21R4 and 108.222V."

known_check:
  date: "2026-12-24"
  sources:
    - NASA Exoplanet Archive and its TESS candidate list
    - Gaia DR4 exoplanet candidate and orbit tables
    - SIMBAD reference list (titles only)
    - Kiefer et al. 2025
    - Kervella et al. 2019
    - Brandt 2021
    - web searches
    - Skydex
    - OpenAlex
  result: "No earlier planet claim found. The NASA ADS full-text search is not finished. ExoFOP and Zenodo were not searched. The HARPS volume-limited survey team is still observing this star and may know of the signal."

reported_to: "HARPS volume-limited survey team, by email, 2026-12-24 (no reply yet)"
---

## Introduction
Gaia DR4 lists HIP 7743 as a star with accelerating motion, without giving it an orbit or naming it a planet candidate. We tested whether archival HARPS velocities show the same companion.

## Methods
We fitted Gaia DR4 epoch astrometry and 21 nights of HARPS velocities (2004 to 2025) with one Keplerian orbit, allowing a velocity offset at the 2015 fibre change. The Gaia signal (chi-square improvement 205) exceeded all 1,500 shuffled versions of the data (highest 85). The orbit was first fitted to data up to 2021, and its forecast was saved before the six newer velocities were read.

## Results
The joint fit gives a period of 4.28 to 4.36 years, 1.2 to 1.5 Jupiter masses and a tilt of 59 to 74 degrees (5th to 95th percentile). The newer velocities followed the forecast fall and rise, although the 2022 dip was deeper than forecast (chance probability about 2%); a constant velocity fits them far worse (chi-square 176 against 14 for six points). The orbit sizes from velocities and positions agree (ratio 1.08, range 0.90 to 1.37), as expected for a companion that gives off almost no light.

## Discussion
One team ran every fit, so this is not independent confirmation. The mass assumes a star of 0.73 solar masses, estimated from brightness, and two velocities taken 13 days apart in 2025 differ by 17 m/s, more than their errors suggest. One HARPS spectrum from August 2004 was dropped as unusable. HARPS spectra from August and September 2026 become public in 2027; this orbit predicts velocities near its mean then (-12 to 9 m/s), which would be a direct test.

## Corrections
- 2026-12-29: Removed the plain-language summary. No results changed.
- 2026-12-30: Added a link to the analysis code. No results changed.
- 2026-12-30: Updated the code link to the current version of the repository. No results changed.
