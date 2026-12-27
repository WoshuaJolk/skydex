# TIC 232615051: files

- `light_curve.csv`: TESS brightness in 15-minute bins (30-minute data before 2020), divided by a straight line fitted outside the event. Times are BTJD (BJD - 2457000).
- `eclipses.csv`: date, sector, mean light lost within 25 minutes of the predicted middle, and scatter outside the event. The times come from the fitted period, not from timing each event.
- `check_depths.py`: measures those depths again.

A = main eclipse, B = second eclipse; the number counts orbits from the first one listed. The second-eclipse bin in sector 16 holds a single 30-minute point. Light from the MIT Quick-Look Pipeline.
