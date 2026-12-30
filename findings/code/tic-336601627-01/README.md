# TIC 336601627.01 | Five-sector transit photometry

Saurabh Prakash · Independent Researcher · GitHub @lightninGod100

**Likely Planet, NOT statistically validated.** TRICERATOPS gives FPP 0.0455 ± 0.0031 and NFPP 0.000 without a contrast curve (validation requires FPP < 0.015, NFPP < 0.001, and high-resolution imaging). The 444 ppm hunt signal (five-sector period 1.4817070 d, joint radius 1.81 ± 0.15 R⊕, or 1.77 R⊕ excluding S109 Cycle 1966) recurs in unseen Sector 109 via **custom 2-px TESSCut photometry** (no crowding correction for the G = 11.95 neighbor 28.7″ away, TIC contamination ratio 0.39; ruled out as the source by 5-sector difference images): 462 ± 67 ppm across all 14 events (6.8σ; χ² = 0.38), or 363 ± 70 ppm (5.2σ across 13 events; χ² = 2.37) excluding discrepant Cycle 1966 (1752 ± 252 ppm).

Read summary.md for the finding and notes.md for assumptions, limitations and data credits. In this standalone copy open transit.png, checks.png and field.png directly. The summary uses Skydex asset paths.

Run `python -B verify_336601627.py` with Python 3.12, numpy, pandas, scipy, PyYAML and Pillow. Add matplotlib to regenerate figures with `python -B figures.py` in a working copy. Hashes apply to the original files.

The sector CSVs contain BTJD and input flux. rv.csv contains Gaia epoch time in days, velocities and errors in km/s and archive flags. evidence.json stores catalog selections, hunt results, pixel reduction outputs and individual probability runs. analysis.py and measure.py refit the included light curves. claims.py renders the templates. results.json includes timing covariance and binned data. forecast.csv gives all 246 midpoints in 2027.

Verification starts from these reduced products. It does not repeat the initial search, raw image extraction, catalog requests or TRICERATOPS simulations.
