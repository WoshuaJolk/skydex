---
id: wdj054243-spherex-dusty-wd
name: "WDJ054243.47-261011.29 (Gaia DR3 2908195134345338496)"
short_description: "SPHEREx DR1 & 12-yr W2 PM confirmation of warm 800 K dusty disk candidate around 144 pc white dwarf"
claim: "Previously flagged only as an unconfirmed CatWISE color-excess candidate in Madurga Favieres et al. (2024, A&A 688, A168, Table 3, FinalExcess = 'Only Color', SpType = 'No'), the nearby DA white dwarf WDJ054243.47-261011.29 (Gaia DR3 2908195134345338496, d = 143.57 pc, G = 17.634, RUWE = 1.011) receives its first NASA SPHEREx DR1 0.75-4.4 um spectrophotometric confirmation (3 to 13 sigma), bridging the J/H/K turnover gap with a 2.24 um minimum and +5.1 sigma rise at 3.8 to 4.4 um. Legacy Survey DR10 Tractor deblending of two faint nearby background galaxies (at 3.02\" SE and 5.44\" W-SW) isolates a clean 9.2x photospheric W2 excess (+20.3 sigma), while a 12-year pixel-level unWISE W2 proper-motion test favors Gaia co-motion by 5.7:1 odds and joint 17-point SED fitting yields a warm dusty white dwarf candidate (T_dust = 800 K, L_IR/L_WD = 2.0%, R_eff = 0.405 R_sun = 38 R_WD, chi2_red = 1.16, Delta BIC = 872.4 over a single WD and +10.8 over a power law) while quantitatively excluding empirical M8V-T8 brown-dwarf templates; optical Ca II K spectroscopy or high-resolution NIR imaging is still required to confirm DAZ accretion and exclude a chance-aligned < 0.2\" obscured AGN."
claim_type: confirmation
status: candidate
kind: white-dwarf-debris-disk
uat:
  - "White dwarf stars"
  - "DA stars"
  - "Debris disks"
  - "Infrared excess"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 30
  survey: legacy
  blink_surveys:
    - legacy
    - unwise
  figure: "findings/assets/wdj054243-spherex-dusty-wd/sed_and_cutouts.webp"
  figure_caption: "WDJ054243.47-261011.29 diagnostics: 17-pt SPHEREx+WISE SED, LS DR10 optical neighbors, 12-yr unWISE W2 PM, and 16-epoch W2 light curve."
coords:
  ra_deg: 85.681071
  dec_deg: -26.169931
  epoch_mjd: null
identifiers:
  - "WDJ054243.47-261011.29"
  - "Gaia DR3 2908195134345338496"
  - "AllWISE J054243.44-261011.7"
  - "CatWISE2020 J054243.44-261011.8"
  - "GALEX J054243.4-261011"
summary_rows:
  - label: "dust temperature"
    value: "T_dust = 800 K"
    dim: "L_IR/L_WD = 2.0%, R_eff = 0.405 R_sun (38 R_WD)"
  - label: "17-pt SED fit"
    value: "chi2_red = 1.16"
    dim: "Delta BIC = 872.4 vs single WD; +10.8 vs power law"
  - label: "SPHEREx DR1"
    value: "0.75 to 4.4 um (3-13 sigma)"
    dim: "2.24 um turnover minimum; +5.1 sigma excess in D5 (4.12 um)"
  - label: "Tractor WISE"
    value: "W1 = 16.332, W2 = 15.355"
    dim: "Vega (deblended); W2 is 9.2x WD (+20.3 sigma), 0% from neighbors"
  - label: "12-yr W2 PM"
    value: "pmDE = -44.9 +/- 23.3 mas/yr"
    dim: "5.7:1 co-motion vs Gaia (-28.89); CatWISE -70.3 +/- 27.8; 0.058\" align"
  - label: "host white dwarf"
    value: "d = 143.57 pc (DA, G = 17.63)"
    dim: "Teff = 11,516 K (GF21), M = 0.627 M_sun, RUWE = 1.011"
viewer_data:
  plot:
    mode: spectrum
    x_label: "Wavelength (um)"
    y_label: "Flux Density F_nu (uJy)"
    x_log: true
    y_log: true
    series:
      - label: "DES DR2 optical (g, r, i, z, Y)"
        style: points
        color: "#2563eb"
        points:
          - [0.472, 357.18, 6.58]
          - [0.642, 292.70, 5.39]
          - [0.784, 237.80, 4.38]
          - [0.926, 194.76, 3.59]
          - [0.990, 176.69, 4.07]
      - label: "SPHEREx DR1 (0.75 to 5.0 um, 10 bins)"
        style: points
        color: "#0d9488"
        points:
          - [0.84, 185.2, 19.9]
          - [1.02, 137.8, 31.7]
          - [1.25, 117.5, 8.9]
          - [1.51, 77.3, 11.9]
          - [1.85, 72.9, 11.2]
          - [2.24, 43.2, 15.0]
          - [2.76, 63.1, 12.9]
          - [3.46, 85.0, 12.4]
          - [4.12, 81.7, 12.9]
          - [4.71, 119.5, 55.7]
      - label: "LS DR10 Tractor-deblended WISE (W1, W2)"
        style: points
        color: "#ef4444"
        points:
          - [3.353, 88.95, 3.10]
          - [4.603, 121.18, 5.32]
      - label: "Pure WD photosphere (13,200 K BB)"
        style: line
        color: "#64748b"
        points:
          - [0.45, 366.80]
          - [0.52, 342.20]
          - [0.62, 300.02]
          - [0.74, 251.98]
          - [0.88, 205.54]
          - [1.05, 162.60]
          - [1.25, 126.30]
          - [1.50, 95.23]
          - [1.75, 74.12]
          - [2.00, 59.22]
          - [2.25, 48.36]
          - [2.50, 40.20]
          - [2.80, 32.86]
          - [3.15, 26.57]
          - [3.55, 21.35]
          - [4.00, 17.12]
          - [4.50, 13.75]
          - [5.00, 11.27]
      - label: "Best-fit WD + 800 K dust (L_IR/L_WD = 2.0%)"
        style: line
        color: "#dc2626"
        points:
          - [0.45, 366.80]
          - [0.52, 342.20]
          - [0.62, 300.02]
          - [0.74, 251.98]
          - [0.88, 205.54]
          - [1.05, 162.62]
          - [1.25, 126.44]
          - [1.50, 96.16]
          - [1.75, 77.36]
          - [2.00, 67.08]
          - [2.25, 63.35]
          - [2.50, 64.52]
          - [2.80, 70.30]
          - [3.15, 80.35]
          - [3.55, 93.06]
          - [4.00, 106.19]
          - [4.50, 117.59]
          - [5.00, 125.22]
reproduce:
  command: "python3 findings/code/wdj054243-spherex-dusty-wd/verify_wdj054243.py"
  files:
    - path: findings/code/wdj054243-spherex-dusty-wd/verify_wdj054243.py
      label: "Standalone 17-pt SED fitter, brown-dwarf test, 16-epoch LC constancy, and 12-yr W2 PM check"
    - path: findings/code/wdj054243-spherex-dusty-wd/sed_17pt.csv
      label: "Dereddened 17-point photometry (DES DR2 grizY + 10 SPHEREx DR1 bins + LS DR10 Tractor W1/W2)"
    - path: findings/code/wdj054243-spherex-dusty-wd/unwise_epochs.csv
      label: "16-epoch LS DR10 Tractor forced unWISE W1/W2 light curve (WD objid=10278, SE gal objid=10299, and sum)"
    - path: findings/code/wdj054243-spherex-dusty-wd/unwise_pm_12yr.csv
      label: "Disjoint 12-year unWISE W1/W2 astrometry slices (2010.5 to 2022.5) with Gaia reference zero-points"
  repo: null
  data_inputs: "Public NASA SPHEREx DR1 all-sky spectral cube (Norder5/Dir0/Npix5165/Npix5165_cube.fits), DESI Legacy Survey DR10 Tractor catalog (tractor-0855m262.fits), unWISE AllWISE/NEO7/NEO11 coadds (tile 0850m258), DES DR2, ESA Gaia DR3, AllWISE, CatWISE2020, GALEX AIS, SkyMapper DR4, VLASS 1.2, NVSS, RACS, and eROSITA eRASS1."
credit:
  observed_by: "NASA SPHEREx mission (DR1); NASA WISE / NEOWISE; DESI Legacy Imaging Surveys (DECam DR10); DES DR2; ESA Gaia"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "SPHEREx DR1 + WISE / unWISE + LS DR10"
  release: "Public NASA SPHEREx DR1 (Npix5165_cube.fits), LS DR10 South, unWISE NEO11, DES DR2, Gaia DR3"
  usage_rules: "Public NASA/IPAC IRSA, NOIRLab/NERSC Legacy Survey, DES, and ESA Gaia archive data."
known_check:
  date: "2026-12-29"
  sources:
    - "Madurga Favieres et al. (2024, A&A 688, A168, VizieR J/A+A/688/A168/table3)"
    - "Montreal White Dwarf Database (MWDD) for Gaia DR3 2908195134345338496"
    - "24 published dusty-WD, variable-WD, and QSO/AGN catalogs via VizieR (incl. Xu+2020, Lai+2021, Wang+2023, Swan+2020/2024, Manser+2024, Rogers+2024, Milliquas v8, Quaia, VSX, Assef+2018)"
    - "Gaia DR3 NSS/QSO/Var catalogs, SIMBAD, NED, arXiv, and Skydex existing findings and open PRs"
  result: "Previously listed as an unconfirmed CatWISE color-excess-only photometric candidate in Madurga Favieres et al. (2024, A&A 688, A168, Table 3; VizieR J/A+A/688/A168/table3, recno=2512, FinalExcess = 'Only Color', chiW1 = 25.47, chiW2 = 37.32, sigmaW12 = 9.43, SpType = 'No') without spectroscopic, proper-motion, or deblended confirmation. Otherwise cataloged as a Gaia DA white dwarf (Gentile Fusillo et al. 2019, 2021; Vincent et al. 2024) with a blank MWDD disk field, while AllWISE J054243.44-261011.7 appears in the automated Assef et al. (2018, J/ApJS/234/23) WISE R90 AGN color-box list (and its NED cross-match) due to AllWISE W1-W2 = +0.942. This work adds the first SPHEREx DR1 0.75-4.4 um spectrophotometric confirmation, LS DR10 Tractor neighbor deblending, 12-year unWISE W2 co-motion testing, and empirical brown-dwarf exclusion."
reported_to: "not yet"
---

## Plain-language summary
Previously flagged only as an unconfirmed mid-infrared color-excess candidate in CatWISE, the white dwarf WDJ054243.47-261011.29 (468 light-years away) is confirmed by NASA's SPHEREx space telescope to dip to a 2.24-micron minimum before rising into a warm 800 K glow nine times brighter than its stellar surface at 4.6 microns. After Tractor-deblending two faint nearby background galaxies, ruling out brown-dwarf templates, and verifying southward co-motion across 12 years of unWISE W2 imaging, the system stands as a strongly supported planetary debris disk candidate.

## Introduction
Circumstellar dust disks around white dwarfs trace tidally disrupted rocky planets, yet fewer than a hundred are confirmed and broadband mid-infrared candidates are frequently mimicked by background galaxies or obscured AGN. WDJ054243.47-261011.29 (Gaia DR3 2908195134345338496; d = 143.57 +/- 1.51 pc, G = 17.634, RUWE = 1.011, pmRA = -6.973, pmDE = -28.892 mas/yr) is a DA white dwarf (Teff = 11,516 +/- 335 K, M = 0.627 M_sun, Gentile Fusillo et al. 2021; Gaia XP P_DA = 0.99, Teff = 11,106 +/- 191 K, Vincent et al. 2024) that was previously flagged as an unconfirmed CatWISE color-only infrared-excess candidate in Madurga Favieres et al. (2024, A&A 688, A168, Table 3; VizieR J/A+A/688/A168/table3, recno=2512, FinalExcess = "Only Color", chiW1 = 25.47, chiW2 = 37.32, sigmaW12 = 9.43, SpType = "No"), while carrying a blank MWDD disk field and an automated Assef et al. (2018, J/ApJS/234/23) WISE R90 AGN color-box cross-match from AllWISE W1 - W2 = +0.942. Here we present the first NASA SPHEREx DR1 0.75-4.4 um spectrophotometric confirmation bridging the J/H/K turnover gap, LS DR10 Tractor deblending of two faint neighboring galaxies, a 12-year pixel-level unWISE W2 proper-motion co-motion test, and quantitative empirical brown-dwarf template exclusion.

## Methods
We combined dereddened (E(B-V) = 0.0216) DES DR2 photometry (g, r, i, z, Y), 10 aperture-corrected bins (0.75 to 5.0 um) extracted from the public NASA SPHEREx DR1 cube (Npix5165_cube.fits, calibrated against an in-stamp reference star), and DESI Legacy Survey DR10 Tractor-deblended WISE fluxes (tractor-0855m262.fits) for a joint 17-point SED fit. DECam DR10 imaging and Tractor reveal two nearby faint background galaxies inside the WISE beam that must be explicitly deblended: an r = 22.48 DEV galaxy (LS DR10 objid=10299) at 3.02" SE contributing ~13% of unblended W1 (3.692 +/- 0.632 nmgy) and 0% of W2 (0.074 +/- 1.359 nmgy), plus an r = 24.68 REX galaxy (objid=10224) at 5.44" W-SW (0% of W2: -2.845 +/- 1.046 nmgy). We measured 12-year pixel-level W2 proper motion across three disjoint unWISE slices (2010.5, 2017.4, 2022.5, calibrated per epoch to 41 to 45 Gaia stars), checked the 16-epoch Tractor combined W2 light curve, audited VLASS/NVSS/RACS/eRASS1 archives, and tested empirical M8V to T8 brown-dwarf templates at d = 143.57 pc.

## Results
| Quantity | Verified Value | Notes |
|---|---|---|
| Tractor WISE (deblended) | W1 = 88.95 +/- 3.10; W2 = 121.18 +/- 5.32 uJy | Vega 16.332 / 15.355; +21.0 sigma (3.8x) / +20.3 sigma (9.2x WD) |
| SPHEREx DR1 (0.75-4.4 um) | 3 to 13 sigma in 9 bins (D1a to D5) | 2.24 um minimum (43.2 +/- 15.0 uJy); D5 = 81.7 +/- 12.9 (+5.1 sigma) |
| Joint 17-pt WD + dust | T_dust = 800 K, L_IR/L_WD = 2.0%, R_eff = 0.405 R_sun | 38 R_WD, chi2_red = 1.16 (dof 13), Delta BIC = 872.4 vs single WD |
| Power-law AGN proxy | F_nu ~ lam^1.9, chi2 = 25.97 (dof 13) | Worse by Delta BIC = +10.8 than 800 K blackbody |
| W2 align & 12-yr PM | 0.058" (0.3 sigma); pmDE = -44.9 +/- 23.3 mas/yr | Favors Gaia (-28.89) 5.7:1; CatWISE -70.3 +/- 27.8 mas/yr |
| 16-epoch W2 light curve | Mean 31.63 nmgy (WD + SE sum), chi2/dof = 0.59 | Constant over 2010.2 to 2020.7 (slope -0.41 +/- 0.49 nmgy/yr) |

SPHEREx DR1 bridges the missing 1.0 to 3.3 um J/H/K gap, tracing the falling Rayleigh-Jeans continuum to 2.24 um and rising into Tractor W1/W2; predicted W3 flux (89.8 uJy) matches Tractor W3 (161 +/- 97 uJy). At d = 143.57 pc (DM = 5.785), the pure excess requires M_W1 = 10.88, M_W2 = 9.69, and W1 - W2 = +1.19 (R_eff = 0.405 R_sun), ruling out all M/L/T/Y brown dwarfs (a color-matched T4 is 2.61 mag or 11x too faint; M8V violates DES Y and W1). Full 14-year NEO11 W2 aligns within 0.088" (0.52 sigma) of the WD, VLASS/NVSS/RACS/eRASS1 show zero counterparts, and optical PSF rchisq (r/i/z = 9.11, 6.38, 3.43) beats the brick median of 44 nearby stars.

![WDJ054243.47-261011.29 multi-wavelength SED, LS DR10 optical neighbors, unWISE W2 proper motion, and 16-epoch light curve](findings/assets/wdj054243-spherex-dusty-wd/sed_and_cutouts.webp)

## Discussion
Uncorrected AllWISE/CatWISE W1 fluxes were excluded from the SED fit because the 3.02" SE galaxy (objid=10299) contributes ~13% of unblended W1 (and lies inside the 12.88" SPHEREx pixel, adding at most ~13 uJy near 3.4 um and ~0 uJy at 4.6 um); we also analyzed the combined WD + SE 16-epoch W2 light curve to cancel single-epoch deblend anti-correlation. Although the 0.058" W2 alignment, southward 12-year W2 proper motion (5.7:1 co-motion preference; CatWISE 2.53 sigma south), steady 10.5-year W2 flux, thermal 2.24 um turnover, and radio/X-ray nulls disfavor an AGN, this remains a strong dusty white dwarf candidate rather than a confirmed DAZ disk because a chance-aligned < 0.2" obscured AGN cannot be 100% excluded. Blue-arm optical spectroscopy (Ca II K / Mg II metal lines) paired with high-resolution NIR imaging provides the decisive confirmation test.

## Corrections
- **2026-12-29:** Literature update adding explicit citation to Madurga Favieres, Kissler-Patig, Xu & Bonsor (2024, A&A 688, A168, Table 3; VizieR J/A+A/688/A168/table3, recno=2512), which previously listed this white dwarf as an unconfirmed CatWISE color-only candidate (FinalExcess = "Only Color", chiW1 = 25.47, chiW2 = 37.32, sigmaW12 = 9.43, SpType = "No"). Updated `claim_type` to `confirmation` and reframed the novel contributions around first SPHEREx DR1 0.75-4.4 um spectrophotometric confirmation bridging the J/H/K turnover gap, LS DR10 Tractor deblending of the 3.02" and 5.44" faint background galaxies, the 12-year pixel-level unWISE W2 co-motion test (5.7:1 odds), and quantitative empirical brown-dwarf template exclusion.
