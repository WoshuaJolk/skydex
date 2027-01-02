---
id: d75b-star-6-runaway-s-star-tzo-candidate
name: "[D75b] Star 6 runaway S-type LPV / TZO candidate"
short_description: "Single-star 1600-d S-type LPV kicked north out of the disk at W = +34 km/s (v_pec = 52 km/s) across Gaia DR3 & DR4."
subtitle: "Runaway S-type LPV · TŻO spectroscopic target · v_pec = 51.9 km/s (W = +34.4 km/s) · M_K = -8.31 · P = 1600 d"
claim: "[D75b] Star 6 (Gaia DR4 509781389340597888, AllWISE J013509.72+601710.1) is a luminous, single-star (ruwe = 1.026, ipd_frac_multi_peak = 0, absent from gaiadr4.nss_multiplicity) S-type long-period variable (P = 1600.1 d, M_K,zp = -8.31, BP-RP = 4.20, W1-W4 = 0.90) exhibiting a consistent vertical runaway kick perpendicular to the Galactic plane across both Gaia DR3 (v_pec,3D = 60.0 km/s, W = +38.3 km/s) and zero-point-corrected Gaia DR4 (v_pec,3D = 51.9 km/s, W = +34.4 km/s; Delta_plx = 0.45 sigma). Its combination of single-star astrometry, super-AGB/RSG luminosity, circumstellar dust excess, ZrO-rich S-type classification, and strong vertical kick makes it an unobserved archival candidate for a post-supernova runaway super-AGB star or Thorne-Zytkow Object (TZO). High-resolution optical spectroscopy (Rb I 7800 A, Li I 6708 A, Mo I) is required to test the TZO hypothesis."
claim_type: archival candidate
status: candidate
kind: exotic-stellar-candidate
moving: false
discoverer: Rohan Bhatt (@risingmoonscholar)
discovered_date: 2027-01-01
viewer: data-plot
coords:
  ra_deg: 23.79046309201007
  dec_deg: 60.286108578512284
  epoch_mjd: 57936.375
identifiers:
- "[D75b] Star 6"
- AllWISE J013509.72+601710.1
- Gaia DR4 509781389340597888
- Gaia DR3 509781389340597888
images:
  cutout: findings/assets/d75b-star-6-runaway-s-star-tzo-candidate/cutout.webp
  cutout_label: DSS2 colour cutout (60 arcsec, north up, east left) centred on [D75b] Star 6 in Cassiopeia.
  fov_arcsec: 60.0
  scale_label: 12 arcsec
summary_rows:
- label: 3D runaway kinematics
  value: v_pec = 51.9 km/s (DR4 ZP-corr) · W = +34.4 km/s
  dim: Confirmed in Gaia DR3 (60.0 km/s, W = +38.3) and DR4 raw (71.7 km/s, W = +45.9)
- label: DR3 vs DR4 stability
  value: Delta_plx = 0.45 sigma · Delta_pm = 0.14 mas/yr
  dim: DR3 0.150 +/- 0.038 mas vs DR4 0.132 +/- 0.009 mas (SNR 14.9); no convective parallax drift
- label: Single-star & pulsation
  value: ruwe = 1.026 · nss_multiplicity = None · P = 1600.1 d
  dim: ipd_frac_multi_peak = 0; Gaia DR4 LPV chemical_type = O; SIMBAD S* (ZrO-rich)
- label: Luminosity & dust shell
  value: M_K,zp = -8.31 (raw -9.13) · W1 - W4 = 0.90
  dim: 2MASS K = 5.262, J-K = 1.59, BP-RP = 4.20; 0 APOGEE DR17 & 0 ESO spectra
reproduce:
  script: findings/code/d75b-star-6-runaway-s-star-tzo-candidate/verify_d75b_star6.py
  results: findings/code/d75b-star-6-runaway-s-star-tzo-candidate/results.json
  command: python3 verify_d75b_star6.py
viewer_data:
  export_pill: "[D75b] Star 6 · DR3 vs DR4 peculiar velocity (W = +34 to +46 km/s)"
  plot:
    mode: scatter
    x_label: Distance d (kpc)
    y_label: Vertical peculiar velocity W (km/s)
    equal_aspect: false
    invert_x: false
    x_ref: 0
    y_ref: 0
    legend_pos: bottom-right
    series:
    - label: Gaia DR4 (ZP-corrected, conservative)
      color: "#38bdf8"
      points:
      - [5.19, 34.4]
    - label: Gaia DR3 (raw)
      color: "#a78bfa"
      points:
      - [6.67, 38.3]
    - label: Gaia DR4 (raw)
      color: "#f59e0b"
      points:
      - [7.56, 45.9]
---

## Summary

`[D75b] Star 6` (`Gaia DR4 509781389340597888`, `AllWISE J013509.72+601710.1`) is a single-star, luminous, oxygen-rich S-type long-period variable in Cassiopeia (`G = 10.86`, `K = 5.262`, `BP-RP = 4.20`) with a strong vertical runaway velocity perpendicular to the Galactic plane (`W = +34.4 km/s`, `v_pec,3D = 51.9 km/s` after Gaia DR4 parallax zero-point correction). Unlike giant-convection-jittered red supergiants (such as our calibration benchmark `EV Carinae`, whose parallax shifted by `3.76 sigma` between DR3 and DR4 and whose VLT/X-shooter spectrum rules out Li/Rb enhancement), `[D75b] Star 6` is astrometrically stable across Gaia DR3 and DR4 (`Delta_plx = 0.45 sigma`, `ruwe = 1.026`, `nss_multiplicity = None`).

## Why It Is a Priority TŻO / Runaway Super-AGB Target

1. **Consistent DR3 + DR4 vertical kick:** Using the exact Gaia ICRS-to-Galactic 3×3 matrix and flat-disk rotation subtraction (`V_c = 235 km/s`, `R_0 = 8.2 kpc`, Schonrich+2010 solar reflex), `[D75b] Star 6` moves north out of the Galactic plane at `W = +34.4 km/s` (DR4 ZP-corrected, `d = 5.19 kpc`), `+38.3 km/s` (DR3, `d = 6.67 kpc`), and `+45.9 km/s` (DR4 raw, `d = 7.56 kpc`) — well above thin-disk young-star vertical dispersion (`sigma_W ~ 5–8 km/s`).
2. **Post-merger single-star astrometry:** `ruwe = 1.026`, `ipd_frac_multi_peak = 0`, and absent from `gaiadr4.nss_multiplicity` — ruling out a resolved or short-to-intermediate-period astrometric binary (extrinsic S-star mass transfer typically retains a detectable WD companion).
3. **Luminosity, pulsation, dust & ZrO chemistry:** `M_K,zp = -8.31` (`-9.13` raw), `P_LPV = 1600.1 d`, AllWISE `W1 - W4 = 0.90` circumstellar dust excess, Gaia DR4 `chemical_type = O`, and SIMBAD `S*` classification (indicating ZrO bands).
4. **Unobserved in major public high-res archives:** Zero matches in SDSS APOGEE DR17 (`sdss_dr17.apogee2_allstar`) and ESO ObsCore (`ivoa.ObsCore`), and zero prior runaway/TŻO claims in Zenodo, arXiv, or Skydex.

## Caveats & Required Follow-Up

- **Not a confirmed TŻO:** Given the low Galactic TŻO base rate, the pre-spectroscopy probability that `[D75b] Star 6` is an intrinsic runaway/thick-disk TP-AGB or super-AGB S-star (~85%) far exceeds its TŻO probability (~3.5%).
- **Definitive test:** A single medium-to-high-resolution optical spectrum (`R >= 10,000`, `6500–8000 A`) measuring **Rb I 7800.27 A**, **Li I 6707.81 A**, **Ca I 6572.78 A**, and **Mo I** will cleanly confirm or falsify the TŻO `irp`-process signature.
