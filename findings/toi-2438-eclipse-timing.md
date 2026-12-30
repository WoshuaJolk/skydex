---
id: toi-2438-eclipse-timing
name: 1 eclipsing white dwarf candidate in a close pair with a 46.62-hour cycle
short_description: Which star fades in TOI-2438? Gaia resolves the pair 2.35 arcsec apart. TESS distinguishes two competing periods.
claim_type: candidate
claim: In three deep fades of TOI-2438, EC 04310-3259 dims by 1.29–1.46 mag while its brighter neighbour stays within 0.007 mag of its median. Five TESS sectors favour the 46.62-hour TOI period over the 49.19-hour Gaia binary solution.
kind: Eclipsing white dwarf candidate in a common proper motion pair
uat:
- Eclipsing binary stars
- Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-30'
coords:
  ra_deg: 68.22691158
  dec_deg: -32.8870945
identifiers:
- Gaia DR4 4871521270570577152
- Gaia DR3 4871521270570577152
- EC 04310-3259
- TIC 686072378
- TOI-2438.01
- GALEX J043254.4-325314
summary_rows:
- label: Fading star
  value: EC 04310-3259
  dim: G faded by 1.29, 1.46 and 1.38 mag
- label: Brighter neighbour
  value: TIC 170749928
  dim: Three Gaia measurements within 0.04 seconds of the fades
- label: Eclipse cycle
  value: 46.62377 hours
  dim: TESS sectors 32, 98, 106, 107 and 108
viewer: figure
images:
  survey: auto
  fov_arcsec: 35
  figure_caption: TESS at the two proposed periods and Gaia measurements of the two stars. Only EC 04310-3259 shows the deep fades.
  figure: findings/assets/toi-2438-eclipse-timing/profiles.webp
credit:
  observed_by: ESA Gaia / DPAC and NASA TESS
  measured_by: Xinghang Yu (Tianjin University)
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and TESS
  release: Gaia DR3 and DR4, MAST TESSCut and NASA Exoplanet Archive TOI table
  usage_rules: Reduced photometry with credits in README.md
known_check:
  date: '2026-12-30'
  sources:
  - SIMBAD EC 04310-3259 and identifiers within 10 arcsec
  - VSX 10847783
  - NASA Exoplanet Archive TOI-2438.01
  - Gaia DR3 and DR4 variability tables
  - SkyDex findings and pull requests by Gaia and TIC IDs
  result: TOI-2438.01 already gives the 1.9426-day period and is flagged as a planet false positive. I compare this period with the Gaia eclipsing-binary fit and test both stars during the fades.
reported_to: not yet
reproduce:
  command: python3 findings/code/toi-2438-eclipse-timing/check.py
  data_inputs: Attached reduced photometry. Python 3, NumPy, Astropy and SciPy. Use Matplotlib and Pillow for the figure.
  files:
  - path: findings/code/toi-2438-eclipse-timing/4871_s106.csv
    label: Gaia 4871, TESS sector 106
  - path: findings/code/toi-2438-eclipse-timing/4871_s107.csv
    label: Gaia 4871, TESS sector 107
  - path: findings/code/toi-2438-eclipse-timing/4871_s108.csv
    label: Gaia 4871, TESS sector 108
  - path: findings/code/toi-2438-eclipse-timing/4871_s32.csv
    label: Gaia 4871, TESS sector 32
  - path: findings/code/toi-2438-eclipse-timing/4871_s98.csv
    label: Gaia 4871, TESS sector 98
  - path: findings/code/toi-2438-eclipse-timing/4871_s98b.csv
    label: Gaia 4871, TESS sector 98 (second part)
  - path: findings/code/toi-2438-eclipse-timing/catalog.csv
    label: Gaia IDs, positions, eclipse windows and timing solutions
  - path: findings/code/toi-2438-eclipse-timing/check.py
    label: Repeat each sector search and compare with Gaia
  - path: findings/code/toi-2438-eclipse-timing/companion.csv
    label: Gaia G time series of the 2.35 arcsec neighbour
  - path: findings/code/toi-2438-eclipse-timing/gaia.csv
    label: Gaia DR4 G photometry
  - path: findings/code/toi-2438-eclipse-timing/neighbours.csv
    label: Gaia measurements of nearby stars during the fades
  - path: findings/code/toi-2438-eclipse-timing/plot.py
    label: Rebuild the eclipse profiles
  - path: findings/code/toi-2438-eclipse-timing/README.md
    label: Survey credits, selection and timing conventions
---

## Plain-language summary

Two stars separated by just 2.35 arcseconds fall in the same TESS pixel. Gaia saw the fainter white dwarf candidate lose more than two thirds of its light three times while its brighter neighbour held steady.

## Introduction

The [TESS Objects of Interest catalogue](https://exoplanetarchive.ipac.caltech.edu/overview/TOI-2438) recorded a 1.9426003-day signal in TIC 686072378 in 2021 and marks it as a planet false positive. [SIMBAD](https://simbad.cds.unistra.fr/simbad/sim-id?Ident=EC%2004310-3259) identifies this star as EC 04310-3259. [VSX](https://www.aavso.org/vsx/index.php?view=detail.top&oid=10847783) lists a possible eclipsing nova-like system. The Gaia DR4 eclipsing-binary fit gives 49.19276 hours, about 2.57 hours longer than the TESS signal.

## Methods

I searched each sector independently for recurring dips and fitted the five sets of eclipse times together using TESS alone. At the Gaia catalogue period, I let the phase and duration vary in each sector. I then compared Gaia G measurements of both stars taken less than 0.04 seconds apart.

## Results

| Gaia DR4 source | First fade (mag) | Second | Third |
| --- | ---: | ---: | ---: |
| 4871521270570577152, EC 04310-3259 | 1.288 | 1.455 | 1.379 |
| 4871521270570577024, TIC 170749928 | −0.002 | +0.002 | +0.006 |

All five TESS searches peak at 46.60–46.65 hours. The fitted depth divided by its formal error ranges from 34 to 46 near this peak and from 4 to 7 at 49.19 hours. The joint TESS cycle is **46.62377 hours**. The three Gaia fades fall 11.6, 18.4 and 18.1 minutes after the predicted centres, toward the trailing edge of the 37.7-minute fitted window.

## Discussion

The two trial frequencies sum to 1.00264 cycles per day, close to the sidereal-day frequency. Sparse Gaia timing admits both solutions. TESS strongly favours the earlier TOI clock, while the resolved Gaia visits identify the fading component. The two sources also have similar parallaxes and proper motions. Spectra during eclipse could test which component of the light disappears and whether accretion contributes.
