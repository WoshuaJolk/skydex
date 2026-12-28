# WDJ000844.56-254142.62 (Gaia DR4 2335510753509244032)

- `brightness.csv`: 238 single measurements. Time is BJD (TDB), middle of the exposure; `mag` as published (Gaia G in Vega, the others in AB).
- `colours.csv`: ten catalogue brightnesses (AB), the dimming per unit of dust E(B-V), and the surface brightness of model stars in the same filters. Column names give the family and the temperature in thousands of kelvin: `tmap6` to `tmap8` pure hydrogen at log g 6 to 8, `montrealDA` hydrogen and `montrealDB` helium at log g 8, `blackbody`.
- `check.py`: recomputes every number on the page (numpy only, about five minutes) and writes `numbers.json`.
- One caution about `check.py`: it widens the errors of each filter until the points scatter normally around a wave at Gaia's period, and the ground-only search uses those errors. So it repeats that search with errors widened to the plain scatter, with no use of Gaia at all. This also finds 36.4592 minutes first (gain 39, best elsewhere 32).
- Not in `check.py`: the comparison with real hot stars. For 43 white dwarfs of 46,000 to 100,000 K in the SDSS DR7 catalogue (Kleinman et al. 2013) with good GALEX data and little dust, far ultraviolet minus red is -2.64 to -1.79 mag after the dust correction. For this star it is -2.82, with an error of about 0.08.
- `make_figure.py`: draws the figure.
- `prepare.py`: how the two tables were made; it needs the raw downloads listed at its top.

Nine late DECam frames (2019 to 2023) were measured and left out: two are cloudy and the other seven are too few to test the clock.
