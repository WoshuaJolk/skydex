---
id: red-quasars-spherex-hendrik
name: 'WISEA J111552.58+525311.8: extremely luminous reddened quasar at z = 3.81, and first redshifts for 34 more red quasars'
short_description: SPHEREx spectra give distances for 35 dust-reddened quasars, some among the most luminous in the infrared
claim: WISEA J111552.58+525311.8 has a strong line at 3.16 micron in SPHEREx. Read as H alpha it gives z = 3.81 and about 1e48 erg/s in the mid infrared, among the most luminous quasars known, unless a foreground galaxy magnifies it. A search of 1,429 bright and very red WISE sources gives first redshifts for 34 more, from 0.40 to 3.38. The brightest of them, WISEA J115329.48-343544.4 at z = 3.15, reaches 10^47.8 erg/s at 22 microns.
claim_type: new candidates
status: candidate
kind: quasar
uat:
- Quasars
- Infrared galaxies
- Strong gravitational lensing
- Redshift surveys
- Infrared sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/red-quasars-spherex-hendrik/hyperluminous-quasar-field.webp
  cutouts:
  - src: findings/assets/red-quasars-spherex-hendrik/hyperluminous-quasar-field.webp
    label: unWISE image in W1 and W2, 120 arcsec wide, north up, east left. The box marks the quasar
  - src: findings/assets/red-quasars-spherex-hendrik/hyperluminous-quasar-visible.webp
    label: Legacy Surveys g, r, z, 65 arcsec wide, circle at the WISE position
  - src: findings/assets/red-quasars-spherex-hendrik/hyperluminous-quasar-infrared.webp
    label: unWISE W1 and W2, same field
  cutout_label: unWISE image in W1 and W2, 120 arcsec wide, north up, east left. The box marks the quasar
  crosshair: false
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 168.96909
  dec_deg: 52.88662
  epoch_mjd: 61000.0
identifiers:
- WISEA J111552.58+525311.8
- 4XMM J111552.3+525311
- ILTJ111552.56+525311.4
- WISEA J115329.48-343544.4
- WISEA J012332.54-224852.7
- WISEA J113324.32-012738.8
- WISEA J054829.41-384231.1
- WISEA J110731.22+340944.1
summary_rows:
- label: Redshift
  value: '3.81'
  dim: from H alpha, supported by O I and Pa delta
- label: H alpha
  value: 20 sigma
  dim: at 3.16 micron, same in both passes
- label: WISE
  value: W1 13.79, W2 12.28, W3 7.79, W4 5.44
  dim: AllWISE, Vega
- label: Mid infrared luminosity
  value: about 1e48 erg/s
  dim: nu L_nu at 22 micron observed, not corrected for lensing
- label: Visible light
  value: g 24.3, r 23.9, z 21.5
  dim: Legacy Surveys
- label: J1153-3435
  value: z 3.15, 22 micron luminosity 10^47.8 erg/s
  dim: H alpha 29 sigma, H beta, [O III] and He I at the same redshift
- label: J1133-0127
  value: z 2.38, 6 arcsec from the brightest galaxy of a cluster
  dim: probably magnified by the cluster
- label: All 34
  value: z from 0.40 to 3.38, 30 of them very likely
  dim: positions and redshifts in redshifts.csv
viewer_data:
  export_pill: SPHEREx spectrum
  plot:
    mode: scatter
    x_label: Wavelength (micron)
    y_label: Flux (mJy)
    series:
    - label: April and May 2025
      color: '#c98a1b'
      style: points
      points:
      - - 0.743
        - -0.012
      - - 0.76
        - 0.02
      - - 0.777
        - 0.024
      - - 0.795
        - 0.013
      - - 0.814
        - -0.012
      - - 0.835
        - -0.042
      - - 0.854
        - 0.034
      - - 0.874
        - -0.019
      - - 0.895
        - -0.029
      - - 0.917
        - 0.039
      - - 0.939
        - 0.055
      - - 0.962
        - -0.041
      - - 0.985
        - 0.05
      - - 1.008
        - 0.024
      - - 1.032
        - -0.02
      - - 1.057
        - 0.025
      - - 1.082
        - -0.119
      - - 1.107
        - 0.017
      - - 1.342
        - 0.007
      - - 1.374
        - 0.043
      - - 1.407
        - -0.022
      - - 1.441
        - -0.009
      - - 1.476
        - -0.053
      - - 1.511
        - 0.005
      - - 1.549
        - 0.018
      - - 1.586
        - 0.03
      - - 2.47
        - 0.232
      - - 2.535
        - 0.309
      - - 2.605
        - 0.289
      - - 2.669
        - 0.354
      - - 2.679
        - 0.346
      - - 2.751
        - 0.371
      - - 2.826
        - 0.443
      - - 2.903
        - 0.47
      - - 2.982
        - 0.623
      - - 3.066
        - 0.735
      - - 3.152
        - 1.83
      - - 3.239
        - 1.003
      - - 3.326
        - 0.789
      - - 3.417
        - 0.933
      - - 3.51
        - 1.025
      - - 3.605
        - 1.106
      - - 3.701
        - 1.412
      - - 3.799
        - 1.507
      - - 4.125
        - 1.951
      - - 4.213
        - 1.888
      - - 4.324
        - 1.951
      - - 4.379
        - 2.056
    - label: Since November 2025
      color: '#c8432b'
      style: points
      points:
      - - 0.746
        - 0.012
      - - 0.761
        - -0.011
      - - 0.778
        - -0.012
      - - 0.797
        - -0.014
      - - 0.816
        - -0.033
      - - 0.833
        - -0.021
      - - 0.846
        - -0.043
      - - 0.856
        - -0.03
      - - 0.874
        - 0.009
      - - 0.895
        - -0.007
      - - 0.915
        - 0.004
      - - 0.938
        - 0.01
      - - 0.96
        - -0.032
      - - 0.983
        - -0.078
      - - 1.007
        - 0.023
      - - 1.031
        - -0.022
      - - 1.055
        - -0.029
      - - 1.082
        - -0.044
      - - 1.108
        - -0.012
      - - 1.132
        - -0.04
      - - 1.137
        - 0.006
      - - 1.162
        - -0.025
      - - 1.19
        - 0.019
      - - 1.218
        - 0.0
      - - 1.247
        - -0.02
      - - 1.277
        - 0.072
      - - 1.304
        - 0.017
      - - 1.324
        - 0.009
      - - 1.344
        - 0.049
      - - 1.379
        - 0.047
      - - 1.412
        - 0.02
      - - 1.446
        - 0.001
      - - 1.476
        - 0.054
      - - 1.481
        - 0.036
      - - 1.514
        - 0.027
      - - 1.551
        - 0.011
      - - 1.588
        - 0.006
      - - 1.624
        - 0.021
      - - 1.656
        - 0.041
      - - 1.692
        - -0.006
      - - 1.73
        - 0.033
      - - 1.771
        - 0.039
      - - 1.808
        - 0.074
      - - 1.818
        - 0.061
      - - 1.855
        - 0.074
      - - 1.898
        - 0.076
      - - 1.943
        - 0.064
      - - 1.99
        - 0.079
      - - 2.032
        - 0.089
      - - 2.075
        - 0.095
      - - 2.11
        - 0.091
      - - 2.158
        - 0.093
      - - 2.2
        - 0.118
      - - 2.241
        - 0.155
      - - 2.285
        - 0.152
      - - 2.331
        - 0.195
      - - 2.378
        - 0.23
      - - 2.431
        - 0.2
      - - 2.465
        - 0.195
      - - 2.54
        - 0.304
      - - 2.603
        - 0.307
      - - 2.639
        - 0.329
      - - 2.683
        - 0.33
      - - 2.75
        - 0.371
      - - 2.823
        - 0.437
      - - 2.89
        - 0.465
      - - 2.908
        - 0.529
      - - 2.98
        - 0.575
      - - 3.058
        - 0.803
      - - 3.147
        - 1.805
      - - 3.231
        - 1.073
      - - 3.319
        - 0.879
      - - 3.414
        - 0.956
      - - 3.505
        - 1.057
      - - 3.601
        - 1.291
      - - 3.692
        - 1.376
      - - 3.7
        - 1.255
      - - 3.803
        - 1.421
      - - 3.892
        - 1.473
      - - 3.969
        - 1.613
      - - 4.05
        - 1.961
      - - 4.121
        - 2.129
      - - 4.224
        - 2.022
      - - 4.313
        - 1.953
      - - 4.4
        - 2.159
      - - 4.491
        - 2.184
      - - 4.583
        - 2.189
      - - 4.672
        - 2.256
      - - 4.761
        - 2.329
      - - 4.865
        - 2.57
      - - 4.967
        - 2.44
reproduce:
  command: python3 findings/code/red-quasars-spherex-hendrik/analyze.py
  files:
  - path: findings/code/red-quasars-spherex-hendrik/analyze.py
    label: Runs all parts
  - path: findings/code/red-quasars-spherex-hendrik/output.txt
    label: All measured numbers
  - path: findings/code/red-quasars-spherex-hendrik/README.md
    label: What each folder contains
  - path: findings/code/red-quasars-spherex-hendrik/hyperluminous-quasar/analyze.py
    label: 'hyperluminous-quasar: Line fits, redshift test and luminosity (needs numpy and scipy)'
  - path: findings/code/red-quasars-spherex-hendrik/hyperluminous-quasar/spherex_spectrum.csv
    label: 'hyperluminous-quasar: SPHEREx spectrum, single exposures'
  - path: findings/code/red-quasars-spherex-hendrik/red-quasars/analyze.py
    label: 'red-quasars: Overview and H alpha strengths (standard library only)'
  - path: findings/code/red-quasars-spherex-hendrik/red-quasars/redshifts.csv
    label: 'red-quasars: All 34 quasars'
  - path: findings/code/red-quasars-spherex-hendrik/red-quasars/spherex.csv
    label: 'red-quasars: SPHEREx photometry of five of them'
  repo: null
  data_inputs: SPHEREx DR1 images from IRSA, AllWISE and Legacy Surveys photometry. SPHEREx spectral cube and single exposures from IRSA, AllWISE, a DESI DR1 spectrum of J1133-0127, Legacy Surveys images.
credit:
  observed_by: SPHEREx, WISE, Legacy Surveys
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, in a search for unexplained lines in SPHEREx spectra
data:
  survey: SPHEREx, WISE, Legacy Surveys
  release: DR1, AllWISE, DR9; quick release exposures
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main, by position
  - NED
  - SDSS DR18
  - DESI DR1
  - Milliquas
  - LoTSS value-added catalog
  - OpenAlex
  - web search
  - VizieR tables, including the Gaia quasar lists
  - OpenAlex full text
  result: 'WISEA J111552.58+525311.8: No spectroscopic redshift found. The LoTSS catalog lists a photometric redshift of 0.95 for the faint optical source. SIMBAD could not be reached. Thirty-four dust-reddened quasars with first redshifts from SPHEREx, among them one of the most luminous in the infrared: No correct published redshift found for any of them. Some have color-based estimates. The automatic redshifts of J1133-0127 in DESI (1.640) and of J1107+3409 in SDSS (6.57) are wrong. SIMBAD could not be queried. Lists of candidates for active galaxies chosen by infrared color have named WISEA J111552.58+525311.8 since 2015.'
reported_to: not yet
batch_count: 35
---

## Plain-language summary
These are huge black holes that swallow large amounts of gas. Dust hides them, so in visible light they are only faint red dots, but in the infrared some are among the brightest objects known. Nobody had measured correctly how far away they are. SPHEREx shows a strong hydrogen line in each of them, and its shift gives the distance.

## Evidence

### WISEA J111552.58+525311.8
WISEA J111552.58+525311.8 has W4 = 5.44 but r = 24. Its SPHEREx spectrum shows a strong line at 3.16 micron, equally bright in two separate passes. Read as H alpha it gives z = 3.81. The next strongest feature in the whole spectrum, at 4.09 micron, falls where O I 8446 and Ca II are expected at this redshift, and a weaker one matches Pa delta. The observed 22 micron flux then means about 1e48 erg/s in the mid infrared alone, among the most luminous quasars known, unless a foreground galaxy magnifies it.

- **Strong line.** The peak at 3.16 micron has about 20 sigma and the same strength in spring 2025 and from November 2025 on.
- **Second line at the right place.** A free search over 2.2 to 5 micron finds the strongest other feature at 4.09 micron, with more than 5 sigma. O I 8446 and the Ca II triplet are expected at 4.06 to 4.17.
- **Third feature.** Pa delta is expected at 4.84 micron, where the fit shows a weak excess.
- **Active nucleus.** XMM-Newton sees a hard X-ray source and LOFAR a radio source at the position.

**Other readings.**
- **Pa alpha at z = 0.685:** fits clearly worse. Pa beta is missing, and the feature at 4.09 micron would have no explanation. The luminosity would be about 70 times lower.
- **Lensing:** the faint red optical source looks extended and may be a galaxy in front of the quasar. The very high X-ray flux would also be easier to explain with magnification.

### Thirty-four dust-reddened quasars with first redshifts from SPHEREx, among them one of the most luminous in the infrared
We measured 1,429 bright and very red WISE sources in SPHEREx data and found first redshifts for 34 quasars, from 0.40 to 3.38. The brightest, WISEA J115329.48-343544.4 at z = 3.15, reaches 10^47.8 erg/s at 22 microns. WISEA J113324.32-012738.8 at z = 2.38 lies 6 arcsec from the brightest galaxy of a cluster, which probably magnifies its light.

- **Main line.** Each redshift rests on the broad H alpha line in single SPHEREx exposures. Other readings of that line, such as helium or Paschen lines, would require further lines that are missing.
- **Further lines.** For four of the five quasars plotted here, a second line in SPHEREx agrees with the redshift. For J1133-0127 it is the DESI spectrum, where eight absorption lines give the same value.
- **Test on known quasars.** We ran the same method blind on 24 quasars with published redshifts. 21 came out right. The other three have only rounded, estimated values in the catalog.

![WISEA J113324.32-012738.8 in the box, next to the brightest galaxy of a cluster, Legacy Surveys, 79 arcsec wide](findings/assets/red-quasars-spherex-hendrik/red-quasars-field.webp)

## Limits

### WISEA J111552.58+525311.8
- SPHEREx resolves the lines poorly, so line widths are not measured.
- The redshift rests on one strong and two weak lines.
- SPHEREx pixels are 6 arcsec wide. No other WISE source of similar brightness lies that close.

### Thirty-four dust-reddened quasars with first redshifts from SPHEREx, among them one of the most luminous in the infrared
- SPHEREx has low spectral resolution. The redshifts are good to about 1 percent.
- For most of the list, H alpha is the only strong line. Two of the 34 are only possible and two are likely.
- Lensing of J1133-0127 is not proven. There is no second image yet.

## Confidence

### WISEA J111552.58+525311.8
- **Line at 3.16 micron:** very high.
- **Redshift 3.81:** high.
- **Intrinsic luminosity:** open, because magnification is not known.

### Thirty-four dust-reddened quasars with first redshifts from SPHEREx, among them one of the most luminous in the infrared
- **The five plotted redshifts:** very high.
- **The list as a whole:** high, see the confidence column in the table.

## What would help

### WISEA J111552.58+525311.8
A near infrared spectrum would confirm the redshift. A sharp image with Hubble, Webb or adaptive optics would show whether the quasar is lensed.

### Thirty-four dust-reddened quasars with first redshifts from SPHEREx, among them one of the most luminous in the infrared
Optical or infrared spectra of the brightest ones, and sharp images of J1133-0127 and J1153-3435 to look for lensing.

## Reproduce
- `python3 findings/code/red-quasars-spherex-hendrik/analyze.py` prints all measured numbers. They are also in `output.txt`.

## Corrections

- **2026-12-30:** WISEA J111552.58+525311.8 was already named as a candidate for an active galaxy, without a redshift, by Secrest et al. 2015 (J/ApJS/221/12), Assef et al. 2018 (J/ApJS/234/23) and Liao et al. 2019.
