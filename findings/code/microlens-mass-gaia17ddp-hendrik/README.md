# microlens-mass-gaia17ddp-hendrik

- `gaia_photometry.csv`: Gaia DR4 epoch photometry.
- `gaia_astrometry.csv`: Gaia DR4 epoch astrometry, averaged per transit, along-scan position. Three outliers beyond 4 sigma are left out.
- `analyze.py`: fits the light curve, then the shift on the sky (needs numpy and scipy).
