# two-stars-massive-white-dwarf-companions-hendrik

- `velocities.csv`: velocities from single DESI DR1 exposures, relative to the centre of mass. Second, independent measurement.
- `catalog.csv`: positions, periods, assumed masses of the visible stars.
- `analyze.py`: orbit fit and minimum companion mass (needs numpy).
- `pipeline/desi_exposures.py`: streams one public DESI `spectra-*.fits.gz` file and keeps the exposures of one star.
- `pipeline/velocities.py`: cross-correlates these exposures against their own mean spectrum in two or three camera arms.
