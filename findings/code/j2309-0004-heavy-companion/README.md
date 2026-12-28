# Files

- `exposures.csv`: the seven single SDSS exposures (15 minutes each) and their mid-times, moved to the solar system barycentre (BJD, TDB). Four are from 2000-09-24 (plate 381, fibre 200), three from SDSS-V (DR20, fields 104616 and 103491; 2022-09-25, 2022-11-12, 2024-10-29). An eighth exposure (2024, number 375338) holds no starlight and was left out before any orbit was fitted.
- `spectra.csv`: those exposures around the hydrogen lines. SDSS wavelengths are vacuum and already corrected to the Sun.
- `k2.csv`: K2 campaign 12, corrected flux of the public EVEREST light curve (Luger et al. 2018), good points only.
- `ztf.csv`: ZTF g, r, i, read through the SNAD mirror. Times are already corrected to the Sun.
- `soar_2018.csv`: the twelve SOAR velocities of Moesenlechner et al. (2022), read from the vector drawing of their figure, and our own quick reduction of the raw frames (NOIRLab archive, programme SO2018B-002). Neither is used in the fit.
- `orbit.py`: velocities, orbit, masses, checks. Writes `numbers.json`. About half a minute.
- `make_figure.py`: the figure (needs matplotlib and `numbers.json`).

Run: `uv run --with numpy,scipy python orbit.py`

# How K was measured

`orbit.py` fits seven hydrogen lines (H-alpha to H9), one velocity per exposure, and gives K = 204 +- 7 km/s. Three other measurements with other methods (separate line fits, model spectra, a template made of the star itself; made by separate AI agents) gave 199, 202 and 205. The entry quotes 200 +- 10.

SDSS's own pipeline redshifts of the two extreme exposures are +110 and -269 km/s; its second, cross-correlation value (XCSAO) is +112 +- 25 and -220 +- 25. We measure +114 +- 9 and -277 +- 9. The well-measured night-sky lines in those two exposures are within 14 km/s of their places.

# Not in the script

- Infrared: PHOENIX model spectra fitted to twelve bands bluer than 1 micron (GALEX, SDSS, Pan-STARRS) predict K = 16.7 for the visible star alone. UKIDSS measures 16.85 +- 0.06, so there is no extra light. At the Gaia DR4 distance (parallax 0.46 +- 0.05 mas) an ordinary star of 0.57 solar masses (absolute K 5.15, table of Pecaut & Mamajek 2013, updated online) would have K = 16.8, about as bright as everything we see.
- SOAR velocities at the same period with the phase left free: the published points give K = 189 +- 9 km/s, chi-square 16.7 for 12 points, fastest approach 0.04 orbit (27 minutes) later than in our orbit; our own reduction gives 170 +- 29. The frame headers give the start of each exposure (the lamp frames follow a full exposure later), so a mix-up of start and end times does not explain the shift.
- Gaia DR4 brightness was used by two of the other measurements for the clock, with the same period.
