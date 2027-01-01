---
id: decam-at2025anfd-supernova
name: "AT 2025anfd (DECam J012951-193144)"
short_description: "Unreported DECam r-band supernova peaking at r = 20.52 AB (+3.28 mag above its DES DR2 host) with a 14-epoch light curve"
claim: "AT 2025anfd (DECam J012951-193144, WIS-TNS Bulk #302155) is an archival extragalactic supernova in public NOIRLab DECam r-band imaging (Proposal 2025A-729671, CCD N6), rising within 7 days after 2025-07-09 (r > 22.36), peaking at r = 20.52 +/- 0.04 AB (38.5 sigma, +3.28 mag above its r = 23.80 DES DR2 host at 0.68 arcsec), declining smoothly over 48 days to r = 22.42, and vanishing by 2026-06-19 (r > 23.36)."
claim_type: new discovery
kind: supernova
uat:
  - Supernovae
  - Transient sources
  - Time domain astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutout: null
  survey: legacy
  cutout_label: "AT 2025anfd host field · Legacy DR10 reference"
  fov_arcsec: 24
  figure: findings/assets/decam-at2025anfd-supernova/figure.webp
  figure_caption: "Multi-epoch DECam CCD N6 r-band cutouts showing blank pre-explosion sky, 38.5 sigma peak, and smooth decline."
coords:
  ra_deg: 22.462031
  dec_deg: -19.528992
identifiers:
  - AT 2025anfd
  - DECam J012951-193144
summary_rows:
  - label: Peak brightness
    value: "r = 20.52 +/- 0.04 AB"
    dim: "2025-08-05 (38.5 sigma, +3.28 mag > host)"
  - label: Rise constraint
    value: "<= 7.0 days"
    dim: "r > 22.36 (Jul 9) to 21.91 (Jul 16)"
  - label: Light curve
    value: "14 DECam r epochs"
    dim: "10 detections + 4 deep limits (2025-2026)"
  - label: Stationarity
    value: "< 0.1 arcsec scatter"
    dim: "across 67.8 days; 0 prior TNS/ZTF hits"
reproduce:
  files:
    - path: findings/code/decam-at2025anfd-supernova/light_curve.csv
      label: Complete 14-epoch PS1-calibrated DECam r-band light curve and upper limits
    - path: findings/code/decam-at2025anfd-supernova/detections.csv
      label: 10 detection epochs plotted in the interactive light curve
  data_inputs: "Public NOIRLab Astro Data Archive DECam InstCal exposures (Proposal 2025A-729671, CCD N6), calibrated against Pan-STARRS DR1."
credit:
  observed_by: "NOIRLab CTIO Blanco 4-m Telescope / DECam (Proposal 2025A-729671)"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "NOIRLab DECam Public Archive"
  release: "Proposal 2025A-729671 InstCal (2025-06 to 2026-06)"
  usage_rules: "Public NOIRLab Astro Data Archive"
viewer_data:
  plot:
    made_from: {"file": "findings/code/decam-at2025anfd-supernova/detections.csv", "x": "days_from_peak", "y": ["r_ab_mag"], "err": "e_mag"}
    mode: "scatter"
    x_label: "Days from peak (MJD 60892.29)"
    y_label: "DECam r (AB mag)"
    invert_y: true
    series:
      - label: "DECam r (AB mag)"
        style: points
        points:
          [[-19.88, 21.915, 0.134], [-17.92, 21.548, 0.048], [-15, 20.796, 0.175], [-11.98, 20.802, 0.035], [0, 20.518, 0.045], [23.85, 21.415, 0.057], [26.95, 21.51, 0.046], [32.89, 21.907, 0.169],
           [38.87, 22.018, 0.076], [47.92, 22.42, 0.085]]
---

## Summary

**AT 2025anfd** (`DECam J012951-193144`, `RA = 22.462031 deg, Dec = -19.528992 deg`, `b = -78.1 deg`) is a visually confirmed archival extragalactic supernova discovered in unbrokered public NOIRLab DECam `r`-band InstCal imaging (`Proposal 2025A-729671`, `CCD N6`) and officially minted on WIS-TNS (`https://www.wis-tns.org/object/2025anfd`, `objid 230206`, Bulk `#302155`, 2026-12-22).

## Photometry, Host & Vetting

- **Explosion and fade bounds:** Absent in pre-explosion DECam frames on `2025-06-21` (`r > 23.13`), `2025-07-03` (`r > 23.13`), and `2025-07-09` (`r > 22.36`), tightening the rise onset to `<= 7.0 d` before discovery (`r = 21.915 +/- 0.134`, `8.2 sigma` on `2025-07-16`). After peaking at `r = 20.518 +/- 0.045` (`38.5 sigma`) on `2025-08-05`, it declines smoothly over 48 days (`~0.039 mag/d` tail) to `r = 22.420 +/- 0.085` (`2025-09-22`) and returns completely to blank sky by `2026-06-19` (`r > 23.36`, `1.0 sigma`).
- **Host galaxy (`DES DR2` at `0.68"`):** Faint extended galaxy (`g = 25.21, r = 23.80, i = 23.45, z = 23.35`); peak transient brightness exceeds the entire host by `+3.28 mag` in `r`.
- **Archive & artifact checks:** Zero prior matches in WIS-TNS (`15"`), ZTF/Fink (`10"`), Gaia DR3 (`5"`), AllWISE (`5"`), or Milliquas (`10"`); astrometrically stationary (`< 0.1"` scatter over `67.8 d`) with clean circular PSFs.
