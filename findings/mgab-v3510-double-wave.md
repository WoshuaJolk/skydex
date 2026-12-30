---
id: mgab-v3510-double-wave
name: Two unequal fades every 101.71 minutes in the cataclysmic variable MGAB-V3510
short_description: ZTF and TESS see a 50.85-minute rhythm. Alternating shallow and deep fades point to twice that period.
claim_type: candidate
claim: I measure a 50.85689-minute signal in ZTF r and find evidence in two TESS sectors for a longer 101.71379-minute waveform in MGAB-V3510.
kind: Cataclysmic variable with a candidate double wave
uat:
- Cataclysmic variable stars
- Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-30'
coords:
  ra_deg: 94.53883425
  dec_deg: 22.13660152
identifiers:
- MGAB-V3510
- Gaia DR4 3376813307997713408
- Gaia DR3 3376813307997713408
- TIC 718601222
- VSX 2214896
summary_rows:
- label: ZTF r
  value: 50.856894 min
  dim: 1,170 measurements over 2,749 days
- label: TESS sectors 71 and 72
  value: 50.849 and 50.854 min
  dim: Strongest peaks in separate searches
- label: Candidate full cycle
  value: 101.713787 min
  dim: Successive fades differ in both TESS sectors
viewer: figure
images:
  survey: auto
  fov_arcsec: 48
  figure_caption: Mean brightness in 32 phase bins. Shading marks the two fades. Brighter is up. Each panel uses the same period and zero point.
  figure: findings/assets/mgab-v3510-double-wave/profile.webp
credit:
  observed_by: ESA Gaia / DPAC, NASA TESS and ZTF
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, TESS and ZTF
  release: Gaia DR4, MAST TESSCut and ZTF public light curves
  usage_rules: Reduced photometry with credits in README.md
known_check:
  date: '2026-12-30'
  sources:
  - VizieR VSX, Gaia DR3 classification and TIC by position
  - Gaia DR4 frequency and variability tables
  - SkyDex index, repository and PR search by name, Gaia and TIC identifiers
  - Local OGLE and van Roestel crossmatches
  result: VSX 2214896 and Gaia DR3 already identify this cataclysmic variable. The VSX period field was blank in the crossmatch. I found no matching report in the records checked. I report the alternating fades and the comparison across surveys.
reported_to: not yet
reproduce:
  command: python3 findings/code/mgab-v3510-double-wave/check.py
  data_inputs: Attached reduced photometry. Python 3, NumPy, SciPy and Astropy. Matplotlib and Pillow for the figure.
  files:
  - path: findings/code/mgab-v3510-double-wave/check.py
    label: Search each series and measure alternating fades
  - path: findings/code/mgab-v3510-double-wave/gaia.csv
    label: Gaia G and available colours
  - path: findings/code/mgab-v3510-double-wave/plot.py
    label: Draw the three profiles
  - path: findings/code/mgab-v3510-double-wave/README.md
    label: Selection, timing, credits and checks
  - path: findings/code/mgab-v3510-double-wave/s1751.csv
    label: TESS s1751 photometry
  - path: findings/code/mgab-v3510-double-wave/s43.csv
    label: TESS s43 photometry
  - path: findings/code/mgab-v3510-double-wave/s44.csv
    label: TESS s44 photometry
  - path: findings/code/mgab-v3510-double-wave/s45.csv
    label: TESS s45 photometry
  - path: findings/code/mgab-v3510-double-wave/s71.csv
    label: TESS s71 photometry
  - path: findings/code/mgab-v3510-double-wave/s72.csv
    label: TESS s72 photometry
  - path: findings/code/mgab-v3510-double-wave/ztf.csv
    label: ZTF green and red measurements with positions as angular offsets
---

## Plain-language summary

MGAB-V3510 fades about every 51 minutes. In two TESS observing runs, every other fade is deeper. That pattern gives us a way to test whether the full cycle takes about 102 minutes.

## Introduction

[VSX 2214896](https://www.aavso.org/vsx/index.php?view=detail.top&oid=2214896) and Gaia DR3 classify this object as a cataclysmic variable. The VSX entry I checked lists no period. I selected Gaia DR4 3376813307997713408 for two deep fades and found a broader, repeating pattern in ground and space observations.

## Methods

My initial search for dips stopped at 18 cycles per day. A sinusoidal search extending to 72 cycles per day recovered a much stronger signal at twice the frequency of the 102-minute candidate. I doubled the period measured in ZTF red light and tested whether the two halves of the resulting profile differ in TESS. I used the red data to set the direction of the difference before measuring it in TESS.

## Results

| Data | Measurements | Strongest period (min) |
| --- | ---: | ---: |
| ZTF r | 1,170 | 50.856894 |
| TESS 71 | 9,373 | 50.849187 |
| TESS 72 | 9,045 | 50.854229 |

At **101.713787 minutes**, the second fade is deeper in both TESS profiles. The fitted contrast between opposite phases is 0.142 in sector 71 and 0.222 in sector 72, in units of the scatter of each light curve. Resampling whole days gives 95% intervals of 0.091–0.196 and 0.159–0.282. The same side is fainter in each half of both sectors.

One day contributes 752 of the 1,170 red measurements. Removing it moves the strongest red peak to 52.72 minutes, close to a daily alias. The red contrast alone has an interval that includes zero. The strongest peaks in TESS 43–45 and 1751, Gaia G and ZTF g also differ from 50.86 minutes.

## Discussion

Two unequal dips could reflect a changing view of the accretion flow. The 101.71-minute cycle is a candidate photometric repeat time. Spectra covering several cycles could show whether the orbital motion follows that longer period. Neither the two deep Gaia visits nor the blended TESS flux alone establishes a pair of eclipses.
