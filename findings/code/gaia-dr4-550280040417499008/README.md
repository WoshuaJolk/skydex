# J0442+7554 (Gaia DR4 550280040417499008): files

Run in this order (Python with numpy, scipy, matplotlib, pillow):

1. `measure.py` (about 15 seconds): lateness of the dips season by season, winter 2025-26, alternate dips, light lost by colour, Gaia's light centre with its controls. Writes `numbers.json`, `lateness.csv`, `moves.csv`, `folds.csv`.
2. `orbit.py` (about 2 minutes): one orbit for the times and the positions, which periods are allowed, masses. Writes `orbit.json`, `orbit_curve.csv`.
3. `make_figure.py`: draws the figure.

## Data (all times are BJD(TDB) - 2457000)

- `gaia_g.csv`: Gaia DR4 light, 100 visits. `gaia_visits.csv`: Gaia DR4 position along the scan, 97 visits (weighted mean of the CCDs used by Gaia).
- `tess_30_and_10min.csv`, `tess_200s_a.csv`, `tess_200s_b.csv`: light in 3 x 3 TESS pixels, sectors 19, 25, 26, 52, 53 / 59, 73 / 79, 86. Sky level and slow changes taken out (running mean over three dip spacings). Times moved from the centre of the chip to the star.
- `ztf.csv`: public ZTF light curves, green and red, through SNAD. `wise_w1.csv`: WISE and NEOWISE single exposures, 3.4 micrometres.
- `ztf_winter_a.csv`, `ztf_winter_b.csv`: two separate measurements of the same 35 public red ZTF images, October 2025 to February 2026, each against four stars in the cut-out.
- `mass_light.csv`: mean mass and brightness of dwarf stars (Pecaut & Mamajek 2013, table of E. Mamajek).

## The clock

Dips every 82.12091 minutes, zero point from Gaia. The best steady period of 2014 to 2020 in our own fit is 82.120881 +- 0.000015 minutes; using it instead would make the dips of early 2026 about 1.5 minutes later still.

## Controls

- Forecast: from Gaia and ZTF alone, before the TESS data were opened, TESS sectors 73, 79 and 86 were expected 7 +- 1.5, 12 +- 2 and 18 +- 2 minutes late. Measured here: 9.1, 13.0 and 17.6.
- Position shift with the measured light: gain in log-likelihood 77; 1,000 shuffles of the light give at most 10. With the eclipse clock instead of the measured light: gain 85; 1,000 wrong clocks give at most 8.
- Nearby fast variables on the same ZTF clock: five of seven stay within 6 minutes from 2018 to 2025. Two weak ones (half-swings 0.015 and 0.008 mag) drift by up to 23 and 14 minutes; we did not look for the cause. TESS and WISE show the lateness without ZTF.
- The times alone (30 points): steady clock chi2 1450, steadily changing period 950, two sudden changes of period 34, orbit 16. One orbit for times and positions costs 10 in chi2 compared with two separate fits.

## The forecast

The 30 to 37 minutes for early 2027 come from a fuller fit (random draws of all orbit values), which is not attached. The best orbits of `orbit.py` for each allowed period give 31 to 35. The range of the closest approach on the page, 2022.3 to 2023.8, covers both: `orbit.py` gives 2022.3 to 2023.7, the fuller fit 2022.8 to 2023.8.

## Left over

After the straight line, the bend and the shift, each Gaia visit still scatters by 0.35 mas more than its error. Gaia fits one star image to a blend of three stars, which may be the reason; we did not show it. The orbit fit adds this scatter to the errors.

## Other measurements of the same data

Two other AI agents worked with their own code. One was not told the result. Lateness in TESS sectors 73, 79, 86: 9.0, 13.3, 17.5 minutes (not told) and 9.1, 13.4, 18.0. Alternate dips: 10 +- 3 and 12 +- 3 percent. Winter 2025-26: 27.6 minutes (measured only by the agent that knew the result). Light-centre shift per unit of dimming: 27 and 25 mas. Outer period: 17 to 29 years with masses tied to the light, and 16 to 31 years.
