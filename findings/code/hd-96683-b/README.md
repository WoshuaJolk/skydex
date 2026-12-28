# A 24.2 yr Orbit and 0.50 M_sun Dynamical Mass for the Companion to the K0III Giant HD 96683 with 40-Sigma Blind Gaia DR4 RVS Confirmation

Authors: Ayan Mitra and Phuong M. Cao (equal contribution, University of Illinois Urbana-Champaign).
License: CC BY 4.0 (note and tables), MIT (verification script).

## Reproduce
```bash
python verify.py
```
Requires only `numpy`, `scipy`, and `pandas`. All input tables are packaged under `data/`:
- `data/gaia_dr4_transits.csv` (77 Gaia DR4 transits)
- `data/gaia_dr4_ccd.csv` (682 individual AL CCD measurements)
- `data/radial_velocities.csv` (11 archival radial velocities)
- `data/hgca_brandt2021.json` (Brandt 2021 Hipparcos-Gaia proper motion)
- `data/best_fit_and_posterior.json` (4-chain MCMC posterior summary, split R-hat, AR(1) CCD MAP, LOTO bounds)
- `data/gaia_dr4_rvs_blind.csv` (35 unfitted Gaia DR4 RVS epochs)
