---
parent: tess-pc-20-hidden-ebs
id: two-signatures-absent-in-more-sectors
title: 'TOI 4230.01 and TOI 4162.01 show no eclipsing-binary signature when more TESS sectors are used'
kind: correction
author: 'Hendrik (@Ginandstocks)'
date: '2026-12-29'
summary: 'The reported secondary eclipses of TOI 4230.01 and TOI 4162.01 are absent in 46 and 69 orbits of public SPOC data, and odd and even transits are equally deep. Three more signatures are not confirmed. The lead target TOI 4289.01 holds, at a smaller depth.'
reproduce:
  command: python3 findings/followups/tess-pc-20-hidden-ebs/code/two-signatures-absent-in-more-sectors/audit.py
  files:
    - path: findings/followups/tess-pc-20-hidden-ebs/code/two-signatures-absent-in-more-sectors/audit.py
      label: Secondary-eclipse and odd-even test in up to 14 SPOC sectors, with injection test
    - path: findings/followups/tess-pc-20-hidden-ebs/code/two-signatures-absent-in-more-sectors/results.csv
      label: Results for seven targets
  data_inputs: 'MAST TESS SPOC 2-minute PDCSAP light curves (public); catalog.csv of the entry'
evidence:
  - label: TOI 4230.01
    value: 'Secondary at phase 0.5: 8 +/- 250 ppm (46 orbits, 4 sectors); entry: 1760 ppm, 5.65 sigma. Odd and even depths differ by 0.9 sigma'
  - label: TOI 4162.01
    value: 'Secondary at phase 0.5: 25 +/- 57 ppm (69 orbits, 14 sectors); entry: 4.14 sigma, with a depth of 0.0 ppm in its own table. Odd and even depths differ by 0.9 sigma'
  - label: Not confirmed
    value: 'TOI 3072.01: 447 +/- 268 ppm (entry 1661); TOI 4387.01: 84 +/- 64 ppm (entry 255); TOI 4271.01: odd-even difference 0.8 sigma (entry 3.85)'
  - label: Injection test
    value: 'A 1760 ppm secondary added to the TOI 4230.01 data, and a 300 ppm one added to TOI 4162.01, are recovered at full depth'
  - label: Positive controls
    value: 'The same code finds the secondaries of TOI 4289.01 (803 +/- 122 ppm) and TOI 3068.01 (1767 +/- 223 ppm)'
---

## Findings
- The entry measured each star in one TESS sector. We repeated its two tests with the public SPOC 2-minute data of up to 14 sectors per star, the most recent ones. Each orbit was measured separately, and the errors come from the scatter between orbits.
- TOI 4230.01 and TOI 4162.01 show neither a secondary eclipse at phase 0.5 nor an odd-even difference. In the entry's own sectors, 109 and 86, the secondary reaches only 2.5 and 1.2 sigma when the error is taken from the scatter between orbits.
- For TOI 3072.01, TOI 4387.01 and TOI 4271.01 the published signature is not confirmed either. For these three we claim no more than that, since the data leave room for a weaker signal.
- The lead target TOI 4289.01 does have a secondary eclipse. Averaged over six sectors it is about 800 ppm deep rather than 2238 ppm.
- This does not show that any of these objects is a planet. TOI 4230.01 and TOI 4162.01 simply have no eclipsing-binary evidence from these two tests, and an eclipse far from phase 0.5 was not tested in depth. We make no statement about the 13 targets of the entry that are not listed here.
