---
parent: gaia-dr4-five-uncataloged-dual-quasars
id: three-pairs-in-desi-legacy-lens-lists
title: 'Three of the five pairs were already listed as quasar pair or lens candidates (Dawes et al. 2023; He et al. 2023)'
kind: correction
author: Hendrik (@Ginandstocks)
date: '2026-12-29'
summary: 'J0447-0753, J2358-5216 and J0519-5329 are in the DESI Legacy Surveys candidate list of Dawes et al. (2023); the latter two are also grade A in He et al. (2023). Positions and separations agree. J0311-6717 and J1240+2113 are in neither list.'
reproduce:
  command: python3 findings/followups/gaia-dr4-five-uncataloged-dual-quasars/code/three-pairs-in-desi-legacy-lens-lists/audit.py findings/code/gaia-dr4-five-uncataloged-dual-quasars/dual_quasars.csv
  files:
    - path: findings/followups/gaia-dr4-five-uncataloged-dual-quasars/code/three-pairs-in-desi-legacy-lens-lists/audit.py
      label: Catalogue comparison with shifted-position control
    - path: findings/followups/gaia-dr4-five-uncataloged-dual-quasars/code/three-pairs-in-desi-legacy-lens-lists/matches.csv
      label: Matches for each pair
  data_inputs: 'VizieR J/ApJS/269/61 (Dawes et al. 2023) and J/A+A/672/A123 (He et al. 2023); dual_quasars.csv of the entry'
evidence:
  - label: Prior publications
    value: 'Dawes et al. 2023, ApJS 269, 61 (doi:10.3847/1538-4365/ad015a, arXiv:2208.06356); He et al. 2023, A&A 672, A123 (doi:10.1051/0004-6361/202245484, arXiv:2301.11080)'
  - label: J2358-5216
    value: 'Dawes: DESI-359.6382-52.2791, grade A; He: 2841088, grade A, separation 2.291 arcsec (entry: 2.291)'
  - label: J0519-5329
    value: 'Dawes: DESI-079.7905-53.4879, grade B; He: 2844983, grade A, separation 2.254 arcsec (entry: 2.255)'
  - label: J0447-0753
    value: 'Dawes: DESI-071.8739-07.8961, grade C, "Double", separation 0.50 arcsec (entry: 0.506)'
  - label: Chance-match check
    value: 'No match within 3 arcsec at 120 shifted positions around each of the five pairs'
---

## Findings
- Three of the five pairs were published in 2023 as lensed or binary quasar candidates from the DESI Legacy Surveys. All positions agree within 0.2 arcsec, and the separations match. The entry lists nine catalogues as checked; these two are not among them.
- J0447-0753 is described as newly split by Gaia DR4. That holds within Gaia, where DR3 has one source, but Dawes et al. had already listed it as a double with 0.50 arcsec separation. Their grade C is the lowest of their three grades.
- Dawes et al. give 3.74 arcsec for J2358-5216. This fits the same pair if the right-ascension difference was not multiplied by cos(Dec); He et al. give 2.291 arcsec, as the entry does.
- What stands: both papers list candidates, not confirmed systems, so the nature of the pairs is still open. The Gaia DR4 redshift estimates, proper motions and spectral comparison are newer than both papers. We found no earlier listing of J0311-6717 or J1240+2113 in these two catalogues; we did not search further for them.
