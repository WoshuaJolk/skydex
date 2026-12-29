# Rule for tracing S140, S068 and S117 back, fixed 2026-12-28 before any older image was listed or downloaded
1. Orbits: refitted to all Roman positions (first and later) and all DECam images of 2024 to 2026 already used. Then frozen.
2. Images: all public DECam g, r, i, z images of 2013 to May 2024, 30 s or longer, that the path can cross and that were not used before.
3. Statistic: best score over 4,000 orbits drawn from the fit, with its errors doubled, because the formal errors for S068 proved too small. No limit per night. Flux ratios as for S067.
4. Known sources of Legacy Surveys DR10 are masked as for S067.
5. Passes if it beats 99.9% of the same statistic on 1,000 skies shifted by 15 to 90 arcsec.
6. Planted objects at each object's own brightness, with the object masked, give the chance to pass. A failure is reported with that chance.
7. All three results are reported, whatever they are.
