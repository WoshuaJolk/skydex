# Four-Year Blind HARPS Confirmation and 19 yr Updated Orbit of the M-Dwarf Companion HIP 116374 B (Version 2.0)

Authors: Ayan Mitra and Phuong M. Cao (equal contribution, University of Illinois Urbana-Champaign).
License: CC BY 4.0 (note and tables), MIT (verification script).

## Reproduce
```bash
python verify.py
```
Requires only `numpy`, `scipy`, and `pandas`. All input tables are packaged under `data/`:
- `data/gaia_dr4_transits.csv` (81 Gaia DR4 transits)
- `data/gaia_dr4_ccd.csv` (715 individual AL CCD measurements)
- `data/radial_velocities.csv` (29 archival radial velocities)
- `data/hgca_brandt2021.json` (Brandt 2021 Hipparcos-Gaia proper motion)
- `data/best_fit_and_posterior.json` (4-chain MCMC posterior summary, split R-hat, AR(1) CCD MAP, LOTO bounds)
