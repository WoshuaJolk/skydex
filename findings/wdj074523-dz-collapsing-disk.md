---
id: wdj074523-dz-collapsing-disk
name: "WDJ074523.69+555114.60 Collapsing DZ Debris Disk"
short_description: "16-year infrared outburst and -89% debris-disk collapse around metal-polluted DZ white dwarf WDJ074523.69+555114.60"
claim: "The isolated, metal-polluted DZ white dwarf WDJ074523.69+555114.60 (Gaia DR3 985948088265005696; d = 121.28 +/- 1.37 pc, G = 17.325) underwent a 16-year mid-infrared outburst and collapse tracked across AllWISE, NEOWISE/unWISE, and 238 live NASA SPHEREx DR1+QR3 frames (2025.75 to 2026.78). After brightening +5.1 to +5.7 sigma from 2010 to a 2015-2017 peak (W1 = 0.1101 +/- 0.0026 mJy; 2016 W2 = 0.1190 +/- 0.0096 mJy; T_dust ~ 1,010 K, L_IR/L_WD ~ 1.5%), W1 fell -44.5% (-10.5 sigma) by 2023-2024 and reached 0.0400 +/- 0.0050 mJy (SNR 8.1) in comparison-star-calibrated EPSF SPHEREx 3.39 um photometry (-63.7% total, -12.4 sigma; -85% dust-only above the 0.0275 mJy bare photosphere), dropping further to 0.0367 +/- 0.0053 mJy (-89% dust-only) in 2026.2-2026.8 while 4.71 um fell -75.5% (-4.7 sigma) to 0.0292 +/- 0.0161 mJy."
claim_type: new discovery
kind: white-dwarf-debris-disk
status: candidate
uat:
  - "White dwarf stars"
  - "DZ stars"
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
  figure: "findings/assets/wdj074523-dz-collapsing-disk/collapse_diagnostics.webp"
  figure_caption: "WDJ074523.69+555114.60 16-year mid-IR outburst and collapse: unWISE and SPHEREx EPSF light curve with flat comparison stars, multi-epoch SED, LS DR9 optical and unWISE W1 difference image, and 13-year optical stability."
coords:
  ra_deg: 116.348834
  dec_deg: 55.854134
  epoch_mjd: null
identifiers:
  - "WDJ074523.69+555114.60"
  - "Gaia DR3 985948088265005696"
  - "AllWISE J074523.70+555114.7"
  - "CatWISE2020 J074523.73+555114.9"
  - "unWISE 1173p560o0011019"
  - "PSO J116.3488+55.8541"
  - "GALEX J074523.7+555115"
summary_rows:
  - label: "3.4 um collapse"
    value: "-63.7% (-12.4 sigma)"
    dim: "-85% full-yr / -89% 2026.2-2026.8 dust-only collapse"
  - label: "SPHEREx 3.39 um"
    value: "0.0400 +/- 0.0050 mJy"
    dim: "EPSF cal. (SNR 8.1, N=34); 0.0367 mJy in 2026.2-2026.8"
  - label: "SPHEREx 4.71 um"
    value: "0.0292 +/- 0.0161 mJy"
    dim: "-75.5% (-4.7 sigma) from 2016 W2 peak (0.1190 mJy)"
  - label: "2016 outburst peak"
    value: "T_d ~ 1,010 K, 1.5% L*"
    dim: "0.1101 mJy W1 (+5.1 to +5.7 sigma rise from 2010)"
  - label: "host white dwarf"
    value: "DZ, d = 121.3 pc"
    dim: "G = 17.325, M = 0.671 M_sun (H) / 0.442 M_sun (XP DZ)"
  - label: "isolation & optical"
    value: "28 mas AllWISE match"
    dim: "0 W1 blends <16.8\", flat 13-yr optical (0.011 mag)"
reproduce:
  command: "python3 findings/code/wdj074523-dz-collapsing-disk/verify_wdj074523_collapse.py"
  files:
    - path: findings/code/wdj074523-dz-collapsing-disk/verify_wdj074523_collapse.py
      label: "Standalone verification of outburst, collapse, SED, Roche limit, PM, and optical stability"
    - path: findings/code/wdj074523-dz-collapsing-disk/lightcurve_16yr_midir.csv
      label: "16-year 3.4 um and 4.6 um light curve (unWISE + SPHEREx EPSF) and Ref2 control star"
    - path: findings/code/wdj074523-dz-collapsing-disk/unwise_11slice_and_pm.csv
      label: "Unbiased 11-slice unWISE W1/W2 photometry (2010-2024), 3 control stars, and centroids"
    - path: findings/code/wdj074523-dz-collapsing-disk/untimely_16epoch_w1_w2.csv
      label: "16-epoch unTimely W1/W2 forced photometry (2010.25-2020.78) for target and controls"
    - path: findings/code/wdj074523-dz-collapsing-disk/sed_multiepoch_and_spherex.csv
      label: "Multi-epoch SED and 238-frame SPHEREx EPSF spectrum for target, 3 controls, and empty sky"
    - path: findings/code/wdj074523-dz-collapsing-disk/optical_13yr_stability.csv
      label: "13-year optical stability across Pan-STARRS1, Gaia DR3, LS DR9, and ZTF"
  repo: null
  data_inputs: "Public NASA SPHEREx DR1 and QR3 Level-2 FITS cutouts (238 frames via IRSA SIA2); AllWISE, CatWISE2020, unWISE (allwise through neo11), and unTimely catalogs/coadds; ESA Gaia DR3; Legacy Survey DR9 Tractor brick 1165p557; Pan-STARRS1 DR2; GALEX AIS; VLASS 1.2; ZTF DR23 optical photometry."
credit:
  observed_by: "NASA SPHEREx (DR1/QR3); NASA WISE and NEOWISE; ESA Gaia; DESI Legacy Imaging Surveys; Pan-STARRS1; ZTF; GALEX; NRAO VLASS"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "SPHEREx / WISE / NEOWISE"
  release: "SPHEREx DR1 + QR3 (2025.75 to 2026.78); unWISE allwise-neo11 (2010-2024)"
  usage_rules: "Public NASA/IPAC IRSA, NOIRLab/NERSC, MAST, and ESA Gaia archive data."
known_check:
  date: "2026-12-29"
  sources:
    - "Madurga Favieres et al. (2024, A&A 688, A168, VizieR J/A+A/688/A168/table3)"
    - "Montreal White Dwarf Database (MWDD) and VizieR dusty-WD catalogs"
    - "SIMBAD, NED, AAVSO VSX, Milliquas v8, VLASS 1.2, NVSS, FIRST, and 4XMM/ROSAT"
    - "Gaia XP white dwarf catalogs (Gentile Fusillo et al. 2019, 2021; Vincent et al. 2024; Garcia-Zamora et al. 2025)"
    - "OpenAlex, arXiv, Zenodo, and Skydex existing findings and open PRs"
  result: "WDJ074523.69+555114.60 is a cataloged metal-polluted DZ white dwarf (Vincent et al. 2024; Garcia-Zamora et al. 2025, A&A) with an automated AllWISE entry in NED (WISEA J074523.70+555114.7) and a 1-detection ZTF stellar alert (ZTF18acclnwp). Notably, Madurga Favieres et al. (2024, A&A 688, A168, Table 3; VizieR J/A+A/688/A168/table3, recno=3439) explicitly classified this star as FinalExcess = 'No Excess' (chiW1 = 21.03, chiW2 = 25.58, sigmaW12 = 5.36, SpType = 'No'), further confirming the novelty of both the infrared-excess identification and the 2010-2026 mid-IR outburst and -85% to -89% SPHEREx collapse."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/wdj074523-dz-collapsing-disk/lightcurve_16yr_midir.csv", "x": "year", "y": ["flux_mjy"], "err": "err_mjy", "by": "series"}
    mode: "scatter"
    x_label: "Year (UTC)"
    y_label: "Mid-IR Flux Density (mJy)"
    series:
      - label: "WD 3.4 um (WISE W1 + SPHEREx EPSF)"
        style: points
        points:
          [[2010.5, 0.0833, 0.0045], [2014.5, 0.1089, 0.0057], [2015.5, 0.111, 0.0049], [2016.5, 0.1069, 0.0047], [2017.5, 0.112, 0.0043], [2018.5, 0.0953, 0.0049], [2019.5, 0.101, 0.0039], [2020.5, 0.0976, 0.0053],
           [2021.5, 0.0747, 0.0052], [2022.5, 0.0648, 0.0047], [2023.8, 0.0611, 0.0039], [2025.77, 0.051, 0.0087], [2026.22, 0.0359, 0.0073], [2026.76, 0.0375, 0.0076]]
      - label: "WD 4.6 um (WISE W2 + SPHEREx EPSF)"
        style: points
        points:
          [[2010.5, 0.0833, 0.0085], [2014.5, 0.1018, 0.0105], [2015.5, 0.0874, 0.011], [2016.5, 0.1276, 0.0104], [2017.5, 0.0813, 0.01], [2018.5, 0.0771, 0.0112], [2019.5, 0.0678, 0.0099], [2020.5, 0.0543, 0.01],
           [2021.5, 0.0464, 0.0108], [2022.5, 0.0534, 0.0119], [2023.8, 0.0524, 0.0089], [2026.26, 0.0292, 0.0161]]
      - label: "Ref2 29\" control star (3.4 um)"
        style: points
        points:
          [[2010.5, 0.1373, 0.0045], [2014.5, 0.1501, 0.0057], [2015.5, 0.1413, 0.0049], [2016.5, 0.1352, 0.0047], [2017.5, 0.1369, 0.0043], [2018.5, 0.1304, 0.0049], [2019.5, 0.1306, 0.0039], [2020.5, 0.1358, 0.0053],
           [2021.5, 0.1293, 0.0052], [2022.5, 0.1411, 0.0047], [2023.8, 0.1291, 0.0039], [2025.77, 0.1281, 0.0129], [2026.22, 0.1215, 0.0096], [2026.76, 0.1228, 0.0062]]
      - label: "Bare WD photosphere (3.4 um, 0.0275 mJy)"
        style: points
        points:
          [[2010.5, 0.0275], [2014.5, 0.0275], [2018.5, 0.0275], [2022.5, 0.0275], [2026.76, 0.0275]]
---

## Plain-language summary
The nearby white dwarf WDJ074523.69+555114.60, located 396 light-years away with heavy elements polluting its atmosphere, brightened in mid-infrared light between 2010 and 2017 and has since collapsed almost back to a bare stellar photosphere. Live 2025-2026 NASA SPHEREx data show the warm dust glow fell 85% to 89% from its peak while optical light stayed flat for 13 years, revealing a disrupted rocky asteroid's debris cloud dispersing in real time.

## Introduction
Metal-polluted DZ white dwarfs accrete tidally disrupted rocky planetesimals, and a rare subset exhibits dramatic multi-year infrared variability from collisional dust grinding inside the Roche limit (as in WD 0145+234). WDJ074523.69+555114.60 (Gaia DR3 985948088265005696; d = 121.28 +/- 1.37 pc, G = 17.325, RUWE = 0.988) was classified from Gaia XP spectra as a calcium-polluted DZ white dwarf by Vincent et al. (2024, A&A 682, A5) and Garcia-Zamora et al. (2025, A&A) with P(DZ) = 1.00, T_eff = 10,354 K, log(Ca/He) = -9.5, and UV-blanketed XP mass M = 0.442 M_sun, compared with the Gentile Fusillo et al. (2019, MNRAS 482, 4570) pure-H mass M = 0.671 M_sun (Gentile Fusillo et al. 2021: P_WD = 0.998, T_eff,H = 12,428 K). Notably, Madurga Favieres et al. (2024, A&A 688, A168, Table 3; VizieR J/A+A/688/A168/table3, recno=3439) explicitly classified this white dwarf as FinalExcess = "No Excess" (chiW1 = 21.03, chiW2 = 25.58, sigmaW12 = 5.36, SpType = "No"), confirming the novelty of both the infrared-excess identification and the 2010-2026 mid-IR outburst and -85% to -89% SPHEREx collapse.

## Methods
We built a 16-year mid-IR light curve (2010 to 2026.8) combining 16-epoch unTimely forced photometry (2010.25 to 2020.78), 11 differential unWISE coadd slices (AllWISE through neo11, 2010.5 to 2023.8) calibrated against three steady in-field control stars (Ref2 29", Ref3 34", Ref5 38"), and 238 live NASA SPHEREx DR1 (171 frames) and QR3 (67 frames) cutouts (MJD 60947.9 to 61327.5). On each SPHEREx frame we subtracted ZODI and clipped local sky, masked fatal flags, and ran proper-motion-propagated 5x oversampled EPSF forced photometry, validated on the same three control stars and empty sky 15" E and 15" S. Isolation and optical stability were audited using Legacy Survey DR9 Tractor brick 1165p557, Pan-STARRS1 DR2, GALEX, VLASS 1.2, and 1,621 ZTF exposures across 694 unique nights (2018 to 2025).

## Results
| Epoch | Dataset | 3.4 um (mJy) | 4.6 um (mJy) | Notes |
|---|---|---|---|---|
| 2010.5 | AllWISE / unWISE | 0.0833 +/- 0.0045 | 0.0833 +/- 0.0085 | 28 mas Gaia match; cc_flags 0000 |
| 2015-2017 | unWISE peak | 0.1101 +/- 0.0026 | 0.0987 +/- 0.0060 | +5.1 to +5.7 sigma rise; 2016 W2 0.1190 |
| 2023.8 | unWISE neo11-neo9 | 0.0611 +/- 0.0039 | 0.0524 +/- 0.0089 | -10.5 sigma W1 / -4.3 sigma W2; Ref5 -2.2% |
| 2025.75-2026.78 | SPHEREx EPSF | 0.0400 +/- 0.0050 | 0.0292 +/- 0.0161 | 3.39 um SNR 8.1 (-63.7%, -12.4 sigma; -85% dust) |
| 2026.20-2026.78 | SPHEREx visits 2+3 | 0.0367 +/- 0.0053 | N/A | -89% dust collapse above 0.0275 mJy WD |

Comparison-star-calibrated SPHEREx EPSF photometry matches unWISE across all controls (Ref5: 0.2172 +/- 0.0050 vs 0.2192 mJy, -0.9%; Ref2: 0.1241 vs 0.1291 mJy; Ref3: 0.1090 vs 0.1204 mJy) and yields zero on empty sky (+0.0053 +/- 0.0050 and -0.0011 +/- 0.0039 mJy). On the white dwarf, SPHEREx tracks live 3.39 um fading across three visits (0.0510 +/- 0.0087 mJy in 2025.77; 0.0359 +/- 0.0073 in 2026.22; 0.0375 +/- 0.0076 in 2026.76), while 4.71 um falls -75.5% (-4.7 sigma) from the 2016 unTimely peak. An optical+NIR blackbody fit (PS1, LS DR9 z, SPHEREx B1/B2; chi2 = 4.56 / 5 dof) fixes the bare photosphere at 0.0275 mJy (3.39 um), yielding a 2016 peak dust blackbody with T_dust ~ 1,010 K, L_IR/L_WD ~ 1.5%, and R_eq ~ 0.90 R_sun inside the Roche radius for both 0.671 M_sun (R_Roche = 1.04 R_sun) and 0.442 M_sun (R_Roche = 0.90 R_sun). UnWISE W1 differencing cancels Ref2, Ref3, and Ref5 to zero while isolating the fading core on the white dwarf.

![WDJ074523.69+555114.60 collapsing debris disk diagnostics](findings/assets/wdj074523-dz-collapsing-disk/collapse_diagnostics.webp)

## Discussion
Because Gaia DR3 proper motion is modest (23.3 mas/yr, 0.31" over 13.3 yr), unWISE W1 proper motion (+9.1 +/- 12.0, +13.1 +/- 12.0 mas/yr; 0.5 sigma from Gaia +15.31, +17.58 mas/yr) and CatWISE2020 (+9.0 +/- 28.1, +11.7 +/- 32.1 mas/yr) are consistent with co-motion but cannot rule out a stationary interloper at >3 sigma on astrometry alone. Physical association rests on five independent pillars: 28 mas AllWISE-to-Gaia alignment; an isolated pure PSF in LS DR9 Tractor (shape_r = 0.000; nearest optical neighbor at 7.25" has -0.0029 +/- 0.0019 mJy in W1; nearest W1 neighbor is 16.85" away); zero VLASS 1.2 radio emission; a flat 13-year optical photosphere (0.011 mag g-band and 0.002 mag r-band PS1-to-LS agreement; ZTF zg std 0.022 mag, zr std 0.026 mag, drift <= 1.0 mmag/yr); and independent DZ metal pollution (P_chance < 10^-6). High-resolution optical spectroscopy can measure the accreted asteroid's bulk composition, while SPHEREx Year-2 monitoring will test for collisional re-brightening.

## Corrections
- **2026-12-29:** Literature cross-check update citing Madurga Favieres, Kissler-Patig, Xu & Bonsor (2024, A&A 688, A168, Table 3; VizieR J/A+A/688/A168/table3, recno=3439), which explicitly classified WDJ074523.69+555114.60 as FinalExcess = "No Excess" (chiW1 = 21.03, chiW2 = 25.58, sigmaW12 = 5.36, SpType = "No"), further confirming the novelty of both the infrared-excess identification and the 2010-2026 mid-IR outburst and -85% to -89% SPHEREx collapse.
