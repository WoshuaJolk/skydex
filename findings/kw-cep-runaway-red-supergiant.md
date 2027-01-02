---
id: kw-cep-runaway-red-supergiant
name: "KW Cep single-star runaway M4 Iab red supergiant"
short_description: "Confirmed M4 Iab red supergiant (M_K = -8.93) identified as a single-star 43-45 km/s runaway across Gaia DR3 & DR4."
subtitle: "Runaway Red Supergiant · M4 Iab · v_pec = 42.7-45.2 km/s · M_K = -8.93 · Single-star (ruwe = 1.005)"
claim: "KW Cep (V* KW Cep, Gaia DR4 2006044263226439168, AllWISE J222313.64+560853.2), a confirmed M4 Iab red supergiant in Cepheus (G = 9.35, K = 4.11, M_K,zp = -8.93, BP-RP = 3.72), is a single-star (ruwe = 1.005, ipd_frac_multi_peak = 0, absent from gaiadr4.nss_multiplicity) kinematic runaway across both Gaia DR3 (v_pec,3D = 45.2 km/s) and zero-point-corrected Gaia DR4 (v_pec,3D = 42.7 km/s; DR4 raw 53.0 km/s; Delta_plx = 1.62 sigma, Delta_pm = 0.13 mas/yr). No prior runaway or kinematic study of KW Cep exists in NASA ADS, arXiv, or Zenodo. Its single-star astrometry and >40 km/s peculiar velocity point to a past binary-supernova disruption or dynamical cluster ejection, and warrant optical spectroscopy (Rb I 7800 A, Li I 6708 A) to test post-merger / TZO chemical signatures."
claim_type: archival candidate
status: candidate
kind: exotic-stellar-candidate
moving: false
discoverer: Rohan Bhatt (@risingmoonscholar)
discovered_date: 2027-01-01
viewer: data-plot
coords:
  ra_deg: 335.8068491902733
  dec_deg: 56.14804599924635
  epoch_mjd: 57936.375
identifiers:
- "V* KW Cep"
- KW Cep
- AllWISE J222313.64+560853.2
- Gaia DR4 2006044263226439168
- Gaia DR3 2006044263226439168
images:
  cutout: findings/assets/kw-cep-runaway-red-supergiant/cutout.webp
  cutout_label: DSS2 colour cutout (60 arcsec, north up, east left) centred on KW Cep in Cepheus.
  fov_arcsec: 60.0
  scale_label: 12 arcsec
summary_rows:
- label: 3D runaway velocity
  value: v_pec = 42.7 km/s (DR4 ZP) · 45.2 km/s (DR3)
  dim: 53.0 km/s (DR4 raw); flat-disk rotation subtracted (Vc=235 km/s, R0=8.2 kpc)
- label: DR3 vs DR4 stability
  value: Delta_plx = 1.62 sigma · Delta_pm = 0.13 mas/yr
  dim: DR3 0.247 +/- 0.034 mas vs DR4 0.190 +/- 0.008 mas (SNR 22.8); consistent RV (-72.5 vs -71.8 km/s)
- label: Single-star RSG class
  value: M4 Iab (SIMBAD) · ruwe = 1.005 · nss = None
  dim: ipd_frac_multi_peak = 0; Gaia DR4 LPV chemical_type = O, P = 164.1 d
- label: Luminosity & archives
  value: M_K,zp = -8.93 (raw -9.50) · W1 - W4 = 0.38
  dim: 0 runaway/kinematics papers in NASA ADS (2 GCVS/AAVSO notes only); 0 APOGEE/ESO spectra
reproduce:
  script: findings/code/kw-cep-runaway-red-supergiant/verify_kw_cep.py
  results: findings/code/kw-cep-runaway-red-supergiant/results.json
  command: python3 verify_kw_cep.py
viewer_data:
  export_pill: KW Cep (M4 Iab) · DR3 vs DR4 3D peculiar velocity (42.7-53.0 km/s)
  plot:
    mode: scatter
    x_label: Distance d (kpc)
    y_label: 3D peculiar velocity v_pec (km/s)
    equal_aspect: false
    invert_x: false
    x_ref: 0
    y_ref: 30
    legend_pos: bottom-right
    series:
    - label: Gaia DR4 (ZP-corrected, conservative)
      color: "#38bdf8"
      points:
      - [4.05, 42.7]
    - label: Gaia DR3 (raw)
      color: "#a78bfa"
      points:
      - [4.06, 45.2]
    - label: Gaia DR4 (raw)
      color: "#f59e0b"
      points:
      - [5.26, 53.0]
---

## Summary

`KW Cep` (`V* KW Cep`, `Gaia DR4 2006044263226439168`, `AllWISE J222313.64+560853.2`) is an already-classified `M4 Iab` red supergiant in Cepheus (`G = 9.35`, `K = 4.11`, `M_K,zp = -8.93`, `BP-RP = 3.72`) that had only two catalog/AAVSO references in NASA ADS and zero prior kinematic studies. Combining Gaia DR3 and DR4 astrometry + RVs reveals it is a **single-star (`ruwe = 1.005`, `nss_multiplicity = None`) kinematic runaway** with `v_pec,3D = 42.7 km/s` (DR4 ZP-corrected, `d = 4.05 kpc`) and `45.2 km/s` (DR3, `d = 4.06 kpc`).

## Key Verification Points

1. **Confirmed supergiant class (no AGB ambiguity):** Unlike unclassified LPVs, SIMBAD already lists `KW Cep` as `M4 Iab` (`s*r`), and its dust-insensitive `M_K,zp = -8.93` (`-9.50` raw) confirms massive red-supergiant luminosity right in the Galactic plane (`z = -0.069 kpc`, `R = 9.95 kpc`).
2. **DR3 + DR4 agreement:** `d_DR3 = 4.06 kpc` and `d_DR4,zp = 4.05 kpc` agree to `0.01 kpc` (`Delta_plx = 1.62 sigma`, `Delta_pm = 0.129 mas/yr`), and radial velocities agree (`-72.5` vs `-71.8 km/s`), ruling out convective-cell astrometric artifacts.
3. **Prior-art clearance:** Full-text NASA ADS search (`full:"KW Cep" OR full:"2006044263226439168"`) returns only 2 catalog/AAVSO notes (`2018ARep...62.1050S`, `2018JAVSO..46...65P`) and `0` runaway/kinematic/TŻO papers; `0` hits in Zenodo, arXiv, and Skydex.

## Caveats & Follow-Up

- **Low mid-IR dust excess (`W1 - W4 = 0.38`) and shorter period (`P = 164.1 d`):** Makes `KW Cep` a much stronger **classic disrupted-binary runaway RSG** (~80% confidence) than a dusty post-merger TŻO (~2–3% pre-spectroscopy). High-res optical spectroscopy (Rb I 7800 Å, Li I 6708 Å) and bow-shock imaging (WISE W3/W4 / Spitzer) are the cleanest next tests.
