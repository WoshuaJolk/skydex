---
parent: jwst-brown-dwarf-phosphine-census
id: jwst-phosphine-extended-search
title: No new phosphine candidates in 34 further JWST brown dwarf spectra with a fixed single-slab test
kind: follow-up
author: Jay Dine (@AlphaBetaGammaChi)
date: '2026-12-28'
summary: A preset single-slab PH3 test on 34 further JWST NIRSpec G395H spectra gives no candidates. This limits what this simple test finds, not the objects' PH3 abundance.
reproduce:
  files:
  - path: findings/followups/jwst-brown-dwarf-phosphine-census/code/jwst-phosphine-extended-search/results.csv
    label: Fit results for all 38 spectra
  data_inputs: Public JWST NIRSpec G395H x1d spectra from MAST; ExoMolOP R=15000 cross-sections
---

## Findings
- **Sample:** public JWST NIRSpec G395H spectra of brown-dwarf-labelled targets outside the 15 used before. 38 spectra were tested; 34 had usable signal.
- **Test:** ExoMol PH3 template in a 765 K single slab, 4.10-4.40 um, velocity measured from 4.40-4.54 um. Rules were written before the new data were fitted.
- **A candidate needed all of:** at least 5 sigma; amplitude above 0.76; main feature (4.290-4.315 um) agreeing with the rest within 3 sigma; shifted-template z of 3 or more; best PH3 velocity within 60 km/s of the object's.
- **Result:** no spectrum passed.
- **Closest:** J050305.68-564834.0 has 0.94 +- 0.23 (4.1 sigma, z 0.9, velocity off by 90 km/s). J1810-1010 has 0.15 +- 0.02 (6.4 sigma), far below the 0.76 floor, with z 2.65.
- **Formal reach:** for 27 of the 34, five times the fit error is 0.76 or less. It is larger for J050305.68-564834.0, J235402.79+024014.1, J193518.59-154620.3, W1055, WISEA J193054.55-205949.4, J182831.08+265037.7 and WISE J035000.32-565830.2.

## Caveats
- One temperature (765 K) was used for the fit, although the sample includes L dwarfs, L subdwarfs, T subdwarfs and young accreting objects. The test was not designed for many of them.
- The model fits poorly (reduced chi-squared 1.5 to 700), so true errors are larger than quoted. No injection-recovery test was run, so "formal reach" is not a measured completeness.
- No usable signal in any file tried: GL570D, VCS2020-BDR-J1750+3809, WISE1457+5815, WISEJ220905.73+271143.9. Two targets with only time-series products were not tested.
- Changes during the work: a first run was invalid (cross-sections exponentiated twice) and was rerun after reproducing the earlier J1316+0755 and Wolf 1130C values. For J193518.59-154620.3 (now program 7793) and WISE2209-2734 (now slit s200a2), the first file held no signal and was replaced, chosen on continuum signal-to-noise before fitting PH3.
- The search script is not attached yet, so this entry cannot be rerun from the files here. The results table was copied from the run output, without the file names.
- Analysis and drafting used Claude (Anthropic).
