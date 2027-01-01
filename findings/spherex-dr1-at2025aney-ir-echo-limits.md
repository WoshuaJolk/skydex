---
id: spherex-dr1-at2025aney-ir-echo-limits
name: "AT 2025aney (SPHEREx DR1 1.6-4.4 um Mid-IR Dust-Echo Upper Limits)"
short_description: "10-star calibrated SPHEREx DR1 photometry sets 3-sigma mid-IR dust-echo limits (65-190 uJy) on AT 2025aney"
claim: "Using 10 pre-outburst and 10 post-outburst NASA SPHEREx DR1 Level-2 frames normalized by 10 constant nearby 2MASS stars, we detect the host of the 380-day Rubin nuclear transient AT 2025aney (163-244 uJy across 1.6-4.4 um) and place 3-sigma mid-IR dust-echo upper limits of <= 65 uJy (D3), <= 115 uJy (D4), and <= 190 uJy (D5) through MJD 61055, refuting an apparent 26-45% brightening seen in uncalibrated 3-frame snapshots."
claim_type: null-result
kind: infrared-upper-limits
uat:
  - Infrared astronomy
  - Transient sources
  - Tidal disruption
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-22"
viewer: figure
images:
  cutout: null
  survey: legacy
  cutout_label: "AT 2025aney EDFS host · Legacy DR10 reference"
  fov_arcsec: 24
  figure: findings/assets/spherex-dr1-at2025aney-ir-echo-limits/figure.webp
  figure_caption: "Pre-outburst, post-outburst, and difference SPHEREx DR1 coadds (D3-D5, 1.6-4.4 um) of AT 2025aney."
coords:
  ra_deg: 61.17655
  dec_deg: -47.34687
identifiers:
  - AT 2025aney
  - AT 2025anex
  - AT 2026apms
summary_rows:
  - label: SPHEREx-D3 (1.6-2.4 um)
    value: "+0.22 sigma (<= 65 uJy)"
    dim: "ref-star scale 1.067x (10 2MASS stars)"
  - label: SPHEREx-D4 (2.4-3.8 um)
    value: "+0.10 sigma (<= 115 uJy)"
    dim: "ref-star scale 0.989x"
  - label: SPHEREx-D5 (3.8-4.4 um)
    value: "+0.66 sigma (<= 190 uJy)"
    dim: "ref-star scale 0.996x"
  - label: TESS overlap check
    value: "0 simultaneous sectors"
    dim: "5 TESS sectors were 15.5-421 d pre-outburst"
reproduce:
  files:
    - path: findings/code/spherex-dr1-at2025aney-ir-echo-limits/spherex_ir_echo_limits.csv
      label: 10-reference-star calibrated SPHEREx DR1 pre/post fluxes and 3-sigma limits
  data_inputs: "Public NASA SPHEREx DR1 Level-2 spectral images (IRSA), 2MASS PSC reference stars, and MAST TESS FFI sector timings."
credit:
  observed_by: "NASA SPHEREx (DR1), Vera C. Rubin Observatory, NASA TESS"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "NASA SPHEREx DR1 + Vera C. Rubin Observatory"
  release: "SPHEREx DR1 Level-2 (Nov 2026)"
  usage_rules: "Public NASA/IPAC IRSA data"
---

## Summary

NASA SPHEREx DR1 covers eight of our 2025-2026 Rubin LSSTCam nuclear transients with `290-393` Level-2 spectral frames each. While an uncalibrated 3-frame snapshot on the 380-day EDFS nuclear transient **AT 2025aney** (`RA = 61.17655 deg, Dec = -47.34687 deg`, `g = 21.54`, dead-nuclear host in Euclid DR1) showed an apparent `+26%` to `+45%` rise in `D3-D5`, expanding to `10` pre-outburst vs. `9-10` post-outburst frames normalized by **10 constant nearby 2MASS (`Ks = 12.0-14.5`) reference stars** reveals zero statistically significant mid-IR brightening through DR1 end (`MJD 61055`).

## Calibrated Measurements & Controls

| Band (`um`) | Pre (`uJy`) | Post (`uJy`) | 10-Ref Scale | Corrected `Delta F` | Significance | `3 sigma` Limit |
|---|---:|---:|---:|---:|---:|---:|
| `SPHEREx-D3` (`1.6-2.4`) | `243.9 +/- 15.1` | `265.2 +/- 14.4` | `1.067x` | `+4.5 uJy` | `+0.22 sigma` | `<= 65 uJy` |
| `SPHEREx-D4` (`2.4-3.8`) | `200.6 +/- 37.7` | `202.2 +/- 9.9` | `0.989x` | `+3.9 uJy` | `+0.10 sigma` | `<= 115 uJy` |
| `SPHEREx-D5` (`3.8-4.4`) | `162.5 +/- 36.2` | `202.9 +/- 50.7` | `0.996x` | `+41.3 uJy` | `+0.66 sigma` | `<= 190 uJy` |

- **Control targets:** `AT 2026apms` (`290` frames) shows a flat `~301 uJy` host (`+0.9%` in `D3`); `AT 2025anex` (`376` frames) is below single-frame SPHEREx noise (`SNR = -0.04` to `+0.73`).
- **TESS FFI timing audit:** All five TESS sector overlaps (`AT 2026apee`/`apef` Sec 92, `AT 2025anex` Sec 91, `AT 2026apms` Sec 89, `AT 2025aney` Sec 97) occurred `15.5-421 d` **before** the Rubin outbursts, providing pre-explosion baselines only.
- **Methodological takeaway:** Small-sample (`n = 3`) SPHEREx LVF frame comparisons can produce `~30-45%` false apparent brightenings unless normalized by `>= 10` constant reference stars over `>= 10` frames.
