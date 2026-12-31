---
id: ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik
name: 'OGLE-LMC-ECL-17989 and 06595: double eclipsing stars, one losing its eclipses, one with eclipses growing deeper'
short_description: 'Eclipses of 17989 shrank from 0.25 to about 0.04 mag in 20 years; those of a second pair in 06595 grew'
claim: 'OGLE-LMC-ECL-17989 and OGLE-LMC-ECL-06595 each consist of two eclipsing pairs, and the eclipses change over the years. In 17989 the eclipses of the 0.8685-day pair shrink steadily from about 0.25 mag before 2009 to about 0.04 mag after 2020, while a second pair with 2.909 days eclipses only from about 2010 to 2016. In 06595 the 1.1314-day pair keeps its depth, while the eclipses of the 2.6497-day pair are absent before 2010 and reach 0.13 to 0.15 mag since 2015. Tilting orbits are the likely cause.'
claim_type: discovery
status: candidate
kind: 'double eclipsing stars with precessing orbits'
uat:
- Eclipsing binary stars
- Multiple stars
- Large Magellanic Cloud
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/context.jpg
  figure: findings/assets/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/eclipses-17989.webp
  cutouts:
  - src: findings/assets/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/eclipses-06595.webp
    label: ''
  cutout_label: 'OGLE-LMC-ECL-17989 in the box, SkyMapper survey, north up'
  fov_arcsec: 120
coords:
  ra_deg: 82.7637
  dec_deg: -68.5939
  epoch_mjd: 56000
identifiers:
- 'OGLE-LMC-ECL-17989'
- 'OGLE-LMC-ECL-06595'
summary_rows:
- label: '17989, pair 1 (0.8685 days)'
  value: '0.23 mag in 2001-2009, 0.14 in 2012-2014, 0.04 from 2020'
  dim: 'OGLE, inside the eclipse center'
- label: '17989, pair 2 (2.9095 days)'
  value: '0.02 mag before 2009, 0.09 to 0.15 in 2010-2014, none from 2018'
  dim: 'OGLE'
- label: '06595, pair 1 (1.1314 days)'
  value: '0.27 to 0.35 mag in all time ranges'
  dim: 'check of the measurement'
- label: '06595, pair 2 (2.6497 days)'
  value: '0.00 mag before 2012, 0.14 in 2015-2017, 0.13 from 2020'
  dim: 'OGLE; Gaia also sees the rise'
- label: '06595 position'
  value: 'RA 76.1495, Dec -69.5921'
  dim: 'second star of this entry'
reproduce:
  command: uv run --with numpy python findings/code/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/reproduce.py
  files:
  - path: findings/code/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/reproduce.py
    label: 'Measures the eclipse depth of each pair in several time ranges with the other pair masked'
  - path: findings/code/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/ogle-lmc-ecl-17989.csv
    label: 'OGLE-III and OGLE-IV I-band values, median subtracted'
  - path: findings/code/ogle-lmc-ecl-17989-and-06595-eclipses-that-fade-and-grow-hendrik/ogle-lmc-ecl-06595.csv
    label: 'OGLE-III and OGLE-IV I-band values, median subtracted'
  repo: null
  data_inputs: 'OGLE-III and OGLE-IV catalogs of eclipsing binaries; MACHO light curves; Gaia DR4 epoch photometry'
credit:
  observed_by: 'OGLE; MACHO; Gaia'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), search for changing eclipse depths in double eclipsing stars'
data:
  survey: 'OGLE, MACHO'
  release: 'public light curves, 1992 to 2024'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror'
  - 'OGLE catalogs and remarks'
  - 'Jurysek et al. (2018)'
  - 'Zasche et al. (2019), Zasche and Henzl (2025)'
  result: 'Both stars are cataloged eclipsing binaries. OGLE-LMC-ECL-06595 is listed as double eclipsing in Zasche et al. (2019), with 1.189 days for the second pair; no signal at that period was found in the OGLE-IV data. The second pair of OGLE-LMC-ECL-17989 is not in the OGLE remarks. No report of changing eclipses was found for either star (31 Dec 2026) in the sources listed.'
reported_to: not yet
---

## Plain-language summary

Each of these points of light holds two pairs of stars, and both pairs eclipse. In one star the eclipses are fading away, in the other a second set of eclipses has appeared and grown. This happens when an orbit tilts relative to our line of sight.

## Results

- **OGLE-LMC-ECL-17989.** The first pair loses its eclipses steadily. The average brightness stayed the same, so extra light from another star does not explain it.
- **OGLE-LMC-ECL-06595.** The first pair stays the same through all years. This shows that the measurement is sound and the change belongs to the second pair.

## Discussion

- **Bound or not.** It has not been measured that the pairs of each star belong together.
- **Few values.** OGLE-LMC-ECL-17989 is faint (I = 18.0), and only about 45 values fall into the eclipses of its second pair. From 2018 on only two values per time range lie in the center of the first pair's main eclipse.
- **Different depth scales.** The fitted depths in the figures are somewhat larger than the medians in the table, because the fit follows the shape of the eclipse.
