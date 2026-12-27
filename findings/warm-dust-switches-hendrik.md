---
id: warm-dust-switches-hendrik
name: Six stars whose warm dust appeared or vanished within months, among them an ordinary red dwarf
batch_count: 6
short_description: Infrared excess of six stars switched on or off within about half a year between 2017 and 2019
claim: Six stars changed their W1-W2 color abruptly in NEOWISE and stayed at the new level for years. In three of them warm dust appeared (2017 and 2019), in three it vanished (2017 and 2018), and in one of those it came back from 2023. The lead object, Gaia DR4 5504778498598579968, is a nearby red dwarf with no excess for at least five years before 2019. The other five are probably young stars.
claim_type: new discovery
status: candidate
kind: variable-infrared-excess
uat:
- Circumstellar dust
- Debris disks
- Young stellar objects
- M dwarf stars
- Infrared excess
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: findings/assets/warm-dust-switches-hendrik/a2.webp
  cutouts:
  - src: findings/assets/warm-dust-switches-hendrik/a1.webp
    label: J111317-583545 at 4.6 micron (unWISE), 2015 and 2016
  - src: findings/assets/warm-dust-switches-hendrik/a2.webp
    label: J111317-583545 at 4.6 micron (unWISE), 2019 and 2020
  cutout_label: J111317-583545 at 4.6 micron (unWISE), 2019 and 2020
  crosshair: true
  fov_arcsec: 99
  survey: auto
coords:
  ra_deg: 106.70014
  dec_deg: -50.96396
  epoch_mjd: 58750.0
identifiers:
- Gaia DR4 5504778498598579968
- Gaia DR4 5339415523249122432
- Gaia DR4 2207237883024825088
- Gaia DR4 5531496115766259584
- Gaia DR4 2946310495198278400
- Gaia DR4 3018219449005084032
summary_rows:
- label: Dust appeared
  value: J070648 (2019), J064725 and J060711 (2017)
  dim: still there in the last data
- label: Dust vanished
  value: J111317, J075312 (2017), J230046 (2018)
  dim: 'J230046: back from 2023'
- label: Color change
  value: 0.4 to 0.7 mag in W1-W2
  dim: within one or two half-year visits
- label: Visible light
  value: changes at the same time in the five young stars
  dim: two of them stopped dipping
viewer_data:
  export_pill: NEOWISE and Gaia DR4
  plot:
    mode: scatter
    x_label: Year
    y_label: W1-W2 (mag), higher means more warm dust
    invert_y: false
    series:
    - label: J070648-505750
      color: '#c2513f'
      style: line
      points:
      - - 2014.311
        - 0.154
      - - 2014.834
        - 0.155
      - - 2015.294
        - 0.152
      - - 2015.826
        - 0.12
      - - 2016.276
        - 0.144
      - - 2016.83
        - 0.159
      - - 2017.271
        - 0.149
      - - 2017.827
        - 0.141
      - - 2018.257
        - 0.16
      - - 2018.827
        - 0.139
      - - 2019.254
        - 0.14
      - - 2019.909
        - 0.612
      - - 2020.257
        - 0.578
      - - 2020.828
        - 0.611
      - - 2021.255
        - 0.678
      - - 2021.828
        - 0.71
      - - 2022.256
        - 0.672
      - - 2022.829
        - 0.615
      - - 2023.259
        - 0.734
      - - 2023.826
        - 0.616
      - - 2024.256
        - 0.515
    - label: J111317-583545
      color: '#b8862b'
      style: line
      points:
      - - 2014.045
        - 0.608
      - - 2014.537
        - 0.597
      - - 2015.048
        - 0.596
      - - 2017.038
        - 0.623
    - label: J230046+624724
      color: '#7a8090'
      style: line
      points:
      - - 2014.046
        - 0.589
      - - 2014.564
        - 0.754
      - - 2015.039
        - 0.752
      - - 2015.555
        - 0.633
      - - 2016.027
        - 0.589
      - - 2016.555
        - 0.686
      - - 2017.013
        - 0.938
      - - 2017.556
        - 0.685
      - - 2018.005
        - 0.329
      - - 2018.553
        - 0.162
      - - 2018.992
        - 0.085
      - - 2019.551
        - 0.107
      - - 2019.995
        - 0.006
      - - 2020.995
        - 0.149
      - - 2021.552
        - 0.034
      - - 2021.992
        - 0.113
      - - 2022.553
        - 0.078
      - - 2022.989
        - 0.305
      - - 2023.555
        - 0.31
      - - 2023.993
        - 0.528
    - label: J075312-441334
      color: '#3f8f5f'
      style: line
      points:
      - - 2014.344
        - 0.7
      - - 2014.867
        - 0.618
      - - 2015.331
        - 0.555
      - - 2015.862
        - 0.632
      - - 2016.314
        - 0.527
      - - 2016.859
        - 0.548
      - - 2017.301
        - 0.504
      - - 2017.86
        - 0.163
      - - 2018.29
        - 0.139
      - - 2018.861
        - 0.15
      - - 2019.292
        - 0.163
      - - 2019.858
        - 0.197
      - - 2020.289
        - 0.157
      - - 2020.864
        - 0.184
      - - 2021.288
        - 0.161
      - - 2021.86
        - 0.069
      - - 2022.292
        - 0.202
      - - 2022.86
        - 0.146
      - - 2023.289
        - 0.151
      - - 2023.862
        - 0.151
      - - 2024.289
        - 0.165
    - label: J064725-164616
      color: '#8a5fa8'
      style: line
      points:
      - - 2014.248
        - 0.052
      - - 2015.081
        - -0.011
      - - 2015.985
        - 0.0
      - - 2016.988
        - -0.09
      - - 2017.994
        - 0.484
      - - 2018.955
        - 0.528
      - - 2020.09
        - 0.414
      - - 2021.072
        - 0.581
      - - 2022.016
        - 0.301
      - - 2023.036
        - 0.502
      - - 2024.002
        - 0.429
    - label: J060711-065746
      color: '#2f7f86'
      style: line
      points:
      - - 2014.216
        - 0.05
      - - 2014.74
        - -0.028
      - - 2015.199
        - 0.027
      - - 2015.731
        - 0.001
      - - 2016.185
        - 0.0
      - - 2016.733
        - -0.008
      - - 2017.176
        - 0.041
      - - 2017.733
        - 0.576
      - - 2018.164
        - 0.549
      - - 2018.73
        - 0.517
      - - 2019.127
        - 0.449
      - - 2019.735
        - 0.408
      - - 2020.16
        - 0.435
      - - 2020.732
        - 0.497
      - - 2021.164
        - 0.488
      - - 2021.729
        - 0.502
      - - 2022.16
        - 0.428
      - - 2022.734
        - 0.471
      - - 2023.159
        - 0.493
      - - 2023.732
        - 0.484
      - - 2024.163
        - 0.545
reproduce:
  command: python3 findings/code/warm-dust-switches-hendrik/analyze.py
  files:
  - path: findings/code/warm-dust-switches-hendrik/analyze.py
    label: Time and size of each switch (standard library only)
  - path: findings/code/warm-dust-switches-hendrik/neowise.csv
    label: NEOWISE medians per half year
  - path: findings/code/warm-dust-switches-hendrik/gaia.csv
    label: Gaia DR4 epoch photometry
  - path: findings/code/warm-dust-switches-hendrik/unwise_j111317.csv
    label: Aperture sums on unWISE coadds
  - path: findings/code/warm-dust-switches-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: NEOWISE-R single exposures from IRSA, unWISE coadds, Gaia DR4 epoch photometry from the public LSDB mirror.
credit:
  observed_by: NEOWISE, IRSA, unWISE, ESA Gaia, DPAC, LSDB
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching NEOWISE for stars whose infrared color jumps once
data:
  survey: NEOWISE, unWISE, Gaia
  release: NEOWISE-R final release, Gaia DR4 epoch photometry
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main and pull requests, by position
  - AAVSO VSX (mirror copy, not up to date)
  - Transient Name Server (mirror copy)
  - OpenAlex
  - VizieR (IDIA mirror)
  - HEASARC observation logs of Swift, XMM-Newton, Chandra, NuSTAR and NICER
  result: Some of the stars are listed as young or variable. No report of these infrared switches found. SIMBAD could not be queried.
reported_to: not yet
---

## Plain-language summary
Warm dust close to a star glows in the infrared. In these six stars that glow switched on or off within months and then stayed that way for years. Three stars gained dust, three lost it, and one of those got it back about five years later. The strangest case is an ordinary red dwarf that had shown no dust at all before 2019.

## Objects
| Star | Gaia DR4 | RA | Dec |
|---|---|---|---|
| J070648-505750 | 5504778498598579968 | 106.70014 | -50.96396 |
| J111317-583545 | 5339415523249122432 | 168.31973 | -58.59573 |
| J230046+624724 | 2207237883024825088 | 345.19038 | +62.79002 |
| J075312-441334 | 5531496115766259584 | 118.30150 | -44.22615 |
| J064725-164616 | 2946310495198278400 | 101.85541 | -16.77112 |
| J060711-065746 | 3018219449005084032 | 91.79617 | -6.96267 |

## Evidence
- **One switch, then stable.** The color is flat for years before and after. J230046+624724 is the exception, its dust returned from 2023.
- **Not the satellite.** Of 404 neighbor stars of similar color around four of the stars, only one changed by more than 0.4 mag between the same visits.
- **Visible light changes too.** J230046+624724 and J075312-441334 had frequent short dips that stopped when the dust vanished. J064725-164616 began to dip when the dust appeared.

Output of the script:
- J070648-505750: W1-W2 0.15 until 2019-04, 0.62 from 2019-11; W2 12.13 to 10.93; Gaia G before 15.96 to 16.09, after 15.85 to 15.97
- J111317-583545: W1-W2 0.60 until 2017-01, too faint for NEOWISE single exposures afterwards
- J230046+624724: W1-W2 0.69 until 2017-07, 0.13 from 2018-01; W2 11.65 to 12.77; Gaia G before 18.32 to 20.41, after 18.15 to 18.73
- J075312-441334: W1-W2 0.55 until 2017-04, 0.16 from 2017-11; W2 12.24 to 13.18; Gaia G before 17.59 to 18.58, after 17.50 to 17.63
- J064725-164616: W1-W2 -0.01 until 2016-12, 0.48 from 2017-12; W2 14.15 to 13.41; Gaia G before 17.69 to 17.88, after 17.87 to 19.97
- J060711-065746: W1-W2 0.00 until 2017-03, 0.49 from 2017-09; W2 12.29 to 11.39; Gaia G before 16.29 to 16.43, after 16.19 to 16.49
- J111317-583545 on unWISE coadds: W2 flux after/before 0.40, W1 0.49 (upper limits, the aperture also holds light of a brighter neighbor)

## Limits
- Five of the six switches fall between mid-2017 and mid-2018. Injected jumps are recovered equally well from 2017 to 2021, so the search does not prefer that year. Chance is the most likely reason.
- J111317-583545 became too faint for single exposures. Its fading is measured on unWISE coadds, where a brighter neighbor adds light.
- No spectra were taken. That five of the stars are young is inferred from their position, color and variability.

## Confidence
- **Infrared changes are real:** very high.
- **Warm dust as the cause:** high.
- **Why it changes so fast:** open.

## What would help now
A spectrum of the red dwarf J070648-505750, and mid-infrared spectra of the stars that still have dust.
