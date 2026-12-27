---
id: warm-dust-switches-hendrik
name: Ten stars whose warm dust appeared or vanished, among them two hot stars that do not look young
batch_count: 10
short_description: Infrared excess of ten stars switched on or off between 2014 and 2023, in eight of them within about half a year
claim: 'In ten stars the W1-W2 color in NEOWISE shows warm dust appearing or vanishing. In eight the change took between half a year and one year: dust appeared in three (2017, 2023) and vanished in five (2014 to 2018), and in two of those it came back, from 2020 and 2023. In two hot stars the dust built up over three to four years from late 2015 and has declined since. Seven of these eight are probably young stars. J232745+605706 and the two hot ones show no sign of youth.'
claim_type: new discovery
status: candidate
kind: variable-infrared-excess
uat:
- Circumstellar dust
- Debris disks
- Young stellar objects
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
  ra_deg: 168.31973
  dec_deg: -58.59573
  epoch_mjd: 57900.0
identifiers:
- Gaia DR4 5339415523249122432
- Gaia DR4 2207237883024825088
- Gaia DR4 5531496115766259584
- Gaia DR4 2946310495198278400
- Gaia DR4 3018219449005084032
- Gaia DR4 5527180429547795328
- Gaia DR4 2026834894231095040
- Gaia DR4 466808248676648704
- Gaia DR4 2010623213745484544
- Gaia DR4 2015378086145277696
summary_rows:
- label: Dust built up slowly
  value: J195415 and J031121, from 2015 and 2016
  dim: peak in 2017 and 2020
- label: Dust appeared
  value: J064725, J060711 (2017), J081949 (2023)
  dim: in about half a year
- label: Dust vanished
  value: J231632 (2014), J232745 (2016), J111317, J075312 (2017), J230046 (2018)
  dim: J231632 back from 2020, J230046 from 2023
- label: Color change
  value: 0.4 to 0.7 mag in W1-W2
  dim: within one or two half-year visits
- label: Visible light
  value: changes in the same period in most of the stars
  dim: no Gaia data yet for J081949
viewer_data:
  export_pill: NEOWISE and Gaia DR4
  plot:
    mode: scatter
    x_label: Year
    y_label: W1-W2 (mag), higher means more warm dust
    invert_y: false
    series:
    - label: J111317-583545
      color: '#b8862b'
      style: line
      points:
      - - 2014.045
        - 0.614
      - - 2014.537
        - 0.583
      - - 2015.048
        - 0.552
      - - 2015.519
        - 0.596
      - - 2016.041
        - 0.545
      - - 2016.501
        - 0.545
      - - 2017.039
        - 0.596
      - - 2017.49
        - 0.375
      - - 2018.044
        - 0.022
      - - 2018.483
        - -0.042
      - - 2019.04
        - 0.01
      - - 2019.48
        - 0.007
      - - 2020.041
        - 0.053
      - - 2020.479
        - -0.089
      - - 2021.042
        - -0.009
      - - 2021.482
        - -0.059
      - - 2022.039
        - -0.007
      - - 2022.479
        - -0.112
      - - 2023.04
        - -0.009
      - - 2023.478
        - -0.026
      - - 2024.041
        - -0.012
      - - 2024.482
        - -0.1
    - label: J230046+624724
      color: '#7a8090'
      style: line
      points:
      - - 2014.045
        - 0.608
      - - 2014.564
        - 0.76
      - - 2015.039
        - 0.745
      - - 2015.554
        - 0.616
      - - 2016.026
        - 0.59
      - - 2016.553
        - 0.69
      - - 2017.012
        - 0.934
      - - 2017.556
        - 0.731
      - - 2018.005
        - 0.326
      - - 2018.553
        - 0.148
      - - 2018.992
        - 0.034
      - - 2019.551
        - 0.169
      - - 2019.991
        - 0.017
      - - 2020.556
        - 0.096
      - - 2020.994
        - 0.059
      - - 2021.553
        - 0.124
      - - 2021.992
        - 0.082
      - - 2022.554
        - 0.127
      - - 2022.989
        - 0.303
      - - 2023.555
        - 0.261
      - - 2023.993
        - 0.582
      - - 2024.554
        - 0.613
    - label: J075312-441334
      color: '#3f8f5f'
      style: line
      points:
      - - 2014.345
        - 0.704
      - - 2014.867
        - 0.618
      - - 2015.331
        - 0.555
      - - 2015.862
        - 0.635
      - - 2016.314
        - 0.545
      - - 2016.859
        - 0.567
      - - 2017.301
        - 0.504
      - - 2017.861
        - 0.172
      - - 2018.29
        - 0.118
      - - 2018.861
        - 0.15
      - - 2019.293
        - 0.174
      - - 2019.859
        - 0.173
      - - 2020.289
        - 0.138
      - - 2020.863
        - 0.182
      - - 2021.289
        - 0.152
      - - 2021.86
        - 0.167
      - - 2022.292
        - 0.207
      - - 2022.859
        - 0.166
      - - 2023.289
        - 0.161
      - - 2023.863
        - 0.208
      - - 2024.289
        - 0.182
    - label: J064725-164616
      color: '#8a5fa8'
      style: line
      points:
      - - 2014.248
        - 0.052
      - - 2015.091
        - -0.011
      - - 2016.006
        - 0.012
      - - 2016.988
        - -0.09
      - - 2017.971
        - 0.446
      - - 2019.007
        - 0.486
      - - 2020.002
        - 0.404
      - - 2020.99
        - 0.469
      - - 2021.999
        - 0.36
      - - 2023.001
        - 0.507
      - - 2023.991
        - 0.409
    - label: J060711-065746
      color: '#2f7f86'
      style: line
      points:
      - - 2014.216
        - 0.052
      - - 2014.74
        - -0.028
      - - 2015.199
        - 0.028
      - - 2015.731
        - 0.006
      - - 2016.184
        - 0.001
      - - 2016.732
        - -0.006
      - - 2017.181
        - 0.039
      - - 2017.733
        - 0.552
      - - 2018.164
        - 0.543
      - - 2018.73
        - 0.513
      - - 2019.13
        - 0.444
      - - 2019.735
        - 0.425
      - - 2020.16
        - 0.429
      - - 2020.732
        - 0.492
      - - 2021.163
        - 0.493
      - - 2021.73
        - 0.492
      - - 2022.161
        - 0.399
      - - 2022.734
        - 0.472
      - - 2023.161
        - 0.47
      - - 2023.731
        - 0.493
      - - 2024.163
        - 0.549
    - label: J081949-420020
      color: '#a0522d'
      style: line
      points:
      - - 2014.366
        - 0.096
      - - 2014.888
        - 0.087
      - - 2015.349
        - 0.104
      - - 2015.88
        - 0.082
      - - 2016.332
        - 0.093
      - - 2016.878
        - 0.077
      - - 2017.32
        - 0.098
      - - 2017.881
        - 0.084
      - - 2018.309
        - 0.099
      - - 2018.879
        - 0.059
      - - 2019.311
        - 0.095
      - - 2019.879
        - 0.08
      - - 2020.308
        - 0.06
      - - 2020.881
        - 0.093
      - - 2021.31
        - 0.086
      - - 2021.878
        - 0.081
      - - 2022.309
        - 0.072
      - - 2022.881
        - 0.062
      - - 2023.309
        - 0.398
      - - 2023.881
        - 0.498
      - - 2024.312
        - 0.522
    - label: J195415+254857
      color: '#d08a5a'
      style: line
      points:
      - - 2014.33
        - -0.096
      - - 2014.822
        - -0.084
      - - 2015.321
        - -0.061
      - - 2015.812
        - 0.007
      - - 2016.319
        - 0.081
      - - 2016.795
        - 0.276
      - - 2017.323
        - 0.483
      - - 2017.782
        - 0.614
      - - 2018.32
        - 0.502
      - - 2018.769
        - 0.49
      - - 2019.324
        - 0.522
      - - 2019.774
        - 0.485
      - - 2020.323
        - 0.442
      - - 2020.772
        - 0.355
      - - 2021.321
        - 0.355
      - - 2021.771
        - 0.32
      - - 2022.325
        - 0.335
      - - 2022.773
        - 0.336
      - - 2023.322
        - 0.314
      - - 2023.771
        - 0.322
      - - 2024.32
        - 0.359
    - label: J031121+631205
      color: '#5f7f3f'
      style: line
      points:
      - - 2014.142
        - 0.034
      - - 2014.665
        - 0.025
      - - 2015.125
        - 0.036
      - - 2015.657
        - -0.043
      - - 2016.11
        - -0.024
      - - 2016.66
        - 0.092
      - - 2017.113
        - 0.128
      - - 2017.657
        - 0.237
      - - 2018.091
        - 0.282
      - - 2018.656
        - 0.423
      - - 2019.088
        - 0.441
      - - 2019.659
        - 0.525
      - - 2020.089
        - 0.535
      - - 2020.656
        - 0.485
      - - 2021.091
        - 0.452
      - - 2021.656
        - 0.413
      - - 2022.09
        - 0.288
      - - 2022.659
        - 0.207
      - - 2023.093
        - 0.208
      - - 2023.656
        - 0.189
      - - 2024.09
        - 0.239
    - label: J231632+585525
      color: '#7a5c2e'
      style: line
      points:
      - - 2014.039
        - 0.583
      - - 2014.555
        - 0.458
      - - 2015.033
        - 0.09
      - - 2015.547
        - -0.003
      - - 2016.019
        - 0.012
      - - 2016.545
        - -0.004
      - - 2017.004
        - 0.048
      - - 2017.548
        - -0.008
      - - 2017.998
        - 0.038
      - - 2018.546
        - 0.048
      - - 2018.986
        - 0.042
      - - 2019.543
        - 0.139
      - - 2019.983
        - 0.214
      - - 2020.548
        - 0.479
      - - 2020.987
        - 0.577
      - - 2021.545
        - 0.582
      - - 2021.985
        - 0.707
      - - 2022.545
        - 0.539
      - - 2022.994
        - 0.565
      - - 2023.547
        - 0.604
      - - 2023.987
        - 0.58
      - - 2024.544
        - 0.585
    - label: J232745+605706
      color: '#4a6f9a'
      style: line
      points:
      - - 2014.049
        - 0.55
      - - 2014.568
        - 0.575
      - - 2015.043
        - 0.585
      - - 2015.558
        - 0.541
      - - 2016.032
        - 0.436
      - - 2016.556
        - -0.072
      - - 2017.017
        - -0.026
      - - 2017.56
        - -0.037
      - - 2018.008
        - -0.004
      - - 2018.557
        - -0.082
      - - 2018.996
        - -0.073
      - - 2019.558
        - -0.05
      - - 2019.995
        - -0.002
      - - 2020.559
        - -0.004
      - - 2020.998
        - 0.017
      - - 2021.557
        - -0.078
      - - 2021.995
        - 0.01
      - - 2022.561
        - -0.078
      - - 2022.997
        - -0.053
      - - 2023.559
        - -0.048
      - - 2023.997
        - 0.012
      - - 2024.556
        - -0.091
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
  - Zenodo
  - VizieR (IDIA mirror)
  - HEASARC observation logs of Swift, XMM-Newton, Chandra, NuSTAR and NICER
  result: Some of the stars are listed as young or variable. No report of these infrared switches found. SIMBAD could not be queried.
reported_to: not yet
---

## Plain-language summary
Warm dust close to a star glows in the infrared. In eight of these stars that glow switched on or off within about a year. Three gained dust, five lost it, and two of those got it back about five years later. In two more stars, both hotter than the Sun, dust built up over several years and is now fading. That is what debris from a large collision could look like, but this is not proven.

## Objects
| Star | Gaia DR4 | RA | Dec |
|---|---|---|---|
| J111317-583545 | 5339415523249122432 | 168.31973 | -58.59573 |
| J230046+624724 | 2207237883024825088 | 345.19038 | +62.79002 |
| J075312-441334 | 5531496115766259584 | 118.30150 | -44.22615 |
| J064725-164616 | 2946310495198278400 | 101.85541 | -16.77112 |
| J060711-065746 | 3018219449005084032 | 91.79617 | -6.96267 |
| J081949-420020 | 5527180429547795328 | 124.95519 | -42.00551 |
| J195415+254857 | 2026834894231095040 | 298.56315 | +25.81588 |
| J031121+631205 | 466808248676648704 | 47.83637 | +63.20148 |
| J231632+585525 | 2010623213745484544 | 349.13215 | +58.92370 |
| J232745+605706 | 2015378086145277696 | 351.93813 | +60.95164 |

## Evidence
- **Quiet for years before.** All stars that gained dust had a flat color since 2014. J230046+624724 lost its dust and got it back from 2023.
- **Gone and back.** J231632+585525 lost its dust in 2014, showed a bare star for more than four years and has had dust again since 2020. It is about 434 parsecs away and probably belongs to a group about 11 million years old.
- **Slow rise in two hot stars.** J195415+254857 and J031121+631205 changed smoothly over ten years. J031121+631205 dimmed by about 0.2 mag in visible light when the dust appeared. Older IGAPS photometry shows no H-alpha emission, so a gas disk of a Be star is unlikely.
- **Not the satellite.** Of 404 neighbor stars of similar color around four of the young stars, only one changed by more than 0.4 mag between the same visits.
- **Visible light changes too.** J230046+624724 and J075312-441334 had frequent short dips that stopped when the dust vanished. J064725-164616 began to dip when the dust appeared.

Output of the script:
- J111317-583545: W1-W2 0.57 until 2017-06, -0.01 from 2018-01; W2 11.62 to 13.09; Gaia G before 15.33 to 15.45, after 15.41 to 15.57
- J230046+624724: W1-W2 0.71 until 2017-07, 0.14 from 2018-01; W2 11.65 to 12.76; Gaia G before 18.32 to 20.41, after 18.15 to 18.73
- J075312-441334: W1-W2 0.57 until 2017-04, 0.17 from 2017-11; W2 12.24 to 13.18; Gaia G before 17.59 to 18.58, after 17.50 to 17.63
- J064725-164616: W1-W2 0.00 until 2016-12, 0.45 from 2017-12; W2 14.15 to 13.48; Gaia G before 17.69 to 17.88, after 17.87 to 19.97
- J060711-065746: W1-W2 0.01 until 2017-03, 0.49 from 2017-09; W2 12.32 to 11.39; Gaia G before 16.29 to 16.43, after 16.19 to 16.49
- J081949-420020: W1-W2 0.08 until 2022-11, 0.50 from 2023-04; W2 11.93 to 11.12; Gaia G before 15.46 to 15.74, after no data
- J195415+254857: W1-W2 -0.07 at first (4 visits from 2014-05), peak 0.61 in 2017-10, 0.33 in the last 4 visits; W2 12.80 to 11.74
- J031121+631205: W1-W2 0.03 at first (4 visits from 2014-02), peak 0.54 in 2020-02, 0.21 in the last 4 visits; W2 13.45 to 12.60
- J231632+585525: W1-W2 0.58 in 2014-01, 0.04 from 2015 to 2018, 0.58 in the last 4 visits; W2 10.51, 11.89, 10.58
- J232745+605706: W1-W2 0.55 until 2016-01, -0.05 from 2016-07; W2 11.52 to 12.94; Gaia G before 16.57 to 16.64, after 16.63 to 16.75
- J111317-583545 on unWISE coadds: W2 flux after/before 0.40, W1 0.49 (upper limits, the aperture also holds light of a brighter neighbor)

## Limits
- Five of the ten changes fall between mid-2017 and mid-2018. Injected jumps are recovered equally well from 2017 to 2021, so the search does not prefer that year. Chance is the most likely reason.
- J111317-583545 has a brighter neighbor 10 arcsec away that adds light on the coadds. The single exposures show the same change.
- J195415+254857 became about 0.1 mag brighter in visible light, which dust alone does not explain.
- J031121+631205 is a close pair of stars, so single Gaia values scatter.
- Another star from the same search, the red dwarf J070648-505750, is left out because P. Singh already described it on 22 December 2026 (https://zenodo.org/records/25543987).
- No spectra were taken. That seven of the stars are young is inferred from their position, color and variability.

## Confidence
- **Infrared changes are real:** very high.
- **Warm dust as the cause:** high.
- **Why it changes so fast:** open.

## What would help now
Spectra of J195415+254857 and J031121+631205, and mid-infrared spectra of the stars that still have dust.
