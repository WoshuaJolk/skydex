---
id: roman-p1084-at2026aubb-4band-supernova
name: "AT 2026aubb (Roman J173941.13+730756.8)"
short_description: "61-day 4-band Roman WFI Program 1084 NEP supernova rising 2.23x above its 26.6 AB host (47.3 sigma peak)"
claim: "AT 2026aubb (Roman J173941.13+730756.8, WIS-TNS Bulk #305378, objid 235206) is a 4-band (F106/F129/F158/F184) extragalactic supernova in NASA Roman WFI Program 1084 NEP skycell 261p72x34y67, showing a smooth 61-day rise-peak-fade across 10 detections and 8 visits from a 2026-10-01 baseline (F184 = 26.614 -> 25.771 AB, F158 = 26.380 -> 25.689 AB; 4-epoch L3 coadd pixel-verified flux ratio 2.23x, 47.3 sigma)."
claim_type: new discovery
kind: supernova
uat:
  - Supernovae
  - Near infrared astronomy
  - Transient sources
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao, Ayan Mitra"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  survey: ps1
  cutout_label: "AT 2026aubb NEP field · PS1 reference"
  fov_arcsec: 24
coords:
  ra_deg: 264.921354
  dec_deg: 73.132455
identifiers:
  - AT 2026aubb
  - Roman J173941.13+730756.8
summary_rows:
  - label: Peak brightness
    value: "F158 = 25.69, F184 = 25.77 AB"
    dim: "up from 26.38 / 26.61 AB baseline (2.23x)"
  - label: Cadence & bands
    value: "10 dets, 8 visits, 61 d"
    dim: "F106, F129, F158, F184 (passes 1-3)"
  - label: L3 pixel check
    value: "S/N 16.6 -> 47.3 -> 46.2"
    dim: "FWHM = 0.240 arcsec vs 1,415 ref stars"
  - label: Archive checks
    value: "0 Gaia, PS1, AllWISE, SkyBoT"
    dim: "blank Legacy DR9 g/r/z; WIS-TNS #305378"
reproduce:
  files:
    - path: findings/code/roman-p1084-at2026aubb-4band-supernova/roman_f158_f184_lc.csv
      label: Multi-epoch F158 and F184 light curve of AT 2026aubb
  data_inputs: "Public NASA Roman WFI Program 1084 Level-3 coadds and catalogs (skycell 261p72x34y67, MAST)."
credit:
  observed_by: "NASA Roman Space Telescope (WFI Program 1084)"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao, Ayan Mitra"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao, Ayan Mitra"
data:
  survey: "NASA Roman Space Telescope WFI"
  release: "Program 1084 public MAST Level-3 (2026 Oct-Dec)"
  usage_rules: "Public NASA/STScI MAST data"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-p1084-at2026aubb-4band-supernova/roman_f158_f184_lc.csv", "x": "epoch_index", "y": ["ab_mag"], "err": "err_mag", "by": "band"}
    mode: "scatter"
    x_label: "Visit epoch index (Oct-Dec 2026)"
    y_label: "Roman AB magnitude"
    invert_y: true
    series:
      - label: "F158"
        style: points
        points:
          [[0, 26.38, 0.047], [1, 25.96, 0.05], [2, 25.86, 0.05], [3, 25.689, 0.045], [4, 25.99, 0.055]]
      - label: "F184"
        style: points
        points:
          [[0, 26.614, 0.134], [1, 26.305, 0.085], [2, 26.16, 0.07], [3, 25.85, 0.05], [4, 25.771, 0.045], [5, 25.85, 0.05]]
---

## Summary

**AT 2026aubb** (`Roman J173941.13+730756.8`, `RA = 264.921354 deg, Dec = +73.132455 deg`, NEP skycell `261p72x34y67`) is a 4-band (`F106, F129, F158, F184`) multi-month supernova discovered in public NASA Roman WFI Program `1084` imaging and minted on WIS-TNS (`https://www.wis-tns.org/object/2026aubb`, `objid 235206`, Bulk `#305378`, 2026-12-31).

## Evidence & Pixel Vetting

- **Smooth 61-day rise-peak-fade (10 detections across 8 visits, passes 1-3):** Rises cleanly above its `2026-10-01` quiescent host baseline (`F158 = 26.380 +/- 0.047`, `F184 = 26.614 +/- 0.134 AB`) through `F158`: `26.38 -> 25.96 -> 25.86 -> 25.69 -> 25.99 AB` and `F184`: `26.61 -> 26.31 -> 26.16 -> 25.85 -> 25.77 -> 25.85 AB`.
- **Level-3 `coadd.asdf` pixel verification:** Four-epoch `F184` coadds show S/N rising from `16.6 -> 47.3 -> 47.3 -> 46.2` (flux ratio `2.23x`) with a symmetric point-source PSF (`FWHM = 0.240"`) against `1,415` field reference stars (`median Delta mag = -0.023`).
- **Archive clearance:** Blank in Legacy DR9 `g, r, z` with zero matches in Gaia DR3, PS1, AllWISE, SkyBoT, or WIS-TNS (`15"`), and covered by coeval `PID 1084/1088` Roman PRISM/GRISM footprints.
