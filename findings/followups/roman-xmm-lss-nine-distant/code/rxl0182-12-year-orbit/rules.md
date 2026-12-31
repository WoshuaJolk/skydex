# Rules and results for RXL0182, in the order written

Shortened from the working log. The log is not an independently timestamped preregistration.

1. Images: public DECam g, r, i, z exposures of at least 30 s on the possible paths, calibrated on Gaia DR3. DES DR2 sources brighter than about r 24.8 are masked, with a radius that grows with brightness.
2. Score: matched-filter signal at the predicted place in each exposure, weighted by the signal expected for r 24.87, g-r 0.65, r-i 0.2, r-z 0.3. Added per night, each night limited to +-3.5, then nights added.
3. Orbits: every bound orbit that the Roman positions allow (99.9% region). Two-body motion about the barycentre.

## Search, 2025 season. Fixed before any score was computed
A candidate must beat the same search on 40 skies shifted by 15 to 90 arcsec. The 2024 season is kept aside.
Result: 9.03; best shifted search 7.21. Candidate.

## First test, 2024 season. Fixed before any 2024 image was scored
Orbit refitted to Roman and 2025, then frozen. Score = best of 3,000 orbits drawn from that fit with its errors doubled. Pass if at most 1 of 1,000 shifted skies is as high.
Result: 4.91; 3 of 1,000 as high. It does NOT pass.

## Second test, 2014-2018. Fixed before any older image was listed or downloaded
Orbit refitted to Roman, 2025 and 2024, then frozen. All public g, r, i, z exposures of 2012 to May 2024 on the path (40 exist, all of 2014-2018).
Score = best of 4,000 orbits drawn from that fit with its errors doubled; an orbit needs at least 40% of the median possible signal. 1,000 skies shifted by 60 to 180 arcsec. Pass if at most 1 is as high.
Result: 7.94; none of 1,000 as high, best 5.70. PASS. Planted objects pass 32 of 40 times at r 24.87 and 16 of 40 at r 25.17.

## Checks made after the result
- 30,000 more shifted skies: none as high, best 6.57.
- One season left out of the final fit, the rest predict it, compared with 2,000 shifts: 2014 1 as high, 2017 none, 2024 none, 2016 45, 2015 118. The orbit cloud used to start each of these fits came from the full fit.
