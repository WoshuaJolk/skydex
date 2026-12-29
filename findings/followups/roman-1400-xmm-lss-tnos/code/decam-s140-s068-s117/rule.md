# Rule fixed 2026-12-28 before any search result was seen (R1400-S140, S068, S117)
1. Search: public DECam r and i images, June 2025 to February 2026, all bound orbits within delta chi2 11.8 of the Roman fit.
2. Controls: the identical full search repeated with the sky shifted by at least 15 arcsec from the true track (40 shifts or more).
3. Candidate only if the best score beats every control, and removing any single night leaves it above the control median, and r and i are each above 2.5.
4. Sensitivity: fake objects of the expected brightness planted along random allowed orbits; report the recovered fraction. A null counts only against this.
5. Confirmation: orbit frozen from r+i. Test on images not used: g band of the same season, then the 2024 season. Score at the frozen prediction must exceed 99% of shifted positions. A candidate failing this is reported as unconfirmed.
# Amendment, 2026-12-28 13:25 PT, after seeing S140 (detected) and S068 (no detection)
Second statistic: exposures are summed per night, each night's score is limited to +-3.5, then nights are combined. It is exploratory. It needs its own controls (found track masked) and planted objects, and point 5 (prediction on unused images) still decides.
# Correction, 2026-12-28: the minimum-data cutoff was 35% of the information in ALL maps; S068 orbits reach only 28%, so they were skipped. New cutoff: half the median information of allowed orbits. The first S068 null is void.
