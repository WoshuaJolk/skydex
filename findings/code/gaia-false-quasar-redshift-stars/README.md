# Files

`verify.py` recomputes the quoted numbers from the tables here (numpy only, a few minutes). `make_figure.py` draws the figure.

| File | Content |
|---|---|
| `stars.csv` | The stars: positions, Gaia colour, parallax, distance (1 / parallax), absolute G (no dust correction), Gaia's false redshifts in DR3 and DR4, period and time of mid-eclipse |
| `spike_histogram.csv` | Gaia sources with parallax over 5 sigma, counted in redshift steps of 0.005, DR3 and DR4 |
| `spike_stars.csv` | The 946 stars inside the pile-ups (absolute G fainter than 4, G brighter than 19.5) and 335 in windows beside them, with their type in AAVSO VSX (copy of November 2026). `cataclysmic` is 1 for cataclysmic variables, novae and nova-like stars, uncertain types included |
| `gaia_epochs.csv` | Gaia DR4 brightness on every visit. Times: Barycentric Julian Date minus 2457000, TDB (converted from Gaia's TCB) |
| `tess_*.csv` | TESS light from the full-frame images (cut-outs from MAST), background and slow changes removed, 10-minute averages, electrons per second, same time system. TESS's own correction to the centre of the solar system holds for the middle of each detector; it was replaced by the one for the star |

# How the stars were chosen

1. Gaia's table of quasar candidates (`qso_candidates`, DR3 and DR4), column `redshift_qsoc`. The table is built to be complete, not pure: Gaia's own quasar probability in DR3 is only 0.02 for J0718-2025 and 0.11 for J2144-5015, and in DR4 0.04 for J1740-5512. Windows: DR3 4.345 to 4.380 and 1.335 to 1.352, DR4 1.335 to 1.355 and 4.335 to 4.360, G brighter than 19.5. Comparison windows: DR3 4.27 to 4.325 and 4.40 to 4.44, DR4 1.295 to 1.32 and 1.385 to 1.41. J1740-5512 and J1435-4910 come from DR4 (1.35), the other four from DR3. In DR4 those four carry another redshift, 1.02 to 1.04.
2. Parallax over 5 sigma and absolute G fainter than 4 gives 946 stars. We set aside those listed as cataclysmic variables or with a class in VSX, SDSS or the spectral-type list of Skiff, and later those found as such in papers. Stars in the Hα catalogue HELIX were marked but kept (12 of the 48 below, among them J1435-4910 and J1813-3800). Of the rest, 48 have BP-RP below 0.95 and vary strongly in Gaia DR4 (over 0.15 mag).
3. A box search (1.2 to 12 hours) in Gaia's light curves, then TESS at the same positions.

Published periods that this search gave back: Gaia DR4 5437167737603965568, 2.4784 h, and 5822261072394880384, 3.379 h (Raymond Flanagan, Zenodo 25457142 and 25305464), 6132026341527645312, 3.7286 h (TIC 72177745, Brian Jordan, Skydex `tess-200s-wd-planet-cbls-mega-survey`), and 2930034080971245824 (J0718-2025), 2.768923 h (ZTFJ0718-2025, eclipsing and accreting, Jan van Roestel 2026, Zenodo 15007293). It missed the periods of five others among the 48 that Flanagan has published (Zenodo 25091968, 25301961 and 25305464), so it is not complete.

A seventh star, Gaia DR4 5605936385852247424 (J0712-3044, 3.4079 h), hardly flickers, so it probably accretes little. Wentao Li lists it as an eclipsed white dwarf (Skydex `white-dwarfs-eclipsed-by-likely-brown-dwarfs`). It is not claimed here and serves as the steady comparison star.

# Columns of the table in the entry

- Period and mid-eclipse: a straight line through the eclipse times of the TESS sectors and one of Gaia. The formal errors are 0.000001 to 0.000002 h and 0.0002 to 0.0006 day; the eclipses are not quite symmetric, so take the times as good to about 0.001 day.
- Eclipse: the deepest Gaia point below the median of the visits outside eclipse within 120 days.
- Flicker: pairs of Gaia visits less than 2.2 hours apart, both outside eclipse; rms difference over the square root of 2, after two harmonics of the orbit are fitted and removed. Without that step: 0.07 to 0.12 mag. The steady star J0712-3044 gives 0.02 (0.05 without that step). Gaia's own errors are about 0.01 mag.
- Slow changes: span of the yearly medians outside eclipse: 0.19, 0.37, 0.39, 1.09, 0.11 and 0.12 mag, in the order of the table.

# Timing test

- Blind searches of the Gaia visits alone and of each of the 29 TESS sector light curves alone give the same period for each star.
- Period and eclipse time from TESS alone (2020 to 2026), run back to Gaia (2014 to 2020): the 41 Gaia points deeper than 60% of the deepest lie 0.002 to 0.043 cycles from the time TESS gives. No equally deep point lies outside the eclipse.
- The other way round is weaker, because Gaia alone fixes the period less well: the TESS eclipses then fall 0.02 cycles or less from the prediction for four stars, and 0.13 and 0.18 for J1435-4910 and J1813-3800.
- With one period for both, the eclipse times miss by at most 0.02 cycles.
- ZTF, a third telescope, saw two of them: 27 of its 28 faint points of J0718-2025 (over 0.5 mag) and all 8 of J0811-3021 fall within 0.06 cycles of mid-eclipse.

# Other checks

- Colour: about 3,400 Gaia DR3 stars within 40 parsecs (parallax over 25 mas and over 50 sigma, G 7.5 to 11.5). For each of the six, 900 to 1,300 of them have an absolute G within 0.75 mag, and none of those is as blue. Medians of BP-RP at the same brightness: 1.2 to 1.8.
- Gaia DR4 tables: the short-timescale table has the periods of J0718-2025, J0811-3021, J1435-4910 and J1813-3800, and 1.0610 h, a third of the period, for J1740-5512. The classifier's feature table (`hybrid_frequency`) has the periods of all five. The class "eclipsing binary" comes from the classifier; none of the six is in the table of eclipsing binaries.
- X-rays: eRASS1, ROSAT, 4XMM-DR13 and 2SXPS were searched within 9 arcsec for 51 candidates and 204 empty positions beside them. 12 candidates have a source, no empty position has one; none of the six has one. As a rough guide, a limit of 5e-14 erg/s/cm2 in eRASS1 is 1e31 to 3e31 erg/s at 1.3 to 2.1 kpc, and many accreting white dwarfs are fainter.
- Nature: a hot subdwarf or a white dwarf with a red dwarf beside it, without any gas flowing, can also eclipse at these periods. Such pairs should not flicker, and in many the red dwarf is heated on one side, which gives extra light around the time opposite the eclipse. In TESS the light there is at most 4% of the eclipse depth above the rest. Only a spectrum can settle it.
- Spectra: none of the six is in SDSS DR20, and the ESO archive has none, raw or reduced, within about an arcminute (a star in NGC 300 as control). Gaia DR4's per-visit low-resolution spectra (DataLink, EPOCH_SPECTRUM_XP), median over the visits: the mean red flux in samples 15 to 17 (Hα) divided by that in samples 20 to 35 is 0.85, 0.96, 1.01, 0.94, 0.98 and 0.98 in the order of the table, errors 0.01 to 0.03. The 30 quiet white dwarf candidates nearest in colour and brightness, out of 400, have a median of 0.82 to 0.83 with a spread of 0.01 to 0.03. The excess is 1.2 spreads for J0718-2025, so not detected, and 5 to 16 spreads for the other five; for J2144-5015 it is 4 times its own error. A rule fixed earlier for other stars (over 4 spreads and over 4 errors) flags 4 of the 400 quiet ones. These spectra are not attached.
- Other listings: GLADE+ and NED carry J2144-5015 as a galaxy (WISEA J214435.63-501521.9). Its parallax of 6.9 sigma and its eclipses say it is a star.

# Data

ESA Gaia DR3 and DR4 (DPAC), CC BY-NC 3.0 IGO. TESS full-frame images (MAST at STScI). ZTF through SNAD. AAVSO VSX. eRASS1 (Merloni et al. 2024) and ROSAT (Voges et al. 1999) through VizieR.
