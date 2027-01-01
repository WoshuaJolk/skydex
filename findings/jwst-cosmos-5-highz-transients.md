---
id: jwst-cosmos-5-highz-transients
name: "JWST/NIRCam COSMOS High-z Transients (lead: AT 2025anfq)"
batch_count: 5
short_description: "Five multi-band JWST/NIRCam high-z transients discovered by 3-band difference imaging of COSMOS PID 7417 vs 5893"
claim: "RANSAC 6-DOF affine-aligned 3-band JWST/NIRCam difference imaging (F115W, F200W, F356W; 0.012 arcsec RMS across 2.91 arcmin^2) between public COSMOS PID 7417 (2025-12-23) and COSMOS-3D PID 5893 (2024-11/12) discovers five multi-band high-redshift transients minted on WIS-TNS (AT 2025anfq, AT 2024aimw, AT 2024aimx, AT 2024aimy, AT 2025anfr; Bulk #302539)."
claim_type: new discovery
kind: supernova
uat:
  - Transient sources
  - Supernovae
  - James Webb Space Telescope
  - Near infrared astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  survey: legacy
  cutout_label: "AT 2025anfq COSMOS field · Legacy DR10 reference"
  fov_arcsec: 24
  figure: findings/assets/jwst-cosmos-5-highz-transients/figure.webp
  figure_caption: "3-band (F115W, F200W, F356W) JWST/NIRCam Epoch 1, Epoch 2, and difference montage of all five COSMOS transients."
coords:
  ra_deg: 149.910325
  dec_deg: 2.506329
identifiers:
  - AT 2025anfq
  - AT 2024aimw
  - AT 2024aimx
  - AT 2024aimy
  - AT 2025anfr
summary_rows:
  - label: Transients registered
    value: "5 multi-band JWST SNe"
    dim: "WIS-TNS Bulk #302539 (2026-12-26)"
  - label: Alignment precision
    value: "0.012 arcsec RMS"
    dim: "2.91 arcmin^2 overlap, 0 dipoles"
  - label: Redshift span
    value: "z_phot = 0.64 to F115W drop"
    dim: "COSMOS2020 host photo-z"
  - label: Prior archive matches
    value: "0 / 5 in TNS, Chandra, Milliquas"
    dim: "0 Gaia DR3 matches"
reproduce:
  files:
    - path: findings/code/jwst-cosmos-5-highz-transients/jwst_cosmos_5_transients.csv
      label: 3-band JWST/NIRCam photometry, astrometry, and COSMOS2020 host redshifts
  data_inputs: "Public JWST/NIRCam MAST mosaics from PID 7417 (PI C. Casey) and COSMOS-3D PID 5893 (PI K. Kakiichi); COSMOS2020 and Chandra COSMOS-Legacy catalogs."
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (NIRCam PID 7417 and PID 5893)"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "JWST NIRCam COSMOS"
  release: "Public MAST PID 7417 (2025-12-23) vs. PID 5893 (2024-12-17)"
  usage_rules: "Public NASA/STScI MAST data"
---

## Summary

Split-module RANSAC 6-DOF affine-aligned difference imaging (`0.38-0.42 px` / `0.012"` RMS across `2.91 arcmin^2`) comparing newly public **JWST/NIRCam PID 7417** (`2025-12-23`, PI C. Casey) against **COSMOS-3D PID 5893** (`2024-11-24` to `12-21`, PI K. Kakiichi) in `F115W`, `F200W`, and `F356W` reveals **five visually verified, zero-dipole multi-band transients**, all registered on WIS-TNS (`Bulk #302539`, 2026-12-26) with zero prior TNS, Chandra COSMOS-Legacy X-ray, Milliquas v8, or Gaia DR3 matches.

## Catalog

| TNS Name | Epoch | RA, Dec (deg) | `F115W / F200W / F356W` (AB) | Host & `z_phot` (COSMOS2020) |
|---|---|---|---|---|
| **AT 2025anfq** | NEW E2 (`2025-12-23`) | `149.910325, +2.506329` | `24.64 / 24.62 / 25.38` (`23/29/21 sigma`) | `0.21"` off-nuc, `z = 0.638` (`M_R ~ -18.3`) |
| **AT 2024aimw** | FADED E1 (`2024-12-17`) | `149.917178, +2.523722` | `27.38 / 26.66 / 26.85` (`7.5/18/14 sigma`) | `0.67"` off-nuc, `z = 1.469` (`M_I ~ -18.4`) |
| **AT 2024aimx** | FADED E1 (`2024-12-17`) | `149.893732, +2.479316` | `28.3 / 26.70 / 27.47` (`2.4/18/8.4 sigma`) | `0.22"` off-nuc, `z = 1.838` (`M_R ~ -19.0`) |
| **AT 2024aimy** | FADED E1 (`2024-12-17`) | `149.906291, +2.491621` | `>29 / 26.74 / 26.94` (`--/20/13 sigma`) | `F356W`-only NIR host (`z ~ 2.5-4+`, `F115W` dropout) |
| **AT 2025anfr** | NEW E2 (`2025-12-23`) | `149.918042, +2.519643` | `26.94 / 26.91 / 27.14` (`10.5/15/7.6 sigma`) | Hostless blank sky; stationary `0.008"` over 30 min |
