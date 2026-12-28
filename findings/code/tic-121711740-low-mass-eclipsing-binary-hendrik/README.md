# tic-121711740-low-mass-eclipsing-binary-hendrik

- `photometry.csv`: TESS brightness around five eclipses (200 s images, 3x3 pixel aperture, background subtracted, straight line removed).
- `catalog.csv`: position, period and eclipse times.
- `analyze.py`: eclipse depths, period and the next eclipses (standard library only).
- `pipeline/tess_eclipses.py`: reads the public TESS image cubes and measures the eclipses, for example `python3 tess_eclipses.py 107 2026/225` (needs numpy, astropy, requests).
