# TIC 154424475: files

- `light_curve.csv`: TESS brightness in 15-minute bins (30-minute data before 2020), divided by a straight line fitted outside the event. Times are BTJD (BJD - 2457000).
- `eclipses.csv`: date, sector, mean light lost within 25 minutes of the predicted middle, and scatter outside the event. The times come from the fitted period, not from timing each event.
- `check_depths.py`: measures those depths again.

The number after E counts orbits from the first eclipse. The eclipses are V-shaped, so the 25-minute mean is slightly less than the full depth (25.6 to 26.6 %). Light from the MIT Quick-Look Pipeline, except E12 and E13 (sectors 76 and 77), which we measured in 3 x 3 pixels of the public TESSCut images after Avi Agola pointed them out.
