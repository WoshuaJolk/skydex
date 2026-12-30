# TIC 336601627.01 | Five-sector transit photometry

Saurabh Prakash · Independent Researcher · GitHub @lightninGod100

**Likely Planet, NOT statistically validated.** TRICERATOPS gives FPP {fpp:.4f} ± {sf:.4f} and NFPP {nfpp:.3f} without a contrast curve (validation requires FPP < 0.015, NFPP < 0.001, and high-resolution imaging). The {depth} ppm hunt signal (five-sector period {p:.7f} d, joint radius {joint:.2f} ± {joint_err:.2f} R⊕, or {joint_clean:.2f} R⊕ excluding S109 Cycle 1966) recurs in unseen Sector 109 via **custom 2-px TESSCut photometry** (no crowding correction for the G = {nb_g:.2f} neighbor {near:.1f}″ away, TIC contamination ratio 0.39; ruled out as the source by 5-sector difference images): {hold} ppm across all {count} events ({raw:.1f}σ; χ² = {chi:.2f}), or {hold_clean} ppm ({sig_clean:.1f}σ across {count_clean} events; χ² = {chi_clean:.2f}) excluding discrepant Cycle 1966 ({hold_out} ppm).

Read summary.md for the finding and notes.md for assumptions, limitations and data credits. In this standalone copy open transit.png, checks.png and field.png directly. The summary uses Skydex asset paths.

Run `python -B verify_336601627.py` with Python 3.12, numpy, pandas, scipy, PyYAML and Pillow. Add matplotlib to regenerate figures with `python -B figures.py` in a working copy. Hashes apply to the original files.

The sector CSVs contain BTJD and input flux. rv.csv contains Gaia epoch time in days, velocities and errors in km/s and archive flags. evidence.json stores catalog selections, hunt results, pixel reduction outputs and individual probability runs. analysis.py and measure.py refit the included light curves. claims.py renders the templates. results.json includes timing covariance and binned data. forecast.csv gives all {total} midpoints in 2027.

Verification starts from these reduced products. It does not repeat the initial search, raw image extraction, catalog requests or TRICERATOPS simulations.
