# Rules and results for RXL0158 (R1400-E1), in the order written

Shortened from the working log, which is public with its dates: https://github.com/pie-tras/astro-research/blob/cc969aed948278f53ceff3a5d1870ff36fdb3ff8/precovery/rxl0158-rule.md

1. Images: public DECam g, r, i, z exposures of at least 30 s on the possible paths, calibrated on Gaia DR3. For 2024 to 2026 the shallowest exposures, which hold 5% of the information, are left out. DES DR2 sources brighter than about r 24.8 are masked.
2. Score: matched-filter signal at the predicted place in each exposure, weighted by the signal expected for r 25.46, g-r 0.65, r-i 0.2, r-z 0.3. Added per night, each night limited to +-3.5, then nights added.
3. Orbits: every bound orbit that the nine Roman positions allow. Two-body motion about the barycentre.

## Search, 2024 and 2025 together. Fixed before any image was copied or opened
Every path through 2025 is scored; those above a threshold are followed into 2024 and scored on both. Candidate if it beats the same search on 100 skies shifted by 15 to 90 arcsec, each season alone gives at least 3, and g alone and r, i, z together are each above 1.
Settled with shifted skies and artificial objects only, before the real sky was scored: threshold 4.0, and a further mask for what other nights show at the same place.
Result: 8.25 (2025 6.48, 2024 5.13; g 3.36, r and i 7.78); best shifted search 6.79. Candidate. Artificial objects found: 16 of 20 at r 25.46, 20 of 20 at r 25.16.

## Test, 2013 to 2023. Fixed before any older image was copied or opened
Orbit fitted to Roman, 2025 and 2024, then frozen. All public g, r, i, z exposures of 2012 to May 2024 on the path (65 detector images). Score = best of 20,000 orbits drawn from that fit with its errors doubled; an orbit needs at least 40% of the median possible signal. 1,000 skies shifted by 60 to 180 arcsec. Pass if at most 1 is as high.
Result: 6.28; none of 1,000 as high, best 5.63. PASS. Artificial objects pass 6 of 40 times at r 25.46 and 2 of 40 at r 25.76.

## Checks made after the result
- 24,616 more shifted skies: none as high, best 6.27.
- One orbit for Roman and all DECam seasons: score 10.35, chi-square of the Roman positions 11.7.
