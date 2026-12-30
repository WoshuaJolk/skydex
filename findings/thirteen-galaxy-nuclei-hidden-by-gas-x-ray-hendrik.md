---
id: thirteen-galaxy-nuclei-hidden-by-gas-x-ray-hendrik
name: Thirteen galaxy nuclei temporarily hidden by gas in X-rays
short_description: Active galaxies whose soft X-rays collapsed or came back while the hard X-rays changed much less
batch_count: 13
claim: In thirteen active galaxies the soft X-ray light collapsed or came back between XMM-Newton, Chandra or Swift observations, while the hard X-rays changed much less. This is what a gas cloud passing in front of the black hole would do. The best case, J0046+0907 (redshift 0.238), was covered in July 2021 and January 2023 and uncovered in July 2023, while its visible and infrared light stayed the same. We found no earlier report of these events.
claim_type: archival candidate
status: candidate
kind: agn-behavior
uat:
- Active galactic nuclei
- X-ray active galactic nuclei
- Seyfert galaxies
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/thirteen-galaxy-nuclei-hidden-by-gas-x-ray-hendrik/spectra.webp
  cutouts:
  - src: findings/assets/thirteen-galaxy-nuclei-hidden-by-gas-x-ray-hendrik/spectra.webp
    label: X-ray spectra, uncovered and covered
  - src: findings/assets/thirteen-galaxy-nuclei-hidden-by-gas-x-ray-hendrik/j0046-soft.webp
    label: J0046+0907 in soft X-rays in 2021, January 2023 and July 2023
  - src: findings/assets/thirteen-galaxy-nuclei-hidden-by-gas-x-ray-hendrik/galaxies.webp
    label: 'Legacy Surveys: J0046 and J1155 (top), J1533 and J0047 (bottom)'
  cutout_label: XMM-Newton, Chandra, Swift
  crosshair: false
  survey: auto
coords:
  ra_deg: 11.5335
  dec_deg: 9.1226
  epoch_mjd: 60126.0
identifiers:
- SDSS J004607.97+090720.9
- XWAS J004727.3-204723
- PGC 139725
- XBS J113128.6-195903
- SDSS J153304.06+302508.7
- WISEA J025142.74-050825.1
- WISEA J171632.44+423157.1
- PGC 3096527
- J1149+2222
- ESO 424-12
- SDSS J114755.07+090228.8
- SDSS J152139.66+033729.2
- J1420+5258
summary_rows:
- label: J0046+0907
  value: covered July 2021 and January 2023, uncovered July 2023
  dim: 11.5335 +9.1226, redshift 0.238
- label: J0047-2047
  value: uncovered 2009 and 2014, covered December 2019 and January 2020
  dim: 11.8639 -20.7896, redshift 0.371
- label: J1155+2327
  value: uncovered 2007, covered December 2008
  dim: 178.8993 +23.4565, redshift 0.136
- label: J1131-1959
  value: uncovered 2001, covered July 2020
  dim: 172.8685 -19.9841, redshift 0.363
- label: J1533+3025
  value: uncovered 2002, covered August 2010, uncovered 2024
  dim: 233.2670 +30.4191, redshift 0.227
- label: J0251-0508
  value: covered January 2023, uncovered July 2023
  dim: 42.9283 -5.1401, redshift unknown
- label: J1716+4231
  value: covered August 2018, uncovered September 2020
  dim: 259.1354 +42.5324, redshift unknown
- label: J1702+3411
  value: uncovered 2003, covered 2007 and 2014
  dim: 255.6091 +34.1882, redshift 0.105
- label: J1149+2222
  value: uncovered 2014, covered January and February 2015, uncovered 2019
  dim: 177.3912 +22.3742, redshift 0.554
- label: ESO 424-12
  value: uncovered 2008, covered 2012 and since 2021
  dim: 85.8879 -27.6514, redshift 0.010
- label: J1147+0902
  value: uncovered 2010, covered from 2014 at the latest to July 2025
  dim: 176.9795 +9.0413, redshift 0.069
- label: J1521+0337
  value: uncovered 2010, covered December 2013, uncovered 2020
  dim: 230.4152 +3.6248, redshift 0.126
- label: J1420+5258
  value: covered 2005, uncovered since December 2007
  dim: 215.1982 +52.9686, redshift about 0.20
viewer_data:
  export_pill: XMM-Newton
  plot:
    mode: scatter
    x_label: Energy (keV), J0046+0907
    y_label: Counts per ks and keV
    series:
    - label: 2021-07-15, covered
      color: '#9b948a'
      points:
      - - 0.39
        - 1.996
      - - 0.49
        - 2.725
      - - 0.61
        - 1.047
      - - 0.77
        - 1.617
      - - 0.96
        - 1.129
      - - 1.2
        - 1.665
      - - 1.5
        - 2.23
      - - 1.87
        - 2.155
      - - 2.34
        - 1.498
      - - 2.93
        - 1.6
      - - 3.66
        - 1.682
      - - 4.58
        - 1.434
      - - 5.72
        - 0.841
      - - 7.15
        - 0.167
    - label: 2023-01-13, covered
      color: '#6f8f6b'
      points:
      - - 0.39
        - 2.203
      - - 0.49
        - 2.165
      - - 0.61
        - 1.119
      - - 0.77
        - 1.283
      - - 0.96
        - 1.507
      - - 1.2
        - 2.095
      - - 1.5
        - 3.061
      - - 1.87
        - 2.585
      - - 2.34
        - 1.93
      - - 2.93
        - 1.896
      - - 3.66
        - 1.568
      - - 4.58
        - 1.224
      - - 5.72
        - 0.551
      - - 7.15
        - 0.163
    - label: 2023-07-01, uncovered
      color: '#e08a3c'
      points:
      - - 0.39
        - 18.488
      - - 0.49
        - 21.233
      - - 0.61
        - 8.7
      - - 0.77
        - 7.716
      - - 0.96
        - 11.875
      - - 1.2
        - 13.636
      - - 1.5
        - 14.523
      - - 1.87
        - 8.779
      - - 2.34
        - 4.498
      - - 2.93
        - 3.65
      - - 3.66
        - 2.572
      - - 4.58
        - 1.694
      - - 5.72
        - 0.789
      - - 7.15
        - 0.23
reproduce:
  command: python3 findings/code/thirteen-galaxy-nuclei-hidden-by-gas-x-ray-hendrik/compare.py
  files:
  - path: findings/code/thirteen-galaxy-nuclei-hidden-by-gas-x-ray-hendrik/compare.py
    label: Soft and hard rates per state
  - path: findings/code/thirteen-galaxy-nuclei-hidden-by-gas-x-ray-hendrik/counts.csv
    label: Photon counts per energy bin and observation
  repo: null
  data_inputs: Public XMM-Newton, Chandra and Swift event lists, observation numbers in counts.csv.
credit:
  observed_by: ESA XMM-Newton, NASA Chandra, NASA Swift
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event lists
  found_by: Hendrik (@Ginandstocks) with Claude, by comparing 355,996 XMM-Newton, 199,527 Chandra and 23,346 Swift sources seen more than once
data:
  survey: XMM-Newton, Chandra, Swift
  release: public archives
  usage_rules: public data; small extracts only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main and pull requests, by position
  - NED
  - OpenAlex full text, by names
  - Zenodo
  - arXiv
  result: No report of covering events found for the thirteen. The thick gas in front of ESO 424-12 in 2012 is published, the change is not, as far as we could find. J1155+2327 is on a 2017 list of sources with variable X-ray spectra (arXiv 1612.08414). Another source of our search, SDSS J151106.42+054122.9, was left out because arXiv 2506.04457 already lists it with variable absorption. SIMBAD could not be checked.
reported_to: not yet
---

## Plain-language summary
Matter falling into a black hole shines in X-rays. Gas in front of it swallows the soft part of this light and lets most of the hard part through. In these thirteen galaxies the soft light was gone in some years and there in others. Clouds near the black holes probably moved in front of them and away again.

## Evidence
- **Soft light changes more than hard light.** Counted again from the event lists, see the output below. Soft is about 0.35 to 1.3 keV, hard about 2.6 to 8 keV.
- **Gas column.** Fits of all cameras give 8.0e22 atoms per cm2 for J0046+0907 in 2021, 3.9e22 in January 2023 and none in July 2023. The absorption model fits far better than a change of brightness alone (statistic lower by 2053).
- **J0046+0907 did not switch off.** Its visible light (g = 16.55) was the same in January and September 2023, the infrared light too. Sixteen other sources in the field stayed constant on average.
- **J0047-2047 was also seen by Swift.** The soft light vanished between September and November 2019 and was back after May 2020.
- **J1149+2222 came back.** Chandra saw it uncovered in February 2014 and covered in January and February 2015. XMM-Newton found it uncovered again in December 2019. The infrared light stayed the same.
- **ESO 424-12 keeps changing.** Fits give less than 0.3e22 atoms per cm2 in 2008, about 41e22 in June 2012, 3e22 in July 2021 and about 13e22 in January 2025.
- **J1131-1959 started quickly.** eROSITA still saw soft photons on 10 and 11 June 2020, XMM-Newton found it covered on 2 July.

Output of compare.py:
- J0046+0907 2021-07-15 covered: soft 1.58 +- 0.12, hard 5.24 +- 0.21 counts/ks, soft 12 %, hard 69 % of the brightest uncovered state
- J0046+0907 2023-01-13 covered: soft 1.69 +- 0.12, hard 4.75 +- 0.19 counts/ks, soft 13 %, hard 62 % of the brightest uncovered state
- J0046+0907 2023-07-01 uncovered: soft 12.66 +- 0.32, hard 7.62 +- 0.25 counts/ks, soft 100 %, hard 100 % of the brightest uncovered state
- J0047-2047 2009-12-27 uncovered: soft 4.12 +- 0.27, hard 1.24 +- 0.17 counts/ks, soft 59 %, hard 68 % of the brightest uncovered state
- J0047-2047 2014-07-01 uncovered: soft 6.97 +- 0.34, hard 1.82 +- 0.18 counts/ks, soft 100 %, hard 100 % of the brightest uncovered state
- J0047-2047 2019-12-03 covered: soft 0.68 +- 0.07, hard 0.83 +- 0.08 counts/ks, soft 10 %, hard 46 % of the brightest uncovered state
- J1155+2327 2007-11-25 uncovered: soft 28.15 +- 0.58, hard 9.43 +- 0.34 counts/ks, soft 100 %, hard 100 % of the brightest uncovered state
- J1155+2327 2008-12-04 covered: soft 1.35 +- 0.13, hard 2.30 +- 0.16 counts/ks, soft 5 %, hard 24 % of the brightest uncovered state
- J1131-1959 2001-07-01 uncovered: soft 6.23 +- 0.51, hard 0.78 +- 0.20 counts/ks, soft 100 %, hard 100 % of the brightest uncovered state
- J1131-1959 2020-07-02 covered: soft 1.00 +- 0.23, hard 1.44 +- 0.28 counts/ks, soft 16 %, hard 184 % of the brightest uncovered state
- J1533+3025 2002-07-08 uncovered: soft 10.03 +- 0.64, hard 1.52 +- 0.27 counts/ks, soft 100 %, hard 100 % of the brightest uncovered state
- J1533+3025 2010-08-04 covered: soft 0.32 +- 0.11, hard 1.05 +- 0.16 counts/ks, soft 3 %, hard 69 % of the brightest uncovered state
- J1533+3025 2024-01-21 uncovered: soft 8.21 +- 0.19, hard 2.30 +- 0.11 counts/ks, soft 82 %, hard 151 % of the brightest uncovered state
- J0251-0508 2023-01-15 covered: soft 1.20 +- 0.12, hard 1.22 +- 0.13 counts/ks, soft 14 %, hard 55 % of the brightest uncovered state
- J0251-0508 2023-07-25 uncovered: soft 8.30 +- 0.27, hard 2.20 +- 0.15 counts/ks, soft 100 %, hard 100 % of the brightest uncovered state
- J1716+4231 2018-08-13 covered: soft 1.87 +- 0.18, hard 2.45 +- 0.21 counts/ks, soft 21 %, hard 64 % of the brightest uncovered state
- J1716+4231 2020-09-12 uncovered: soft 8.77 +- 0.39, hard 3.83 +- 0.26 counts/ks, soft 100 %, hard 100 % of the brightest uncovered state
- J1702+3411 2003-10-10 uncovered: soft 79.39 +- 1.18, hard 33.12 +- 0.77 counts/ks, soft 100 %, hard 100 % of the brightest uncovered state
- J1702+3411 2007-07-27 covered: soft 4.15 +- 0.94, hard 11.17 +- 1.51 counts/ks, soft 5 %, hard 34 % of the brightest uncovered state
- J1149+2222 2014-02-05 uncovered: soft 2.20 +- 0.17, hard 1.78 +- 0.15 counts/ks, soft 100 %, hard 100 % of the brightest uncovered state
- J1149+2222 2015-01-17 and 2015-02-18 covered: soft 0.11 +- 0.04, hard 1.20 +- 0.10 counts/ks, soft 5 %, hard 67 % of the brightest uncovered state
- ESO 424-12 2008-03-18 uncovered: soft 28.75 +- 3.08, hard 29.59 +- 3.11 counts/ks, soft 100 %, hard 100 % of the brightest uncovered state
- ESO 424-12 2021-07-30 covered: soft 5.19 +- 0.99, hard 33.10 +- 2.45 counts/ks, soft 18 %, hard 112 % of the brightest uncovered state
- J1147+0902 2010-07-02 uncovered: soft 67.62 +- 2.74, hard 34.86 +- 1.97 counts/ks, soft 100 %, hard 100 % of the brightest uncovered state
- J1147+0902 2022-05-06 covered: soft 5.62 +- 1.00, hard 12.97 +- 1.49 counts/ks, soft 8 %, hard 37 % of the brightest uncovered state
- J1521+0337 2010-09-24 uncovered: soft 47.20 +- 2.25, hard 17.00 +- 1.35 counts/ks, soft 100 %, hard 100 % of the brightest uncovered state
- J1521+0337 2013-12-22 covered: soft 4.75 +- 1.86, hard 13.92 +- 2.94 counts/ks, soft 10 %, hard 82 % of the brightest uncovered state
- J1521+0337 2020-09-21 and 2020-09-24 uncovered: soft 35.37 +- 4.27, hard 14.31 +- 2.74 counts/ks, soft 75 %, hard 84 % of the brightest uncovered state
- J1420+5258 2005-03-24 and 2005-09-28 covered: soft 0.38 +- 0.07, hard 1.51 +- 0.13 counts/ks, soft 20 %, hard 68 % of the brightest uncovered state
- J1420+5258 2008-06-05 uncovered: soft 1.91 +- 0.22, hard 2.23 +- 0.24 counts/ks, soft 100 %, hard 100 % of the brightest uncovered state

## Limits
- In J1155+2327, J0251-0508, J1702+3411 and J1147+0902 the hard light dropped strongly as well. These nuclei probably also became fainter themselves.
- J1131-1959 and J1533+3025 have only about 210 and 250 photons in the covered state.
- For J1533+3025 a change of the spectral slope fits slightly better than absorption.
- J0251-0508 has two galaxies or nuclei close together. Which one emits the X-rays is open.
- J0251-0508 and J1716+4231 have no known redshift. The redshift of J1420+5258 is uncertain.
- In J1147+0902 the ultraviolet light faded as well. Dust or a real fading may contribute.
- J1521+0337 has only 41 photons and J1702+3411 about 100 in the covered state shown here.
- Chandra lost sensitivity to soft X-rays over the years. In J1420+5258 the covered state is the earlier one, so this cannot cause the change. In J1149+2222 less than a year lies between the states.

## Confidence
- **The soft X-rays really changed:** very high for all thirteen.
- **Gas in front is the cause:** very high for J0046+0907, J0047-2047, J1155+2327, J1702+3411, J1149+2222 and ESO 424-12, high for the other seven.

## What would help now
A new X-ray observation of each, above all J0046+0907, to see whether the clouds return.
