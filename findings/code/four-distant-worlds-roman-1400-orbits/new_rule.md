# Rule for R1400-D042, D021, D031, D030, fixed 2026-12-28 before any DECam image of them was downloaded
1. Images: public DECam g, r and i images on which the object can lie (chipsD2.csv). June 2024 to May 2025 is searched; everything later is kept for the test in point 6 and not looked at before.
2. Orbits: all bound orbits within delta chi2 11.8 of the fit to first and later Roman positions (4 to 4.4 days).
3. Statistic: as in RULE_B: combined within each night, each night limited to +-3.5, then nights combined. Same flux ratios.
4. Controls: the same search with the sky shifted by 15 to 45 arcsec, 40 times, with the best path masked.
5. Candidate only if it beats every control, and r and i together and g alone are each above 2.
6. Found only if the orbit, refitted with the 2024 positions and then frozen, also beats 99.9% of 2,000 shifted places on the later images, with Legacy Surveys DR10 sources masked.
7. Planted objects at the expected brightness, and fainter and brighter, give the sensitivity. A null counts only against that.
8. Four objects are searched. All four results are reported, whatever they are.
# S084, added 2026-12-29 before any of its images were downloaded: same rule, but only orbits near the one published by Wentao Li (a 45.0-47.4 au, distance 51.5-52.2 au). It is a refit of that recovery, not a new discovery.
# Tracing D031 back, fixed 2026-12-29 before any image older than June 2024 was listed or downloaded
Same rule as RULE_C (S140, S068, S117): orbit frozen from all Roman and June 2024 - 2026 DECam images; all public DECam g, r, i, z images of 2013 to May 2024, 30 s or longer, on the path; best score over 4,000 orbits drawn from the fit with its errors doubled; Legacy Surveys DR10 sources masked; passes if it beats 99.9% of 1,000 skies shifted by 15 to 90 arcsec; planted objects at r 24.55 and fainter. The result is reported whatever it is.
# D042, D021, D030, S084, fixed 2026-12-29 before any of their images older than June 2024 was listed: the same trace-back rule as for D031, with planted objects at r 24.3, 24.45, 24.3 and 24.55. S084 note: Wentao Li's test on 2023 images fell short of its threshold. All results are reported.
