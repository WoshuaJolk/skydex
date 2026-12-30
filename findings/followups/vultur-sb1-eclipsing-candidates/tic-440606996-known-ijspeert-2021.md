---
parent: vultur-sb1-eclipsing-candidates
id: tic-440606996-known-ijspeert-2021
title: 'One of the 121 systems was already catalogued: TIC 440606996 (IJspeert et al. 2021)'
kind: correction
author: Hendrik (@Ginandstocks)
date: '2026-12-29'
summary: 'TIC 440606996 (CD-64 698) is listed as an eclipsing binary in the 2021 catalogue of IJspeert et al., with P = 3.8328 d (entry: 3.8358 d). The entry checked only the 2024 catalogue of that group. The other 120 systems are not in the 2021 catalogue.'
reproduce:
  command: python3 findings/followups/vultur-sb1-eclipsing-candidates/code/tic-440606996-known-ijspeert-2021/audit.py findings/code/vultur-sb1-eclipsing-candidates/headline121.csv
  files:
    - path: findings/followups/vultur-sb1-eclipsing-candidates/code/tic-440606996-known-ijspeert-2021/audit.py
      label: Catalogue match and TESS sector 11 eclipse times
    - path: findings/followups/vultur-sb1-eclipsing-candidates/code/tic-440606996-known-ijspeert-2021/sector11.csv
      label: Predicted and measured eclipse times
  data_inputs: 'VizieR J/A+A/652/A120 (table eb-cat); MAST TESS QLP light curve, sector 11'
evidence:
  - label: Prior identification
    value: 'IJspeert et al. 2021, A&A 652, A120, eclipsing-binary table: TIC 440606996, P = 3.83281 d, primary depth 2.4%, secondary depth 0.4%'
  - label: Same eclipses
    value: 'Four primary eclipses in TESS sector 11 lie 0.2 to 0.6 h from the times predicted by the 2021 catalogue; depth 2.2-2.4%'
  - label: Coverage
    value: '121 systems of the entry compared by TIC number with all 3425 stars of the 2021 table; one match'
---

## Findings
- TIC 440606996 is in the eclipsing-binary table of IJspeert et al. (2021, A&A 652, A120). The entry checked the later catalogue of the same group (IJspeert et al. 2024), which does not carry this star as an eclipsing binary.
- It is the same signal: the eclipses in TESS sector 11 fall where the 2021 catalogue predicts them. By the entry's own rule that earlier eclipsing-binary listings are not counted, the total becomes 120.
- What stands: the eclipses are real, and the entry's period is the better one. Seven QLP sectors from 2019 to 2026 clearly prefer 3.8357 d over the catalogue's 3.8328 d. The link to the Gaia DR4 orbit is new relative to the 2021 catalogue. We did not test the other 120 systems beyond this comparison.
