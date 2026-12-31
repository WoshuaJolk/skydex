---
id: ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik
name: 'OGLE-LMC-ECL-03906 and 28161: double eclipsing stars whose eclipses appear and vanish within decades'
short_description: 'In one star the eclipses of both pairs come and go, in the other those of one pair'
claim: 'In OGLE-LMC-ECL-03906 the eclipses of both pairs change strongly. Pair B (9.928 days) was deepest around 2001 and shows no eclipses from 2016. Pair A (10.636 days) shows none in the 1990s, about 0.17 mag around 2013 and hardly any since 2016. In OGLE-LMC-ECL-28161 the first pair (1.0336 days) keeps its depth, while the eclipses of the second (3.0335 days) reach about 0.15 mag in 2012 and are absent from late 2014 to 2018. Orbits that tilt through the pull of the other pair are the likely cause.'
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
  cutout: findings/assets/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/context.jpg
  figure: findings/assets/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/eclipses-03906.webp
  cutouts:
  - src: findings/assets/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/eclipses-28161.webp
    label: ''
  cutout_label: 'OGLE-LMC-ECL-03906 in the box, SkyMapper survey, north up'
  fov_arcsec: 120
coords:
  ra_deg: 74.415284
  dec_deg: -69.13137
  epoch_mjd: 56000
identifiers:
- 'OGLE-LMC-ECL-03906'
- 'OGLE-LMC-ECL-28161'
- 'Gaia DR4 4655278222856737024'
- 'Gaia DR4 4662281355975897344'
summary_rows:
- label: '03906, pair B (9.928 days)'
  value: 'median 0.16 mag in 2001-2002, 0.03 in 2010-2011, 0.00 from 2016'
  dim: 'OGLE, inside the eclipse center'
- label: '03906, pair A (10.636 days)'
  value: '-0.01 mag in 2001-2002, about 0.10 in 2012-2015, 0.01 from 2016'
  dim: 'OGLE'
- label: '03906 in the 1990s'
  value: 'pair B 0.05 to 0.14 mag, pair A not detected'
  dim: 'MACHO'
- label: '28161, pair 1 (1.0336 days)'
  value: '0.15 to 0.16 mag in all four time ranges'
  dim: 'check of the measurement'
- label: '28161, pair 2 (3.0335 days)'
  value: '0.14 mag in 2011-2013, 0.00 from late 2014 to 2018'
  dim: 'OGLE'
- label: '28161 position'
  value: 'RA 74.73515, Dec -66.02153'
  dim: 'second star of this entry'
reproduce:
  command: uv run --with numpy python findings/code/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/reproduce.py
  files:
  - path: findings/code/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/reproduce.py
    label: 'Measures the eclipse depth of each pair in several time ranges with the other pair masked'
  - path: findings/code/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/ogle-lmc-ecl-03906.csv
    label: 'OGLE-III and OGLE-IV I-band values, median subtracted'
  - path: findings/code/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/ogle-lmc-ecl-28161.csv
    label: 'OGLE-IV I-band values, median subtracted'
  - path: findings/code/ogle-lmc-ecl-03906-and-28161-pairs-with-vanishing-eclipses-hendrik/depth_history_03906.csv
    label: 'Fitted eclipse depths from MACHO and OGLE with free phase'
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
  - 'VizieR mirror'
  - 'OpenAlex, arXiv and Zenodo'
  result: 'Both stars are cataloged as double eclipsing: OGLE-LMC-ECL-03906 in Zasche et al. (2019) and OGLE-LMC-ECL-28161 in the OGLE-IV remarks. No report of changing or vanishing eclipses was found (31 Dec 2026) in these sources, Jurysek et al. (2018) on tipping orbits in the Magellanic Clouds, SIMBAD (mirror), arXiv, OpenAlex or Skydex. Related: OGLE-LMC-ECL-12857 on Skydex, where both pairs change, and three systems by Zasche and Henzl (2025), where one pair does.'
reported_to: not yet
---

## Plain-language summary

In each of these two points of light sit two pairs of stars, and both pairs eclipse. Over the years some of the eclipses appear and vanish again. This happens when an orbit tilts out of our line of sight. The two pairs probably pull on each other.

## Results

- **OGLE-LMC-ECL-03906.** One pair fades out while the other grows, then both nearly stop. The change is steady over 32 years.
- **OGLE-LMC-ECL-28161.** The first pair keeps its depth in every time range. This shows that the measurement is sound and the change belongs to the second pair.
- **Not a wrong period.** The search fitted the phase freely in each time range, and the eclipses are still missing.

## Discussion

- **Bound or not.** It has not been measured that the pairs of each star belong together. Two separate triple stars in the same line of sight are possible.
- **Few late values.** Since 2018 only five to nine values of OGLE-LMC-ECL-03906 fall into the expected eclipses.
- **Possible return.** The second pair of OGLE-LMC-ECL-28161 may show weak eclipses again since 2020. This does not beat a random test.
- **Neighbor.** OGLE-LMC-ECL-28161 has a bright neighbor 2.9 arcsec away that shows neither period in Gaia data.
