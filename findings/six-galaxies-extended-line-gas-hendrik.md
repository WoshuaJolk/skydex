---
id: six-galaxies-extended-line-gas-hendrik
name: Six galaxies with line-emitting gas far outside the nucleus
batch_count: 6
short_description: Glowing gas 6 to 14 arcsec long around six galaxies, one confirmed by a DESI spectrum with very strong [O III]
claim: Six galaxies in the Legacy Surveys have gas that is bright in only one broad-band filter and reaches 6 to 14 arcsec, roughly 30 to 70 kpc if the photometric redshifts are right. This points to strong line emission, most likely [O III] lit by an active nucleus. For J042847.2+002533 a DESI spectrum confirms it at z = 0.349. The other five have no spectrum, so their redshifts and the power source are not confirmed.
claim_type: new discovery
status: candidate
kind: extended-emission-line-region-candidates
uat:
- Active galactic nuclei
- Emission line galaxies
- Quasars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-26'
viewer: data-plot
images:
  cutout: findings/assets/six-galaxies-extended-line-gas-hendrik/j0330.webp
  cutouts:
  - src: findings/assets/six-galaxies-extended-line-gas-hendrik/j0330.webp
    label: 'J033004.7-163848: gas on both sides of the nucleus of the radio galaxy PKS 0327-16. Legacy Surveys, line filter shown in green, 21 arcsec wide, north up, east left'
  - src: findings/assets/six-galaxies-extended-line-gas-hendrik/j0142.webp
    label: 'J014237.2-195935: thin filament north and south of the galaxy. Legacy Surveys, line filter shown in green, 20 arcsec wide, north up, east left'
  - src: findings/assets/six-galaxies-extended-line-gas-hendrik/j2052.webp
    label: 'J205242.7-264551: separate bright cloud 2.5 arcsec from the nucleus. Legacy Surveys, line filter shown in green, 14 arcsec wide, north up, east left'
  - src: findings/assets/six-galaxies-extended-line-gas-hendrik/j0006.webp
    label: 'J000648.9-214713: gas extending to the northeast. Legacy Surveys, line filter shown in green, 14 arcsec wide, north up, east left'
  - src: findings/assets/six-galaxies-extended-line-gas-hendrik/j1003.webp
    label: 'J100307.6-033201: elongated gas across the galaxy. Legacy Surveys, line filter shown in green, 15 arcsec wide, north up, east left'
  - src: findings/assets/six-galaxies-extended-line-gas-hendrik/j0428.webp
    label: 'J042847.2+002533: cloud 4 arcsec south, DESI spectrum. Legacy Surveys, line filter shown in green, 15 arcsec wide, north up, east left'
  cutout_label: 'J033004.7-163848: gas on both sides of the nucleus of the radio galaxy PKS 0327-16. Legacy Surveys, line filter shown in green, 21 arcsec wide, north up, east left'
  crosshair: false
  fov_arcsec: 21
  survey: auto
coords:
  ra_deg: 52.519779
  dec_deg: -16.646673
  epoch_mjd: null
identifiers:
- J033004.7-163848
- J014237.2-195935
- J205242.7-264551
- J000648.9-214713
- J100307.6-033201
- J042847.2+002533
- PKS 0327-16
summary_rows:
- label: J033004.7-163848
  value: gas on both sides of the nucleus of the radio galaxy PKS 0327-16
  dim: 52.51978 -16.64667, z ~0.32, 13.8 arcsec
- label: J014237.2-195935
  value: thin filament north and south of the galaxy
  dim: 25.65515 -19.99303, z ~0.5, 11.1 arcsec
- label: J205242.7-264551
  value: separate bright cloud 2.5 arcsec from the nucleus
  dim: 313.17810 -26.76405, z ~0.65, 8.9 arcsec
- label: J000648.9-214713
  value: gas extending to the northeast
  dim: 1.70390 -21.78683, z ~0.34, 9.6 arcsec
- label: J100307.6-033201
  value: elongated gas across the galaxy
  dim: 150.78150 -3.53370, z ~0.31, 8.0 arcsec
- label: J042847.2+002533
  value: cloud 4 arcsec south, DESI spectrum
  dim: 67.19683 +0.42584, z 0.349 (DESI), 6.3 arcsec
viewer_data:
  export_pill: DESI spectrum of J042847.2+002533
  plot:
    mode: timeseries
    x_label: Wavelength (angstrom)
    y_label: Flux (1e-17 erg/s/cm2/A)
    series:
    - label: DESI
      color: '#2f8f4e'
      style: line
      points:
      - - 6450.4
        - 0.95
      - - 6452.8
        - 1.31
      - - 6455.2
        - 1.19
      - - 6457.6
        - 1.15
      - - 6460.0
        - 0.4
      - - 6462.4
        - 0.77
      - - 6464.8
        - 0.58
      - - 6467.2
        - 0.86
      - - 6469.6
        - 1.14
      - - 6472.0
        - 1.3
      - - 6474.4
        - 1.27
      - - 6476.8
        - 0.75
      - - 6479.2
        - 0.91
      - - 6481.6
        - 0.53
      - - 6484.0
        - 0.65
      - - 6486.4
        - 1.15
      - - 6488.8
        - 1.29
      - - 6491.2
        - 1.06
      - - 6493.6
        - 0.54
      - - 6496.0
        - 0.59
      - - 6498.4
        - 0.85
      - - 6500.8
        - 1.01
      - - 6503.2
        - 1.41
      - - 6505.6
        - 0.59
      - - 6508.0
        - 0.91
      - - 6510.4
        - 1.28
      - - 6512.8
        - 0.65
      - - 6515.2
        - 0.5
      - - 6517.6
        - 0.43
      - - 6520.0
        - 0.74
      - - 6522.4
        - 0.92
      - - 6524.8
        - 1.55
      - - 6527.2
        - 1.13
      - - 6529.6
        - 2.1
      - - 6532.0
        - 1.07
      - - 6534.4
        - 0.71
      - - 6536.8
        - 0.54
      - - 6539.2
        - 1.45
      - - 6541.6
        - 0.75
      - - 6544.0
        - 1.94
      - - 6546.4
        - 2.13
      - - 6548.8
        - 2.27
      - - 6551.2
        - 4.04
      - - 6553.6
        - 8.15
      - - 6556.0
        - 13.91
      - - 6558.4
        - 17.7
      - - 6560.8
        - 14.72
      - - 6563.2
        - 10.85
      - - 6565.6
        - 7.61
      - - 6568.0
        - 2.53
      - - 6570.4
        - 1.75
      - - 6572.8
        - 1.19
      - - 6575.2
        - 1.19
      - - 6577.6
        - 1.18
      - - 6580.0
        - 1.69
      - - 6582.4
        - 1.02
      - - 6584.8
        - 1.07
      - - 6587.2
        - 0.25
      - - 6589.6
        - 1.48
      - - 6592.0
        - 0.48
      - - 6594.4
        - 0.88
      - - 6596.8
        - 0.98
      - - 6599.2
        - 1.01
      - - 6601.6
        - 1.57
      - - 6604.0
        - 1.37
      - - 6606.4
        - 1.15
      - - 6608.8
        - 1.83
      - - 6611.2
        - 1.02
      - - 6613.6
        - 0.81
      - - 6616.0
        - 0.96
      - - 6618.4
        - 0.77
      - - 6620.8
        - 0.82
      - - 6623.2
        - 1.35
      - - 6625.6
        - 0.96
      - - 6628.0
        - 0.48
      - - 6630.4
        - 1.05
      - - 6632.8
        - 0.81
      - - 6635.2
        - 1.1
      - - 6637.6
        - 1.55
      - - 6640.0
        - 1.45
      - - 6642.4
        - 0.98
      - - 6644.8
        - 0.99
      - - 6647.2
        - 1.04
      - - 6649.6
        - 1.26
      - - 6652.0
        - 0.71
      - - 6654.4
        - 1.01
      - - 6656.8
        - 0.59
      - - 6659.2
        - 1.23
      - - 6661.6
        - 1.22
      - - 6664.0
        - 0.81
      - - 6666.4
        - 0.8
      - - 6668.8
        - 1.08
      - - 6671.2
        - 0.29
      - - 6673.6
        - 1.63
      - - 6676.0
        - 2.23
      - - 6678.4
        - 2.87
      - - 6680.8
        - 4.75
      - - 6683.2
        - 9.28
      - - 6685.6
        - 19.95
      - - 6688.0
        - 42.11
      - - 6690.4
        - 50.78
      - - 6692.8
        - 36.85
      - - 6695.2
        - 25.62
      - - 6697.6
        - 9.41
      - - 6700.0
        - 3.43
      - - 6702.4
        - 2.61
      - - 6704.8
        - 2.05
      - - 6707.2
        - 0.85
      - - 6709.6
        - 0.55
      - - 6712.0
        - 1.5
      - - 6714.4
        - 1.7
      - - 6716.8
        - 1.22
      - - 6719.2
        - 1.17
      - - 6721.6
        - 0.27
      - - 6724.0
        - 1.21
      - - 6726.4
        - 2.03
      - - 6728.8
        - 1.56
      - - 6731.2
        - 0.83
      - - 6733.6
        - 0.71
      - - 6736.0
        - 1.87
      - - 6738.4
        - 1.84
      - - 6740.8
        - 3.87
      - - 6743.2
        - 6.47
      - - 6745.6
        - 12.03
      - - 6748.0
        - 25.02
      - - 6750.4
        - 61.34
      - - 6752.8
        - 129.84
      - - 6755.2
        - 151.39
      - - 6757.6
        - 104.99
      - - 6760.0
        - 72.64
      - - 6762.4
        - 26.14
      - - 6764.8
        - 10.01
      - - 6767.2
        - 6.12
      - - 6769.6
        - 2.48
      - - 6772.0
        - 1.86
      - - 6774.4
        - 1.06
      - - 6776.8
        - 1.11
      - - 6779.2
        - 0.68
      - - 6781.6
        - 1.42
      - - 6784.0
        - 0.64
      - - 6786.4
        - 0.96
      - - 6788.8
        - 0.83
      - - 6791.2
        - 1.18
      - - 6793.6
        - 0.82
      - - 6796.0
        - 0.73
      - - 6798.4
        - 0.62
      - - 6800.8
        - 0.8
      - - 6803.2
        - 1.06
      - - 6805.6
        - 0.85
      - - 6808.0
        - 1.38
      - - 6810.4
        - 0.41
      - - 6812.8
        - 0.75
      - - 6815.2
        - 1.59
      - - 6817.6
        - 1.24
      - - 6820.0
        - 0.6
      - - 6822.4
        - 0.95
      - - 6824.8
        - 1.16
      - - 6827.2
        - 1.08
      - - 6829.6
        - 0.69
      - - 6832.0
        - 1.22
      - - 6834.4
        - 0.94
      - - 6836.8
        - 0.62
      - - 6839.2
        - 0.97
      - - 6841.6
        - 0.55
      - - 6844.0
        - 0.65
      - - 6846.4
        - 0.76
      - - 6848.8
        - 1.06
reproduce:
  command: python3 findings/code/six-galaxies-extended-line-gas-hendrik/analyze.py
  files:
  - path: findings/code/six-galaxies-extended-line-gas-hendrik/analyze.py
    label: Line excess and line fluxes (needs numpy)
  - path: findings/code/six-galaxies-extended-line-gas-hendrik/catalog.csv
    label: Machine-readable list with photometry
  - path: findings/code/six-galaxies-extended-line-gas-hendrik/spectrum_j0428.csv
    label: DESI spectrum around the main lines
  - path: findings/code/six-galaxies-extended-line-gas-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Legacy Surveys DR11 (DR10 for the i band of two galaxies) and DESI DR1.
credit:
  observed_by: DESI Legacy Imaging Surveys and DESI teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: Legacy Surveys; DESI
  release: DR11, DR10; DESI DR1
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-26'
  sources:
  - Skydex main, by position
  - NED
  - Green Bean list of Schirmer et al. 2013
  - Green-Chile catalog
  - arXiv and OpenAlex search
  result: No description of extended gas was found. J033004.7-163848 is the known radio galaxy PKS 0327-16. J042847.2+002533 is a galaxy in DESI DR1. The others are automatic catalog entries without a redshift. SIMBAD could not be reached.
reported_to: not yet
---

## Plain-language summary
Around these six galaxies, large clouds of gas are glowing, far away from the center. The likely cause is a black hole that lights them up like a floodlight. Light needs a long time to reach such clouds, so they can record how bright the black hole was many thousands of years ago.

## Evidence
- **One filter only.** The gas is bright in r or i, but not in the neighboring filters. Stars do not look like that, strong emission lines do.
- **A spectrum for one of them.** DESI shows [O III] in J042847.2+002533 exactly in the filter with the excess.
- **A second camera.** Pan-STARRS shows the central excess in five of the six (for J2052 in its z filter, whose edge lies near the line). For J0428 the Pan-STARRS signal is weak (2.7 sigma).

## Measured
Flux in nanomaggies within 3 arcsec. The expected flux is interpolated from the two neighboring filters. The length is the connected region above 4 sigma in the excess image.

| Galaxy | Line filter | Flux | Expected | Excess ratio | Sigma | Length (arcsec) |
|---|---|---|---|---|---|---|
| J033004.7-163848 | r | 33.1 | 21.6 | 0.53 | 37 | 13.8 |
| J014237.2-195935 | i | 14.1 | 8.8 | 0.61 | 13 | 11.1 |
| J205242.7-264551 | i | 43.4 | 14.4 | 2.01 | 49 | 8.9 |
| J000648.9-214713 | r | 25.4 | 11.4 | 1.23 | 52 | 9.6 |
| J100307.6-033201 | r | 24.1 | 14.5 | 0.66 | 41 | 8.0 |
| J042847.2+002533 | r | 14.8 | 5.9 | 1.50 | 38 | 6.3 |

Lines of J042847.2+002533 in DESI:

| Line | Flux (1e-17 erg/s/cm²) | Rest equivalent width |
|---|---|---|
| [O II] 3727 | 297 ± 7 | 225 A |
| H-beta | 178 ± 4 | 129 A |
| [O III] 4959 | 466 ± 4 | 256 A |
| [O III] 5007 | 1424 ± 6 | 789 A |
| H-alpha and [N II] | 599 ± 3 | 274 A |

## Inferred
- **Redshifts of the other five** come from the filter pattern, assuming [O III] in the bright filter.
- **Size:** 30 to 70 kpc at these redshifts.
- **Power source:** infrared colors of the nuclei fit active black holes. [O III] is about eight times stronger than H-beta in J0428, which also fits.

## Limits
- Five of the six have no spectrum.
- In the i band, the line could be H-alpha at z about 0.2 instead of [O III]. The clouds would then be smaller.
- Strong star formation is not excluded, especially for J1003 and J0428.
- The faint cloud south of J0428 has no spectrum of its own.

## Confidence
Judgment calls, not computed probabilities.
- **Line emission far outside the nucleus:** high for all six.
- **Lit by an active nucleus:** medium to high.

## Open questions
- **A long-slit spectrum** along the gas would give the redshift and the power source.
- **Is any nucleus fainter today** than the gas requires? That would mean it has faded.

## Reproduce
- `python3 findings/code/six-galaxies-extended-line-gas-hendrik/analyze.py` prints both tables.

## Corrections
- 2026-12-29: the size range is 30 to 70 kpc, not 30 to 90 kpc. It follows from the lengths and redshifts in the table (31, 36, 47, 62, 64 and 68 kpc).
