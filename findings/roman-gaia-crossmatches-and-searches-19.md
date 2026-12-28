---
id: roman-gaia-crossmatches-and-searches-19
name: 'Roman and Gaia DR4: 19 cross-matches and searches with no new objects claimed'
batch_count: 19
short_description: 19 searches of Roman and Gaia DR4 data for quasars, odd stars, binaries, streams and shells
claim: '19 searches and catalogue cross-matches using Roman commissioning data and Gaia DR4: eight for quasars and
  galaxies, four that sort stars by type, five for variable stars and binaries, one for star streams and one for
  galaxy shells. None claims a new object. Several quasar searches are incomplete because NED or a Gaia archive
  was unavailable when they ran, so their zero counts do not show that nothing is there.'
claim_type: null-result
status: candidate
kind: archival-null-and-crossmatch
uat:
- Infrared astronomy
- Sky surveys
- Astrometry
moving: false
discoverer: Phuong M. Cao (@pmcao), Anna Cao, Alex Cao
discovered_date: '2026-12-14'
summary_rows:
- label: New objects claimed
  value: '0'
  dim: 19 searches
- label: Incomplete quasar checks
  value: 3 fields
  dim: NED was unavailable
reproduce:
  files:
  - path: findings/code/roman-gaia-crossmatches-and-searches-19/entries.csv
    label: All 19 original entries with full claims and links to their pages and code
  data_inputs: Public Roman WFI commissioning catalogues and images, and Gaia DR4
credit:
  observed_by: Nancy Grace Roman Space Telescope Wide Field Instrument commissioning data, processed and served
    by the Roman SOC at STScI (MAST), and ESA Gaia DR4
  measured_by: '@pmcao, Anna Cao and Alex Cao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the
    public products'
---

## Summary

These 19 entries match Roman commissioning sources to Gaia DR4 or search the two data sets for particular kinds of object. None claims a new object. Most compare their counts with a control made by shifting the positions, which shows how many matches happen by chance.

## Results

| Kind | Original entry | Result | PR |
| --- | --- | --- | --- |
| Quasars and galaxies | [`roman-1061-gaia-dr4-spec-search`](https://github.com/macrogrants/skydex/blob/706ad787bd8812037cafddb30146c70cedb618a1/findings/roman-1061-gaia-dr4-spec-search.md) | 692 matches within 1 arcsec against 365 in a shifted control. 214 pass the cuts, and 98 of the top 100 were already known. The other 2 were not checked. | [#1545](https://github.com/macrogrants/skydex/pull/1545) |
| Quasars and galaxies | [`roman-ecliptic-gaia-dr4-spec-search`](https://github.com/macrogrants/skydex/blob/24174bf18cb6318ecd8033537ecb412b289b2982/findings/roman-ecliptic-gaia-dr4-spec-search.md) | 5,046 matches against 1,904 and 1,804 in shifted controls. 729 pass the novelty cuts, but only 5 were checked in the images and 3 of those passed. | [#1601](https://github.com/macrogrants/skydex/pull/1601) |
| Quasars and galaxies | [`roman-m13-gaia-dr4-spectroscopic-search`](https://github.com/macrogrants/skydex/blob/bc5127f97306588163f9550ca2d3f065b2a3d0ad/findings/roman-m13-gaia-dr4-spectroscopic-search.md) | Cross-match only. Three of the six Gaia tables could not be queried. | [#1566](https://github.com/macrogrants/skydex/pull/1566) |
| Quasars and galaxies | [`roman-1061-gaia-dr4-qso-classified-crossmatch`](https://github.com/macrogrants/skydex/blob/87b278b2420adc58c6481f22b5fb6a557920b21b/findings/roman-1061-gaia-dr4-qso-classified-crossmatch.md) | 377 likely quasars. 3 reached the final check, which could not be completed because NED was down. | [#1551](https://github.com/macrogrants/skydex/pull/1551) |
| Quasars and galaxies | [`roman-1007-gaia-dr4-qso-classified-crossmatch`](https://github.com/macrogrants/skydex/blob/bc5127f97306588163f9550ca2d3f065b2a3d0ad/findings/roman-1007-gaia-dr4-qso-classified-crossmatch.md) | 179 likely quasars. 11 reached the final checks and none passed them all. NED was not checked for 7. | [#1566](https://github.com/macrogrants/skydex/pull/1566) |
| Quasars and galaxies | [`roman-kepler-gaia-dr4-qso-classified-crossmatch`](https://github.com/macrogrants/skydex/blob/906d2f2c91a26bd57e75c8fab076abfa869fdadb/findings/roman-kepler-gaia-dr4-qso-classified-crossmatch.md) | 20,317 likely quasars. 171 reached the final check. 111 of those were never looked up and NED was not checked for 52. | [#1576](https://github.com/macrogrants/skydex/pull/1576) |
| Quasars and galaxies | [`roman-1007-gaia-dr4-apclass-dsc-search-limits`](https://github.com/macrogrants/skydex/blob/a1b2cb5f436123f928f34f1f8687fa963056fb66/findings/roman-1007-gaia-dr4-apclass-dsc-search-limits.md) | 11 likely quasars against 0 in shifted controls. None is new. Some Gaia rows could not be fetched. | [#1582](https://github.com/macrogrants/skydex/pull/1582) |
| Quasars and galaxies | [`roman-kepler-gaia-dr4-apclass-dsc-candidates`](https://github.com/macrogrants/skydex/blob/3d550ddd0e84de19ff2d631ea0e6c979e33143b0/findings/roman-kepler-gaia-dr4-apclass-dsc-candidates.md) | 7 likely quasars pass the cuts. None is left as uncatalogued after the later checks. | [#1606](https://github.com/macrogrants/skydex/pull/1606) |
| Star types | [`roman-ecliptic-gaia-dr4-xp-classification`](https://github.com/macrogrants/skydex/blob/ec03f94a75b30733d9bac7f1c493bebd481b0ada/findings/roman-ecliptic-gaia-dr4-xp-classification.md) | 50,344 stars matched and 4,833 flagged as unusual. 8 of the 30 checked in the images passed. | [#1546](https://github.com/macrogrants/skydex/pull/1546) |
| Star types | [`roman-1007-gaia-dr4-xp-classification`](https://github.com/macrogrants/skydex/blob/4f76dcf22fbd41f9c8334a0dbec107fa5ebbe53b/findings/roman-1007-gaia-dr4-xp-classification.md) | 21,453 stars matched and 2,434 flagged as unusual. 26 of the 30 checked passed. | [#1609](https://github.com/macrogrants/skydex/pull/1609) |
| Star types | [`roman-1043-gaia-dr4-xp-classification`](https://github.com/macrogrants/skydex/blob/1991c86524787c727b6f50c2a092ab9733c43590/findings/roman-1043-gaia-dr4-xp-classification.md) | 8,730 stars matched and 1,371 flagged as unusual. 28 of the 30 checked passed. | [#1610](https://github.com/macrogrants/skydex/pull/1610) |
| Star types | [`roman-bulge-gaia-dr4-xp-classification`](https://github.com/macrogrants/skydex/blob/98cdda21a977fd625479b1290383cf7fdc0c28d2/findings/roman-bulge-gaia-dr4-xp-classification.md) | 183,273 stars matched and 18,691 flagged as unusual, which is no more than in shifted controls. 21 of the 30 checked passed. | [#2401](https://github.com/macrogrants/skydex/pull/2401) |
| Variable stars and binaries | [`roman-1026-gaia-dr4-variable-cone-search`](https://github.com/macrogrants/skydex/blob/bc5127f97306588163f9550ca2d3f065b2a3d0ad/findings/roman-1026-gaia-dr4-variable-cone-search.md) | 31 sources pass the first cuts, fewer than the 48 in each shifted control, so none is a candidate. | [#1566](https://github.com/macrogrants/skydex/pull/1566) |
| Variable stars and binaries | [`roman-program-1018-saturated-lpv-two-epoch-measurement`](https://github.com/macrogrants/skydex/blob/98cdda21a977fd625479b1290383cf7fdc0c28d2/findings/roman-program-1018-saturated-lpv-two-epoch-measurement.md) | No significant change in known long-period variables over 12.6 days. The median change is 0.017 mag. | [#2401](https://github.com/macrogrants/skydex/pull/2401) |
| Variable stars and binaries | [`roman-lmc-two-eclipse-template-search`](https://github.com/macrogrants/skydex/blob/706ad787bd8812037cafddb30146c70cedb618a1/findings/roman-lmc-two-eclipse-template-search.md) | 1,462,535 sources searched for paired eclipses. No unknown candidate is left. | [#1545](https://github.com/macrogrants/skydex/pull/1545) |
| Variable stars and binaries | [`roman-gaia-dr4-nss-ecliptic-census`](https://github.com/macrogrants/skydex/blob/98cdda21a977fd625479b1290383cf7fdc0c28d2/findings/roman-gaia-dr4-nss-ecliptic-census.md) | 412 of 1,299 known Gaia binary and orbital systems matched to a Roman source. | [#2401](https://github.com/macrogrants/skydex/pull/2401) |
| Variable stars and binaries | [`roman-ecliptic-1020-1083-wide-cpm-pairs`](https://github.com/macrogrants/skydex/blob/5ddc3e7739d1021d43dedf5ca1ab98c3e0776062/findings/roman-ecliptic-1020-1083-wide-cpm-pairs.md) | 1,774 possible wide pairs against 1,254 and 3,029 in two controls, so none is claimed. | [#1569](https://github.com/macrogrants/skydex/pull/1569) |
| Streams and galaxy shells | [`gaia-dr4-kepler-tile-pm-stream-search-limits`](https://github.com/macrogrants/skydex/blob/5ddc3e7739d1021d43dedf5ca1ab98c3e0776062/findings/gaia-dr4-kepler-tile-pm-stream-search-limits.md) | No new star stream among 6.1 million stars. 3 of 4 planted streams of 120 stars were recovered. | [#1569](https://github.com/macrogrants/skydex/pull/1569) |
| Streams and galaxy shells | [`roman-commissioning-stellar-shell-galaxy-search-limits`](https://github.com/macrogrants/skydex/blob/98cdda21a977fd625479b1290383cf7fdc0c28d2/findings/roman-commissioning-stellar-shell-galaxy-search-limits.md) | No shell galaxy among 60 bright galaxies and 30 controls. | [#2401](https://github.com/macrogrants/skydex/pull/2401) |

## Limits

- **Zero does not always mean none.** In the program 1061, program 1007 and Kepler tile quasar searches, NED was unavailable, so some sources that passed every other test could not be cleared as new or known.
- **Likely quasars are Gaia classifications.** No redshift was measured with Roman and none is confirmed here.
- **Unusual stars are also Gaia classifications.** All of them are known Gaia sources.
- **Only small samples were checked in the images,** usually 30 sources or fewer.

## Data and credit

The numbers here are copied from the original entries. They were not measured again for this summary. Full claims are in `entries.csv`. An earlier group of 11 searches is in [this entry](https://skydex.org/roman-wfi-commissioning-archival-null-and-crossmatch-limits).
