# TIC 206327745: files

- `light_curve.csv`: TESS brightness in 15-minute bins (30-minute data in 2018), 3 x 3 pixel sum from the full-frame images, divided by a running 1.5-day median. Times are BTJD (BJD - 2457000).
- `eclipses.csv`: time, depth and length of the six eclipses, from three reductions (`a3`: 3 x 3 pixels, `c16`: 16 pixels, `qlp`: the MIT Quick-Look Pipeline).
- `missing_eclipses.csv`: the windows where an eclipse was expected and none was found, with the share of the window that has data and the share of fake dips of 3, 5, 10, 50 and 110 parts per thousand that we recovered. A window with low coverage or low recovery proves nothing.
- `check_depths.py`: measures the depths again from `light_curve.csv`.

Limits of these files:
- The expected windows come from an exploratory three-body model whose chains have not converged.
- The phase coverage quoted on the page (100 % in 2026, 92 % in 2018, 85 % in 2020, no 3-hour median dip of 2 % or more) was measured after extra masking of bad stretches. `light_curve.csv` does not carry those masks and still contains instrumental dips; sector 105, mostly spoiled by scattered light, is left out. `check_depths.py` therefore checks only the depths and the expected windows.
- The recovery shares are somewhat optimistic: simple fake dips were added after binning and tested at their true time.
- The three reductions use the same pixels, so they are not independent, and their depths differ by more than the formal errors.
