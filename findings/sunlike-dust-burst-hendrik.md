---
id: sunlike-dust-burst-hendrik
name: '2MASS J06102282-6040072: a Sun-like field star with a burst of warm dust from 2014 to 2024, and a young red dwarf with a similar one'
short_description: Infrared excess of about 700 K rose and decayed around an ordinary G8 star, possibly after a collision of small planets
claim: The Sun-like star Gaia DR3 5482220265207188096 had no infrared excess in 2010. From 2014 an excess rose smoothly, peaked at the end of 2016 at W1-W2 = 0.68 and decayed over seven years to nearly zero, while the star stayed within 0.05 mag in Gaia. The excess fits dust at about 700 K with roughly 5 percent of the starlight. The young red dwarf Gaia DR3 5232240932216209152 had strong warm dust from before 2014 to 2017, which was mostly gone by 2021. A collision of small planets is a possible cause, not a proven one.
claim_type: new discovery
status: candidate
kind: infrared-excess
uat:
- Debris disks
- Circumstellar dust
- Infrared excess
- G dwarf stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: findings/assets/sunlike-dust-burst-hendrik/a2.webp
  cutouts:
  - src: findings/assets/sunlike-dust-burst-hendrik/a1.webp
    label: J0610, unWISE 2014, 3.4 and 4.6 micron, 110 arcsec wide, north up
  - src: findings/assets/sunlike-dust-burst-hendrik/a2.webp
    label: J0610, unWISE 2017, dust near its peak, 3.4 and 4.6 micron, 110 arcsec wide, north up
  - src: findings/assets/sunlike-dust-burst-hendrik/f1.webp
    label: J0610, Legacy Surveys, 120 arcsec wide, north up
  - src: findings/assets/sunlike-dust-burst-hendrik/f2.webp
    label: J1039, field image, north up
  cutout_label: J0610, unWISE 2017, dust near its peak, 3.4 and 4.6 micron, 110 arcsec wide, north up
  crosshair: true
  survey: auto
coords:
  ra_deg: 92.59512
  dec_deg: -60.66867
  epoch_mjd: 57740.0
identifiers:
- Gaia DR3 5482220265207188096
- WISEA J061022.82-604007.1
- Gaia DR3 5232240932216209152
- WISEA J103936.91-692922.6
summary_rows:
- label: J0610
  value: no excess in 2010, peak at the end of 2016, nearly gone in 2024
  dim: RA 92.59512, Dec -60.66867, G 15.12, 960 pc
- label: J0610, star
  value: 5390 K, 0.63 solar luminosities, 28 degrees off the galactic plane
- label: J0610, dust
  value: about 700 K, about 5 percent of the starlight
- label: J1039
  value: strong excess 2014 to 2017, mostly gone in 2021
  dim: RA 159.9037, Dec -69.4897, G 18.1, 224 pc
- label: Visible light
  value: nearly constant for both in Gaia
viewer_data:
  export_pill: NEOWISE
  plot:
    mode: scatter
    x_label: Year
    y_label: Infrared magnitude
    invert_y: true
    series:
    - label: J0610 W1
      color: '#b8862b'
      style: line
      points:
      - - 2014.24
        - 13.499
      - - 2015.033
        - 13.443
      - - 2015.749
        - 13.349
      - - 2015.981
        - 13.249
      - - 2016.963
        - 13.149
      - - 2017.965
        - 13.215
      - - 2018.748
        - 13.24
      - - 2018.967
        - 13.244
      - - 2019.955
        - 13.325
      - - 2020.959
        - 13.367
      - - 2022.012
        - 13.424
      - - 2022.964
        - 13.457
      - - 2023.939
        - 13.479
    - label: J0610 W2
      color: '#c2513f'
      style: line
      points:
      - - 2014.24
        - 13.421
      - - 2015.033
        - 13.189
      - - 2015.749
        - 12.805
      - - 2015.981
        - 12.635
      - - 2016.963
        - 12.468
      - - 2017.965
        - 12.625
      - - 2018.748
        - 12.765
      - - 2018.967
        - 12.776
      - - 2019.955
        - 13.016
      - - 2020.959
        - 13.119
      - - 2022.012
        - 13.222
      - - 2022.964
        - 13.304
      - - 2023.939
        - 13.399
    - label: J1039 W1
      color: '#5f8f6e'
      style: line
      points:
      - - 2014.085
        - 13.18
      - - 2014.57
        - 13.174
      - - 2015.077
        - 13.137
      - - 2015.556
        - 13.195
      - - 2016.073
        - 13.173
      - - 2016.544
        - 13.201
      - - 2017.078
        - 13.341
      - - 2017.531
        - 13.455
      - - 2018.075
        - 13.574
      - - 2018.517
        - 13.678
      - - 2019.077
        - 13.578
      - - 2019.517
        - 13.679
      - - 2020.077
        - 13.651
      - - 2020.519
        - 13.642
      - - 2021.076
        - 13.767
      - - 2021.517
        - 13.759
      - - 2022.079
        - 13.769
      - - 2022.517
        - 13.79
      - - 2023.076
        - 13.814
      - - 2023.518
        - 13.75
      - - 2024.075
        - 13.785
      - - 2024.518
        - 13.81
    - label: J1039 W2
      color: '#8a5a9e'
      style: line
      points:
      - - 2014.085
        - 12.284
      - - 2014.57
        - 12.242
      - - 2015.077
        - 12.184
      - - 2015.556
        - 12.206
      - - 2016.073
        - 12.165
      - - 2016.544
        - 12.228
      - - 2017.078
        - 12.441
      - - 2017.531
        - 12.772
      - - 2018.075
        - 13.14
      - - 2018.517
        - 13.331
      - - 2019.077
        - 13.168
      - - 2019.517
        - 13.379
      - - 2020.077
        - 13.242
      - - 2020.519
        - 13.356
      - - 2021.076
        - 13.584
      - - 2021.517
        - 13.648
      - - 2022.079
        - 13.591
      - - 2022.517
        - 13.624
      - - 2023.076
        - 13.558
      - - 2023.518
        - 13.604
      - - 2024.075
        - 13.592
      - - 2024.518
        - 13.726
reproduce:
  command: python3 findings/code/sunlike-dust-burst-hendrik/analyze.py
  files:
  - path: findings/code/sunlike-dust-burst-hendrik/analyze.py
    label: Peak, color, temperature and position of the excess
  - path: findings/code/sunlike-dust-burst-hendrik/neowise.csv
    label: NEOWISE medians and positions per half year
  - path: findings/code/sunlike-dust-burst-hendrik/gaia.csv
    label: Gaia DR4 epoch photometry
  - path: findings/code/sunlike-dust-burst-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: NEOWISE-R single exposures from IRSA, AllWISE, unWISE images, Gaia DR4 epoch photometry from the public LSDB mirror.
credit:
  observed_by: NEOWISE, WISE, IRSA, unWISE, ESA Gaia, DPAC, LSDB, Legacy Surveys
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching 114 million NEOWISE sources for stars whose infrared color jumps
data:
  survey: NEOWISE, Gaia, SPHEREx
  release: NEOWISE-R final release, Gaia DR4 epoch photometry, SPHEREx DR1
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
  result: No report of an infrared excess or variability found for either star. SIMBAD could not be queried.
reported_to: not yet
---

## Plain-language summary
Around an ordinary star that is a little smaller and cooler than the Sun, a lot of hot dust appeared within about three years and then slowly went away again. The star itself did not change much. Old stars should have lost their dust long ago, so something must have made new dust. A collision between small planets or large asteroids could do that. A second star, a young red dwarf, went through a similar episode.

## Evidence
- **Clean before.** In 2010 the infrared colors of J0610 are those of a bare star.
- **Smooth rise and decay.** More than 1,100 single exposures give a rise until the end of 2016 and a decay over seven years, in both bands.
- **On the star.** The position does not move by more than about 0.1 arcsec when the excess is strongest, although it then gives more than half of the light at 4.6 micron. A galaxy behind the star is therefore very unlikely.
- **Bare again.** SPHEREx in 2025/26 gives values close to those of 2010.
- **J1039** shows the same kind of decay between 2017 and 2021.

Output of the script:
- J0610: 2010 W1 13.55 W2 13.58; peak 2016-12 W1 13.15 W2 12.47; last 2023-12 W1 13.48 W2 13.40
- J0610: W1-W2 by visit: 2014-03:0.08 2015-01:0.25 2015-10:0.54 2015-12:0.61 2016-12:0.68 2017-12:0.59 2018-10:0.47 2018-12:0.47 2019-12:0.31 2020-12:0.25 2022-01:0.20 2022-12:0.15 2023-12:0.08
- J0610: excess at peak about 708 K, 5 percent of the starlight (blackbody estimate)
- J0610: largest declination offset from the Gaia position 0.12 arcsec
- J0610: Gaia G 15.11 to 15.17 between 2014 and 2020
- J1039: 2010 W1 13.80 W2 13.58; peak 2016-01 W1 13.17 W2 12.16; last 2024-07 W1 13.81 W2 13.73
- J1039: W1-W2 by visit: 2014-01:0.90 2014-07:0.93 2015-01:0.95 2015-07:0.99 2016-01:1.01 2016-07:0.97 2017-01:0.90 2017-07:0.68 2018-01:0.43 2018-07:0.35 2019-01:0.41 2019-07:0.30 2020-01:0.41 2020-07:0.29 2021-01:0.18 2021-07:0.11 2022-01:0.18 2022-07:0.17 2023-01:0.26 2023-07:0.15 2024-01:0.19 2024-07:0.08
- J1039: excess at peak about 647 K, 35 percent of the starlight (blackbody estimate)
- J1039: largest declination offset from the Gaia position 0.17 arcsec
- J1039: Gaia G 18.12 to 18.22 between 2014 and 2020

## Limits
- There is no spectrum of either star. The age of J0610 of about 10 billion years comes from the Gaia pipeline and is uncertain.
- The dust temperature rests on two bands only. A small remaining excess in 2024 cannot be ruled out.
- J1039 is young, probably a member of the Carina-Musca group with an age near 28 million years, so normal disk activity is also possible there.

## Confidence
- **The infrared changes are real:** very high.
- **Warm dust as the cause:** high.
- **Collision of small planets:** possible, not shown.

## What would help now
A spectrum of J0610 to check its age and to look for a companion, and a search for transits of dust clouds in TESS data.
