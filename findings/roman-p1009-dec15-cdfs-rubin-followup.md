---
id: roman-p1009-dec15-cdfs-rubin-followup
name: "Roman WFI P1009 4-Filter Follow-Up of 6 Rubin CDFS Transients (lead: AT 2026apnm)"
batch_count: 6
short_description: "Simultaneous 0.11 arcsec 4-filter Roman WFI follow-up and 6-dither stacks of six Rubin CDFS transients"
claim: "Simultaneous 2026-12-15 NASA Roman WFI Program 1009 observations (F062, F106, F158, F213 at 0.11 arcsec/px) detect six of our Rubin LSSTCam Chandra Deep Field South transients, separating off-nuclear supernovae (AT 2026apnm at 0.78 arcsec, AT 2026aouq blue knot at 0.40 arcsec) from nuclear events and boosting Legacy-DR10-blank AT 2026apco to 25.6 sigma in F158 in a 6-dither multi-detector stack."
claim_type: multi-wavelength follow-up
kind: transient-followup
uat:
  - Supernovae
  - Near infrared astronomy
  - Transient sources
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  survey: legacy
  cutout_label: "AT 2026apnm CDFS field · Legacy DR10 reference"
  fov_arcsec: 24
  figure: findings/assets/roman-p1009-dec15-cdfs-rubin-followup/figure.webp
  figure_caption: "4-filter (F062, F106, F158, F213) Roman WFI Program 1009 cutouts of six Rubin LSSTCam CDFS transients."
coords:
  ra_deg: 53.16204
  dec_deg: -27.95004
identifiers:
  - AT 2026apnm
  - AT 2026apbp
  - AT 2026apcr
  - AT 2026apmq
  - AT 2026aouq
  - AT 2026apco
summary_rows:
  - label: Targets followed up
    value: "6 Rubin CDFS transients"
    dim: "Roman PID 1009 (2026-12-15)"
  - label: Bandpasses
    value: "F062, F106, F158, F213"
    dim: "0.11 arcsec/px space NIR resolution"
  - label: Deep stack boost
    value: "AT 2026apco: 25.6 sigma F158"
    dim: "6 dithers across WFI14+WFI16; DR10-blank"
  - label: Off-nuclear resolved
    value: "AT 2026apnm & AT 2026aouq"
    dim: "0.78 arcsec and 0.40 arcsec host offsets"
reproduce:
  files:
    - path: findings/code/roman-p1009-dec15-cdfs-rubin-followup/cdfs_6_roman_followup.csv
      label: 4-filter single-frame and 6-dither stacked Roman WFI SNR and host-offset table
  data_inputs: "Public NASA Roman WFI Program 1009 Level-2 _cal.asdf exposures (2026-12-15, MAST) and Rubin LSSTCam WIS-TNS coordinates."
credit:
  observed_by: "NASA Roman Space Telescope (WFI Program 1009), Vera C. Rubin Observatory"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "NASA Roman Space Telescope WFI + Vera C. Rubin Observatory"
  release: "Roman PID 1009 public MAST Level-2 (2026-12-15)"
  usage_rules: "Public NASA/STScI MAST data"
---

## Summary

Simultaneous `2026-12-15` Roman WFI Program `1009` Level-2 `_cal.asdf` imaging across Chandra Deep Field South captures six of our Rubin LSSTCam WIS-TNS discoveries in four filters (`F062, F106, F158, F213`, `0.11"/px`), providing space-based host-offset astrometry and NIR counterpart verification.

## Key Measurements

- **Off-nuclear supernovae resolved:** `AT 2026apnm` (`F158 = 30.2 sigma`, `F213 = 23.9 sigma`) cleanly separates from its compact host nucleus by `~0.78"`; 6-dither stacking of `AT 2026aouq` (`F106 = 16.8 sigma`, `F158 = 17.1 sigma`) resolves a blue compact knot dead-center on the Rubin position (`F062/F106`) `~0.4"` NE of a red extended host (`F158/F213`).
- **DR10-blank red counterpart confirmed:** `AT 2026apco` (undetected in Legacy DR10 and `F062`) rises from `6.2 sigma` in a single `F158` frame to **`25.63 sigma` in `F158`** (`13.40 sigma` `F106`, `7.98 sigma` `F213`) in a 6-dither WCS-aligned median stack across `WFI14` and `WFI16` (`5/5` individual frames).
- **Nuclear transients:** `AT 2026apbp` (`47.2 sigma F158`), `AT 2026apcr` (`47.2 sigma F158`), and `AT 2026apmq` (`17.8 sigma F158`) lie within `0.02"-0.09"` of their compact host cores.

## Caveat

Aperture SNRs measure combined transient plus compact host-core light in `2026-12-15` frames without pre-explosion Roman template subtraction.
