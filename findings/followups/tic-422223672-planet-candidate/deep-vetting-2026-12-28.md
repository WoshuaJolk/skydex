---
parent: tic-422223672-planet-candidate
id: deep-vetting-2026-12-28
title: "TIC 422223672: four on-target transits support an unconfirmed 41.48-day planet candidate"
kind: follow-up
author: "Sean League (@nadventr2)"
date: "2026-12-28"
summary: "December 28, 2026 deep vetting finds four on-target transits of TIC 422223672 at P = 41.476747 d. It remains an unconfirmed non-TOI planet candidate pending speckle/AO imaging and ground radial velocities."
images:
  figure: findings/followups/tic-422223672-planet-candidate/assets/deep-vetting-2026-12-28/transits.webp
  figure_caption: "TIC 422223672: four TESS transits in sectors 16, 17, 77, and 83, and the folded light curve."
evidence:
  - label: "Transits"
    value: "4"
    dim: "TESS sectors 16, 17, 77, and 83"
  - label: "Period"
    value: "41.476747 ± 0.000026 d"
  - label: "Epoch"
    value: "2458744.95170 ± 0.00071 BJD_TDB"
  - label: "Duration"
    value: "2.549 ± 0.059 h"
  - label: "Depth"
    value: "10915 ± 211 ppm"
    dim: "Combined 2x2 box depth"
  - label: "Difference-image PRF offset"
    value: "2.31 arcsec"
    dim: "Scatter 1.57 arcsec; bootstrap uncertainty 0.73 arcsec"
  - label: "ExoFOP-TESS"
    value: "0 TOIs, 0 CTOIs"
    dim: "Checked 2026-12-28"
---

## Findings
Deep vetting on December 28, 2026 of all eight available TESS sectors (16, 17, 56, 57, 76, 77, 83, and 84) finds **four transits**, in sectors 16, 17, 77, and 83. The predicted sector 57 transit falls in a data gap.

| Parameter | Value |
| --- | --- |
| Period | 41.476747 ± 0.000026 d |
| Epoch | 2458744.95170 ± 0.00071 BJD_TDB |
| Duration (T14) | 2.549 ± 0.059 h |
| Depth | 10915 ± 211 ppm (combined 2x2 box depth; SNR 51.8) |

- **Localization:** Difference-image PRF fits place the lost light on TIC 422223672, with a combined offset of 2.31 arcsec (scatter 1.57 arcsec; bootstrap uncertainty 0.73 arcsec). The nearest other Gaia source, 10.08 arcsec away, fits worse by Δχ² = 264.6.
- **False-positive checks:** The half-period epochs are flat, ruling out 20.738 d, and phase 0.5 shows no secondary eclipse. No neighbor within 36 arcsec is bright enough to produce the dip, and ZTF clears the bright-enough neighbors from 39 to 74 arcsec where it has samples. Gaia DR4 radial velocities show no significant orbit at this period (3σ limit K < 9.12 km/s).
- **Catalog status:** ExoFOP-TESS remains clear as of December 28, 2026, with 0 TOIs and 0 CTOIs.
- **Caveats:** Only four transits are covered, and only one is an odd epoch; the 2x2 odd/even depth difference is 2.8σ and is not decisive. The transit has a short flat bottom (T23/T14 = 0.187), consistent with a high impact parameter. Several variable-star catalogs could not be requeried because of service errors.

## Status
TIC 422223672 survives as an **unconfirmed non-TOI planet candidate**, pending speckle or adaptive-optics imaging and ground-based radial velocities.

## Link
- [TIC 422223672 star page](https://tesseclipses.com/tic-422223672/)
