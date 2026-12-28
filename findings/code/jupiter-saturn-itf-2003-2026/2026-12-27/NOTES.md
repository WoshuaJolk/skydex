# MoonSearch I · Saturn additions · 27 December 2026

[Catalogue](catalog.csv) covers all six candidates. The [25 December data](../2026-12-25/NOTES.md) still describe the first four. The two new local labels imply no official designation or claim to priority. The earlier MPC Identifications receipts apply only to the first four.

## Measurements

The original observers contributed 24 ITF positions at T14. The MPC identifiers, UTC, station, measured coordinates and available photometry are in the two per-candidate tables. Fourteen have no reported magnitude. The remaining six positions come from free centroids in CFHT MegaCam images obtained through CADC. We thank the observing teams, CFHT and CADC. Match each stack identifier to [the exposure list](exposures.csv). The broad gri.MP9605 magnitudes approximate Pan-STARRS r. The colour term and selection bias for faint peaks remain uncertain.

## Reading the tests

Compare the unrounded CSV directions to topocentric predictions at the listed epochs. East residuals include cos(dec). The ITF-only forecast precedes fitting the six archival measurements but shares the path selection. Radial RMS is the square root of the mean of east squared plus north squared. The JSON files specify the frame, units, model and formal covariance. Fit uncertainties include an error floor and group weighting. The [season tests](seasons.csv) start from the selected solution, omit all positions of a year and refit. The 2023 test for S-5C5D4E has insufficient arc. Empty values in the catalogue indicate unavailable tests.

[S-6F39B6](https://sso.fullnode.pro/n-sats/s-6f39b6/) has a prograde orbit. The July 2020 sum is a coherence check. The fitted points are the separate nightly measurements. [S-5C5D4E](https://sso.fullnode.pro/n-sats/s-5c5d4e/) is retrograde. Its early extension depends on 2 July 2019. The weaker 1 July feature is excluded. Both image searches used local predictions, so peak selection and background subtraction matter. The false-positive rate of the full search is unknown.

## Cross-checks

On 27 December 2026 all 24 original rows were still unassigned. No existing record matched a contributing exposure within 15 seconds and 10 arcseconds per axis. The nominal known-moon comparison covered 292 of 293 reference orbits, with S/2009 S 1 missing. We also compared positions at the published epochs and sites of the three SkyDex tables below. Minimum separations are descriptive, especially for extrapolations before 2019.

| Other SkyDex table | Rows | S-6F39B6 | S-5C5D4E |
| --- | ---: | ---: | ---: |
| [saturn-irregular-moon-candidate-2004-2023](https://skydex.org/saturn-irregular-moon-candidate-2004-2023) | 24 | 731.7″ | 1719.9″ |
| [saturn-irregular-moon-candidate-2019-2023](https://skydex.org/saturn-irregular-moon-candidate-2019-2023) | 17 | 880.9″ | 116.6″ |
| [saturn-irregular-moon-candidate-b-2005-2023](https://skydex.org/saturn-irregular-moon-candidate-b-2005-2023) | 14 | 1300.5″ | 334.8″ |

These checks cannot exclude unpublished associations or uncertain ephemerides. See [methods and image controls](https://sso.fullnode.pro/n-sats/methods/#dec27).
