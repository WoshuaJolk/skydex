---
id: star-flash-2017-then-hot-dust-j131629-hendrik
name: 'J131629-454303: a star brightened briefly in 2017, then hot dust glowed for years'
short_description: Flash of 9 percent in late 2017, then a strong infrared excess that peaked in early 2020 and was gone by 2024
claim: The dwarf star Gaia DR3 6087846594235482624 (G 16.3, about 4600 K, about 850 pc) at 199.12207 -45.71764 showed no infrared excess in 2010 and from 2014 to mid 2017. Between 10 September and 13 December 2017 it brightened by about 9 percent in Gaia and then faded smoothly until 2019. From January 2018 on it glowed in NEOWISE, and in January 2020 it was more than three times as bright as normal at 4.6 microns. By mid 2024 the excess was gone. The extra light fits dust at roughly 1100 to 1200 K. A collision of planets or a swallowed planet could explain this but is not shown. We found no earlier report.
claim_type: new discovery
status: candidate
kind: debris-disk-variability
uat:
- Circumstellar dust
- Debris disks
- Infrared astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/star-flash-2017-then-hot-dust-j131629-hendrik/lightcurve.webp
  cutouts:
  - src: findings/assets/star-flash-2017-then-hot-dust-j131629-hendrik/lightcurve.webp
    label: Infrared and visible brightness 2010 to 2024
  - src: findings/assets/star-flash-2017-then-hot-dust-j131629-hendrik/position.webp
    label: Position, SkyMapper color, 60 arcsec wide
  cutout_label: NEOWISE and Gaia
  crosshair: false
  survey: auto
coords:
  ra_deg: 199.12207
  dec_deg: -45.71764
  epoch_mjd: 58100.0
identifiers:
- Gaia DR3 6087846594235482624
summary_rows:
- label: Flash
  value: 0.095 mag in Gaia G
  dim: between 10 September and 13 December 2017
- label: Peak in the infrared
  value: W2 12.87 in January 2020
  dim: 14.03 to 14.22 before the flash
- label: Dust
  value: roughly 1100 to 1200 K
  dim: about 10 percent of the light of the star
- label: Star
  value: about 4600 K, 0.7 solar radii
  dim: about 850 pc, on the main sequence, 17 degrees from the Galactic plane
viewer_data:
  export_pill: NEOWISE and Gaia
  plot:
    mode: scatter
    x_label: Year
    y_label: Magnitude
    invert_y: true
    series:
    - label: W1, 3.4 microns
      color: '#f0b657'
      points:
      - - 2014.0807
        - 13.9275
      - - 2014.5662
        - 13.983
      - - 2015.0731
        - 13.956
      - - 2015.5497
        - 14.002
      - - 2016.0702
        - 13.969
      - - 2016.5381
        - 13.965
      - - 2017.0739
        - 13.962
      - - 2017.5261
        - 14.0125
      - - 2018.071
        - 13.696
      - - 2018.5131
        - 13.8335
      - - 2019.0732
        - 13.6065
      - - 2019.5105
        - 13.274
      - - 2020.0728
        - 13.25
      - - 2020.515
        - 13.689
      - - 2021.0702
        - 13.835
      - - 2021.5122
        - 13.812
      - - 2022.0729
        - 13.685
      - - 2022.5114
        - 13.7475
      - - 2023.0719
        - 13.8515
      - - 2023.5139
        - 13.892
      - - 2024.0707
        - 13.965
      - - 2024.5143
        - 13.9795
    - label: W2, 4.6 microns
      color: '#dd6a40'
      points:
      - - 2014.0807
        - 14.1125
      - - 2014.5662
        - 14.027
      - - 2015.0731
        - 14.0955
      - - 2015.5497
        - 14.157
      - - 2016.0702
        - 14.215
      - - 2016.5381
        - 14.061
      - - 2017.0739
        - 14.165
      - - 2017.5261
        - 14.147
      - - 2018.071
        - 13.55
      - - 2018.5131
        - 13.796
      - - 2019.0732
        - 13.472
      - - 2019.5105
        - 12.941
      - - 2020.0728
        - 12.866
      - - 2020.515
        - 13.64
      - - 2021.0702
        - 13.648
      - - 2021.5122
        - 13.881
      - - 2022.0729
        - 13.605
      - - 2022.5114
        - 13.621
      - - 2023.0719
        - 13.799
      - - 2023.5139
        - 13.759
      - - 2024.0707
        - 13.921
      - - 2024.5143
        - 14.2165
reproduce:
  command: python3 findings/code/star-flash-2017-then-hot-dust-j131629-hendrik/analyze.py
  files:
  - path: findings/code/star-flash-2017-then-hot-dust-j131629-hendrik/analyze.py
    label: Flash, extra infrared light and its temperature
  - path: findings/code/star-flash-2017-then-hot-dust-j131629-hendrik/neowise.csv
    label: NEOWISE averages per half-year
  - path: findings/code/star-flash-2017-then-hot-dust-j131629-hendrik/gaia.csv
    label: Gaia measurements
  repo: null
  data_inputs: Public NEOWISE single exposures and Gaia DR4 epoch photometry.
credit:
  observed_by: NASA NEOWISE and ESA Gaia
  measured_by: Hendrik (@Ginandstocks) with Claude, from public data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching the infrared data of 41.6 million ordinary stars for new dust
data:
  survey: NEOWISE, Gaia
  release: NEOWISE-R, Gaia DR4
  usage_rules: public data; derived values only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main and pull requests, by position
  - VSX
  - OpenAlex and Zenodo, by name
  - arXiv
  result: No report of this star found, also none in the Gaia alerts. SIMBAD and TNS could not be checked. An automatic list on Zenodo (Fabian Juenemann, 10.5281/zenodo.25637048) flags the brightening without examining it.
reported_to: not yet
---

## Plain-language summary
For years there was nothing special about this star. In late 2017 it became nine percent brighter within three months and then slowly faded back. At the same time it began to glow in the infrared, strongest in early 2020. That fits freshly produced hot dust close to the star. This is what it could look like when two planets collide or a star swallows a planet. Both have been seen only a few times.

## Evidence
- **Two independent satellites.** Gaia sees the flash in four transits and the decline in about 30 more. NEOWISE sees the infrared light in 13 half-years.
- **Second method.** A separate measurement on yearly NEOWISE images gives a brightening of 0.94 +- 0.03 mag at 4.6 microns.
- **It is this star.** The extra light lies 0.09 +- 0.09 arcsec from the star. Nine neighboring stars stay the same.
- **Not a young star as far as we can tell.** It lies on the main sequence, is hardly reddened and does not belong to a visible young group.

Output of analyze.py:
- W1 before the flash: 8 half-years, median 13.97, scatter 0.03 mag
- W2 before the flash: 8 half-years, median 14.13, scatter 0.06 mag
- 2018.07: W1 13.70, W2 13.55, extra light 0.23 and 0.27 mJy, W2 at 1.71 times normal
- 2018.51: W1 13.83, W2 13.80, extra light 0.10 and 0.14 mJy, W2 at 1.36 times normal
- 2019.07: W1 13.61, W2 13.47, extra light 0.32 and 0.32 mJy, W2 at 1.83 times normal
- 2019.51: W1 13.27, W2 12.94, extra light 0.72 and 0.76 mJy, W2 at 2.99 times normal
- 2020.07: W1 13.25, W2 12.87, extra light 0.75 and 0.84 mJy, W2 at 3.20 times normal
- 2020.51: W1 13.69, W2 13.64, extra light 0.23 and 0.22 mJy, W2 at 1.57 times normal
- 2021.07: W1 13.84, W2 13.65, extra light 0.10 and 0.21 mJy, W2 at 1.56 times normal
- 2021.51: W1 13.81, W2 13.88, extra light 0.12 and 0.10 mJy, W2 at 1.26 times normal
- 2022.07: W1 13.69, W2 13.61, extra light 0.24 and 0.24 mJy, W2 at 1.62 times normal
- 2022.51: W1 13.75, W2 13.62, extra light 0.18 and 0.23 mJy, W2 at 1.60 times normal
- 2023.07: W1 13.85, W2 13.80, extra light 0.09 and 0.14 mJy, W2 at 1.36 times normal
- 2023.51: W1 13.89, W2 13.76, extra light 0.06 and 0.16 mJy, W2 at 1.41 times normal
- 2024.07: W1 13.96, W2 13.92, extra light 0.00 and 0.08 mJy, W2 at 1.21 times normal
- 2024.51: W1 13.98, W2 14.22, extra light -0.01 and -0.03 mJy, W2 at 0.92 times normal
- Gaia before the flash: 36 transits, median 16.340, scatter 4 mmag, last on MJD 58006
- First transit in the flash: MJD 58101, 95 mmag brighter
- Color temperature of the extra light at its peak: about 1140 K

## Limits
- There is no spectrum.
- A supernova or a flaring galaxy nucleus exactly behind the star is not ruled out. That it would shine in the infrared for years makes this unlikely.
- A swallowed planet or another kind of outburst is possible as well.
- The available Gaia measurements end in January 2020.

## Confidence
- **Flash and infrared excess are real:** very high.
- **Both belong to this star:** high.
- **Hot dust:** likely.
- **Collision of planets:** possible, not shown.

## What would help now
A spectrum to confirm an ordinary old dwarf star and to look for gas or a background galaxy.

## Corrections

- **2026-12-30:** The automatic Gaia DR4 dip catalog of Fabian Juenemann (10.5281/zenodo.25637048, 25 December 2026) flags this star as "brightening" and not examined, without a date or infrared data. Gaia DR4 classifies it as an ordinary active star. No mention of the hot dust was found.
