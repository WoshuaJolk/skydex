---
parent: giant-planet-candidates-tic-468905918
id: three-listed-in-tess-ten-thousand
title: 'Three of the 61 candidates were already published as eclipsing binaries (Kostov et al. 2025)'
kind: correction
author: Hendrik (@Ginandstocks)
date: '2026-12-29'
summary: 'TIC 468905918, TIC 146713859 and TIC 93029810 are in the TESS Ten Thousand catalogue of eclipsing binaries (Kostov et al. 2025) with the same periods and dip times. The signals are therefore not new. Whether the companions are planets or stars stays open.'
reproduce:
  command: python3 findings/followups/giant-planet-candidates-tic-468905918/code/three-listed-in-tess-ten-thousand/audit.py findings/code/giant-planet-candidates-tic-468905918/candidates.csv
  files:
    - path: findings/followups/giant-planet-candidates-tic-468905918/code/three-listed-in-tess-ten-thousand/audit.py
      label: Catalogue comparison for all 61 stars
    - path: findings/followups/giant-planet-candidates-tic-468905918/code/three-listed-in-tess-ten-thousand/matches.csv
      label: The three matches, side by side
  data_inputs: 'VizieR J/ApJS/279/50 (table3); candidates.csv of the entry'
evidence:
  - label: Prior publication
    value: 'Kostov et al. 2025, ApJS 279, 50 (arXiv:2506.05631), table 3 "new eclipsing binaries"'
  - label: TIC 468905918
    value: 'P = 2.259259 d (entry), 2.258985 d (2025 catalogue); dip times agree to 9 min after 483 cycles'
  - label: TIC 146713859
    value: 'P = 1.858086 d (entry), 1.858081 d (2025 catalogue); dip times agree to 1 min after 398 cycles'
  - label: TIC 93029810
    value: 'P = 1.619660 d (entry), 1.619657 d (2025 catalogue); dip times agree to 2 min after 462 cycles'
  - label: Coverage
    value: 'All 61 stars compared by TIC number; three matches'
---

## Findings
- The dips of these three stars were published in 2025 in the TESS Ten Thousand catalogue, classified as eclipsing binaries. Period and dip time agree in each case. The entry says that stars already published by others are not claimed, so these three belong in that group.
- This does not show that the three are not planets. Kostov et al. searched for eclipses and note that such a search also picks up transiting planets. For all three stars their table gives a single dip per orbit with no second one, which agrees with the entry's own test.
- What stands: the improved periods, the ZTF and Gaia checks and the radius estimates are the entry's own work, and the other 58 stars are not in table 3 of that catalogue. We did not test any of the 61 further.
