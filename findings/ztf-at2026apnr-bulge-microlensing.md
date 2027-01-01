---
id: ztf-at2026apnr-bulge-microlensing
name: "AT 2026apnr (ZTF26abdgtui, 56-Day Galactic Microlensing)"
short_description: "Unreported 56.3-day, 8.5x Galactic microlensing event (29.3 sigma Gaia proper motion; Delta chi^2 = +129 vs SN)"
claim: "AT 2026apnr (ZTF26abdgtui, WIS-TNS Bulk #302170) is an unreported 56.3 +/- 6.3 day, 8.47x magnification Galactic gravitational microlensing event peaking on 2026-07-21 (MJD 61242.859) north of OGLE/KMTNet core fields (b = +8.59 deg); an 81-point 3-band Paczynski PSPL model (chi^2/dof = 34.0/75) beats an asymmetric Bazin supernova fit by Delta chi^2 = +129.2, with achromaticity Delta(g-r) = 0.010 mag, 29.3 sigma Gaia DR3 source proper motion, and 0 outbursts across 885 ZTF DR epochs (2018-2025)."
claim_type: new discovery
kind: gravitational-microlensing
uat:
  - Gravitational microlensing
  - Galactic bulge
  - Time domain astronomy
moving: false
discoverer: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
discovered_date: "2026-12-22"
viewer: figure
images:
  cutout: null
  survey: ps1
  cutout_label: "AT 2026apnr source star · PS1 reference"
  fov_arcsec: 24
  figure: findings/assets/ztf-at2026apnr-bulge-microlensing/figure.webp
  figure_caption: "81-point 3-band (g, r, i) ZTF Paczynski PSPL microlensing fit (t_E = 56.3 d, u_0 = 0.119) vs. Bazin SN model."
coords:
  ra_deg: 261.526672
  dec_deg: -19.890203
identifiers:
  - AT 2026apnr
  - ZTF26abdgtui
  - Gaia DR3 4121329159911040000
summary_rows:
  - label: Einstein timescale
    value: "t_E = 56.3 +/- 6.3 d"
    dim: "t_0 = MJD 61242.859 (2026-07-21)"
  - label: Peak magnification
    value: "A_max = 8.47x (u_0 = 0.119)"
    dim: "chi^2/dof = 34.0 / 75 (81 pts, g/r/i)"
  - label: Model preference
    value: "Delta chi^2 = +129.2 vs SN"
    dim: "Delta(g-r) = +0.010 mag achromatic"
  - label: Source star
    value: "10.32 +/- 0.35 mas/yr (29.3 sigma)"
    dim: "885 ZTF DR epochs (2018-2025) flat"
reproduce:
  files:
    - path: findings/code/ztf-at2026apnr-bulge-microlensing/pspl_summary.json
      label: 81-point 3-band PSPL fit parameters and model-comparison statistics
  data_inputs: "Public ZTF alerts (Fink and ALeRCE), SNAD ZTF DR archival photometry (885 epochs), Gaia DR3, and Pan-STARRS DR1."
credit:
  observed_by: "Zwicky Transient Facility (P48), ESA Gaia DR3, Pan-STARRS1"
  measured_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
  found_by: "Phuong M. Cao (@pmcao), Anna Cao, Alex Cao"
data:
  survey: "Zwicky Transient Facility (ZTF)"
  release: "Public Fink/ALeRCE alerts + ZTF DR (2018-2025)"
  usage_rules: "Public ZTF / Gaia DR3 / PS1 data"
---

## Summary

**AT 2026apnr** (`ZTF26abdgtui`, `RA = 261.526672 deg, Dec = -19.890203 deg`, Galactic `l = 5.288 deg, b = +8.587 deg`) is a bright (`r_peak ~ 17.3 mag`), high-magnification (`A_max = 8.47x`), long-timescale (`t_E = 56.3 +/- 6.3 d`) Galactic gravitational microlensing event peaking on `2026-07-21 20:36 UTC` (`MJD 61242.859 +/- 0.082`), registered on WIS-TNS (`https://www.wis-tns.org/object/2026apnr`, Bulk `#302170`, 2026-12-22). Lying north of core OGLE-IV/KMTNet Bulge fields, it was previously misclassified as `SNIbc` by automated extragalactic brokers.

## Key Evidence

- **81-point 3-band PSPL fit (`g = 21, r = 35, i = 25`, `60.9 d` span):** `u_0 = 0.1186 +/- 0.0165`, `t_E = 56.30 +/- 6.34 d`, blending fractions `f_s(g, r, i) = (1.15, 0.96, 0.82)`, `chi^2/dof = 34.0/75 = 0.45`. Beats an asymmetric Bazin supernova fit by **`Delta chi^2 = +129.2`** (`163.2` vs `34.0`), with `Delta(g - r) = +0.010 mag` between rising and declining wings.
- **Galactic stellar source (`0.074"` match):** `Gaia DR3 4121329159911040000` (`G = 19.31`, `BP - RP = 1.78`, `RUWE = 0.92`, `pm = 10.32 +/- 0.35 mas/yr` = **`29.3 sigma`**), decisively ruling out an extragalactic supernova.
- **7.4-year quiescent baseline (`SNAD ZTF DR`, `885` epochs, `2018-2025`):** Flat across `zg` (`n=66`, RMS `0.168`), `zr` (`n=804`, RMS `0.101`), and `zi` (`n=15`, RMS `0.048`) with zero prior outbursts `> 0.5 mag`, ruling out dwarf novae or recurring flare stars.
- **Annual parallax test:** `|pi_E,E| <= 1.0` (`Delta chi^2 = 0.05`), consistent with a distant Bulge/inner-disk or massive lens.
