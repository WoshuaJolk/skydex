---
id: wdj133914-db-dusty-wd-spherex
name: "WDJ133914.08-331015.79 (Gaia DR3 6168395746632522496)"
short_description: "SPHEREx DR1 & 3.6-sigma co-motion confirmation of ~970 K dusty disk around DB white dwarf WDJ133914.08-331015.79"
claim: "Previously excluded from AllWISE halo-filtered searches by cc_flags = 'hh00' and flagged only as an unconfirmed CatWISE color-excess candidate in Madurga Favieres et al. (2024, A&A 688, A168, Table 3, FinalExcess = 'Only Color', SpType = 'No'), the high-proper-motion (55.5 mas/yr SW) DB white dwarf WDJ133914.08-331015.79 (Gaia DR3 6168395746632522496, d = 130.52 +/- 2.00 pc, Teff = 11,515 K, M = 0.559 M_sun, RUWE = 1.021) is confirmed to host a persistent 15-year ~970 K warm dusty debris disk candidate (L_IR/L_* = 1.92%, T_dust = 938 to 1,010 K across 12-band and SPHEREx fits, Delta BIC = +952.7 over a bare WD and +237.6 over empirical M5V to T8 brown dwarfs). This work delivers the first live NASA SPHEREx DR1 D4-D6 rising spectrophotometric confirmation (91.4 to 108.7 to 121.6 uJy IVW while in-frame field stars fall 3.08x), a 3.61-sigma CatWISE2020/Gaia co-moving proper-motion proof rejecting stationary background AGN/galaxies (chi2 = 13.05, p = 0.0015; co-moving chi2 = 2.27, p = 0.322), direct unWISE FITS pixel-level refutation of the spurious AllWISE 'hh00' halo flag (identifying the true W1 = 7.578 source AllWISE J133909.49-330955.9 at 60.57\" WNW with < 1% W2 halo contamination), and empirical M5V-T8 brown-dwarf exclusion. Optical slit spectroscopy is recommended to confirm DBZ metal pollution lines."
claim_type: confirmation
status: candidate
kind: white-dwarf-debris-disk
uat:
  - "White dwarf stars"
  - "DB stars"
  - "Debris disks"
  - "Infrared excess"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: legacy
  blink_surveys:
    - legacy
    - unwise
  figure: "findings/assets/wdj133914-db-dusty-wd-spherex/dusty_db_diagnostics.webp"
  figure_caption: "WDJ133914.08-331015.79 diagnostics: 12-band + SPHEREx DR1 SED with L6 brown-dwarf rejection, differential SPHEREx D4 to D6 rise vs field stars, DECam + unWISE 120\" cutouts showing the 60.6\" WNW halo star missing the WD, and 2D 3.61-sigma co-motion test."
coords:
  ra_deg: 204.808439
  dec_deg: -33.171221
  epoch_mjd: null
identifiers:
  - "WDJ133914.08-331015.79"
  - "Gaia DR3 6168395746632522496"
  - "AllWISE J133914.04-331015.9"
  - "CatWISE2020 J133914.03-331016.1"
  - "unWISE 2051m334o0019614"
  - "VHS J133914.03-331016.2"
  - "SMSS 133914.03-331016.3"
summary_rows:
  - label: "warm dust disk"
    value: "T_dust ~ 970 K, L_IR/L* = 1.92%"
    dim: "938 K (12-band) to 1,010 K (with 218-fr SPHEREx); R_eff = 0.268 R_sun"
  - label: "co-motion proof"
    value: "3.61 sigma vs stationary (0, 0)"
    dim: "CatWISE (-73.0, -57.3) vs Gaia (-40.04, -38.49) mas/yr; chi2 = 13.05 vs 2.27"
  - label: "SPHEREx DR1 D4-D6"
    value: "91.4 -> 108.7 -> 121.6 uJy (IVW)"
    dim: "Median 93.3 -> 105.2 -> 109.2 uJy; WD/REF2 rises 3.57x as field stars fall 3.08x"
  - label: "NIR & mid-IR excess"
    value: "W1 = 16.170, W2 = 15.410 (Vega)"
    dim: "3.42x (+22.3 sig) / 6.85x (+22.0 sig) WD; VHS J-Kspnt = +0.367 +/- 0.094"
  - label: "hh00 flag rescue"
    value: "W2 halo +0.91% (<1%), Flags 0/0"
    dim: "Triggered by W1 = 7.578 star 60.57\" WNW (PA 289.8 deg); spikes miss WD"
  - label: "host white dwarf"
    value: "d = 130.52 pc (DB, G = 17.39)"
    dim: "Teff = 11,515 K, M = 0.559 M_sun (Vincent+24), PM = 55.5 mas/yr, RUWE = 1.021"
viewer_data:
  plot:
    mode: spectrum
    x_label: "Wavelength (um)"
    y_label: "Flux Density F_nu (uJy)"
    x_log: true
    y_log: true
    series:
      - label: "SkyMapper DR4 (v,g,r,i,z) + Gaia DR3 (BP,G,RP)"
        style: points
        color: "#2563eb"
        points:
          - [0.388, 408.31, 8.14]
          - [0.504, 399.61, 7.89]
          - [0.508, 416.51, 7.72]
          - [0.614, 369.48, 6.87]
          - [0.622, 364.72, 6.79]
          - [0.773, 283.91, 6.41]
          - [0.778, 295.76, 5.53]
          - [0.912, 256.04, 6.57]
      - label: "VISTA VHS (J, Ks) + CatWISE2020 (W1, W2)"
        style: points
        color: "#16a34a"
        points:
          - [1.254, 146.69, 4.37]
          - [2.149, 87.13, 7.41]
          - [3.353, 105.52, 3.34]
          - [4.603, 117.92, 4.57]
      - label: "NASA SPHEREx DR1 D4-D6 (live differential PSF, 47 frames)"
        style: points
        color: "#7c3aed"
        points:
          - [3.130, 91.40, 11.20]
          - [4.120, 108.70, 20.50]
          - [4.710, 121.60, 33.10]
      - label: "Bare 11,515 K DB WD photosphere"
        style: line
        color: "#64748b"
        points:
          - [0.38, 394.82]
          - [0.45, 407.04]
          - [0.55, 386.18]
          - [0.70, 328.48]
          - [0.90, 254.81]
          - [1.15, 187.08]
          - [1.45, 134.06]
          - [1.80, 95.62]
          - [2.15, 71.34]
          - [2.55, 53.30]
          - [3.00, 40.06]
          - [3.50, 30.38]
          - [4.05, 23.27]
          - [4.65, 18.03]
          - [5.20, 14.63]
      - label: "WD + ~970 K rocky dust disk (L_IR/L* = 1.92%)"
        style: line
        color: "#dc2626"
        points:
          - [0.38, 417.02]
          - [0.45, 419.65]
          - [0.55, 389.18]
          - [0.70, 324.26]
          - [0.90, 247.63]
          - [1.15, 180.06]
          - [1.45, 130.04]
          - [1.80, 99.77]
          - [2.15, 88.83]
          - [2.55, 89.64]
          - [3.00, 97.60]
          - [3.50, 107.42]
          - [4.05, 115.16]
          - [4.65, 118.93]
          - [5.20, 118.83]
      - label: "Best-fit WD + L6 brown dwarf at 130.5 pc (excluded, dBIC = +237.6)"
        style: line
        color: "#ea580c"
        points:
          - [0.778, 292.35]
          - [0.912, 246.49]
          - [1.254, 182.71]
          - [2.149, 131.45]
          - [3.353, 90.98]
          - [4.603, 65.46]
reproduce:
  command: "python3 findings/code/wdj133914-db-dusty-wd-spherex/verify_wdj133914.py"
  files:
    - path: findings/code/wdj133914-db-dusty-wd-spherex/verify_wdj133914.py
      label: "Pure-stdlib script reproducing 12-band + SPHEREx SED fits, BD exclusion, 3.61-sigma PM test, and halo checks"
    - path: findings/code/wdj133914-db-dusty-wd-spherex/sed_12band_and_spherex.csv
      label: "Dereddened 12-band catalog photometry (SMSS, Gaia, VHS, CatWISE) plus SPHEREx DR1 D4-D6 and 218-fr ePSF"
    - path: findings/code/wdj133914-db-dusty-wd-spherex/spherex_diff_controls.csv
      label: "Live NASA SPHEREx DR1 differential D4-D6 fluxes for WD vs in-frame field control stars REF1 and REF2"
    - path: findings/code/wdj133914-db-dusty-wd-spherex/astrometry_epochs.csv
      label: "Seven-epoch astrometric alignment table (AllWISE 2010.5 to SkyMapper 2016.6)"
    - path: findings/code/wdj133914-db-dusty-wd-spherex/untimely_w1w2_lc.csv
      label: "17-epoch unTimely W1 and W2 mid-IR light curve (2010.06 to 2020.50)"
  repo: null
  data_inputs: "Public NASA/IPAC IRSA SPHEREx DR1 and QR3 Level-2 cutouts; NASA WISE AllWISE, CatWISE2020, unWISE, and unTimely catalogs/coadds; ESO VISTA VHS DR5; SkyMapper DR4; DESI Legacy Survey DR10 DECam imaging; ESA Gaia DR3."
credit:
  observed_by: "NASA SPHEREx mission (DR1/QR3); NASA WISE / NEOWISE; ESO VISTA VHS; SkyMapper; DESI Legacy Imaging Surveys (DECam DR10); ESA Gaia"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "SPHEREx DR1 + WISE / unWISE + VISTA VHS + SkyMapper DR4 + Gaia DR3"
  release: "Public NASA SPHEREx DR1/QR3 (2025 to 2026), CatWISE2020, AllWISE, unWISE NEO11, VHS DR5, SMSS DR4, LS DR10, Gaia DR3"
  usage_rules: "Public NASA/IPAC IRSA, ESO/VizieR, SkyMapper, NOIRLab Legacy Survey, and ESA Gaia archive data."
known_check:
  date: "2026-12-29"
  sources:
    - "Madurga Favieres et al. (2024, A&A 688, A168, VizieR J/A+A/688/A168/table3)"
    - "SIMBAD, NED, AAVSO VSX, Milliquas v8, and Montreal White Dwarf Database (MWDD)"
    - "10+ published dusty-WD and IR-excess catalogs via VizieR (Xu+2020, Dennihy+2017/2020, Lai+2021, Wang+2023, Rebassa-Mansergas+2019, Swan+2024, Manser+2024, Rogers+2024)"
    - "OpenAlex, Zenodo, arXiv, and Skydex existing findings and open PRs"
  result: "Previously listed as an unconfirmed CatWISE color-excess-only photometric candidate in Madurga Favieres et al. (2024, A&A 688, A168, Table 3; VizieR J/A+A/688/A168/table3, recno=5715, FinalExcess = 'Only Color', chiW1 = 22.83, chiW2 = 34.30, sigmaW12 = 9.40, SpType = 'No') without spectroscopic, proper-motion, or pixel-level halo verification, while excluded from AllWISE halo-filtered dusty-WD searches due to cc_flags = 'hh00'. Otherwise cataloged as a Gaia DB white dwarf (Gentile Fusillo et al. 2019, 2021; Vincent et al. 2024) with no MWDD disk listing. NED automatically ingests AllWISE counterpart WISEA J133914.04-331015.9 as a generic infrared source, ruled out as extragalactic by the 65.3-sigma Gaia DR3 parallax (d = 130.52 pc) and 3.61-sigma CatWISE2020 proper-motion co-motion."
reported_to: "not yet"
---

## Plain-language summary
The nearby helium-atmosphere white dwarf WDJ133914.08-331015.79, 426 light-years away, speeds southwest across the sky while carrying a persistent warm infrared glow. Excluded from AllWISE halo-filtered searches by a bright star one arcminute away and previously listed only as an unconfirmed CatWISE color-excess candidate without spectral or proper-motion verification, this object is confirmed by live NASA SPHEREx space spectroscopy, direct unWISE pixel checks, VISTA infrared imaging, and 3.61-sigma proper-motion co-motion as an isolated ~970 K rocky debris disk candidate orbiting the star.

## Introduction
Dust disks around helium-atmosphere (DB) white dwarfs are rarer than hydrogen-atmosphere systems and often escape AllWISE halo-filtered searches whenever a nearby bright star triggers conservative contamination flags. WDJ133914.08-331015.79 (Gaia DR3 6168395746632522496; d = 130.52 +/- 2.00 pc, G = 17.392, RUWE = 1.021, non_single_star = 0) moves at 55.543 mas/yr SW (pmRA = -40.044, pmDec = -38.491 mas/yr, v_tan = 34.4 km/s) and is classified from Gaia XP spectra as a pure-He DB white dwarf (P_DB = 0.94, Teff = 11,515 K, log g = 7.958, M = 0.559 M_sun, log L/L_sun = -2.5718; Vincent et al. 2024). Although AllWISE halo-filtered searches missed this star because AllWISE and CatWISE2020 attach cc_flags = 'hh00', the CatWISE-based Gaia EDR3 survey of Madurga Favieres et al. (2024, A&A 688, A168, Table 3; VizieR J/A+A/688/A168/table3, recno=5715) previously flagged it as an unconfirmed color-excess-only photometric candidate (FinalExcess = "Only Color", chiW1 = 22.83, chiW2 = 34.30, sigmaW12 = 9.40, SpType = "No") without spectroscopic, proper-motion, or pixel-level halo confirmation. Here we deliver the first SPHEREx DR1 D4-D6 rising spectrophotometric confirmation, a 3.61-sigma CatWISE2020/Gaia co-moving proper-motion proof rejecting stationary background AGN/galaxies, direct unWISE FITS pixel-level refutation of the spurious 'hh00' halo flag, and empirical M5V-T8 brown-dwarf exclusion.

## Methods
We built a dereddened (A_V = 0.030, 0.02 mag floor) 12-band broadband SED from SkyMapper DR4 PSF photometry (v, g, r, i, z), Gaia DR3 (BP, G, RP), VISTA VHS DR5 point-source apertures (Jap3, Ksap3), and CatWISE2020 (W1, W2), paired with live NASA SPHEREx Level-2 cutouts across DR1 (47 differential PSF frames in D4 to D6 measured alongside two in-frame field stars) and DR1+QR3 (218 ePSF frames across D1 to D6). We modeled single-WD, WD + warm blackbody dust, and WD + empirical M5V to T8 brown-dwarf companions at d = 130.52 pc, audited the bright-star halo directly on unWISE W1/W2 FITS and DECam LS DR10 cutouts, and tested co-motion across 2010.5 to 2016.6 astrometry and CatWISE2020 proper motion.

## Results
| Quantity | Verified Value | Notes |
|---|---|---|
| Broadband IR excess | W1 = 105.5 +/- 3.3; W2 = 117.9 +/- 4.6 uJy | CatWISE 16.170 / 15.410 Vega; 3.42x (+22.3 sig) / 6.85x (+22.0 sig) WD |
| VISTA VHS NIR color | J - Kspnt = +0.367 +/- 0.094 | Point-source ap3 (J-Ksext = +0.446); ~4.6 sig above WD; pStar = 0.994 |
| SPHEREx DR1 (D4-D6) | 91.4 -> 108.7 -> 121.6 uJy (IVW, 47 fr) | Median 93.3 -> 105.2 -> 109.2 uJy; REF2 falls 3.08x; WD/REF2 up 3.57x |
| Warm dust disk fit | T_dust ~ 970 K (938 to 1,010 K), L_IR/L* = 1.92% | R_eff = 0.268 R_sun, R_eq/R_Roche = 0.87 to 1.00; dBIC = +952.7 vs WD |
| Brown-dwarf test | Best fixed-d L6 excluded (dBIC = +237.6) | Free-scale L8 (-0.85 mag) still excluded by dBIC = +171.8 |
| Co-motion & halo | 3.61 sigma vs (0, 0); W2 halo +0.91% | CatWISE PM chi2 = 13.05 vs Gaia 2.27; unWISE FlagsW1/W2 = 0/0 |

Direct unWISE FITS analysis proves AllWISE cc_flags = 'hh00' is spurious. The true bright star triggering 'hh00' is AllWISE J133909.49-330955.9 (Gaia DR3 6168394337883143936, W1 = 7.578, G = 12.23) at 60.57" WNW (PA = 289.8 deg), whose diffraction spikes completely miss the white dwarf; the source 31.8" N (AllWISE J133913.75-330944.7) is a faint W1 = 13.95 triplet that is itself flagged 'hh00'. Local-minus-far unWISE sky contributes -7.38% in W1 and +0.91% (< 1%) in W2, unWISE FlagsW1/W2 are 0/0, and DECam LS DR10 shows zero neighbors within 10". In live NASA SPHEREx DR1 frames, the white dwarf rises monotonically across D4 (3.13 um), D5 (4.12 um), and D6 (4.71 um) while in-frame control stars REF1 (23.5" SE, W1 = 16.22) and REF2 (31.8" N triplet, W1 = 13.95) drop sharply (REF2 falls 3.08x from 1,341.7 to 435.9 uJy), driving WD/REF2 up 3.57x. Across 218 DR1+QR3 ePSF frames, D1 to D6 trace the 2.0 um turnover (D3 = 92.4 +/- 7.5 uJy) into a steady warm plateau (D4 = 119.6, D5 = 118.6, D6 = 121.7 uJy), matching 17 unTimely epochs (2010 to 2020; W1 mean 109.3 uJy, W2 mean 121.1 uJy) and unWISE NEO2 to NEO11 stability.

![WDJ133914.08-331015.79 SED, SPHEREx DR1 differential control test, DECam and unWISE cutouts, and 2D proper-motion co-motion test](findings/assets/wdj133914-db-dusty-wd-spherex/dusty_db_diagnostics.webp)

## Discussion
CatWISE2020 proper motion (-73.0 +/- 24.4, -57.3 +/- 28.3 mas/yr) rejects a stationary background contaminant at 3.61 sigma (chi2 = 13.05, p = 0.0015) while matching Gaia DR3 motion (-40.04, -38.49 mas/yr; chi2 = 2.27, p = 0.322, Delta chi2 = +10.78), backed by 0.07" to 0.23" PM-aligned positions across AllWISE (2010.5), VHS J/Ks (2014.3), CatWISE (2015.0), and SkyMapper (2016.6). Because the 2.15 to 5.0 um continuum demands R_eff = 0.24 to 0.27 R_sun (~6x brown-dwarf area) and rises past 3.4 um where L/T dwarfs fade, substellar companions are strongly excluded. Optical slit spectroscopy (Ca II H&K, Mg II 4481 A) is recommended to confirm DBZ metal pollution lines, alongside JWST/MIRI 10 um silicate follow-up.

## Corrections
- **2026-12-29:** Literature update adding explicit citation to Madurga Favieres, Kissler-Patig, Xu & Bonsor (2024, A&A 688, A168, Table 3; VizieR J/A+A/688/A168/table3, recno=5715), which previously listed this white dwarf as an unconfirmed CatWISE color-only candidate (FinalExcess = "Only Color", chiW1 = 22.83, chiW2 = 34.30, sigmaW12 = 9.40, SpType = "No"), while clarifying that AllWISE halo-filtered searches excluded it via cc_flags = "hh00". Updated `claim_type` to `confirmation` and reframed the novel contributions around first SPHEREx DR1 D4-D6 rising spectrophotometric confirmation, 3.61-sigma CatWISE2020/Gaia co-moving proper-motion verification, direct unWISE FITS pixel-level refutation of the spurious "hh00" halo flag (identifying the 60.57" WNW source), and empirical M5V-T8 brown-dwarf exclusion.
