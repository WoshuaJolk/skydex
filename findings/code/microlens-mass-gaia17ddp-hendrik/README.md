# microlens-mass-gaia17ddp-hendrik

- `gaia_photometry.csv`: Gaia DR4 epoch photometry.
- `gaia_astrometry.csv`: Gaia DR4 epoch astrometry, averaged per transit, along-scan position. Three outliers beyond 4 sigma are left out.
- `analyze.py`: fits the light curve, then the shift on the sky (needs numpy and scipy).

Added 2026-12-29: `fit_two_blend_models.py` reads `photometry.csv` and `astrometry.csv` (per-visit averages from Gaia DR4) and fits the lens mass with the second star unlensed and lensed. `result_gaia17ddp.json` is its output. It replaces the mass from `analyze.py`.
