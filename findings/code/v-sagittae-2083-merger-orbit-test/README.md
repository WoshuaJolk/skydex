# Is V Sagittae on course for a 2083 merger?

`python3 v_sge_2083.py` repeats the whole test in a few seconds. It needs numpy, pandas and scipy.

| File | What it is |
| :--- | :--- |
| `v_sge_2083.py` | Measures the TESS eclipses, combines them with the published ones, and compares a steady spiral with one that runs away in 2083 |
| `output.txt` | What it prints, including the tests with one choice changed at a time |
| `published_minima.csv` | Published eclipse times, 1947 to 2020. `ph` is the method: V eye, P photograph, E photoelectric, C CCD. Epochs and `oc` use HJD 2437889.9154 + 0.514195 E |
| `tess_eclipses.csv` | Average mid-eclipse time in each TESS observing run (BJD, TDB), measured here |
| `tess_s14.csv` to `tess_s82.csv` | The TESS light curves, one per observing run; `t` is BJD - 2457000 |
| `yearly.csv` | The 28 points that go into the fit: `r` is the timing in days against the same formula, `s` its error |
| `get_tess.py` | Downloads the TESS images again and rebuilds the light curves (also needs astropy) |
| `figure.py` | Draws the graph (also needs matplotlib and pillow) |

## Sources

- Eclipse times 1947 to 2017: Lichtenknecker Database of the BAV (bav-astro.eu), which credits each observer.
- Eclipse times 2015 to 2020: Table 1 of Smak (2022), Acta Astronomica 72, 1, arXiv 2206.02177, mostly from AAVSO light curves.
- TESS full-frame images: MAST, through TESScut. Sector 41 is left out because the star fell off the imaging area.

## Choices that matter

- **The model:** the forecast has mass transfer growing as 1/(D - t), where D is the merger date. We let the rate of orbital shrinking grow the same way. That assumes the shrinking is driven by the mass transfer.
- **Main test:** photoelectric and CCD times only, averaged by year so one odd season counts once, with an extra 0.003 day error on every point. Adding the eye and photographic estimates moves the best date to 2096.
- **Lopsided light curve:** in 2024 the star was brighter after each eclipse than before it, which drags the lowest point about 20 minutes early. We fit the lopsidedness and the eclipse together. Without this step the preference for 2083 would look much stronger, and wrongly so.
- **Clock:** published times are moved from UTC to the uniform time scale used by TESS (28 to 69 seconds).
- **Slow wobbles:** 1,000 fake histories per case, with random drifts of 0, 4 or 7 minutes that last about 5 years.
