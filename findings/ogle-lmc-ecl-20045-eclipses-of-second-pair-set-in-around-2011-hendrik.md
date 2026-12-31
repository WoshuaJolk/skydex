---
id: ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik
name: 'OGLE-LMC-ECL-20045: second star pair began to eclipse around 2011 and now dims the system by a quarter'
short_description: 'No eclipses of the 5.66-day pair from 1993 to 2009, then deeper every year; the 1.04-day pair changes too'
claim: 'OGLE-LMC-ECL-20045 is a known doubly eclipsing star in the star group LH 89. Pair B (5.659 days) showed no eclipses from 1993 to 2009: at most 4 percent of the depth of 2015 to 2024. They set in around 2011 and reached 0.31 mag in 2022 to 2024. Pair A (1.0397 days) has grown from about a third of its present depth since 1993. Both orbits are probably tipping because the pairs orbit each other. The mutual orbit has not been measured directly.'
claim_type: discovery
status: candidate
kind: 'doubly eclipsing system with changing inclinations'
uat:
- Eclipsing binary stars
- Multiple stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/context.jpg
  figure: findings/assets/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/eclipses.webp
  cutout_label: 'The star in the box, Digitized Sky Survey, north up'
  fov_arcsec: 120
coords:
  ra_deg: 83.9182
  dec_deg: -69.0254
  epoch_mjd: 60310
identifiers:
- 'OGLE-LMC-ECL-20045'
- 'MACHO 82.9013.34'
summary_rows:
- label: 'pair B, period'
  value: '5.6593 days'
  dim: '2.83 days if both eclipses are the same one'
- label: 'pair B, median depth'
  value: 'below 0.015 mag until 2009; 0.02, 0.07, 0.12, 0.20, 0.31 mag'
  dim: '2010-12, 2012-14, 2014-16, 2016-18, 2022-24'
- label: 'pair A, period'
  value: '1.03968 days'
  dim: ''
- label: 'pair A, depth'
  value: '32 to 34 % in 1993, 71 % in 2004, 96 +- 5 % in 2023'
  dim: 'of the depth in 2015 to 2024'
- label: 'Gaia DR4'
  value: '0.13 mag in 2015, 0.28 mag in 2019'
  dim: 'pair B, measured by the search'
reproduce:
  command: uv run --with numpy python findings/code/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/reproduce.py
  files:
  - path: findings/code/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/reproduce.py
    label: 'Measures the eclipse depth of both pairs in each block of years'
  - path: findings/code/ogle-lmc-ecl-20045-eclipses-of-second-pair-set-in-around-2011-hendrik/lightcurve.csv
    label: 'MACHO and OGLE brightness values, median of each data set subtracted'
  repo: null
  data_inputs: 'MACHO light curves (HATS copy at data.lsdb.io); OGLE-III and OGLE-IV catalogs of variable stars; Gaia DR4'
credit:
  observed_by: 'MACHO; OGLE'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), search for stars whose eclipses should change'
data:
  survey: 'MACHO, OGLE'
  release: 'public light curves, 1992 to 2024'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror'
  - 'VizieR mirror'
  - 'OpenAlex, arXiv and Zenodo'
  result: 'OGLE-IV marks the star as double eclipsing. No report of changing depths was found (31 Dec 2026) in the OGLE-III and OGLE-IV catalogs with their remarks, Jurysek et al. 2018, SIMBAD (mirror), arXiv, OpenAlex, Zenodo or Skydex. Closest earlier cases: Hong et al. (2018, PASP 130, 054204) reported inclination changes in both pairs of OGLE-LMC-ECL-15674; only the abstract and a review were read. Zasche et al. (2025, MNRAS 539, 1015) describe three systems with one changing pair, and TIC 329089161 (Zenodo 25709744, not refereed) shows deepening eclipses in both pairs.'
reported_to: not yet
---

## Plain-language summary

Two close pairs of stars shine here as one point. For almost twenty years only one pair showed eclipses. Then the second pair tipped into our line of sight. Its stars now cover each other a little more every year.

## Results

- **A clear start.** MACHO and OGLE-III together cover 1992 to 2009 without a sign of the 5.66-day eclipses.
- **Steady growth.** The depth increases in every block of years since 2010. Gaia sees the same independently.
- **Pair A changes too.** Its eclipses are about three times as deep as in 1993.

## Discussion

- **Mutual orbit.** It is likely but not measured.
- **Next years.** The eclipses should first deepen further, then level off when the orbit is edge-on.
