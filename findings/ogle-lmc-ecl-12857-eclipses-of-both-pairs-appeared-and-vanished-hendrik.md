---
id: ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik
name: 'OGLE-LMC-ECL-12857: the eclipses of both star pairs appeared in the 1990s and had almost vanished by 2023'
short_description: 'Doubly eclipsing system in the LMC; both orbits tip in and out of eclipse within 30 years (MACHO, OGLE)'
claim: 'OGLE-LMC-ECL-12857 is a known doubly eclipsing star with periods of 2.0827 days (pair A) and 1.8254 days (pair B). Over 30 years the eclipses of both pairs came and went. In 1993 pair A had 0 to 3 percent of its later depth and pair B about 15 percent. Full depth was reached between 1999 and 2003. In 2022 to 2024 pair A was down to 33 percent and pair B to 2 +- 3 percent. The most likely cause is that both orbits tip because the pairs orbit each other. That mutual orbit has not been measured directly.'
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
  cutout: findings/assets/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/context.jpg
  figure: findings/assets/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/eclipses.webp
  cutout_label: 'The star in the box, Digitized Sky Survey, north up'
  fov_arcsec: 120
coords:
  ra_deg: 79.93
  dec_deg: -68.647
  epoch_mjd: 60310
identifiers:
- 'OGLE-LMC-ECL-12857'
- 'MACHO 3.6356.70'
summary_rows:
- label: 'pair A'
  value: '2.08270 days, full depth 0.17 mag (I)'
  dim: 'both eclipses about equally deep'
- label: 'pair B'
  value: '1.82543 days, full depth 0.13 mag (I)'
  dim: 'both eclipses about equally deep'
- label: 'depth in 1993'
  value: 'A 0 to 3 %, B 14 to 17 %'
  dim: 'MACHO red and blue, each with errors of 3 to 4 %'
- label: 'depth in 1999'
  value: 'A 54 to 60 %, B 59 to 64 %'
  dim: 'MACHO red and blue'
- label: 'depth in 2001 to 2012'
  value: '100 %'
  dim: 'OGLE-III and OGLE-IV, reference'
- label: 'depth in 2018'
  value: 'A 94 +- 2 %, B 40 +- 3 %'
  dim: 'OGLE-IV'
- label: 'depth in 2022 to 2024'
  value: 'A 33 +- 3 %, B 2 +- 3 %'
  dim: 'OGLE-IV, 84 values'
reproduce:
  command: uv run --with numpy python findings/code/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/reproduce.py
  files:
  - path: findings/code/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/reproduce.py
    label: 'Measures the eclipse depth of both pairs in each block of years'
  - path: findings/code/ogle-lmc-ecl-12857-eclipses-of-both-pairs-appeared-and-vanished-hendrik/lightcurve.csv
    label: 'MACHO and OGLE brightness values, median of each data set subtracted'
  repo: null
  data_inputs: 'MACHO light curves (HATS copy at data.lsdb.io); OGLE-III and OGLE-IV catalogs of variable stars'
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
  result: 'The double eclipses have been known since 2011 (Graczyk et al. 2011; Zasche et al. 2019). No report of changing depths was found for this star (31 Dec 2026) in the OGLE-III and OGLE-IV catalogs with their remarks, Jurysek et al. 2018, SIMBAD (mirror), arXiv, OpenAlex, Zenodo or Skydex. Closest earlier cases: Hong et al. (2018, PASP 130, 054204) reported inclination changes in both pairs of OGLE-LMC-ECL-15674; only the abstract and a review were read. Zasche et al. (2025, MNRAS 539, 1015) describe three systems with one changing pair, and TIC 329089161 (Zenodo 25709744, not refereed) shows deepening eclipses in both pairs. No system was found in which the eclipses of both pairs appear and vanish.'
reported_to: not yet
---

## Plain-language summary

Four stars sit here in two close pairs. In each pair one star passes in front of the other, but only while its orbit lies edge-on to us. Both orbits have tipped into view and out again within a single human generation. The two pairs very probably orbit each other and pull each other over.

## Results

- **Both pairs, two surveys, two colors.** The red and blue MACHO data agree with each other, and OGLE continues the curve.
- **Not a wrong period.** The eclipses stay at the same phase in every block of years. If the period were off, they would drift.
- **Not more foreign light.** Extra light would weaken both pairs by the same factor. In 2018 pair B had lost 60 percent of its depth and pair A almost nothing.

## Discussion

- **Mutual orbit.** It is not shown directly. Two unrelated pairs that both tip at the same time would need two more unseen companions.
- **Last block.** The years 2022 to 2024 rest on 84 values.
- **Neighbor.** Gaia lists a second, fainter source 0.4 arcsec away. It cannot explain the course of the depths.

If the tipping goes on, the eclipses of pair A should vanish too. Later OGLE data will show it.
