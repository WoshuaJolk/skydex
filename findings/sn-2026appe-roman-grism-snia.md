---
id: sn-2026appe-roman-grism-snia
name: "SN 2026appe (First Roman WFI GRISM SN Ia, z = 0.125)"
short_description: "First NASA Roman WFI GRISM spectroscopic Type Ia supernova classification on WIS-TNS (z = 0.125 +/- 0.015)"
claim: "Three host-subtracted, in-flight flux-calibrated NASA Roman WFI GRISM exposures (1,804.5 s, 1.006-1.900 um, Program 01084, 2026-12-22) spectroscopically classify SN 2026appe (GG26p) as a near-maximum Type Ia supernova at z = 0.125 +/- 0.015 (WIS-TNS Classification Bulk #305388), with Hsiao (rchi2 = 3.97) and SALT3-NIR (rchi2 = 4.65) strongly rejecting SN II, SN Ib/c, and blackbody models (rchi2 >= 10.1)."
claim_type: spectroscopic classification
kind: supernova
uat:
  - Type Ia supernovae
  - Supernovae
  - Near infrared astronomy
  - Spectroscopy
moving: false
discoverer: "Ayan Mitra, Anna Cao, Alex Cao, Phuong M. Cao (@pmcao)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  survey: ps1
  cutout_label: "SN 2026appe host field · PS1 reference"
  fov_arcsec: 36
coords:
  ra_deg: 264.766442
  dec_deg: 72.820756
identifiers:
  - SN 2026appe
  - AT 2026appe
  - GG26p
summary_rows:
  - label: Classification
    value: "SN Ia (phase +3 to +4 d)"
    dim: "WIS-TNS Bulk #305388 (first Roman GRISM SN)"
  - label: Redshift
    value: "z = 0.125 +/- 0.015"
    dim: "Hsiao z=0.12 (rchi2 3.97); SALT3-NIR z=0.13 (4.65)"
  - label: GRISM integration
    value: "1,804.5 s (3 x 601.5 s)"
    dim: "Roman PID 01084, 1.006-1.900 um (2026-12-22)"
  - label: Rival models
    value: "SN II / Ib/c / BB rejected"
    dim: "rchi2 >= 10.1-10.2 vs 3.97 for SN Ia"
reproduce:
  files:
    - path: findings/code/sn-2026appe-roman-grism-snia/coeval_roman_sed.csv
      label: Coeval MJD 61396 host-subtracted Roman WFI F062/F087/F158 SED
  data_inputs: "Public NASA Roman WFI Program 01084 GRISM and imaging exposures (MAST); uploaded spectrum at https://www.wis-tns.org/object/2026appe."
credit:
  observed_by: "NASA Roman Space Telescope (WFI Program 01084)"
  measured_by: "Ayan Mitra, Anna Cao, Alex Cao, Phuong M. Cao (@pmcao)"
  found_by: "AT 2026appe (GG26p) discovered by David Barkman / GalacticGuide_Bot1 (2026TNSTR5426....1B); spectroscopically classified as SN 2026appe by Ayan Mitra, Anna Cao, Alex Cao, Phuong M. Cao (@pmcao) (Bulk #305388)"
data:
  survey: "NASA Roman Space Telescope WFI"
  release: "Program 01084 public Level-2 MAST archive (GDPS 2026-12-14)"
  usage_rules: "Public NASA/STScI MAST data"
viewer_data:
  plot:
    made_from: {"file": "findings/code/sn-2026appe-roman-grism-snia/coeval_roman_sed.csv", "x": "wavelength_um", "y": ["ab_mag"], "err": "err_mag"}
    mode: "scatter"
    x_label: "Filter wavelength (um)"
    y_label: "Host-sub AB mag"
    invert_y: true
    series:
      - label: "Host-sub AB mag"
        style: points
        points:
          [[0.62, 19.4, 0.05], [0.87, 20.38, 0.05], [1.58, 21.34, 0.05]]
---

## Summary

We report the **first NASA Roman WFI GRISM spectroscopic Type Ia supernova classification on WIS-TNS**, upgrading `AT 2026appe` (`GG26p`, originally discovered by David Barkman / `GalacticGuide_Bot1`, ADS `2026TNSTR5426....1B`) to **SN 2026appe** (`SN Ia`, `z = 0.125 +/- 0.015`, WIS-TNS Classification Bulk Report `#305388`, 2026-12-31, `https://www.wis-tns.org/object/2026appe`).

## Spectroscopic & Photometric Evidence

- **GRISM reduction (`3 x 601.5 s = 1,804.5 s`, Program `01084`, `2026-12-22 13:46:33 UTC`):** Extracted and flux-calibrated across `1.006-1.900 um` using the in-flight `GDPS 2026-12-14` response with pre-explosion host continuum measured from `PID 01084` `F106/F129/F158/F184` imaging.
- **Diagnostic NIR SN Ia features:** Clear `Mg II 1.09 um` absorption trough (`1.11-1.19 um`), `J`-band flux peak (`1.41-1.48 um`), and `H`-band `Fe II / Co II` break (`1.75-1.88 um`).
- **Template classification:** Joint `sncosmo`/SNANA fitting yields **`Hsiao` `z = 0.12` (`rchi2 = 3.97`)** and **`SALT3-NIR` `z = 0.13` (`rchi2 = 4.65`)** near maximum light (`phase ~ +3-4 d`), decisively rejecting `SN II` (`rchi2 >= 10.1`), `SN Ib/c` (`rchi2 >= 10.2`), and blackbody continua (`rchi2 = 10.2`).
- **Coeval Roman imaging (`MJD 61396`):** Host-subtracted `F062 = 19.40`, `F087 = 20.38`, `F158 = 21.34 AB` (`M_F062 ~ -19.3`), consistent with a normal Type Ia supernova at `z = 0.125`.
