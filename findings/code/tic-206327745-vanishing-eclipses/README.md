# TIC 206327745: files

- `light_curve.csv`: TESS brightness in 15-minute bins (30-minute data in 2018), 3 x 3 pixel sum from the full-frame images, divided by a running 1.5-day median. Times are BTJD (BJD - 2457000).
- `eclipses.csv`: time, depth and length of the six eclipses, from three reductions (`a3`: 3 x 3 pixels, `c16`: 16 pixels, `qlp`: the MIT Quick-Look Pipeline).
- `missing_eclipses.csv`: the windows where an eclipse was expected and none was found, with the share of the window that has data and the share of fake dips of 3, 5, 10, 50 and 110 parts per thousand that we recovered. A window with low coverage or low recovery proves nothing.
- `check_depths.py`: measures the depths again from `light_curve.csv`.
- `gaia_spectra_by_phase.csv`: the 66 public Gaia DR4 spectra (2014 to 2019), averaged in 8 equal steps of the 22-day orbit. The motion on the 555-day orbit and the velocity of the system are removed, and the continuum is divided out. `mean_phase` counts from the expected main eclipse. `orbit_velocity_km_s` is the inner orbit fitted to these same spectra.
- `gaia_spectrum_mean.csv`: all 66 spectra averaged at the velocity of the star. `model_star` is the Gaia spectrum of a bright star of similar type (Gaia DR4 5381537023379295232), used as the model.
- `check_spectra.py`: measures the velocity in each step again.

Limits of these files:
- The expected windows come from an exploratory three-body model whose chains have not converged.
- The phase coverage quoted on the page (100 % in 2026, 92 % in 2018, 85 % in 2020, no 3-hour median dip of 2 % or more) was measured after extra masking of bad stretches. `light_curve.csv` does not carry those masks and still contains instrumental dips; sector 105, mostly spoiled by scattered light, is left out. `check_depths.py` therefore checks only the depths and the expected windows.
- The recovery shares are somewhat optimistic: simple fake dips were added after binning and tested at their true time.
- The three reductions use the same pixels, so they are not independent, and their depths differ by more than the formal errors.
- The search for the other two stars used the single spectra, not these averages. We tried velocity half-swings of 17, 20 and 23 km/s for the third star and 50 to 95 km/s in steps of 5 for the companion, with two cool model stars (Gaia colour BP-RP 1.35 and 1.93). A detection needed a chi-square gain of 12 and a chance below 1 % against 400 wrong orbits; we found 6.9 (2.0 %) for the third star and 5.1 (4.5 %) for the companion.
- The recovery shares come from fake stars added to the real residuals, with the sign of each spectrum flipped at random so that the noise keeps its correlations, and with both parts of the rule applied. The main star's template was kept fixed. The lowest shares, over the velocities tested, were 91 % at half of the light for the third star and 99 % at a quarter of the light for the companion. For a much cooler star (BP-RP 2.56) they drop to 55 % and 63 %. These are sensitivities of the search, not measured upper limits. All model stars have nearly solar metal content, while this star may be metal-poor.
- Gaia data: ESA/Gaia/DPAC, CC BY-NC 3.0 IGO.
