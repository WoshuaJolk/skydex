---
id: rubin-roman-p1400-xmmlss-3-transients
name: "Rubin + Roman P1400 XMM-LSS Transients (lead: AT 2026atye)"
batch_count: 3
short_description: "Three joint Rubin/LSSTCam and NASA Roman WFI Program 1400 XMM-LSS transients (AT 2026atye-atyg; up to 129 sigma)"
claim: "Cross-matching Vera C. Rubin Observatory LSSTCam alerts against coeval NASA Roman WFI Program 1400 XMM-LSS F087/F146 imaging discovers three cross-survey extragalactic transients minted on WIS-TNS (AT 2026atye, AT 2026atyf, AT 2026atyg; Bulk #305331), including isolated blank-template riser AT 2026atye at 129.4 sigma (F087) and 117.5 sigma (F146) in Roman."
claim_type: new discovery
kind: supernova
uat:
  - Supernovae
  - Transient sources
  - Near infrared astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  survey: legacy
  cutout_label: "AT 2026atye XMM-LSS field · Legacy DR10 reference"
  fov_arcsec: 24
coords:
  ra_deg: 34.002116
  dec_deg: -5.479012
identifiers:
  - AT 2026atye
  - AT 2026atyf
  - AT 2026atyg
summary_rows:
  - label: Cross-survey finds
    value: "3 Rubin + Roman transients"
    dim: "WIS-TNS Bulk #305331 (2026-12-31)"
  - label: Lead detection
    value: "AT 2026atye: 129.4 sigma F087"
    dim: "117.5 sigma F146; blank Rubin template & DR10"
  - label: Off-nuclear PSN
    value: "AT 2026atyf: 54.5 / 70.7 sigma"
    dim: "SE tip of inclined disk host; co-detected 17 h prior"
  - label: Host resolution
    value: "AT 2026atyg: 0.3 arcsec offset"
    dim: "4 Rubin nights + Roman compact host resolution"
reproduce:
  files:
    - path: findings/code/rubin-roman-p1400-xmmlss-3-transients/rubin_roman_3_transients.csv
      label: Complete Rubin/LSSTCam and Roman WFI P1400 photometry for all 3 transients
    - path: findings/code/rubin-roman-p1400-xmmlss-3-transients/light_curves.csv
      label: Multi-epoch Rubin and Roman detections for AT 2026atye and AT 2026atyg
  data_inputs: "Public Rubin/LSSTCam alerts via Fink and NASA Roman WFI Program 1400 Level-2/3 data (MAST)."
credit:
  observed_by: "Vera C. Rubin Observatory (LSSTCam), NASA Roman Space Telescope (WFI Program 1400)"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "Vera C. Rubin Observatory + NASA Roman Space Telescope"
  release: "Rubin Fink Dec 2026 + Roman PID 1400"
  usage_rules: "Public Rubin/Fink and NASA/STScI MAST data"
viewer_data:
  plot:
    made_from: {"file": "findings/code/rubin-roman-p1400-xmmlss-3-transients/light_curves.csv", "x": "mjd", "y": ["ab_mag"], "by": "series"}
    mode: "scatter"
    x_label: "MJD"
    y_label: "AB magnitude"
    invert_y: true
    series:
      - label: "AT 2026atye (Rubin i)"
        style: points
        points:
          [[61375.11, 23.38], [61389.14, 23.07], [61398.31, 22.85]]
      - label: "AT 2026atye (Roman F087)"
        style: points
        points:
          [[61398.15, 23.36]]
      - label: "AT 2026atye (Roman F146)"
        style: points
        points:
          [[61398.29, 23.83]]
      - label: "AT 2026atyg (Rubin i)"
        style: points
        points:
          [[61373.1, 23.81], [61375.11, 23.89], [61381.09, 23.48], [61389.14, 23.56]]
---

## Summary

Cross-matching live Vera C. Rubin Observatory LSSTCam alerts against coeval December 2026 NASA Roman WFI Program `1400` (`F087`, `F146`) XMM-LSS imaging confirms **three cross-survey transients**, minted on WIS-TNS (`Bulk #305331`, 2026-12-31) with zero prior Gaia DR3 or `30"` WIS-TNS matches.

## Catalog

- **AT 2026atye** (`LSST-AP-DO-171281944073994330`, `34.002116, -5.479012`, `Other`): Rises across 3 Rubin nights (`i = 23.38 -> 23.07 FP [11.1 sigma] -> 22.85`, blank Rubin template `20 +/- 33 nJy` and blank Legacy DR10, `snn = 0.809`), independently confirmed in Roman WFI as an isolated point source at **`129.4 sigma`** peak (`69.9 sigma` ap, `F087 ~ 23.36 AB`, `MJD 61398.15`) and **`117.5 sigma`** peak (`75.1 sigma` ap, `F146 ~ 23.83 AB`, `MJD 61398.29`).
- **AT 2026atyf** (`LSST-AP-DO-171308320282378251`, `34.969230, -5.049790`, `PSN`): Detected on 2 Rubin nights (`i = 23.55` on `MJD 61389.14`, `23.59` on `61399.06`, `snn = 0.809`) and co-detected 17 hours before the second Rubin epoch in Roman WFI at the SE tip of an inclined disk galaxy (`F087 ~ 24.02`, `54.5 sigma`; `F146 ~ 24.33`, `70.7 sigma`).
- **AT 2026atyg** (`LSST-AP-DO-171273141552152595`, `34.721960, -4.929134`, `PSN`): Four independent Rubin nights (`MJD 61373.10` to `61389.14`, peak `i = 23.48`, `snn = 0.831`), with Roman `F087/F146` resolving its compact host galaxy `~0.3"` east of the transient.
