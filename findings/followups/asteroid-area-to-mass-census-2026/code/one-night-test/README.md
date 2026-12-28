# one-night-test

`python3 count.py` (standard library only) recounts the sample numbers of the page and lists the 65 asteroids with their nights.

- `pushes.csv`: one row per asteroid of the random sample (236; the other 4 of the 240 have more than one force term).
  - `jpl_*`: JPL's A2 and its error (au/d^2). `A2`, `sA2`, `snr`: first fit, all nights. `*_without`: refitted without the night that lowers the significance most (`night`, `station`, `n_pos` positions).
  - `gap_before_d`, `gap_after_d`: days to the neighbouring observations (empty: first or last night of all).
  - `scatter`: real scatter of the positions divided by their assumed errors.
  - `night_chi2`: disagreement of that night with all other nights, two numbers (13.8 = 1 in 1,000).
  - `push_snr_in_other_nights`: significance at which the other nights would see the push that this night asks for.
  - `chance_good_nights`, `chance_good_nights_scatter`: share of 400 simulated data sets, all nights good, A2 held at the fitted value, that fall below 3 sigma without one night (noise as large as the errors; as large as the real scatter).
  - `nights_tested`, `nights_beyond_13p8`: the disagreement test for every night of the asteroid.
  - `fit2_*`: second fit (`refit.py`). `esa2023_snr_without`: Fenucci et al. 2024 (A&A 682, A29), Table B.4, significance without the isolated early observations.
  - `reproduced`, `fit2_reproduced`: 1 if the fit converged, A2 is within 3 JPL errors of JPL's value, the error is within a factor of 2, and a push of 3 sigma or more at JPL is 3 sigma or more here.
- `third_fit.csv`: a third program with its own integrator, 200 asteroids drawn separately from 432 without radar data and with A2 as the only force term.
- `refit.py "2016 TA56"`: the second fit, for any asteroid in `start.csv`. Fetches the positions from the Minor Planet Center (one request per asteroid). The packages it needs are listed in the file; the two ephemeris packages are large.
- `start.csv`: JPL elements (Small-Body Database, 2026-12-13, archived by https://github.com/rpinho/asteroid-area-to-mass-census-2026), used as start values. `in_sample` = 1 for the 240 drawn at random.
- `make_figure.py OUTPUT.webp`: the figure.

A night is one site with no gap over half a day. All three fits use optical positions from the Minor Planet Center (the first two within the dates of JPL's solution, the third all of them), DE440 and 16 asteroids, the star-catalogue corrections of Eggl et al. 2020 and errors after Veres et al. 2017.
The first fit uses the full station list (as in GRSS 4.6.0, Makadia et al.) and numerical derivatives; `refit.py` uses a short station list and variational equations. The code of the first and the third fit is not attached.

Software: ASSIST (Holman et al. 2023), REBOUND (Rein & Liu 2012), DE440 (Park et al. 2021), star-catalogue corrections (Eggl et al. 2020), station errors (Veres et al. 2017).
Written with AI agents (Claude).
