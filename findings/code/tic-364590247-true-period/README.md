# TIC 364590247: files

- `light_curve.csv`: TESS brightness in 15-minute bins (30-minute data before 2020), divided by a straight line fitted outside the event. Times are BTJD (BJD - 2457000).
- `eclipses.csv`: date, sector, mean light lost within 25 minutes of the predicted middle, and scatter outside the event. The times come from the fitted period, not from timing each event.
- `check_depths.py`: measures those depths again.

Events Q1 to Q3 are not eclipses: they are the first three dates predicted by the 34.988-day period of Tey et al. (2023), counted from the first eclipse. The masses and the orbit are not recomputed here.
