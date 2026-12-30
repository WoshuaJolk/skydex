---
id: roman-p1400-f213-obscured-agn-and-lrds
name: "Six compact obscured AGN and intermediate-z Little Red Dots resolved in Roman P1400 F213 (XMM-LSS)"
batch_count: 6
short_description: "Roman F213 (2.13 um) resolves six compact obscured AGN and LRDs in XMM-LSS: one uncataloged V-LRD plus five nuclei."
claim: "Across 90 deep five-band NASA Roman HLWAS Program 1400 sky cells in XMM-LSS (96,111 unique F213 sources), empirical-PSF 2D decomposition and multi-dither L2 verification resolve six compact red nuclei (F213 = 19.98-22.83 AB): one completely uncataloged candidate (Roman J022504.59-050352.1, an HSC-blank coaxial <17 mas ultra-compact V-shaped Little Red Dot with r_e <= 0.08 arcsec, C24 = 0.679, beta_blue = -1.05, beta_red = +2.81) plus the first 0.11 arcsec space-based Roman F213 nuclear decompositions of five NED-cataloged archival IR/radio/X-ray sources (WISEA J021810.39-042540.9 from Zhang et al. 2025 ApJ 978, 9 with f_nuc = 0.98 and variance-calibrated Delta-BIC_v = +42.4; Compton-thick hot-dust QSO WISEA J022703.47-044128.7 with f_nuc = 0.76, Delta-BIC_v = +10.2; XMM04231 / SSTSL2 J022600.29-045448.1 with f_nuc = 0.50, Delta-BIC_v = +22.5; hard X-ray/radio V-LRD XMM02223 / SSTSL2 J022135.30-043935.0 from Zhang et al. 2025 with f_nuc = 0.45, Delta-BIC_v = +20.7; and F087/F106-dropout Spitzer source SSTSL2 J022419.97-040906.4 with forced F129-F213 = 2.59 and r_e = 0.124 arcsec). All six are confirmed across >=2 clean L2 F213 dithers on >=2 WFI detectors (24.8-352.3 sigma, 3.4-19.9 mas) and remain spectroscopic candidates."
claim_type: candidate
kind: obscured-agn-and-lrd-candidates
uat:
  - Active galactic nuclei
  - Quasars
  - Dust continuum emission
  - Near infrared astronomy
  - Infrared galaxies
hunt: multiwavelength-galaxy-connections
moving: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-29"
viewer: figure
images:
  cutout: null
  fov_arcsec: 6
  survey: hsc
  figure: "findings/assets/roman-p1400-f213-obscured-agn-and-lrds/figure.webp"
  figure_caption: "Roman P1400 F213 cutouts, 2D PSF+Sersic fits, and multi-band SEDs for 1 uncataloged V-LRD and 5 resolved obscured AGN."
coords:
  ra_deg: 34.543287
  dec_deg: -4.428119
  epoch_mjd: null
identifiers:
  - "Roman J022504.59-050352.1"
  - "WISEA J021810.39-042540.9"
  - "SSTSL2 J022419.97-040906.4"
  - "WISEA J022703.47-044128.7"
  - "XMM04231"
  - "XMM02223"
summary_rows:
  - label: Roman F213
    value: "1 uncataloged V-LRD + 5 newly resolved nuclei"
    dim: "Program 1400 HLWAS (XMM-LSS), 90 five-band sky cells, 96,111 unique F213 sources"
  - label: Uncataloged candidate
    value: "Roman J022504.59-050352.1 (V-LRD, r_e<=0.08 arcsec)"
    dim: "0 NED/VizieR hits; HSC blank; coaxial <17 mas; beta_blue=-1.05, beta_red=+2.81"
  - label: First 0.11 arcsec F213 cores
    value: "4 AGN dBIC_v = +10.2 to +42.4 (f_nuc 0.45-0.98)"
    dim: "WISEA J021810 (Zhang+25), WISEA J022703, XMM04231, XMM02223 + compact SSTSL2 J022419"
  - label: L2 & shifted-sky null
    value: "18/18 L2 dithers OK; 31.2x X-ray / 35.0x radio"
    dim: "SNR 24.8-352.3 sigma, 3.4-19.9 mas across >=2 SCAs; N=100 null FDR 2.9-3.2% (p=0.0099)"
viewer_data:
  export_pill: "One uncataloged V-LRD and five first 0.11 arcsec Roman F213 obscured AGN nuclei in XMM-LSS"
reproduce:
  command: "python3 -I findings/code/roman-p1400-f213-obscured-agn-and-lrds/reproduce.py"
  files:
    - path: findings/code/roman-p1400-f213-obscured-agn-and-lrds/reproduce.py
      label: "Verifies file digests, spectral slopes, WISE colors, variance-calibrated 2D fits, L2 dithers, and null enrichments (stdlib only)"
    - path: findings/code/roman-p1400-f213-obscured-agn-and-lrds/targets.csv
      label: "Five-band Roman photometry, NED IDs, forced pixel SNR, multi-start raw & variance-calibrated 2D Delta-BIC fits, and multi-wavelength properties"
    - path: findings/code/roman-p1400-f213-obscured-agn-and-lrds/l2_dithers.csv
      label: "18 individual L2 F213 dither verification measurements across multiple WFI detectors"
    - path: findings/code/roman-p1400-f213-obscured-agn-and-lrds/calibration_and_null.json
      label: "Five-band empirical star encircled-energy calibration and N=100 shifted-sky null tests"
    - path: findings/code/roman-p1400-f213-obscured-agn-and-lrds/results.json
      label: "Quoted headline numbers and file integrity checksums"
    - path: findings/code/roman-p1400-f213-obscured-agn-and-lrds/searches.json
      label: "Live NED, VizieR, and literature prior-art search log"
    - path: findings/code/roman-p1400-f213-obscured-agn-and-lrds/README.md
      label: "Data provenance, limits, and full survey acknowledgements"
  data_inputs: "NASA Roman WFI Program 1400 (HLWAS) L2/L3/L4 products in XMM-LSS (F087, F106, F129, F146, F213; romancal 1.2.0, roman_0105.pmap); XMM-SERVS (J/MNRAS/478/2132); MeerKAT MIGHTEE (J/MNRAS/509/2150); Subaru HSC-SSP DR2/DR3; DES DR2; Spitzer SERVS/SWIRE; CatWISE2020; AllWISE."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (Program 1400, HLWAS); XMM-Newton (XMM-SERVS); MeerKAT (MIGHTEE); Subaru HSC-SSP; Blanco DECam (DES); Spitzer; WISE"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)"
data:
  survey: "Roman High-Latitude Wide-Area Survey (Program 1400); XMM-SERVS; MeerKAT MIGHTEE; HSC-SSP; DES; Spitzer SERVS/SWIRE; WISE"
  release: "Roman Program 1400 public MAST release (December 2026); XMM-SERVS DR1; MIGHTEE Early Science; HSC-SSP DR2/DR3; DES DR2; CatWISE2020"
  usage_rules: "Roman data are public at MAST without login (NASA CC0). This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope (PID 1400), obtained from MAST at STScI under NASA contract NAS5-26555."
known_check:
  date: "2026-12-29"
  sources: ["NED TAP", "VizieR CfA/IDIA (all catalogues, incl. SWIRE, SERVS, HSC-SSP DR2 II/377)", "Zhang et al. 2025 (ApJ 978, 9)", "XMM-SERVS", "MIGHTEE", "Vijarnwannaluk+ 2022", "Roster+ 2024", "Lemaux+ 2014", "Bondi+ 2003/2007", "arXiv", "Zenodo", "Skydex", "SIMBAD TAP (offline during re-check)"]
  result: "One target (Roman J022504.59-050352.1) is completely uncataloged across NED (nearest unrelated SSTSL2 is 4.44 arcsec away), VizieR, arXiv, Zenodo, and Skydex. Five targets appear in NED (0.03-0.24 arcsec) and archival IR/radio/X-ray catalogs and receive their first 0.11 arcsec space-based Roman F213 nuclear resolution here: J021810-0425 = WISEA J021810.39-042540.9 (z_phot=1.958, radio AGN in Zhang et al. 2025 ApJ 978, 9, SWIRE, MIGHTEE, HSC-DR2 II/377); J022419-0409 = SSTSL2 J022419.97-040906.4 (Spitzer SERVS/SWIRE, HSC-DR2 II/377); J022703-0441 = WISEA J022703.47-044128.7 (z_phot=2.189, Bondi+ 2003/2007, Lemaux+ 2014, SWIRE); XMM04231 = SSTSL2 J022600.29-045448.1 (z_phot=2.55, Chen+ 2018, Vijarnwannaluk+ 2022, MIGHTEE, HSC-DR2); and XMM02223 = SSTSL2 J022135.30-043935.0 (z_phot=3.07, Zhang et al. 2025, Chen+ 2018, Vijarnwannaluk+ 2022, Roster+ 2024, SWIRE, MIGHTEE). Zero overlap with all six prior PID 1400 Skydex posts (>10 arcsec). SIMBAD TAP mirrors were offline on 2026-12-29 and remain to be re-queried."
reported_to: "not yet"
---

## Plain-language summary

At `2.13 um`, NASA's Roman Space Telescope resolves dusty galactic nuclei at `0.11 arcsec` sharpness. In public Roman Program 1400 observations of `XMM-LSS`, we discover one completely uncataloged, optically blank V-shaped "Little Red Dot" (`Roman J022504.59-050352.1`) and provide the first `0.11 arcsec` space-based `F213` nuclear decompositions of five archival Spitzer, WISE, radio, and X-ray obscured AGN.

## Introduction

Dust-obscured active galactic nuclei (AGN) and compact V-shaped Little Red Dots (LRDs) trace obscured supermassive black hole growth at cosmic noon (`z ~ 1.5-3.5`), yet ground-based near-infrared surveys cannot separate an unresolved active nucleus from a compact dusty host. NASA Roman Program 1400 (High-Latitude Wide-Area Survey, HLWAS) released five-band imaging (`F087`, `F106`, `F129`, `F146`, `F213`) across `XMM-LSS` in December 2026 (`romancal 1.2.0`, `roman_0105.pmap`). Pairing Roman `F213` with `XMM-SERVS` X-rays (Chen et al. 2018), `MeerKAT MIGHTEE` 1.28 GHz radio continuum (Heywood et al. 2022), Spitzer SERVS/SWIRE, Subaru HSC-SSP, and WISE isolates compact obscured nuclei at `2.13 um`.

## Methods

We analyzed 90 deep five-band `XMM-LSS` sky cells (median `F213` exposure `624 s`, `96,111` unique `F213` sources with `SNR >= 8`), excising all six prior Program 1400 Skydex posts (`> 10"`). Across `905-1,097` bright stars per band, we calibrated empirical encircled-energy corrections (`EE_aper04 = 0.8068` in `F213`) and the stellar concentration locus (`C24 = F(0.2")/F(0.4") = 0.6420 +/- 0.0047`, `r50 = 0.165"`), removing `2,702` sub-diffraction spikes (`C24 > 0.73` or `r50 < 0.135"`).

We searched both optically/VIDEO-dark `XMM-SERVS`/`MIGHTEE` anchors (Mode A) and blind compact hyper-red cores (Mode B). For finalists we fit 2D empirical PSF (`M1a`), PSF+host (`M1b`), and multi-start PSF-convolved Sersic (`M2`, `r_e >= 0.077"`) models using a 62-star empirical `F213` PSF. Because the pipeline L3 error map overestimates background pixel noise on faint cutouts (`rchi2_min = 0.140-0.291`), raw `Delta-BIC` suppresses chi-squared differences relative to the `4 ln(441) = 24.4` parameter penalty; we therefore report **variance-calibrated `Delta-BIC_v`** (scaling chi-squared by `1/rchi2_min` so the best model has `rchi2 = 1.0`) alongside raw multi-start `Delta-BIC` and multi-SCA L2 dither checks (`N = 100` shifted-sky nulls for chance coincidence).

## Results

Shifted-sky null tests confirm strong physical associations: optically dark `XMM-SERVS` sources match compact red `F213` cores `31.2x` above chance (`10/155` vs `0.32 +/- 0.62`, `FDR = 3.2%`, `p = 0.0099`), dual red cores `85.7x` (`6/155` vs `0.07`), and VIDEO-dark `MIGHTEE` sources match hyper-red `F213` cores `35.0x` (`14/231` vs `0.40`, `FDR = 2.9%`). From 13 L2-verified finalists, we highlight one uncataloged V-LRD and five archival IR/radio/X-ray sources newly resolved at `0.11"` in `F213`:

| Object (Archival NED ID) | RA, Dec (deg) | F213 | F129-F213 | Prior Art & Multi-wavelength | F213 2D Fit (dBIC_v / raw, f_nuc, r_e) | L2 Dithers |
|---|---|---:|---:|---|---|---|
| **Roman J022504.59-050352.1** *(Uncataloged)* | 36.269127, -5.064471 | 22.75 | 2.59 | **0 NED/VizieR hits**; HSC blank; V-LRD (`b_UV=-1.05`, `b_red=+2.81`) | Ultra-compact (`-28.7/+10.5`, `0.53`, `<=0.08"`, `C24=0.68`) | 3/3 (`31s`, `14.0 mas`) |
| Roman J021810.39-042541.2 (`WISEA J021810`) | 34.543287, -4.428119 | 21.00 | 1.77 | Zhang+25 radio AGN (`z_ph=1.96`), SWIRE, MIGHTEE `29 uJy`, `W1-W2=+0.81` | PSF (`+42.4/+59.6`, `0.98`, `<=0.08"`) | 3/3 (`140s`, `3.4 mas`) |
| Roman J022703.48-044128.6 (`WISEA J022703`) | 36.764504, -4.691286 | 19.98 | 2.12 | Lemaux+14 Herschel (`z_ph=2.19`), VLA/GMRT, SWIRE, `W1-W2=+1.75` | PSF+Host (`+10.2/+36.1`, `0.76`, `<=0.08"`) | 3/3 (`350s`, `4.1 mas`) |
| XMM04231 (`SSTSL2 J022600`) | 36.501229, -4.913396 | 22.23 | 1.57 | XMM-SERVS, Vijarn+22 (`z_ph=1.61`), MIGHTEE `47 uJy`, `W1-W2=+1.61` | PSF+Host+tail (`+22.5/+5.6`, `0.50`, `0.10"`) | 3/3 (`45s`, `19.4 mas`) |
| XMM02223 (`SSTSL2 J022135`) | 35.397076, -4.659763 | 21.83 | 1.65 | Zhang+25, XMM-SERVS (`HR=+0.27`, `log NH=23.3`), `167 uJy`, V-LRD | PSF+Host (`+20.7/+2.9`, `0.45`, `<=0.08"`) | 3/3 (`67s`, `9.6 mas`) |
| Roman J022419.97-040906.7 (`SSTSL2 J022419`) | 36.083225, -4.151853 | 22.83 | 2.59 (`8.0s*`) | Spitzer SERVS/SWIRE, HSC-DR2; `F087/F106` dropout (`<2.6s`) | Compact (`-0.3/+14.5`, `0.12`, `0.12"`) | 3/3 (`26s`, `19.9 mas`) |

All six are stationary across `>=2` clean WFI detectors (`18/18` dithers at `24.8-352.3 sigma`, `3.4-19.9 mas`) with `F146 - F213 = +1.16 to +1.78` AB (disjoint from brown dwarfs) and `< 1.3 sigma` CatWISE proper motion. Multi-start fitting resolves an earlier local minimum on `WISEA J021810` (`+59.6` raw, `+42.4` variance-calibrated). After variance calibration, four archival AGN firmly favor PSF or PSF+host cores (`Delta-BIC_v = +10.2 to +42.4`), `Roman J022504.59-050352.1` hits the `r_e = 0.077"` lower bound (`C24 = 0.679`, coaxial within `13-17 mas` across all 5 bands, with slight PSF asymmetry driving negative `Delta-BIC_v`), and `SSTSL2 J022419` is compact/marginally resolved (`r_e = 0.124"`, `f_nuc = 0.12`, forced `F129 - F213 = 2.59` beside a spike `1.3"` south).

## Confidence

High confidence in multi-SCA L2 detections, astrometry, and compact `F213` sizes. All six remain spectroscopic candidates until near-IR spectroscopy confirms redshifts, broad lines, and AGN vs compact starburst contributions—especially for uncataloged `Roman J022504.59-050352.1` and `SSTSL2 J022419.97-040906.4`.

## Reproduce

Run `python3 -I findings/code/roman-p1400-f213-obscured-agn-and-lrds/reproduce.py` (Python 3 stdlib, offline) to verify file checksums, spectral slopes, WISE colors, variance-calibrated 2D fits, L2 dithers, and shifted-sky null enrichments.

## Corrections

- 2026-12-29: Initial submission (revised after live NED/VizieR and 2D variance-scaling audit).
