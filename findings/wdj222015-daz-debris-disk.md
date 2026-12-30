---
id: wdj222015-daz-debris-disk
name: "WDJ222015.60+250907.48 Co-Moving 994 K Debris Disk and DAZ Pollution"
short_description: "Co-moving 994 K debris disk and new DESI DR1 DAZ Ca II K metal pollution around white dwarf WDJ222015.60+250907.48"
claim: "The isolated DA white dwarf WDJ222015.60+250907.48 (WD 2217+249, HS 2217+2454, Gaia DR3/DR4 1879731813355212672; d = 136.69 +/- 1.07 pc, T_eff = 12,000-12,250 K, log g ~ 7.9-8.0, M ~ 0.56-0.60 M_sun, RUWE = 0.990, NON_VARIABLE, nss = 0) hosts a previously unreported, co-moving ~1,000 K planetary debris disk accompanied by newly discovered DESI DR1 DAZ photospheric metal pollution. Live QSO-deblended SPHEREx DR1 spectrophotometry (253/263 frames, OVSMP=5 2-source EPSF removing the 12.97\" NW z = 1.606 QSO) shows zero excess across 0.88-1.65 um and a ~9.0 sigma combined 2.2-5.0 um thermal excess (+3.93 sigma at 2.73 um, +4.01 sigma at 3.13 um, +5.45 sigma at 3.54 um [72.1 +/- 8.4 uJy, matching LS DR10 Tractor W1 79.7 +/- 1.8 uJy and CatWISE2020 76.5 uJy], +1.11 sigma at 4.04 um, +2.14 sigma at 4.56 um). A Koester DA plus blackbody dust fit gives T_dust = 994 +/- 50 K (L_IR/L_* = 1.00%, Delta BIC = +530.0, Tractor) and 1033 +/- 55 K (0.92%, Delta BIC = +431.1, CatWISE), ruling out all 132 real BT-Settl-CIFIST and Morley12 brown-dwarf and M-dwarf templates even with unconstrained radius by Delta BIC = +99.3 (Tractor) / +82.3 (CatWISE). Over an 11.8-year unWISE baseline (allwise 2010.7 vs neo11-neo7 2022.5, calibrated on 22 control stars), the W1 centroid moves at (+31.7 +/- 19.8, -45.2 +/- 14.4) mas/yr (+55.2 +/- 16.4 mas/yr along the 32.22 mas/yr Gaia PM vector), rejecting a stationary background galaxy at 3.36 sigma (Delta chi^2 = +10.24, p = 0.0020; joint chance-alignment FAP ~ 5e-8), while DESI DR1 spectroscopy (TARGETID 39628381255373279) reveals a new +4.61 sigma EW (5.6 sigma Gaussian depth) Ca II K 3935.28 A line (EW = +0.297 +/- 0.064 A, v = +34.5 +/- 14.3 km/s matching WD Redrock +38.4 +/- 5.4 km/s and Balmer NLTE cores +27 +/- 13 km/s, with zero ISM Na I D) plus tentative +3.0 sigma Mg II 4481 A (EW = +0.160 +/- 0.053 A)."
claim_type: new discovery
kind: white-dwarf-debris-disk
status: candidate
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
  fov_arcsec: 90
  survey: auto
  figure: "findings/assets/wdj222015-daz-debris-disk/diagnostics.png"
  figure_caption: "WDJ222015.60+250907.48 diagnostic proof: (A) broadband UV-to-MIR SED with live 253-frame QSO-deblended SPHEREx DR1 spectrum, 994 K dust disk fit, and ruled-out BT-Settl 1600 K brown dwarf; (B) DESI DR1 optical spectrum showing newly discovered 4.61 sigma Ca II K 3935.28 A, tentative 3.0 sigma Mg II 4481 A, and ISM Na I D null; (C) 11.8-year unWISE W1 proper-motion co-movement (3.36 sigma) calibrated on flux-matched control stars."
coords:
  ra_deg: 335.065083
  dec_deg: 25.151950
  epoch_mjd: null
identifiers:
  - "WDJ222015.60+250907.48"
  - "WD 2217+249"
  - "HS 2217+2454"
  - "Gaia DR3 1879731813355212672"
  - "Gaia DR4 1879731813355212672"
  - "AllWISE J222015.60+250907.4"
  - "CatWISE2020 J222015.61+250907.2"
  - "DESI DR1 39628381255373279"
  - "unWISE 3350p257o0003932"
  - "GALEX J222015.5+250907"
summary_rows:
  - label: "SPHEREx DR1 excess"
    value: "~9.0 sigma (2.2-5.0 um)"
    dim: "253/263 frames OVSMP=5 EPSF; +5.45 sig at 3.54 um (72.1 +/- 8.4 uJy)"
  - label: "dust disk fit"
    value: "994 +/- 50 K, 1.00% L*"
    dim: "Delta BIC +530.0 (Tractor) / 1033 +/- 55 K, +431.1 (CatWISE)"
  - label: "BD/M-dwarf exclusion"
    value: "Delta BIC +99.3 / +82.3"
    dim: "All 132 BT-Settl-CIFIST + Morley12 templates ruled out (free R)"
  - label: "11.8-yr W1 co-motion"
    value: "+55.2 +/- 16.4 mas/yr"
    dim: "3.36 sigma vs stationary (Delta chi^2 +10.24, p=0.0020; FAP ~ 5e-8)"
  - label: "DESI DR1 DAZ metals"
    value: "Ca II K +4.61 sig EW"
    dim: "+0.297 +/- 0.064 A (5.6 sig Gauss, +34.5 km/s) + 3.0 sig Mg II 4481"
  - label: "host white dwarf"
    value: "DAZ, d = 136.69 pc"
    dim: "Teff ~ 12,000-12,250 K, M ~ 0.56-0.60 Msun, RUWE 0.990, flat ZTF"
reproduce:
  command: "python3 findings/code/wdj222015-daz-debris-disk/verify_wdj222015_disk.py"
  files:
    - path: findings/code/wdj222015-daz-debris-disk/verify_wdj222015_disk.py
      label: "Standalone verification of SPHEREx DR1 excess, SED/BD exclusion, DESI DAZ lines, and unWISE co-motion"
    - path: findings/code/wdj222015-daz-debris-disk/sed_chart.csv
      label: "Interactive chart CSV for UV-to-MIR SED and SPHEREx DR1 excess"
    - path: findings/code/wdj222015-daz-debris-disk/sed_spherex_wise.csv
      label: "Complete 21-band UV, optical, QSO-deblended SPHEREx DR1, and WISE SED table"
    - path: findings/code/wdj222015-daz-debris-disk/desi_dr1_metal_lines.csv
      label: "DESI DR1 continuum-normalized spectrum around Ca II K 3935 A, Mg II 4481 A, and Na I D"
    - path: findings/code/wdj222015-daz-debris-disk/unwise_pm_and_controls.csv
      label: "11.8-year unWISE W1 proper-motion table for WDJ222015.60+250907.48 and control stars"
  repo: null
  data_inputs: "Public NASA SPHEREx DR1 Level-2 cutouts (263 frames, 253 measured via IRSA SIA2); DESI DR1 spectrum (TARGETID 39628381255373279, healpix 13356); ESA Gaia DR3/DR4; AllWISE, CatWISE2020, unWISE (allwise, neo7, neo11), and unTimely catalogs/coadds; Legacy Survey DR10 Tractor brick 3350p252; Pan-STARRS1 DR1/DR2; SDSS; GALEX GUVcat; ZTF DR light curves; SVO Koester DA, BT-Settl-CIFIST, and Morley12 synthetic spectra."
credit:
  observed_by: "NASA SPHEREx (DR1); DESI Collaboration (DR1); NASA WISE and NEOWISE; ESA Gaia; DESI Legacy Imaging Surveys; Pan-STARRS1; SDSS; GALEX; ZTF"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "SPHEREx / DESI / WISE / Gaia"
  release: "SPHEREx DR1 (MJD 60822-61005); DESI DR1; unWISE allwise-neo11 (2010.7-2022.5); Gaia DR4"
  usage_rules: "Public NASA/IPAC IRSA, NOIRLab/NERSC, MAST, DESI, SVO, and ESA Gaia archive data."
known_check:
  date: "2026-12-29"
  sources:
    - "Unfiltered VizieR all-catalog sweep (~26,000 catalogs; 59 tables matched at 5\", all 20 non-survey literature tables inspected row-by-row)"
    - "Madurga Favieres et al. (2024, A&A 688, A168, J/A+A/688/A168/table3)"
    - "2026 DESI DR1 Deep-Learning WD IR-Excess Catalog (Zenodo 21234186 / 21786281)"
    - "Montreal White Dwarf Database (MWDD, including Kilic+2026b)"
    - "Skydex existing findings, SIMBAD, NED, arXiv, Zenodo, and OpenAlex under WDJ222015.60+250907.48, WD 2217+249, and HS 2217+2454"
  result: "Cataloged solely as a pure DA white dwarf (plus an automated NED AllWISE entry, WISEA J222015.60+250907.4) with no prior IR-excess, debris-disk, binary, or DAZ metal-pollution claim. Madurga Favieres et al. (2024, A&A 688, A168, J/A+A/688/A168/table3) explicitly classified it as FinalExcess = No Excess (sigmaW12 = 4.88 < 5). The 2026 DESI DR1 Deep-Learning WD IR-Excess Catalog (Zenodo 21234186 / 21786281) placed it in negative_training_samples.csv (no excess) with 0 hits in its 1,887 candidates. MWDD (including Kilic+2026b) leaves Infrared excess, Binarity, Ca/H, and Mg/H blank, and all 20 non-survey VizieR literature tables plus Skydex, arXiv, Zenodo, and OpenAlex return zero prior claims."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/wdj222015-daz-debris-disk/sed_chart.csv", "x": "wavelength_um", "y": ["spx_wise_ujy", "uv_opt_ujy"], "line": ["da_dust_ujy", "da_bare_ujy", "da_bd1600_ujy"], "err": "err_ujy", "log": "xy"}
    mode: "scatter"
    x_label: "Wavelength (um)"
    y_label: "Flux density F_nu (uJy)"
    x_log: true
    y_log: true
    series:
      - label: "SPHEREx DR1 + WISE (uJy)"
        style: points
        points:
          [[0.8748, 241.3, 8.26], [1.1208, 162.3, 10.05], [1.3832, 120.22, 8.21], [1.6476, 88.76, 7.47], [1.9686, 81.74, 7.37], [2.3292, 68.35, 7.26], [2.7274, 70.49, 7.22], [3.1272, 67.57, 7.88],
           [3.54, 72.09, 8.4], [4.0383, 39.25, 16.69], [4.5634, 49.63, 15.47], [3.3526, 79.66, 2.82], [4.6028, 73.66, 4.43]]
      - label: "GALEX + SDSS + PS1 (uJy)"
        style: points
        points:
          [[0.1539, 169.51], [0.2316, 275.62], [0.3557, 302.85], [0.481, 447.91], [0.617, 373.96], [0.752, 305.9], [0.866, 250.44], [0.962, 221.53]]
      - label: "DA + 994 K dust disk"
        style: line
        points:
          [[0.145, 166.3], [0.151, 182.28], [0.1573, 164.13], [0.1638, 196.8], [0.1706, 225.14], [0.1777, 233.23], [0.1927, 248.41], [0.2007, 253.95],
           [0.209, 262.24], [0.2177, 268.82], [0.2459, 287.27], [0.2562, 292.14], [0.2778, 299.82], [0.2894, 303.06], [0.3014, 305.35], [0.3269, 308.15],
           [0.3405, 308.61], [0.3546, 308.45], [0.3693, 307], [0.3846, 312.02], [0.4006, 367.18], [0.4172, 420.03], [0.4345, 380.04], [0.4525, 501.88],
           [0.4713, 472.49], [0.4908, 366.54], [0.5112, 460.61], [0.5324, 445.73], [0.5545, 427.73], [0.5775, 409.52], [0.6014, 390.97], [0.6264, 369.91],
           [0.6524, 297.25], [0.6794, 333.21], [0.7076, 322.48], [0.737, 307.95], [0.7675, 292.19], [0.903, 233.9], [0.9405, 219.01], [0.9795, 216.4],
           [1.0201, 197.97], [1.0625, 196.79], [1.1065, 171.05], [1.1524, 179.4], [1.2002, 168.32], [1.25, 152.76], [1.3019, 135.87], [1.3559, 139.23],
           [1.4121, 130.66], [1.5953, 108.72], [1.6614, 102.85], [1.7304, 97.5], [1.8021, 92.69], [1.8769, 82.52], [1.9548, 85.35], [2.0359, 82.25],
           [2.1203, 79.59], [2.2083, 77.34], [2.2999, 75.48], [2.3953, 74.28], [2.4946, 73.34], [2.5981, 72.77], [2.7059, 72.4], [2.8181, 72.35],
           [2.935, 72.56], [3.0568, 73.14], [3.5964, 75], [3.901, 75.57], [4.0628, 75.66], [4.2314, 75.6], [4.4069, 75.37], [4.5897, 74.97],
           [4.7801, 74.38], [4.9784, 73.61], [5.1849, 72.67], [5.4, 71.56]]
      - label: "Bare 12,250 K DA photosphere"
        style: line
        points:
          [[0.145, 166.3], [0.151, 182.28], [0.1573, 164.13], [0.1638, 196.8], [0.1706, 225.14], [0.1777, 233.23], [0.1927, 248.41], [0.2007, 253.95],
           [0.209, 262.24], [0.2177, 268.82], [0.2459, 287.27], [0.2562, 292.14], [0.2778, 299.82], [0.3014, 305.35], [0.3269, 308.15], [0.3546, 308.45],
           [0.3693, 307], [0.3846, 312.02], [0.4006, 367.18], [0.4172, 420.03], [0.4345, 380.04], [0.4525, 501.88], [0.4713, 472.49], [0.4908, 366.54],
           [0.5112, 460.61], [0.5324, 445.73], [0.5775, 409.52], [0.6014, 390.97], [0.6264, 369.91], [0.6524, 297.25], [0.6794, 333.21], [0.7076, 322.48],
           [0.737, 307.95], [0.7675, 292.18], [0.903, 233.88], [0.9405, 218.98], [0.9795, 216.35], [1.0201, 197.89], [1.0625, 196.66], [1.1065, 170.85],
           [1.1524, 179.11], [1.2002, 167.89], [1.25, 152.15], [1.3019, 135.01], [1.3559, 138.04], [1.5317, 112.81], [1.8021, 85.59], [1.8769, 73.86],
           [1.9548, 74.93], [2.1203, 65.02], [2.3953, 52.12], [2.935, 35.77], [3.0568, 33.43], [3.5964, 24.91], [4.5897, 15.88], [5.4, 11.7]]
      - label: "Best BT-Settl 1600 K BD (ruled out)"
        style: line
        points:
          [[0.145, 168.48], [0.151, 183.15], [0.1573, 162.52], [0.1638, 195.42], [0.1706, 224.07], [0.1777, 231.33], [0.1927, 245.03], [0.2007, 250.17],
           [0.209, 258.01], [0.2267, 270.51], [0.2459, 281.92], [0.2562, 286.53], [0.2778, 293.5], [0.2894, 296.5], [0.3014, 298.64], [0.3269, 301.16],
           [0.3405, 301.45], [0.3693, 300.47], [0.3846, 310.53], [0.4006, 377.28], [0.4172, 433.8], [0.4345, 392.76], [0.4525, 515.56], [0.4713, 485.58],
           [0.4908, 377.28], [0.5112, 470.26], [0.5324, 454.26], [0.5775, 416.62], [0.6014, 397.66], [0.6264, 376.67], [0.6524, 304.97], [0.6794, 339.79],
           [0.7076, 328.02], [0.737, 313.19], [0.903, 239.71], [0.9405, 225.12], [0.9795, 225.01], [1.0201, 206.18], [1.0625, 208.08], [1.1065, 182.15],
           [1.1524, 191.22], [1.2002, 181.81], [1.25, 168.64], [1.3019, 153.8], [1.3559, 152.98], [1.4121, 144.68], [1.4707, 139.76], [1.6614, 131.06],
           [1.7304, 124.23], [1.8021, 113.48], [1.8769, 101.72], [1.9548, 105.11], [2.0359, 106.24], [2.1203, 109.84], [2.2083, 108.93], [2.2999, 101.86],
           [2.3953, 92.92], [2.4946, 77.45], [2.5981, 70.16], [2.7059, 65.59], [2.8181, 62.57], [2.935, 62.95], [3.0568, 66.98], [3.1836, 71.9],
           [3.3157, 75.89], [3.4532, 78.27], [3.5964, 80.4], [3.7456, 84.03], [3.901, 85.14], [4.0628, 76.79], [4.2314, 58.83], [4.4069, 43.38],
           [4.5897, 37.57], [4.7801, 37.7], [4.9784, 37.06], [5.1849, 37.73], [5.4, 36.13]]
---

## Plain-language summary
WDJ222015.60+250907.48, a white dwarf 446 light-years away previously listed as a bare hydrogen star, hosts a warm ~1,000 K planetary debris disk co-moving with the star across 11.8 years of WISE imaging and confirmed by 253 live NASA SPHEREx spectra. DESI DR1 spectroscopy also reveals newly detected photospheric calcium absorption, linking the dusty ring directly to ongoing rocky planetesimal accretion.

## Introduction
WDJ222015.60+250907.48 (WD 2217+249, HS 2217+2454; Gaia DR3/DR4 1879731813355212672) is a bright (G = 17.355), astrometrically single white dwarf at d = 136.69 +/- 1.07 pc (Gaia DR4 parallax 7.3156 +/- 0.0574 mas, PM = 32.22 mas/yr, RUWE = 0.990, NON_VARIABLE, nss = 0; T_eff = 12,000-12,250 K, log g ~ 7.9-8.0, M ~ 0.56-0.60 M_sun). Automated mid-IR searches previously missed its disk: Madurga Favieres et al. (2024, A&A 688, A168, J/A+A/688/A168/table3) measured chiW1 = 15.71 and chiW2 = 18.41 yet assigned FinalExcess = No Excess because sigmaW12 = 4.88 < 5, and the 2026 DESI DR1 Deep-Learning WD IR-Excess Catalog (Zenodo 21234186 / 21786281) placed it in negative_training_samples.csv (no excess; 0 hits in 1,887 candidates). An unfiltered 26,000-catalog VizieR sweep (59 tables within 5", all 20 non-survey literature tables inspected row-by-row), MWDD (including Kilic+2026b: Infrared excess, Binarity, Ca/H, Mg/H all blank), Skydex, arXiv, Zenodo, and OpenAlex confirm zero prior disk, binary, or DAZ claims under all aliases.

## Methods
We analyzed 253 of 263 live NASA SPHEREx DR1 cutouts (MJD 60822.55-61005.15) after ZODI subtraction and fatal-bit masking via exact OVSMP=5 simultaneous 2-source EPSF photometry deblending the 12.97" NW z = 1.606 quasar (DESI TARGETID 39628381255373224; median PSF correlation -0.029). The 21-band UV-to-MIR SED (GALEX, SDSS u, PS1, 11 SPHEREx bins, plus LS DR10 Tractor and CatWISE2020 W1/W2) was fit with Koester DA spectra plus either a dust blackbody or 132 real BT-Settl-CIFIST and Morley12 substellar templates. Mid-IR co-motion was measured across 11.8 years of unWISE coadds (allwise 2010.7 vs pure neo11-minus-neo7 2022.5) calibrated on 22 isolated control stars. Photometric stability used 12-year unTimely W1/W2 and 2,545 clean ZTF DR epochs; metal lines were measured in DESI DR1 (TARGETID 39628381255373279, 3600-9824 A).

## Results
| Diagnostic | Dataset | Measurement | Verdict |
|---|---|---|---|
| SPHEREx 0.88-1.65 um | 253/263 frames (OVSMP=5) | Zero excess (-1.10 to -2.26 sig) | Bare DA photosphere |
| SPHEREx 2.2-5.0 um | 2.73-4.56 um (5 bins) | +3.93, +4.01, +5.45, +1.11, +2.14 sig | ~9.0 sig combined; 3.54 um 72.1 +/- 8.4 uJy |
| Dust disk SED | Tractor / CatWISE W1+W2 | T_dust = 994 +/- 50 K / 1033 +/- 55 K | L_IR/L* = 1.00% / 0.92%; Delta BIC +530.0 / +431.1 |
| BD/M-dwarf test | 132 BT-Settl + Morley12 | Best: 1600 K (free R = 0.081 Rsun) | Ruled out: Delta BIC +99.3 / +82.3 |
| 11.8-yr W1 PM | unWISE (22 controls) | (+31.7 +/- 19.8, -45.2 +/- 14.4) mas/yr | +55.2 +/- 16.4 proj (3.36 sig, p = 0.0020) |
| DESI DR1 metals | 39628381255373279 | Ca II K 3935.28 A: +0.297 +/- 0.064 A | +4.61 sig EW (5.6 sig Gauss, +34.5 +/- 14.3 km/s) |

SPHEREx DR1 confirms the excess independent of WISE, matching the bare DA photosphere through 1.65 um before rising to 70.5 +/- 7.2 uJy (2.73 um, +3.93 sigma), 67.6 +/- 7.9 uJy (3.13 um, +4.01 sigma), and 72.1 +/- 8.4 uJy (3.54 um, +5.45 sigma), consistent with Tractor W1 (79.7 +/- 1.8 uJy) and CatWISE2020 W1 (76.5 uJy). The dust disk sits inside the ~1.0-1.2 R_sun rocky Roche limit (r_eq ~ 0.97 R_sun), while all 132 real substellar templates fail across 0.88-4.6 um (Delta BIC = +99.3 Tractor, +82.3 CatWISE). DESI DR1 shows zero M-dwarf TiO or red upturn (TiO5 = 0.999) and zero galaxy emission, while revealing photospheric Ca II K 3935.28 A (+4.61 sigma EW, 5.6 sigma Gaussian depth; v = +34.5 +/- 14.3 km/s matching WD Redrock +38.4 +/- 5.4 km/s and Balmer NLTE cores +27 +/- 13 km/s, 2.4 sigma from 0 km/s ISM, with zero ISM Na I D1/D2) and tentative +3.0 sigma Mg II 4481 A (EW = +0.160 +/- 0.053 A).

![WDJ222015.60+250907.48 debris disk SED, DESI DR1 DAZ lines, and unWISE W1 co-motion diagnostics](findings/assets/wdj222015-daz-debris-disk/diagnostics.png)

## Discussion
Combining the 3.36 sigma 11.8-year unWISE W1 co-motion (Delta chi^2 = +10.24, p = 0.0020) with the empirical DR10 brick alignment density gives a joint chance-alignment FAP of ~5e-8 per white dwarf. Explicitly, W1 shows a small +0.18 to +0.215 +/- 0.057" northward residual absent in W2 and SPHEREx; together with constant 12-year unTimely W1/W2 (chi^2_red = 0.65 / 1.01), dead-flat ZTF photometry across 2,545 epochs (chi^2_red = 0.94-1.11), and new DAZ Ca II K absorption, the evidence firmly ties the ~1,000 K disk to WDJ222015.60+250907.48. High-resolution optical spectroscopy (e.g. Keck/HIRES, VLT/UVES, or Magellan/MIKE) is recommended to finalize ISM exclusion and measure detailed photospheric abundances.
