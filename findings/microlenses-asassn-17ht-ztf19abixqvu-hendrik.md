---
id: microlenses-asassn-17ht-ztf19abixqvu-hendrik
name: 'Two missed microlensing events: ZTF19abixqvu with a double lens, and ASASSN-17ht, so far listed as a dwarf nova'
batch_count: 2
short_description: A textbook double lens from 2019, and a dwarf nova that was a lensed star
claim: ZTF19abixqvu brightened by 1.6 magnitudes within one night in August 2019, stayed bright for three weeks with a trough in the middle, and dropped by 1.2 magnitudes within one night, at constant color. This is the signature of a lens made of two bodies. ASASSN-17ht is cataloged as a dwarf nova. Gaia DR4 shows a single brightening of 3.2 magnitudes in June 2017 that follows a single lens, with no change of color and no other outburst from 2014 to 2020.
claim_type: new candidates and reclassification
status: candidate
kind: microlensing-event
uat:
- Gravitational microlensing
- Binary stars
- Dwarf novae
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: findings/assets/microlenses-asassn-17ht-ztf19abixqvu-hendrik/a3.webp
  cutouts:
  - src: findings/assets/microlenses-asassn-17ht-ztf19abixqvu-hendrik/a3.webp
    label: ZTF, the night of the jump
  - src: findings/assets/microlenses-asassn-17ht-ztf19abixqvu-hendrik/a1.webp
    label: ZTF19abixqvu, ZTF, 20 days before the jump, 63 arcsec wide
  - src: findings/assets/microlenses-asassn-17ht-ztf19abixqvu-hendrik/a2.webp
    label: ZTF, the night before the jump
  - src: findings/assets/microlenses-asassn-17ht-ztf19abixqvu-hendrik/a4.webp
    label: ZTF, 22 days later, after the drop
  - src: findings/assets/microlenses-asassn-17ht-ztf19abixqvu-hendrik/field_ztf.webp
    label: ZTF19abixqvu, Pan-STARRS color image, 79 arcsec wide
  - src: findings/assets/microlenses-asassn-17ht-ztf19abixqvu-hendrik/field.webp
    label: ASASSN-17ht, DECam color image, 79 arcsec wide
  cutout_label: ZTF, the night of the jump
  crosshair: true
  fov_arcsec: 63
  survey: auto
coords:
  ra_deg: 292.22582
  dec_deg: 38.99467
  epoch_mjd: 58711.0
identifiers:
- ZTF19abixqvu
- Gaia DR4 2053100543376459904
- ASASSN-17ht
- Gaia DR4 5430974192904059520
summary_rows:
- label: ZTF19abixqvu (292.22582 +38.99467)
  value: double lens, July to September 2019
  dim: two jumps, each within one night, 22 days apart
- label: ASASSN-17ht (141.56683 -37.22278)
  value: single lens, June 2017
  dim: G 16.95 to 13.73, color unchanged
viewer_data:
  export_pill: ZTF19abixqvu, ZTF nightly medians
  plot:
    mode: scatter
    x_label: Days from the first jump
    y_label: Magnitude (brighter is up)
    invert_y: true
    series:
    - label: ZTF r
      color: '#c98a1b'
      style: points
      points:
      - - -50.67
        - 19.689
      - - -48.67
        - 19.67
      - - -47.65
        - 19.573
      - - -45.57
        - 19.528
      - - -42.65
        - 19.55
      - - -36.69
        - 19.586
      - - -35.59
        - 19.485
      - - -34.67
        - 19.427
      - - -33.62
        - 19.426
      - - -32.65
        - 19.366
      - - -31.65
        - 19.354
      - - -30.64
        - 19.419
      - - -29.65
        - 19.366
      - - -28.66
        - 19.377
      - - -27.67
        - 19.352
      - - -26.67
        - 19.327
      - - -25.61
        - 19.336
      - - -24.68
        - 19.291
      - - -22.63
        - 19.219
      - - -20.65
        - 19.18
      - - -19.64
        - 19.144
      - - -18.67
        - 19.135
      - - -17.64
        - 19.079
      - - -14.71
        - 18.984
      - - -13.66
        - 18.909
      - - -11.67
        - 18.749
      - - -10.67
        - 18.64
      - - -9.67
        - 18.507
      - - -8.67
        - 18.442
      - - -7.67
        - 18.337
      - - -6.75
        - 18.327
      - - -5.68
        - 18.419
      - - -4.71
        - 18.501
      - - -3.68
        - 18.558
      - - -2.7
        - 18.64
      - - -1.68
        - 18.709
      - - -0.71
        - 18.765
      - - 0.25
        - 17.112
      - - 1.29
        - 17.415
      - - 2.31
        - 17.604
      - - 3.28
        - 17.714
      - - 4.3
        - 17.802
      - - 5.31
        - 17.855
      - - 6.3
        - 17.936
      - - 7.32
        - 17.994
      - - 8.31
        - 18.009
      - - 9.32
        - 18.092
      - - 11.31
        - 18.157
      - - 12.32
        - 18.16
      - - 13.32
        - 18.193
      - - 14.31
        - 18.192
      - - 15.31
        - 18.186
      - - 16.32
        - 18.197
      - - 19.2
        - 18.157
      - - 21.31
        - 17.811
      - - 22.31
        - 19.041
      - - 23.31
        - 19.042
      - - 24.21
        - 19.068
      - - 25.28
        - 19.121
      - - 26.27
        - 19.145
      - - 27.3
        - 19.108
      - - 28.29
        - 19.169
      - - 29.31
        - 19.204
      - - 30.3
        - 19.22
      - - 32.3
        - 19.285
      - - 33.3
        - 19.202
      - - 34.27
        - 19.29
      - - 38.26
        - 19.363
      - - 43.14
        - 19.352
      - - 47.28
        - 19.387
      - - 50.14
        - 19.519
      - - 51.14
        - 19.475
      - - 53.12
        - 19.408
    - label: ZTF g
      color: '#3f8f5a'
      style: points
      points:
      - - -50.65
        - 20.602
      - - -47.55
        - 20.762
      - - -45.76
        - 20.479
      - - -42.69
        - 20.576
      - - -36.65
        - 20.542
      - - -32.64
        - 20.309
      - - -31.67
        - 20.291
      - - -30.55
        - 20.116
      - - -26.61
        - 20.105
      - - -25.62
        - 20.493
      - - -22.69
        - 20.148
      - - -20.69
        - 20.089
      - - -19.7
        - 20.074
      - - -17.72
        - 19.945
      - - -16.68
        - 20.024
      - - -15.68
        - 19.932
      - - -14.68
        - 19.877
      - - -13.63
        - 19.816
      - - -11.65
        - 19.675
      - - -10.65
        - 19.59
      - - -9.65
        - 19.459
      - - -8.65
        - 19.294
      - - -7.65
        - 19.24
      - - -6.65
        - 19.232
      - - -5.65
        - 19.323
      - - -4.69
        - 19.384
      - - -3.61
        - 19.451
      - - -2.66
        - 19.48
      - - -1.66
        - 19.694
      - - -0.8
        - 19.589
      - - 0.2
        - 17.927
      - - 3.2
        - 18.574
      - - 4.28
        - 18.656
      - - 5.3
        - 18.72
      - - 6.32
        - 18.883
      - - 7.34
        - 18.896
      - - 8.33
        - 18.887
      - - 9.34
        - 18.98
      - - 11.33
        - 19.061
      - - 12.34
        - 19.081
      - - 13.34
        - 19.108
      - - 14.33
        - 19.051
      - - 15.33
        - 19.094
      - - 16.32
        - 19.077
      - - 19.31
        - 19.054
      - - 21.36
        - 18.729
      - - 22.33
        - 20.13
      - - 23.3
        - 19.934
      - - 24.32
        - 19.94
      - - 25.23
        - 20.064
      - - 28.13
        - 19.819
      - - 52.14
        - 20.458
reproduce:
  command: python3 findings/code/microlenses-asassn-17ht-ztf19abixqvu-hendrik/analyze.py
  files:
  - path: findings/code/microlenses-asassn-17ht-ztf19abixqvu-hendrik/analyze.py
    label: Lens fit, jumps and color (needs numpy and scipy)
  - path: findings/code/microlenses-asassn-17ht-ztf19abixqvu-hendrik/asassn-17ht_gaia.csv
    label: Gaia DR4 epoch photometry of ASASSN-17ht
  - path: findings/code/microlenses-asassn-17ht-ztf19abixqvu-hendrik/ztf19abixqvu_ztf.csv
    label: ZTF light curve of ZTF19abixqvu
  - path: findings/code/microlenses-asassn-17ht-ztf19abixqvu-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Gaia DR4 epoch photometry from the public LSDB mirror, ZTF light curves from IRSA, ZTF image stamps from ALeRCE.
credit:
  observed_by: ESA Gaia, DPAC, LSDB, Zwicky Transient Facility, IRSA, ALeRCE, ASAS-SN, Pan-STARRS, DECam
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching all Gaia DR4 light curves for unreported brightenings
data:
  survey: ZTF, Gaia
  release: public ZTF light curves, Gaia DR4 epoch photometry
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main, by position, with the tables under findings/code
  - Gaia DR4 and DR3 microlensing catalogs
  - ZTF microlensing lists (arXiv 2001.09584, 2112.07684, 2201.08335, 2311.18627)
  - Zenodo records 25137735, 25235054, 25511465, 25308485
  - AAVSO VSX (mirror copy, not up to date)
  - OpenAlex and Zenodo
  - HEASARC observation logs of Swift, XMM-Newton, Chandra, NuSTAR and NICER
  result: ZTF19abixqvu is known as a ZTF alert only. ASASSN-17ht is listed as a dwarf nova. No report of microlensing found for either. SIMBAD and NED could not be queried.
reported_to: not yet
---

## Plain-language summary
When something passes almost exactly in front of a distant star, its gravity focuses the light of the star like a magnifying glass. If two bodies pass together, there is a sharply bounded zone between them where everything behind looks much brighter. In August 2019 a faint star in Cygnus crossed into such a zone within one night and left it three weeks later just as suddenly. The second star was reported in 2017 as an exploding double star. The new Gaia data show that it was an ordinary star, briefly magnified by something in front of it.

## Evidence
- **ZTF19abixqvu:** a first bump, a jump, a U-shaped trough and a drop, all seen in two bands with observations almost every night. The color stays the same. The star is constant from 2018 to 2025 apart from this.
- **ASASSN-17ht:** the light curve fits a single lens, and the color stays the same. A dwarf nova would turn clearly bluer. The Gaia positions also shift slightly at the right time (chi squared 141 without and 107 with a lens).

Output of the script:
- ASASSN-17ht: quiet G 16.95, brightest 13.73 (19 times brighter), single lens chi2 35 for 126 points, constant star 20897, Einstein time 30 days; color 1.04 while bright, 1.06 otherwise
- ZTF19abixqvu: quiet r 19.72; night before first jump r 18.76, next night 17.11; trough r 18.19; night before the drop 17.81, next night 19.04
  - g-r: quiet 1.00, between the jumps 0.95

## Limits
- A separate binary lens fit to ZTF19abixqvu gives a mass ratio between 0.66 and 0.95. The masses themselves cannot be measured from these data. The fit is not included here.
- For ASASSN-17ht, two ASAS-SN points from 10 and 12 June 2017 are fainter than the single lens predicts. A double lens could explain that.
- There is no spectrum of either star.

## Confidence
- **Double lens in ZTF19abixqvu:** very high.
- **ASASSN-17ht is a lens and not a dwarf nova:** high.

## What would help
A full binary lens model for ZTF19abixqvu with other survey data from 2019, and a spectrum of ASASSN-17ht.
