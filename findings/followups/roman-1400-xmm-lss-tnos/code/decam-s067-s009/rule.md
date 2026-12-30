# Rule fixed 2026-12-28, before any search result for R1400-S009 and R1400-S067
1. Images: all public DECam g, r and i images of June 2024 to September 2026 on which the object can lie (chipsB.csv). All are used in the search, because there are too few to set some aside.
2. Orbits: all bound orbits within delta chi2 11.8 of the Roman fit. S067 also uses its later Roman positions (follow-up longer-roman-arcs). S009 has none.
3. Statistic: images combined within each night, each night limited to +-3.5, then nights combined. Flux ratios g:r:i as for the first three objects.
4. Controls: the same search with the sky shifted by 15 to 45 arcsec, 40 times (20 if one search takes over 5 minutes), with the best path masked.
5. Candidate only if it beats every control, and r and i together and g alone are each above 2.
6. A candidate is called found only if the frozen orbit also passes a test on images not used in the search (99.9% of shifted positions). If there are none, it stays a candidate.
7. Planted objects at the expected brightness, and fainter and brighter, give the sensitivity. A null counts only against that.
# Amendment, 2026-12-28, still before any search result
The search uses the 2024 images only (g, r, i). The 2025 and 2026 images are kept for the test in point 6. This also keeps the search small enough to repeat 40 times.
# Test images for S067, fixed 2026-12-28 after its search (score 8.28, best control 8.16) and before downloading these images
No DECam images from 2021 on are left unused, except two of 5 s. The test uses the 22 Dark Energy Survey images of 2015 to 2018 (g, r, i, z) that the frozen orbit crosses (oldB). The forecast error there is 7 to 20 arcsec, so the statistic is the best score over orbits drawn from the frozen fit. Fixed sources in the DES DR2 catalogue are masked. It passes if it beats 99.9% of the same statistic on shifted sky (1,000 shifts of 15 to 90 arcsec). Flux ratio for z: 0.65. Planted objects at r = 24.75 give the chance to pass if S067 is real.
Change before any test result was seen: the DES DR2 servers were down, so the Legacy Surveys DR10 catalogue is used for the mask instead.
# Last test for S067, fixed before download: all other public DECam images of 2013 to 2022 (30 s or longer) on the final orbit; score at the predicted place against shifted positions, as for the first three objects.
