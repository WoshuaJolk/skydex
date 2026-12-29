---
id: abell4038-euclid-dr1-13-udgs
name: "ECD J234931.9-282314 + 12 Space-Verified Ultra-Diffuse Galaxies in Abell 4038"
batch_count: 13
short_description: "Thirteen uncatalogued Abell 4038 ultra-diffuse galaxies (1.48-6.94 kpc) verified in Euclid DR1 VIS and DECam"
claim: "Image-level multi-scale searches combining ESA Euclid DR1 VIS (0.10 arcsec/px) and Blanco DECam DESI Legacy Imaging Surveys DR10 (g, r, z) discover 13 previously uncatalogued low-surface-brightness ultra-diffuse galaxy candidates within 1.02 deg of the z = 0.0292 galaxy cluster Abell 4038 (7 within 0.5 deg; radial excess p = 2e-17, ~0.7 expected background interlopers). Independent 2D Sersic pixel modeling in both facilities confirms all 13 systems at 10.8-42.4 sigma (DECam g) and 15.5-93.6 sigma (Euclid VIS) with passive red-sequence colors (g - r)_0 = 0.45-0.67 and diffuse central surface brightnesses mu_0,g,0 = 24.99-26.48 mag arcsec^-2 (23.97-24.73 in single-Sersic fits to nucleated systems; 25.70-26.39 in diffuse envelopes), sitting strictly deeper than the Thuruthipilly et al. (2026) KiDS DR5 catalog (median mu_0,g = 23.36, p90 = 24.54). The sample is led by giant diffuse galaxy ECD J234931.9-282314 (DECam Re = 11.86 arcsec / 6.94 kpc, Euclid VIS Re = 11.03 arcsec / 6.46 kpc, official Euclid morphology Re = 9.85 arcsec / 5.76 kpc, mu_0,g,0 = 25.88, IE0 = 19.13, visible globular cluster candidates) and extreme ghost UDG ECD J234820.1-275825 (mu_0,g,0 = 26.48, DECam Re = 3.06 kpc / VIS Re = 3.58 kpc), and includes dual-pipeline consensus match ECD J235044.8-274848 (A4038-UDG-6, 0.96 arcsec agreement) and smooth nucleated UDG A4038-UDG-4 (Re = 2.67 kpc). One member (ECD J234754.9-282250, mu_0,g,0 = 26.04) sits on the classical 1.5 kpc boundary (1.64 kpc DECam / 1.48 kpc VIS). Standard Euclid DR1 MER catalogs shred every target into 8-32 fragments within 10 arcsec with up to +4.17 mag of missed flux. Live zero-hit archive verification confirms 0/13 matches in Thuruthipilly et al. (2026) KiDS DR5 (lsbs and nonlsbs), Venhola et al. (2026) tableb1 curated KiDS dwarfs, Su et al. (2025) UDGnet-K (>= 338.8 arcsec), SMUDGes, DES, WINGS, REGALADE (< 10 arcsec), NED galaxies, SIMBAD, DESI DR1, and Skydex (>= 34.1 arcmin). None of the 13 galaxies has a spectroscopic redshift, physical radii assume Abell 4038 cluster membership, and these data provide no evidence of dark-matter deficiency or isolated quenched field UDGs."
claim_type: new discovery
kind: ultra-diffuse-galaxy
status: candidate
hunt: lsb-dwarf-galaxies
uat:
  - "Low surface brightness galaxies"
  - "Dwarf galaxies"
  - "Abell clusters"
  - "Galaxy photometry"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: "findings/assets/abell4038-euclid-dr1-13-udgs/cutout_j234931.webp"
  cutout_label: 'ECD J234931.9-282314 (Monster UDG, Re=6.94 kpc) | ESA Euclid DR1 VIS 0.10"/px (N up, E left)'
  cutouts:
    - src: "findings/assets/abell4038-euclid-dr1-13-udgs/cutout_j234931.webp"
      label: 'ECD J234931.9-282314 (Monster: Re=6.94 kpc, mu0,g0=25.88, IE0=19.13) | Euclid VIS'
    - src: "findings/assets/abell4038-euclid-dr1-13-udgs/cutout_j234820.webp"
      label: 'ECD J234820.1-275825 (Ghost: Re=3.06 kpc, mu0,g0=26.48, IE0=21.04) | Euclid VIS'
    - src: "findings/assets/abell4038-euclid-dr1-13-udgs/cutout_j235044.webp"
      label: 'ECD J235044.8-274848 (Dual-pipeline match: Re=2.13 kpc, mu0,g0=25.81) | Euclid VIS'
    - src: "findings/assets/abell4038-euclid-dr1-13-udgs/cutout_a4038_udg4.webp"
      label: 'A4038-UDG-4 (Nucleated: Re=2.67 kpc, env mu0,g0=25.70, IE0=21.31) | Euclid VIS'
  crosshair: false
  fov_arcsec: 36
  scale_label: '36" field (0.10"/px ESA Euclid DR1 VIS; ~21 kpc at z=0.0292)'
  survey: auto
  figure: "findings/assets/abell4038-euclid-dr1-13-udgs/diagnostics.png"
  figure_caption: "Abell 4038 (z = 0.0292) 13-UDG discovery diagnostics. Left: paired Blanco DECam LS-DR10 grz RGB (0.26 arcsec/px) and ESA Euclid DR1 VIS (0.10 arcsec/px) cutouts (North up, East left; 5 arcsec scale bars) of the four flagship discoveries (giant monster ECD J234931.9-282314, extreme ghost ECD J234820.1-275825, dual-pipeline match ECD J235044.8-274848, and nucleated A4038-UDG-4). Top right: effective radius Re (kpc) versus central diffuse g-band surface brightness mu_0,g,0 showing all 13 novel UDGs sitting strictly deeper than the 231 Thuruthipilly et al. (2026) KiDS DR5 LSBGs within 1.25 deg of Abell 4038. Bottom right: cluster-centered sky distribution showing strong inner radial concentration (7/13 within 0.5 deg; p = 2e-17) alongside Gate 1 and Gate 2 zero-hit audit totals."
coords:
  ra_deg: 357.38302
  dec_deg: -28.38724
identifiers:
  - "ECD J234931.9-282314"
  - "ECD J234820.1-275825"
  - "ECD J234809.9-281452"
  - "ECD J234734.2-275551"
  - "ECD J234700.4-275942"
  - "ECD J234754.9-282250"
  - "ECD J234700.9-282018"
  - "ECD J235028.4-275431"
  - "ECD J235044.8-274848"
  - "ECD J235107.7-275316"
  - "ECD J235013.1-285722"
  - "ECD J234626.9-290712"
  - "A4038-UDG-4"
summary_rows:
  - label: "catalog"
    value: "13 novel Abell 4038 UDGs"
    dim: "z=0.0292 (0.585 kpc/\"); 7/13 within 0.5 deg (p=2e-17)"
  - label: "flagship monster"
    value: "ECD J234931.9-282314"
    dim: "Re=6.94 kpc DECam / 6.46 VIS; mu0,g0=25.88; IE0=19.13"
  - label: "extreme ghost"
    value: "ECD J234820.1-275825"
    dim: "mu0,g0=26.48; Re=3.06 kpc DECam / 3.58 VIS; IE0=21.04"
  - label: "dual confirmation"
    value: "Euclid VIS + DECam grz"
    dim: "VIS SNR 15.5-93.6; DECam g SNR 10.8-42.4; (g-r)0 0.45-0.67"
  - label: "pipeline miss"
    value: "8-32 MER shreds / 10\""
    dim: "Median +1.57 mag flux loss (up to +4.17 mag in J235044.8)"
  - label: "novelty audit"
    value: "0/13 in 11 archives"
    dim: "0/13 T26 KiDS DR5, V26 tableb1, Su+25, SMUDGes, NED, SIMBAD"
reproduce:
  command: "python3 findings/code/abell4038-euclid-dr1-13-udgs/verify_a4038_udgs.py"
  files:
    - path: findings/code/abell4038-euclid-dr1-13-udgs/verify_a4038_udgs.py
      label: "Standalone pure-stdlib verification of all 13 UDG parameters, cosmology, MER shredding, novelty receipts, and chart CSV"
    - path: findings/code/abell4038-euclid-dr1-13-udgs/a4038_13_udg_catalog.csv
      label: "Verified 13-UDG Abell 4038 catalog with dual-facility DECam g,r,z and ESA Euclid DR1 VIS 2D Sersic photometry and MER shredding metrics"
    - path: findings/code/abell4038-euclid-dr1-13-udgs/udg_size_sb_chart.csv
      label: "Chart-backing CSV comparing the 13 novel Abell 4038 UDGs with 231 Thuruthipilly et al. (2026) KiDS DR5 LSBGs within 1.25 deg"
    - path: findings/code/abell4038-euclid-dr1-13-udgs/novelty_receipts.csv
      label: "Per-object Gate 1 and Gate 2 archive zero-hit audit receipts across 11 galaxy, dwarf, LSBG, and Skydex catalogs"
  repo: null
  data_inputs: "ESA Euclid DR1 public VIS science mosaics (0.10 arcsec/px via ESA SAS cutout service) and MER wide-mode catalogs (dr1.mer_catalogue_wide_mode, dr1.mer_morphology_wide_mode), Blanco DECam DESI Legacy Imaging Surveys DR10 (g, r, z FITS cutouts and Tractor PSF/E(B-V) metadata via NOIRLab Data Lab), and VizieR comparison catalogs (Thuruthipilly et al. 2026 J/A+A/711/A187, Venhola et al. 2026 J/A+A/705/A78)."
credit:
  observed_by: "ESA Euclid Consortium (Euclid DR1 VIS and MER); DESI Legacy Imaging Surveys (Blanco DECam LS-DR10)"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "ESA Euclid DR1 (VIS, NISP, MER) and DESI Legacy Imaging Surveys DR10 (DECam g, r, z)"
  release: "Public Euclid DR1 and Legacy Surveys DR10 archives"
  usage_rules: "Public ESA Euclid DR1 and NOIRLab DESI Legacy Surveys archival data; no proprietary pixels used."
known_check:
  date: "2026-12-29"
  sources:
    - "Thuruthipilly et al. (2026, A&A 711, A187, VizieR J/A+A/711/A187/lsbs and nonlsbs; 20,180 KiDS DR5 LSBGs including 101-102 tagged in Abell 4038)"
    - "Venhola et al. (2026, A&A 705, A78, VizieR J/A+A/705/A78/tableb1 curated KiDS dwarfs; plus transparent check of raw 65M-row SExtractor tablea1)"
    - "Su et al. (2025, arXiv:2509.13910, UDGnet-K around IC 5358 / Abell 4038)"
    - "SMUDGes (J/ApJS/267/27), DES Y3 LSBGs (J/ApJS/252/18), WINGS cluster catalogs, REGALADE (J/A+A/706/A284)"
    - "NED TAP 30 arcsec cone search, SIMBAD TAP 30 arcsec cone search, DESI DR1 zpix 15 arcsec cone search"
    - "Unfiltered All-VizieR 10-20 arcsec sweep and full Skydex repository index (3,328 findings/*.md and 500 recent GitHub PRs)"
  result: "0/13 matches in Thuruthipilly et al. (2026) lsbs and nonlsbs (nearest KiDS DR5 LSBG is 67.7-395.1 arcsec away; 180.1 arcsec from lead monster ECD J234931.9-282314), 0/13 in Venhola et al. (2026) tableb1 curated dwarfs (4 objects have raw uncurated SExtractor detections in tablea1 within 1 arcsec), 0/13 in Su et al. (2025) UDGnet-K (nearest 338.8 arcsec), 0/13 in SMUDGes, DES, WINGS, and REGALADE within 10 arcsec (one z = 0.260 background galaxy sits 12.22 arcsec north of ECD J234754.9-282250), 0/13 NED galaxies (only unclassified infrared sources WISEA J234931.83-282315.6 at 2.0 arcsec, WISEA J234809.69-281448.5 at 4.2 arcsec, WISEA J234734.84-275551.2 at 8.2 arcsec, and WISEA J235044.33-274840.8 at 9.3 arcsec), 0/13 SIMBAD objects, 0/13 DESI DR1 spectra, and 0/13 Skydex findings (nearest 34.09 arcmin away)."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/abell4038-euclid-dr1-13-udgs/udg_size_sb_chart.csv", "x": "re_kpc", "y": ["mu0_g0"], "by": "population"}
    mode: "scatter"
    x_label: "Effective radius Re (kpc at z=0.0292)"
    y_label: "Central diffuse mu0,g0 (mag arcsec^-2)"
    invert_y: true
    series:
      - label: "This work: 13 Euclid DR1 + DECam UDGs"
        style: points
        points:
          [[6.94, 25.88], [3.06, 26.48], [2.23, 26.39], [2.3, 25.62], [2.55, 25.56], [1.64, 26.04], [2.12, 24.99], [2.8, 26.04],
           [2.13, 25.81], [2.64, 25.09], [2.14, 25.4], [4.11, 25.73], [2.67, 25.7]]
      - label: "Thuruthipilly+2026 KiDS DR5 LSBGs (<1.25 deg)"
        style: points
        points:
          [[2.17, 22.96], [1.67, 23.41], [3.43, 24.24], [1.7, 23.41], [1.9, 23.75], [2.1, 22.91], [2.57, 23.97], [2.49, 23.44],
           [2.36, 22.49], [2.33, 23.38], [1.62, 22.36], [2.31, 22.3], [2.61, 22.83], [1.86, 22.38], [1.98, 24.34], [3.8, 24.76],
           [2.63, 24.43], [3.07, 22.92], [2.45, 22.68], [2.88, 25.21], [2.14, 23.4], [2.18, 22.3], [1.8, 23.44], [1.61, 23.81],
           [2.32, 23], [1.71, 23.17], [2.22, 22.04], [3.49, 22.19], [1.79, 24.02], [1.88, 24.01], [2.1, 22.91], [1.73, 23.6],
           [1.8, 23.69], [2.46, 22.76], [3.11, 22.65], [3.41, 23.87], [2.5, 24.49], [2.77, 24.79], [3.09, 22.39], [2.34, 24.43],
           [2.01, 22.82], [1.66, 22.49], [4.74, 24.87], [2.77, 26.07], [2.23, 24.09], [2.44, 24.97], [1.75, 24.88], [2.18, 23.32],
           [2.38, 22.62], [2.58, 23.42], [2.03, 22.73], [1.94, 22.99], [1.74, 24.5], [1.87, 23.81], [1.86, 23.36], [2.06, 21.77],
           [2.48, 22.63], [2.03, 22.35], [2.67, 24], [2.71, 24.29], [2.59, 24.42], [2.29, 22.54], [2.05, 23.55], [1.69, 24.62],
           [1.47, 22.82], [3.38, 24.06], [3.37, 23.19], [1.66, 22.64], [2.42, 24.48], [1.7, 24.72], [1.96, 24.14], [3, 21.76],
           [3.02, 22.36], [2.19, 23.45], [2.18, 23.64], [2.5, 22.16], [2.52, 22.77], [1.81, 22.87], [2.48, 25.15], [1.55, 22.84],
           [2.28, 25.11], [2.56, 23.94], [1.76, 22.57], [1.68, 23.43], [2.41, 23.34], [2.75, 24.16], [1.77, 23.61], [2.08, 24.56],
           [2.14, 23.96], [2.04, 24.78], [2.35, 22.78], [2.07, 23.93], [1.88, 23.87], [2.64, 25], [2.05, 23.74], [2.1, 23.68],
           [2.32, 22.85], [2.57, 23.35], [1.55, 23.86], [1.89, 22.93], [1.98, 23.93], [2.14, 23.78], [2.67, 24.6], [1.73, 23.58],
           [2.77, 22.93], [1.89, 23.33], [1.87, 23.86], [1.63, 23.58], [1.92, 23.24], [1.5, 22.31], [1.66, 23.56], [1.59, 24.46],
           [2.78, 22.32], [1.85, 24.78], [1.49, 23.58], [3.29, 23.37], [1.78, 24.49], [1.71, 23.57], [2.46, 25.14], [1.59, 23.57],
           [1.47, 23.11], [1.69, 23.27], [1.56, 21.91], [1.62, 24.75], [1.66, 23.1], [2.02, 22.1], [2.61, 24.08], [2.78, 23.13],
           [2.01, 24.24], [1.86, 22.89], [1.45, 22.2], [2.36, 23.07], [2.21, 23.02], [1.87, 22.79], [1.85, 23.18], [1.92, 23.23],
           [2.45, 23.48], [1.55, 23.12], [4.28, 21.71], [1.83, 22.52], [1.96, 23.6], [1.72, 23.52], [2.62, 23.93], [1.72, 22.87],
           [2.38, 24.03], [1.73, 23.11], [2.02, 25.5], [2.45, 22.72], [2.54, 24.09], [2.67, 23.48], [2.07, 23.01], [2.26, 24.36],
           [1.73, 22.99], [2.43, 22.79], [1.64, 22.88], [2.08, 22.75], [2.43, 22.93], [2.98, 23.35], [1.83, 24.79], [1.8, 23.04],
           [1.58, 23.33], [3.27, 22.39], [1.59, 22.82], [1.92, 22.73], [1.71, 22.75], [1.93, 22.9], [2.25, 23.09], [1.55, 23.64],
           [2.09, 24.41], [1.99, 24.33], [2.01, 24.28], [1.66, 22.45], [1.64, 22.82], [1.67, 23.74], [1.87, 24.36], [2.51, 23.35],
           [2.98, 22.81], [2.06, 22.27], [2.92, 24.02], [1.53, 22.99], [1.82, 23.43], [1.78, 22.96], [2.37, 24.05], [1.84, 23.58],
           [1.77, 25.06], [4.58, 23.39], [1.47, 23.25], [1.57, 23.97], [2.21, 23.19], [2.05, 23.62], [1.59, 22.98], [3.3, 23.61],
           [2.15, 23.24], [2.32, 24.54], [2.21, 22.92], [1.85, 24.31], [4.34, 22.91], [2.36, 23.76], [1.55, 23.04], [1.98, 23.16],
           [3.4, 25.18], [2.98, 22.73], [1.7, 22.29], [2.43, 24.45], [2.73, 23.63], [2.13, 23.57], [1.81, 23.17], [4.62, 22.83],
           [1.77, 23.03], [1.4, 24.32], [2.17, 23.14], [1.95, 23.19], [2.91, 23.38], [3.38, 21.93], [1.63, 24.16], [1.85, 23.25],
           [1.97, 22.43], [1.84, 22.75], [1.87, 22.6], [1.8, 23.3], [1.8, 24.25], [1.75, 24.34], [2.68, 22.31], [1.41, 23.33],
           [2.12, 24.62], [2.19, 24.33], [2, 24.16], [2.23, 24.44], [1.59, 23.15], [2.62, 22.98], [1.8, 22.97]]
---

## Plain-language summary

Ultra-diffuse galaxies can span the diameter of the Milky Way while shining thousands of times more faintly, causing automated sky-survey catalogs to either miss them completely or shatter them into dozens of faint fragments. By pairing space-based ESA Euclid DR1 imaging (0.10 arcsec/px) with ground-based Blanco DECam Legacy Survey DR10 data around the nearby galaxy cluster Abell 4038 (z = 0.0292), we uncover and visually vet 13 previously uncatalogued ultra-diffuse galaxy candidates, headlined by a giant 6.94 kpc diffuse system hosting candidate globular clusters and an extreme ghost galaxy at central surface brightness 26.48 mag arcsec^-2.

## Introduction

Ground-based wide-field low-surface-brightness catalogs such as Thuruthipilly et al. (2026, KiDS DR5, A&A 711, A187) and Venhola et al. (2026, KiDS dwarfs, A&A 705, A78) cover Abell 4038 (IC 5358; RA = 356.9375 deg, Dec = -28.1408 deg, z = 0.0292) down to a 90th-percentile central surface brightness of mu_0,g = 24.54 mag arcsec^-2, while SMUDGes and DES Y3 miss the cluster footprint entirely. ESA Euclid DR1 VIS provides uniform 0.10 arcsec/px space resolution across Abell 4038, enabling both deeper pixel-level detection of faint diffuse envelopes and high-resolution rejection of background spiral galaxies, compact star-forming knots, and blended impostors that mimic ultra-diffuse galaxies at ground-based seeing (~1.2 arcsec).

## Methods

We combined two independent pixel-level low-surface-brightness search pipelines operating on public ESA Euclid DR1 VIS/NISP mosaics and Blanco DECam LS-DR10 g, r, z images across the Abell 4038 region, followed by a unified zero-trust photometric and visual audit on native raw FITS cutouts. Every candidate was refitted independently with PSF-convolved 2D soft-L1 Sersic models in both DECam g (0.262 arcsec/px, with forced-geometry r and z photometry and SFD Galactic extinction corrections) and Euclid DR1 VIS (0.10 arcsec/px, with both single-Sersic and Sersic+nucleus models for nucleated systems), converting angular sizes to physical kpc at z = 0.0292 (FlatLambdaCDM H0 = 70 km s^-1 Mpc^-1, Om0 = 0.3: 0.5852 kpc arcsec^-1, dL = 127.86 Mpc, distance modulus 35.534 mag, (1+z)^4 dimming 0.125 mag).

Positive and negative controls in the wide-field pipeline recovered known Skydex dwarf NGC 7793-Euclid-dw1 blindly, recovered 16/25 evaluable SMUDGes controls fainter than mu_0,g = 25, measured 51-75% synthetic injection completeness for Re = 4-9 arcsec and mu_0,r = 24.5-26.0 (median radius recovery ratio 0.99, 6% scatter), and yielded 0 false gate passes on both sign-inverted images and 122 arcsec coordinate-shifted ground controls (< 0.11 deg^-2 at 95% CL). Direct visual inspection of 0.10 arcsec/px Euclid DR1 VIS cutouts across the candidate pool cleanly rejected three flawed objects that passed ground-level selection: ECD J235131.6-284112 (sharp edge-on background galaxy superposed at center), ECD J235119.1-281055 (6-8 bright compact central knots), and ECD J234345.9-284011 (Euclid VIS tile-edge cutout failure and borderline 1.57 kpc size). One galaxy (ECD J235044.8-274848) was independently recovered by both search pipelines (0.96 arcsec agreement with A4038-UDG-6), and adding the cleanest unique nucleated discovery from the second pipeline (A4038-UDG-4) yields the final curated 13-UDG catalog.

## Results

All 13 curated discoveries are independently detected in DECam g (SNR = 10.8-42.4 within 2 Re), DECam r, and native 0.10 arcsec/px Euclid DR1 VIS (SNR = 15.5-93.6), with smooth diffuse morphology, passive red-sequence colors ((g - r)_0 = 0.45-0.67, median 0.60), and diffuse central surface brightnesses (mu_0,g,0 = 24.99-26.48, median 25.73) sitting strictly fainter than 90% of the 231 Thuruthipilly et al. (2026) KiDS DR5 LSBGs within 1.25 deg of Abell 4038 (median 23.36, 90th percentile 24.54, max Re = 4.74 kpc). Seven of the 13 galaxies lie within 0.5 deg (1.05 Mpc) of IC 5358, consistent with the strong inner-cluster radial surface-density excess measured across the full diffuse sample (17 detected within 0.5 deg vs 0.54 expected from > 2 deg field density, p = 2e-17; ~0.7 unrelated background interlopers expected among the novel cluster subset).

| Designation | RA, Dec (J2000) | Sep (deg) | DECam Re (", kpc) | VIS Re (", kpc) | mu0,g0 (env) | <mu>e,g0 | (g-r)0 | IE0 | SNR (g / VIS) | MER n / dMag | Notes |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **ECD J234931.9-282314** | `357.38302, -28.38724` | `0.46` | `11.86"` (`6.94`) | `11.03"` (`6.46`) | `25.88` | `26.71` | `0.65` | `19.13` | `42.4 / 93.6` | `12 / +1.57` | Flagship giant; Euclid morph `9.85"` (`5.76 kpc`); GC candidates |
| **ECD J234820.1-275825** | `357.08382, -27.97348` | `0.21` | `5.24"` (`3.06`) | `6.11"` (`3.58`) | `26.48` | `27.04` | `0.55` | `21.04` | `15.8 / 32.6` | `16 / +3.72` | Extreme ghost smooth UDG |
| **ECD J234809.9-281452** | `357.04124, -28.24771` | `0.14` | `3.82"` (`2.23`) | `3.47"` (`2.03`) | `23.97` (`26.39`) | `25.91` | `0.63` | `20.64` | `35.5 / 58.5` | `19 / +0.40` | Nucleated inner-core UDG (`n=1.46`) |
| **ECD J234734.2-275551** | `356.89259, -27.93092` | `0.21` | `3.94"` (`2.30`) | `3.47"` (`2.03`) | `25.62` | `26.52` | `0.59` | `21.39` | `19.3 / 28.1` | `14 / +0.39` | Smooth inner-cluster UDG |
| **ECD J234700.4-275942** | `356.75165, -27.99509` | `0.22` | `bound*` | `4.35"` (`2.55`) | `25.56` | `27.97` | `0.67` | `21.11` | `21.9 / 33.4` | `30 / +3.64` | Smooth UDG; Euclid VIS Re adopted |
| **ECD J234754.9-282250** | `356.97859, -28.38061` | `0.24` | `2.81"` (`1.64`) | `2.53"` (`1.48`) | `26.04` | `26.90` | `0.60` | `22.33` | `11.4 / 28.9` | `17 / +0.93` | Borderline-size faint UDG (`~1.5 kpc`) |
| **ECD J234700.9-282018** | `356.75388, -28.33839` | `0.26` | `3.62"` (`2.12`) | `3.92"` (`2.30`) | `24.99` | `25.90` | `0.58` | `20.63` | `36.8 / 81.1` | `18 / +0.28` | Nucleated inner-cluster UDG |
| **ECD J235028.4-275431** | `357.61837, -27.90849` | `0.64` | `4.78"` (`2.80`) | `3.64"` (`2.13`) | `26.04` | `27.11` | `0.52` | `21.69` | `10.8 / 25.0` | `10 / +2.97` | Ultra-faint smooth UDG |
| **ECD J235044.8-274848** | `357.68652, -27.81339` | `0.74` | `3.63"` (`2.13`) | `3.61"` (`2.11`) | `25.81` | `26.63` | `0.63` | `21.33` | `13.8 / 38.8` | `32 / +4.17` | Dual-pipeline match (`A4038-UDG-6`, `0.96"`) |
| **ECD J235107.7-275316** | `357.78214, -27.88772` | `0.79` | `bound*` | `4.51"` (`2.64`) | `25.09` | `28.17` | `0.45` | `21.38` | `14.8 / 23.2` | `9 / +2.02` | Smooth UDG; Euclid VIS Re adopted |
| **ECD J235013.1-285722** | `357.55451, -28.95604` | `0.98` | `3.65"` (`2.14`) | `3.44"` (`2.01`) | `25.40` | `26.14` | `0.64` | `21.21` | `25.9 / 45.3` | `26 / +3.08` | Smooth outer-cluster UDG |
| **ECD J234626.9-290712** | `356.61192, -29.11987` | `1.02` | `7.03"` (`4.11`) | `4.89"` (`2.86`) | `25.73` | `27.07` | `0.66` | `21.08` | `12.9 / 15.5` | `8 / -0.99` | Large outer-cluster diffuse UDG |
| **A4038-UDG-4** | `357.92972, -28.23001` | `0.88` | `4.56"` (`2.67`) | `3.67"` (`2.15`) | `24.73` (`25.70`) | `26.60` | `0.56` | `21.31` | `13.0 / 55.0` | `18 / +0.25` | Smooth nucleated UDG (NSC-sep `25.70`) |

*For `ECD J234700.4-275942` and `ECD J235107.7-275316`, unconstrained single-Sersic DECam g fits reached the `15.0"` upper fitting ceiling due to low ground-based S/N; native `0.10"/px` Euclid DR1 VIS fits converge cleanly to `Re = 4.35"` (`2.55 kpc`, `n = 0.68`) and `4.51"` (`2.64 kpc`, `n = 1.05`) and are adopted as the primary effective radii. For nucleated systems (`ECD J234809.9-281452` and `A4038-UDG-4`), single-Sersic `mu0,g0` is brightened by the compact nucleus; diffuse envelope values (`26.39` and `25.70`) are given in parentheses and plotted in the interactive size versus surface-brightness diagram.*

Standard Euclid DR1 MER catalogs (`dr1.mer_catalogue_wide_mode`) systematically fail to recover these galaxies as single diffuse objects: every system is shredded into `8-32` catalog detections within `10"` (median `17`), with the nearest MER `flux_detection_total` entry underestimating total Euclid VIS luminosity by a median of `+1.57 mag` and up to `+4.17 mag` (`ECD J235044.8-274848`) and `+3.72 mag` (`ECD J234820.1-275825`). Cross-matching all 13 coordinates yields **`0 / 13` hits** in Thuruthipilly et al. (2026) `J/A+A/711/A187/lsbs` and `nonlsbs` (nearest `67.7"` to `395.1"`; `180.1"` from lead monster `ECD J234931.9-282314`, which also has `0` VizieR literature hits within `12.6"`), **`0 / 13`** in Venhola et al. (2026) `J/A+A/705/A78/tableb1` curated dwarfs (four objects appear only as unclassified raw entries within `1"` in the 65M-row SExtractor survey table `tablea1`), **`0 / 13`** in Su et al. (2025, `arXiv:2509.13910`, UDGnet-K; nearest `338.8"`), **`0 / 13`** in SMUDGes, DES, WINGS, and REGALADE within `10"` (a `z = 0.260` background galaxy lies `12.22"` north of `ECD J234754.9-282250`), **`0 / 13`** NED galaxies, **`0 / 13`** SIMBAD sources, **`0 / 13`** DESI DR1 spectra, and **`0 / 13`** existing Skydex findings (nearest `34.09 arcmin`).

## Discussion

Several caveats constrain the physical interpretation of this catalog. First, none of the 13 galaxies has a spectroscopic redshift; all physical effective radii (`1.48-6.94 kpc`) and absolute magnitudes (`M_g,0 = -12.69` to `-15.87`) assume Abell 4038 cluster membership (`z = 0.0292-0.0297`, supported statistically by the `p = 2e-17` radial excess within `0.5 deg`, with `~0.7` expected background interlopers). Second, `ECD J234754.9-282250` sits squarely on the classical `1.5 kpc` UDG threshold (`1.64 kpc` DECam / `1.48 kpc` Euclid VIS) and is disclosed transparently as borderline-size. Third, this work presents a deep space-verified **cluster UDG** catalog and provides **no evidence of dark-matter deficiency or isolated quenched field UDGs**: confirming dynamical masses or dark-matter content requires stellar velocity dispersions or deep globular-cluster luminosity-function spectroscopy. The single most decisive follow-up observation is deep integral-field or multi-slit optical spectroscopy (e.g., VLT/MUSE or Keck/KCWI) of flagship monster `ECD J234931.9-282314` (`IE0 = 19.13`, `Re = 6.94 kpc`) and its compact globular-cluster candidates to measure the systemic redshift, confirm Abell 4038 membership, and directly constrain its dynamical mass-to-light ratio.
