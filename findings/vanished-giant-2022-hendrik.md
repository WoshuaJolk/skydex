---
id: vanished-giant-2022-hendrik
name: '2MASS J17342287-3642504: luminous red giant that nearly vanished in the infrared at the end of 2022'
short_description: Red giant toward the bulge, stable for years, lost over 90 percent of its 3.4 micron light in 2022 and 2023
claim: The red giant 2MASS J17342287-3642504 (K = 8.39 in 2000) was constant at W1 = 8.0 from 2010 to early 2022. It then faded to W1 = 10.7 and W2 = 10.0 by late 2023 while W1-W2 rose from 0.0 to 0.8. SPHEREx images from August 2025 to April 2026 show almost nothing at the position, so the star has been faint for at least three years. Very dense dust in front of the star is the most likely cause.
claim_type: new discovery
status: candidate
kind: fading-giant
uat:
- Red giant stars
- Circumstellar dust
- Variable stars
- Infrared astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: findings/assets/vanished-giant-2022-hendrik/a2.webp
  cutouts:
  - src: findings/assets/vanished-giant-2022-hendrik/a1.webp
    label: WISE 3.4 micron, 2014, blurred to the SPHEREx resolution, 5 arcmin wide, north up
  - src: findings/assets/vanished-giant-2022-hendrik/a2.webp
    label: SPHEREx, about 2 to 4 micron, August 2025 to April 2026, same field
  cutout_label: SPHEREx, about 2 to 4 micron, August 2025 to April 2026, same field
  crosshair: true
  fov_arcsec: 300
  survey: auto
coords:
  ra_deg: 263.59529
  dec_deg: -36.71401
  epoch_mjd: 60000.0
identifiers:
- 2MASS J17342287-3642504
- Gaia DR3 5962617751819843072
summary_rows:
- label: Before
  value: W1 8.0, W2 8.0
  dim: 2010, and 2014 to early 2022
- label: After
  value: W1 10.7, W2 10.0
  dim: late 2023 and early 2024
- label: Light left at 3.4 micron
  value: about 9 percent
- label: SPHEREx 2025/26
  value: nearly nothing between 2 and 4 micron
  dim: neighbor stars unchanged
- label: Color W1-W2
  value: 0.0 to 0.8
  dim: dust-like reddening
viewer_data:
  export_pill: NEOWISE
  plot:
    mode: scatter
    x_label: Year
    y_label: Infrared magnitude
    invert_y: true
    series:
    - label: W1, 3.4 micron (NEOWISE)
      color: '#b8862b'
      style: line
      points:
      - - 2014.206
        - 8.009
      - - 2014.705
        - 8.008
      - - 2015.205
        - 8.143
      - - 2015.687
        - 8.02
      - - 2016.202
        - 7.983
      - - 2016.673
        - 8.109
      - - 2017.202
        - 7.974
      - - 2017.661
        - 8.0
      - - 2018.204
        - 8.176
      - - 2018.652
        - 8.04
      - - 2019.201
        - 8.027
      - - 2019.649
        - 8.228
      - - 2020.202
        - 7.972
      - - 2020.647
        - 8.106
      - - 2021.203
        - 8.04
      - - 2021.651
        - 7.969
      - - 2022.2
        - 8.14
      - - 2022.648
        - 8.421
      - - 2023.202
        - 10.004
      - - 2023.649
        - 10.711
      - - 2024.202
        - 10.647
    - label: W2, 4.6 micron (NEOWISE)
      color: '#c2513f'
      style: line
      points:
      - - 2014.206
        - 7.966
      - - 2014.705
        - 8.011
      - - 2015.205
        - 8.111
      - - 2015.687
        - 8.018
      - - 2016.202
        - 7.967
      - - 2016.673
        - 8.079
      - - 2017.202
        - 7.916
      - - 2017.661
        - 7.979
      - - 2018.204
        - 8.12
      - - 2018.652
        - 7.997
      - - 2019.201
        - 8.014
      - - 2019.649
        - 8.149
      - - 2020.202
        - 7.944
      - - 2020.647
        - 8.072
      - - 2021.203
        - 8.017
      - - 2021.651
        - 7.992
      - - 2022.2
        - 8.118
      - - 2022.648
        - 8.324
      - - 2023.202
        - 9.359
      - - 2023.649
        - 9.952
      - - 2024.202
        - 9.99
reproduce:
  command: python3 findings/code/vanished-giant-2022-hendrik/analyze.py
  files:
  - path: findings/code/vanished-giant-2022-hendrik/analyze.py
    label: Size and time of the fading (standard library only)
  - path: findings/code/vanished-giant-2022-hendrik/neowise.csv
    label: NEOWISE medians per half year
  - path: findings/code/vanished-giant-2022-hendrik/gaia.csv
    label: Gaia DR4 epoch photometry
  - path: findings/code/vanished-giant-2022-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: NEOWISE-R single exposures from IRSA, SPHEREx DR1 all-sky cube, unWISE images, Gaia DR4 epoch photometry from the public LSDB mirror.
credit:
  observed_by: NEOWISE, SPHEREx, IRSA, unWISE, 2MASS, ESA Gaia, DPAC, LSDB
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching NEOWISE for stars whose infrared color jumps once
data:
  survey: NEOWISE, SPHEREx, Gaia, 2MASS
  release: NEOWISE-R final release, SPHEREx DR1, Gaia DR4 epoch photometry
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main and pull requests, by position
  - AAVSO VSX (mirror copy, not up to date)
  - Transient Name Server (mirror copy)
  - OpenAlex
  - Zenodo
  - VizieR (IDIA mirror)
  - HEASARC observation logs of Swift, XMM-Newton, Chandra, NuSTAR and NICER
  result: Listed in VSX only as a slightly variable star from Gaia. No report of the fading found. SIMBAD could not be queried.
reported_to: not yet
---

## Plain-language summary
This red giant toward the center of the Milky Way was one of the brighter infrared stars in its field for more than 20 years. In 2022 it began to fade, and within a year more than 90 percent of its light at 3.4 micron was gone. New images from 2025 and 2026 show almost nothing at its place, while all neighbor stars are still there. Infrared light normally passes well through dust, so a very thick cloud must be in the way.

## Evidence
- **Constant for years.** The star is clearly seen by 2MASS in July 2000 and by WISE in 2010, and it stayed within about 0.2 mag in NEOWISE from 2014 to early 2022.
- **Smooth decline.** The fading runs over three consecutive visits half a year apart, in both bands.
- **Independent confirmation.** In SPHEREx images the position is almost empty. Matched to the 2014 WISE image, about 7 percent of the light is left, and part of that may come from faint neighbors.
- **Redder while fading.** W1-W2 rises from 0.0 to 0.8, as expected for dust.

Output of the script:
- W1: 8.03 (scatter 0.08) in 17 visits from 2014-03 to 2022-03, 10.68 in the last two, 9 percent of the earlier light
- W2: 8.01 (scatter 0.07) in 17 visits from 2014-03 to 2022-03, 9.97 in the last two, 16 percent of the earlier light
- Decline, W1: 2021-08 7.97, 2022-03 8.14, 2022-08 8.42, 2023-03 10.00, 2023-08 10.71, 2024-03 10.65
- W1-W2: 2021-08 -0.02, 2022-03 0.02, 2022-08 0.10, 2023-03 0.64, 2023-08 0.76, 2024-03 0.66
- Gaia G, 2014 to 2020: 14.93 to 15.32

## Limits
- The field is crowded. The pixels of the SPHEREx all-sky cube are 13 arcsec wide, so the last few percent of the light are uncertain.
- No visible or near-infrared data after 2020 were found, and there is no spectrum.
- The distance of about 6 kpc is uncertain, because the Gaia parallax is not significant.
- The data do not show whether the giant ejected the dust itself or whether a dusty disk around a companion moved in front of it, as proposed for Gaia17bpp.

## Confidence
- **The fading is real:** very high.
- **Dust as the cause:** high.
- **Origin of the dust:** open.

## What would help now
Near-infrared images and a spectrum while the star is still faint. A quick J, H and K measurement would already show how much dust is in the way.
