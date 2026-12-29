---
parent: gaia-dr4-1476464453328299264
id: known-tess-eclipsing-binary-prsa-2022
title: 'Already in the TESS Eclipsing Binary Catalog as TIC 180670276, TESS confirms the eclipses'
kind: correction
author: Hendrik (@Ginandstocks)
date: '2026-12-29'
summary: 'This star is TIC 180670276 in the TESS Eclipsing Binary Catalog of Prsa et al. (2022), P = 2.344476(82) d. It is therefore not a new binary. Three TESS sectors give P = 2.344460 d and confirm the period and both eclipses of the entry.'
images:
  figure: findings/followups/gaia-dr4-1476464453328299264/assets/known-tess-eclipsing-binary-prsa-2022/fold.png
  figure_caption: TESS 2-minute light curves from 2020, 2022 and 2024 folded on the ephemeris given in the entry
reproduce:
  command: python3 findings/followups/gaia-dr4-1476464453328299264/code/known-tess-eclipsing-binary-prsa-2022/audit.py
  files:
    - path: findings/followups/gaia-dr4-1476464453328299264/code/known-tess-eclipsing-binary-prsa-2022/audit.py
      label: Catalogue row and TESS eclipse times
    - path: findings/followups/gaia-dr4-1476464453328299264/code/known-tess-eclipsing-binary-prsa-2022/eclipses.csv
      label: Measured eclipse times and depths
  data_inputs: 'VizieR J/ApJS/258/16; MAST TESS SPOC 2-minute light curves of TIC 180670276, sectors 22, 49 and 76'
evidence:
  - label: Prior identification
    value: 'Prsa et al. 2022, ApJS 258, 16 (VizieR J/ApJS/258/16): TIC 180670276, 0.3 arcsec from the entry coordinates, P = 2.3444761 +/- 0.0000822 d, secondary at phase 0.500'
  - label: Entry
    value: 'P = 2.344458 d (ZTF r), secondary at phase 0.501'
  - label: TESS check
    value: 'P = 2.344460 d from 22 primary eclipses in 2020-2024; median depths 0.21 and 0.16-0.17 in relative flux'
  - label: Blind search
    value: 'Sector 22 alone, searched from 1.5 to 4.5 d, also returns 2.344 d'
---

## Findings
- The binary is listed in the TESS Eclipsing Binary Catalog (Prsa et al. 2022) as TIC 180670276. Position, period and the phase of the second eclipse all agree with the entry, so credit for the identification goes to that catalogue.
- The entry says openly that VizieR and SIMBAD were not reachable when it was checked, and rates its novelty only as moderate. This note closes that open point.
- What stands: the measurement itself. The ZTF period, the true period of 2.3445 d rather than half of it, and the unequal eclipse depths are all confirmed by TESS data that the entry did not use. The TESS eclipses arrive about 0.005 d later than the r-band ephemeris and agree with the entry's own g-band time.
- The ZTF period is more precise than the catalogue value, and the starspot modulation from Gaia DR4 is additional information. We did not check whether either is published elsewhere.
