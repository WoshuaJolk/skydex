---
id: abell2744-uncover14709-dropout-supernova
name: "UNCOVER DR2 14709 (f150d_uncover_046): Refuted z_phot = 11.41 Dropout as Probable Type II Supernova near z ~ 2.60"
short_description: "Published z=11.41 JWST dropout UNCOVER DR2 14709 faded across 4 bands; PRISM favors a Type II SN near z=2.60"
claim: "The published z_phot = 11.41 JWST dropout galaxy candidate UNCOVER DR2 14709 (DR1 8781, f150d_uncover_046, GO 2561 MSA 13805 in Abell 2744; RA 3.566996 deg, Dec -30.399947 deg) is not an ultra-high-redshift galaxy, but a fading, gravitationally magnified (mu ~ 1.90 to 2.09; UNCOVER v2.0 mu = 2.089 at z = 2.60) probable Type II supernova near z ~ 2.60. Multi-epoch raw-data 0.125 arcsec aperture photometry across independent NIRCam modules (Nov 2022 vs Jul 2024, verified through Oct 2024 GO 6434) drops across four bands (F200W 13.34 to 1.97 nJy at 6.61 sigma, F277W 14.82 to 1.27 nJy at 6.77 sigma, F356W 11.67 to 1.34 nJy at 5.70 sigma, F444W 11.90 to 1.73 nJy at 6.23 sigma; 12.68 sigma quadrature, 11.14 sigma empirical weighted-stack MAD, 5.93 sigma ordinary SD). Archival 6.8 h NIRSpec PRISM spectroscopy (GO 2561 MSA 13805) shows a clean central trace with symmetric 3-shutter nods (-7.87, +23.03, -10.83 sigma at -5, 0, +5 px) and favors Type II supernova templates (SN 2016X +48 d at z = 2.610, chi2 = 224.89; SN 1999em +34 d at z = 2.600, chi2 = 230.67 across 196 bins from 0.85 to 3.70 um) over the published z = 11.41 LBG (chi2 = 324.50, Delta chi2 = 99.6), a free-z galaxy (z = 3.854, chi2 = 245.81), and the existing DJA grade-2 redshift z = 3.7199 (chi2 = 247.10)."
claim_type: refutation
kind: transient
uat:
  - "Supernovae"
  - "Transient sources"
  - "Galaxy clusters"
  - "James Webb Space Telescope"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: "findings/assets/abell2744-uncover14709-dropout-supernova/f277w_2022_11_bright.webp"
  cutout_label: "JWST NIRCam F277W 2022-11-02 bright (GO 2561, N up, E left)"
  cutouts:
    - src: "findings/assets/abell2744-uncover14709-dropout-supernova/f277w_2022_11_bright.webp"
      label: "2022-11-02 JWST F277W (GO 2561): bright (14.82 nJy, 0.125\" ap)"
    - src: "findings/assets/abell2744-uncover14709-dropout-supernova/f277w_2023_10_tail.webp"
      label: "2023-10-25 JWST F277W (GO 3990): fading tail"
    - src: "findings/assets/abell2744-uncover14709-dropout-supernova/f277w_2024_07_faded.webp"
      label: "2024-07-03 JWST F277W (GO 3073): faded (1.27 nJy, 6.77 sigma drop)"
    - src: "findings/assets/abell2744-uncover14709-dropout-supernova/f356w_2022_11_bright.webp"
      label: "2022-11-02 JWST F356W (GO 2561): bright (11.67 nJy, 0.125\" ap)"
    - src: "findings/assets/abell2744-uncover14709-dropout-supernova/f356w_2024_07_faded.webp"
      label: "2024-07-03 JWST F356W (GO 3073): faded (1.34 nJy, 5.70 sigma drop)"
    - src: "findings/assets/abell2744-uncover14709-dropout-supernova/f200w_2022_11_bright.webp"
      label: "2022-11-02 JWST F200W (GO 2561): bright (13.34 nJy, 0.125\" ap)"
    - src: "findings/assets/abell2744-uncover14709-dropout-supernova/f200w_2023_10_tail.webp"
      label: "2023-10-29 JWST F200W (GO 3990): fading tail"
  crosshair: true
  fov_arcsec: 3.6
  scale_label: '3.6" field (N up, E left)'
  figure: "findings/assets/abell2744-uncover14709-dropout-supernova/uncover14709_spectrum_and_fits.png"
  figure_caption: "GO 2561 MSA 13805 NIRSpec PRISM 2D slit, cross-dispersion nod profile (-7.87, +23.03, -10.83 sigma), and 196-bin 1D model fits comparing probable Type II SN templates near z ~ 2.60 against DJA z = 3.7199 and the refuted z = 11.41 LBG."
coords:
  ra_deg: 3.566996
  dec_deg: -30.399947
  epoch_mjd: 59885.5
identifiers:
  - "UNCOVER DR2 14709"
  - "UNCOVER DR1 8781"
  - "UNCOVER DR3 24947"
  - "f150d_uncover_046"
  - "GO 2561 MSA 13805"
  - "ASTRODEEP-JWST 11311"
  - "GLASS-JWST 5436"
summary_rows:
  - label: "4-band fade (0.125\" ap)"
    value: "12.68 sigma quadrature"
    dim: "11.14 sigma empirical MAD; 5.93 sigma ordinary SD (Nov 2022 vs Jul 2024)"
  - label: "NIRSpec PRISM (196 bins)"
    value: "SN 2016X z = 2.610 (chi2 224.89)"
    dim: "Beats z = 11.41 LBG (324.50, Delta chi2 = 99.6) & DJA z = 3.7199 (247.10)"
  - label: "2D slit & nods"
    value: "-7.87, +23.03, -10.83 sigma"
    dim: "Symmetric 3-shutter nods at -5, 0, +5 px; 2.36 um repeats in both slitlets"
  - label: "Magnification (z = 2.60)"
    value: "mu ~ 1.90 to 2.09"
    dim: "UNCOVER v2.0 mu = 2.089; 9-model median 1.90 (range 1.52 to 2.10)"
  - label: "Prior catalogs"
    value: "z_EAZY = 11.410 (Wang+24)"
    dim: "f150d_uncover_046 (Yan+23); Price+25 DR4.1 q_zspec = 1, bkgFl = 1"
reproduce:
  command: "python3 findings/code/abell2744-uncover14709-dropout-supernova/verify.py"
  files:
    - path: findings/code/abell2744-uncover14709-dropout-supernova/verify.py
      label: "Pure-stdlib verification of 4-band fade, empirical MAD/SD, spectral chi2, magnification, and separations"
    - path: findings/code/abell2744-uncover14709-dropout-supernova/uncover14709_nircam_photometry.csv
      label: "Multi-epoch JWST NIRCam photometry through Oct 2024 GO 6434"
    - path: findings/code/abell2744-uncover14709-dropout-supernova/uncover14709_spectral_fits.csv
      label: "Common 196-bin (0.85 to 3.70 um) NIRSpec PRISM spectral model fit comparison"
  repo: null
  data_inputs: "Public STScI MAST JWST NIRCam exposures (GO 2561, 2756, 3990, 4111, 3516, 3073, 6434 through Oct 2024), MAST NIRSpec PRISM CAL/S2D/X1D (GO 2561 MSA 13805), and DJA uncover-v4_prism-clear_2561_13805.spec.fits."
credit:
  observed_by: "NASA/ESA/CSA JWST UNCOVER (GO 2561), GO 2756, GO 3990, GO 4111, ALT (GO 3516), GO 3073, and SAPPHIRES (GO 6434)"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "JWST NIRCam & NIRSpec PRISM in Abell 2744"
  release: "Public STScI MAST calibrated exposures & DJA uncover-v4 PRISM spectrum (2022 to Oct 2024)"
  usage_rules: "Public NASA/ESA/CSA STScI MAST and DAWN JWST Archive data; cite original observing programs."
known_check:
  date: "2026-12-29"
  sources:
    - "Transient Name Server (wis-tns.org, 15\" and 60\" cones)"
    - "SIMBAD, IPAC NED, and VizieR (B/sn, B/gcvs, B/vsx, J/ApJS/270/12, J/ApJS/270/7, J/ApJ/982/51, J/A+A/691/A240, J/ApJ/952/20)"
    - "arXiv, Crossref, Europe PMC, and full Skydex repository/PR scan"
  result: "0 transient matches in TNS within 15\" (nearest 39.8\"; GO 2756 SN 2022ret is 120.0\" away) and 0 duplicates in Skydex (A2744c / UNCOVER 14645 is 14.991\" away). Catalogued only as a steady galaxy/dropout in Wang et al. (2024, J/ApJS/270/12, z_EAZY = 11.410098), Weaver et al. (2024, J/ApJS/270/7), and Yan et al. (arXiv:2311.15121 Table A1, f150d_uncover_046), with blank zspec (q_zspec = 1, bkgFl = 1) in Price et al. (2025, J/ApJ/982/51) and an automated DJA grade-2 z = 3.7199."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/abell2744-uncover14709-dropout-supernova/uncover14709_nircam_photometry.csv", "x": "days_since_2022_11_02", "y": ["flux_njy"], "err": "err_njy", "by": "band"}
    mode: "scatter"
    x_label: "Observed days since 2022-11-02 (GO 2561)"
    y_label: "Total PSF flux density (nJy)"
    series:
      - label: "F150W"
        style: points
        points:
          [[-12.9, 10.68, 2.87], [0.1, 12.04, 0.72], [609.3, 0.38, 0.63]]
      - label: "F200W"
        style: points
        points:
          [[-12.9, 19.78, 3.32], [0.1, 18.67, 0.97], [361.2, 3.4, 0.88], [609.2, 1.65, 0.75], [721.4, 2.16, 2.82]]
      - label: "F277W"
        style: points
        points:
          [[-12.9, 15.99, 4.33], [-0.1, 23.39, 1.03], [357.4, 5.83, 0.99], [608.6, 4.34, 2.13]]
      - label: "F356W"
        style: points
        points:
          [[-12.9, 22.83, 3.33], [0, 21.16, 1.16], [357.6, 5.36, 1.26], [389.9, 4.12, 2.63], [402.8, 8.84, 2.49], [609.3, 3.65, 2.63]]
      - label: "F444W"
        style: points
        points:
          [[-13, 15.81, 6.16], [0.2, 25.11, 1.88], [361.2, 6.75, 1.93], [609.2, 4.41, 3.47], [721.4, 1.5, 4.9]]
---

## Plain-language summary
UNCOVER DR2 14709, a faint Abell 2744 source previously catalogued as a distant z = 11.41 galaxy candidate (f150d_uncover_046), faded across four JWST NIRCam bands between November 2022 and July 2024. Archival NIRSpec PRISM spectroscopy rules out a steady z = 11.41 galaxy and favors a gravitationally magnified probable Type II supernova near z ~ 2.60 whose ultraviolet metal-line blanketing mimicked a Lyman break.

## Introduction
Wang et al. (2024, VizieR J/ApJS/270/12; paired with Weaver et al. 2024, J/ApJS/270/7) assigned UNCOVER DR2 14709 (DR1 8781; RA 3.566996 deg, Dec -30.399947 deg) a photometric redshift z_EAZY = 11.410098 (z50 = 11.51, log M_*/M_sun = 7.91, SFR = 1.36 M_sun/yr), and Yan et al. (arXiv:2311.15121, Table A1) independently listed the source as the F150W dropout candidate f150d_uncover_046 with no transient identification. Multi-epoch JWST NIRCam imaging through October 2024 (GO 6434) and a 6.8 h archival GO 2561 NIRSpec PRISM spectrum (MSA 13805) now directly test whether this point-like object (ASTRODEEP-JWST 11311, ClassStarSE = 0.96) is a steady high-redshift galaxy or a supernova behind Abell 2744.

## Methods
We measured 0.125 arcsec aperture photometry directly on raw calibrated JWST NIRCam exposures across independent NIRCam modules comparing the bright Nov 2022 epoch (GO 2561) against Jul 2024 (GO 3073), verified through Oct 2024 (GO 6434) alongside intermediate Oct/Nov 2023 imaging (GO 3990, GO 4111). Rather than assuming Gaussian tails, combined fade significance is evaluated via both quadrature and empirical off-target weighted-stack noise (median absolute deviation and ordinary standard deviation). For spectroscopy, we audited both `uncover-v4_prism-clear_2561_13805.spec.fits` and MAST CAL/S2D/X1D products (observed 2023-07-31 to 2023-08-02, +75.6 rest days at z = 2.60), checking 2D cross-dispersion trace alignment, 3-shutter nod symmetry, and slitlet/nod repeatability before fitting supernova and galaxy models on a common 196-bin grid (0.85 to 3.70 um).

## Results

| Band | Nov 2022 (0.125" ap) | Jul 2024 (0.125" ap) | Fade Significance | Notes |
|---|---:|---:|---:|---|
| F200W | 13.34 nJy | 1.97 nJy | 6.61 sigma | Independent NIRCam modules |
| F277W | 14.82 nJy | 1.27 nJy | 6.77 sigma | Faded through Oct 2023 tail |
| F356W | 11.67 nJy | 1.34 nJy | 5.70 sigma | Confirmed across GO 3073 |
| F444W | 11.90 nJy | 1.73 nJy | 6.23 sigma | Verified faded in Oct 2024 GO 6434 |
| **Combined** | **4 bands** | **Nov 2022 vs Jul 2024** | **12.68 sigma quad** | **11.14 sigma MAD; 5.93 sigma SD** |

The source faded strongly across all four NIRCam bands between Nov 2022 and Jul 2024 (12.68 sigma in quadrature; 11.14 sigma from empirical weighted-stack MAD and 5.93 sigma from ordinary SD) and remained faint in Oct 2024 GO 6434 imaging, refuting any steady galaxy interpretation and voiding the published z_EAZY = 11.410098 stellar-population parameters. In the 6.8 h NIRSpec PRISM data, the 2D trace is clean with symmetric 3-shutter nods (-7.87, +23.03, -10.83 sigma at -5, 0, +5 px), and the 2.36 um excess repeats across both slitlets and all three nod groups. On the common 196-bin grid (0.85 to 3.70 um), Type II supernova templates SN 2016X +48 d at z = 2.610 (chi2 = 224.89) and SN 1999em +34 d at z = 2.600 (chi2 = 230.67) strongly beat the published z = 11.41 EAZY LBG (chi2 = 324.50, Delta chi2 = 99.6), a flexible z = 3.854 galaxy (chi2 = 245.81), and DJA's grade-2 z = 3.7199 fit (chi2 = 247.10). Across nine Abell 2744 lens models at z ~ 2.60, magnification is mu ~ 1.90 to 2.09 (UNCOVER v2.0 mu = 2.089; median 1.90, range 1.52 to 2.10), giving a normal Type II absolute magnitude near M_V ~ -16.3 before dust correction.

![UNCOVER DR2 14709 NIRSpec PRISM 2D slit, nod profile, and 196-bin model fits](findings/assets/abell2744-uncover14709-dropout-supernova/uncover14709_spectrum_and_fits.png)

![UNCOVER DR2 14709 multi-epoch NIRCam light curve and 4-band raw-data fade](findings/assets/abell2744-uncover14709-dropout-supernova/uncover14709_lightcurve_fade.png)

## Discussion
Three caveats require explicit disclosure. First, although the fade and 196-bin PRISM fits favor a probable Type II supernova near z ~ 2.60, low-resolution PRISM spectroscopy does not tightly constrain subtype (such as II-P versus other Type II subclasses) or photospheric velocities: free-profile absorption tests yield Delta chi2 = 7.26 near H-alpha and 10.40 near Ca II, with broad Delta chi2 <= 4 intervals spanning 2,750 to 9,000 km/s and 2,000 to 7,750 km/s (suggestive rather than tightly constrained). Second, DJA already lists an automated grade-2 redshift z = 3.7199 (chi2 = 247.10 vs 224.89 for SN 2016X, placing [O III] and H-alpha near the two features), and Price et al. (2025, J/ApJ/982/51) DR4.1 flags `local-background warning = 1` (`bkgFl = 1`, `q_zspec = 1`, blank `zspec`); while the four-band disappearance rules out a steady z = 3.72 galaxy, local cluster background residuals warrant caution in interpreting faint late-epoch flux. Third, no underlying host galaxy is clearly resolved yet; deeper post-explosion JWST imaging or spectroscopy of any emerging faint host would pin down the exact redshift and host association.
