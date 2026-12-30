---
id: abell2744-uncover14709-dropout-supernova
name: "UNCOVER DR2 14709 (f150d_uncover_046): Four-Band JWST/NIRCam Fading of a Lensed Multi-Epoch Transient (Candidate Slow / Type II-Like Transient near z ~ 2.6)"
short_description: "Lensed JWST transient UNCOVER DR2 14709 faded in 4 bands (12.68s quad); candidate slow / Type II-like near z ~ 2.6"
claim: "Multi-epoch JWST NIRCam 0.125 arcsec radius aperture photometry (no aperture correction) of UNCOVER DR2 14709 in Abell 2744 (DR1 8781, DR3 24947, f150d_uncover_046, GO 2561 MSA 13805; RA 3.566996 deg, Dec -30.399947 deg) shows a four-band fade between Nov 2022 (GO 2561) and Jul 2024 (GO 3073): F200W 13.34 to 1.97 nJy (6.61 sigma), F277W 14.82 to 1.27 nJy (6.77 sigma), F356W 11.67 to 1.34 nJy (5.70 sigma), and F444W 11.90 to 1.73 nJy (6.23 sigma), giving 12.68 sigma in quadrature (11.14 sigma empirical weighted-stack MAD, 5.93 sigma ordinary SD). Wang et al. 2023 (ApJL 957, L34) already disfavored z ~ 11.4 from the same GO 2561 PRISM data (MSA 13805, z_ML = 2.21); the multi-epoch fade establishes a lensed fading transient, framed as a candidate slow / Type II-like transient near z ~ 2.6 (nine-model median mu = 1.90, range 1.52 to 2.10; UNCOVER v2.0 mu = 2.089) whose bright imaging preceded PRISM by 75-78 rest days, in tension with standard Type II templates so neither redshift nor physical class is secure."
claim_type: new discovery
kind: transient
status: candidate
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
      label: "2022-11-02 JWST F277W (GO 2561): bright (14.82 nJy, 0.125\" radius)"
    - src: "findings/assets/abell2744-uncover14709-dropout-supernova/f277w_2023_10_tail.webp"
      label: "2023-10-25 JWST F277W (GO 3990): fading tail"
    - src: "findings/assets/abell2744-uncover14709-dropout-supernova/f277w_2024_07_faded.webp"
      label: "2024-07-03 JWST F277W (GO 3073): faded (1.27 nJy, 6.77 sigma drop)"
    - src: "findings/assets/abell2744-uncover14709-dropout-supernova/f356w_2022_11_bright.webp"
      label: "2022-11-02 JWST F356W (GO 2561): bright (11.67 nJy, 0.125\" radius)"
    - src: "findings/assets/abell2744-uncover14709-dropout-supernova/f356w_2024_07_faded.webp"
      label: "2024-07-03 JWST F356W (GO 3073): faded (1.34 nJy, 5.70 sigma drop)"
    - src: "findings/assets/abell2744-uncover14709-dropout-supernova/f200w_2022_11_bright.webp"
      label: "2022-11-02 JWST F200W (GO 2561): bright (13.34 nJy, 0.125\" radius)"
    - src: "findings/assets/abell2744-uncover14709-dropout-supernova/f200w_2023_10_tail.webp"
      label: "2023-10-29 JWST F200W (GO 3990): fading tail"
  crosshair: true
  fov_arcsec: 3.6
  scale_label: '3.6" field (N up, E left)'
  figure: "findings/assets/abell2744-uncover14709-dropout-supernova/abell2744_uncover14709_diagnostic.png"
  figure_caption: "UNCOVER DR2 14709 v1.0.1 diagnostic summary: (A) four-band 0.125 arcsec radius NIRCam fading (Nov 2022 vs Jul 2024, 12.68 sigma quadrature); (B) historical free-phase 196-bin PRISM model chi2 comparison; (C) DJA uncover-v4 GO 2561 MSA 13805 PRISM spectrum (6.7 h, July-August 2023). Bright imaging preceded PRISM by 75-78 rest days at z ~ 2.61, in tension with both fitted Type II phases."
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
  - label: "4-band fade (0.125\" r)"
    value: "12.68 sigma quadrature"
    dim: "11.14 sigma empirical MAD; 5.93 sigma ordinary SD (Nov 2022 vs Jul 2024)"
  - label: "Timing & PRISM (6.7 h)"
    value: "75-78 rest days before PRISM"
    dim: "Linked-phase penalty +48.02 (SN 2016X) / +67.31 (SN 1999em) at z = 2.60"
  - label: "Prior spectroscopy"
    value: "Wang+23 ApJL 957 L34"
    dim: "Disfavored z ~ 11.4 (z_ML = 2.21); DJA z = 3.7199; Price+25 bkgFl = 1"
  - label: "Catalog redshifts"
    value: "z16=1.706 (Wang+24) / 2.200 (Merlin+24)"
    dim: "Wang+24 z_EAZY=11.410 (z16=1.706..z84=12.109); Merlin+24 zphot=2.200"
  - label: "Lensing & Archive"
    value: "mu=1.90 med (1.52-2.10) / v1.0.1"
    dim: "UNCOVER v2.0 2.089; Zenodo 10.5281/zenodo.25802277 (Concept 25767504)"
reproduce:
  command: "python3 findings/code/abell2744-uncover14709-dropout-supernova/verify.py"
  files:
    - path: findings/code/abell2744-uncover14709-dropout-supernova/verify.py
      label: "Pure-stdlib verification of 4-band fade, empirical MAD/SD, 75-78 rest-day timing, spectral chi2, magnification, and separations"
    - path: findings/code/abell2744-uncover14709-dropout-supernova/uncover14709_nircam_photometry.csv
      label: "Multi-epoch JWST NIRCam forced PSF photometry through Oct 2024 GO 6434"
    - path: findings/code/abell2744-uncover14709-dropout-supernova/uncover14709_spectral_fits.csv
      label: "Historical 196-bin (0.85 to 3.70 um) NIRSpec PRISM model comparison with nominal k and dof"
  repo: "https://github.com/waydelyle/jwst-abell2744-oa2-dropout-supernova"
  data_inputs: "Public STScI MAST JWST NIRCam exposures (GO 2561, 2756, 3990, 4111, 3516, 3073, 6434 through Oct 2024), MAST NIRSpec PRISM CAL/S2D/X1D (GO 2561 MSA 13805), and DJA uncover-v4_prism-clear_2561_13805.spec.fits. Full v1.0.1 verification package archived at GitHub release v1.0.1 (commit 4db9a348abf0d94b8cee5829baebadf35ca5430b), Zenodo v1.0.1 DOI 10.5281/zenodo.25802277 (Concept DOI 10.5281/zenodo.25767504)."
credit:
  observed_by: "NASA/ESA/CSA JWST UNCOVER (GO 2561), GO 2756, GO 3990, GO 4111, ALT (GO 3516), GO 3073, and SAPPHIRES (GO 6434)"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "JWST NIRCam & NIRSpec PRISM in Abell 2744"
  release: "Public STScI MAST calibrated exposures & DJA uncover-v4 PRISM spectrum (2022 to Oct 2024); v1.0.1 archive DOI 10.5281/zenodo.25802277"
  usage_rules: "Public NASA/ESA/CSA STScI MAST and DAWN JWST Archive data; cite original observing programs, Wang et al. 2023, and template authors."
known_check:
  date: "2026-12-30"
  sources:
    - "Transient Name Server (wis-tns.org, 15\" and 60\" cones)"
    - "SIMBAD, IPAC NED, and VizieR (B/sn, B/gcvs, B/vsx, J/ApJS/270/12, J/ApJS/270/7, J/ApJ/982/51, J/A+A/691/A240, J/ApJ/952/20)"
    - "Wang et al. 2023 (ApJL 957, L34, arXiv:2308.03745), Yan et al. (arXiv:2311.15121), PLATE I (arXiv:2608.20781v1), arXiv:2301.09614, DeCoursey et al. 2024 (arXiv:2406.05060), arXiv:2607.18972, and 5,691 Skydex PRs through #5723"
  result: "Wang et al. 2023 (ApJL 957, L34, Table A.1 and Fig. A.1) already disfavored z ~ 11.4 for GO 2561 MSA 13805 (0.05\" away, z_ML = 2.21, 'low-z emission line'); priority on ruling out z ~ 11.4 is withdrawn. 0 transient matches in the original TNS 15\" cone (nearest 39.8\"; GO 2756 SN 2022ret is 120.0\" away) and 0 duplicates in Skydex beyond the author's merged PR #5357 (A2744c / UNCOVER 14645 is 14.991\" away). Catalogued in Wang et al. 2024 (J/ApJS/270/12, z_EAZY = 11.410098, z16 = 1.706, z50 = 11.511, z84 = 12.109), Weaver et al. 2024 (J/ApJS/270/7), Merlin et al. 2024 (J/A+A/691/A240, zphot = 2.200), Paris et al. 2023 (J/ApJ/952/20, ID 5436), Yan et al. (arXiv:2311.15121 Table A1, f150d_uncover_046), Price et al. 2025 (J/ApJ/982/51, blank zspec, q_zspec = 1, bkgFl = 1), and DJA (grade-2 z = 3.7199). PLATE I (arXiv:2608.20781v1) reports ~70 F444W variables in Abell 2744 and the forthcoming Pang et al. catalog could include 14709, so transient priority is uncertain."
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
UNCOVER DR2 14709, a faint lensed source in Abell 2744 previously discussed in high-redshift dropout catalogs and already disfavored at z ~ 11.4 by Wang et al. 2023 using NIRSpec PRISM data, faded across four JWST NIRCam bands between November 2022 and July 2024. The multi-epoch fade establishes a fading transient, candidate slow or Type II-like transient near z ~ 2.6, though neither its redshift nor its physical class is secure once the 75-78 rest-frame day gap between bright imaging and spectroscopy is accounted for.

## Introduction
The contribution here is the multi-epoch JWST NIRCam fading photometry of UNCOVER DR2 14709 (DR1 8781, DR3 24947, GO 2561 MSA 13805; RA 3.566996 deg, Dec -30.399947 deg). Wang et al. 2023 (*ApJL* 957, L34, arXiv:2308.03745, Table A.1 and Fig. A.1) already disfavored z ~ 11.4 from the same GO 2561 PRISM data, listing MSA 13805 at (3.56699, -30.39996) deg (0.05 arcsec away) with z_ML = 2.21 ("low-z emission line"). Photometric catalogs list Wang et al. 2024 (J/ApJS/270/12, Seq 14709; Weaver et al. 2024, J/ApJS/270/7) z_EAZY = 11.410098 with a broad low-z tail (z16 = 1.706, z50 = 11.511, z84 = 12.109), Merlin et al. 2024 (J/A+A/691/A240, ID 11311) zphot = 2.200 (EAzY variants 1.487, 1.250, 1.250; ClassStarSE = 0.96 vs stellarity 0.58 in Paris et al. 2023, J/ApJ/952/20, ID 5436), and Yan et al. (arXiv:2311.15121 Table A1) F150W dropout f150d_uncover_046.

## Methods
We measured 0.125 arcsec radius aperture photometry (no aperture correction; F277W 14.82/29.04 = 0.51 of the Paris et al. total) on STScI MAST NIRCam data comparing Nov 2022 (GO 2561, starting 2022-11-02) vs Jul 2024 (GO 3073), supplemented by GO 2756 (F277W starting MJD 59872.5913, 2022-10-20 UTC), GO 3990 (Oct 2023), GO 4111 (Nov 2023), GO 3516 (Dec 2023), and GO 6434 (Oct 2024). Significance is assessed via quadrature (unrounded difference/error ratios assuming independent errors), empirical off-target weighted-stack MAD and SD, and an independent 396-position sky grid (0.25 arcsec spacing, 1 to 3 arcsec). We also audited `uncover-v4_prism-clear_2561_13805.spec.fits` (34 DJA slits starting MJD 60157.149 to 60158.265, 2023-08-01 to 2023-08-02 UTC; 24,159 s / 6.7 h) and tested an independent two-epoch fit linking five Paris et al. total fluxes (F115W to F356W) with the 196 PRISM bins (0.85 to 3.70 um) at fixed z = 2.60 across the 75.61 rest-day gap.

## Results

| Filter | Wavelength (um) | Nov 2022 (nJy) | Jul 2024 (nJy) | Difference (nJy) | Fade Significance |
|---|---:|---:|---:|---:|---:|
| F200W | 1.988 | 13.34 | 1.97 | 11.37 +/- 1.720 | 6.61 sigma |
| F277W | 2.762 | 14.82 | 1.27 | 13.55 +/- 2.001 | 6.77 sigma |
| F356W | 3.568 | 11.67 | 1.34 | 10.33 +/- 1.812 | 5.70 sigma |
| F444W | 4.404 | 11.90 | 1.73 | 10.17 +/- 1.632 | 6.23 sigma |
| **Combined** | **4 bands** | **Nov 2022** | **Jul 2024** | **0.125" radius** | **12.68s quad (11.14s MAD; 5.93s SD)** |

Between Nov 2022 and Jul 2024 the source faded in four bands at 12.68 sigma in quadrature (11.14 sigma MAD, 5.93 sigma SD; independent 396-position sky check: 10.940 MAD, 9.725 SD). Context epochs include a modest 3.72 sigma GO 2756 Module B F277W detection (16.0 +/- 4.3 nJy rounded; retained PSF 15.99 +/- 4.33 nJy, 3.69 sigma), Oct/Nov 2023 0.20 arcsec stacks (GO 3990 LW 7.40 +/- 1.06 nJy vs GO 4111 four medium bands 13.30 +/- 3.28 nJy; 1.71 sigma difference), and Oct 2024 GO 6434 forced PSF fits supporting the faded state primarily via F200W = 2.2 +/- 2.8 nJy (F444W = 1.5 +/- 4.9 nJy is ~2 sigma below the bright aperture value using the late error alone). In the 6.7 h PRISM data, the DJA spatial profile (1.70 to 4.40 um) gives -8.08, +23.34, and -10.88 sigma at -5, 0, and +5 px (historical nod summary: -7.87, +23.03, -10.83 sigma). Historical free-phase 196-bin fits give chi2 = 224.89 for SN 2016X (+48 d, z = 2.610, k = 4, dof = 192) and 230.67 for SN 1999em (+34 d, z = 2.600, k = 4, dof = 192), vs 245.81 for a flexible galaxy (z = 3.854, k = 8, dof = 188), 247.10 at DJA grade-2 z = 3.7199 (k = 7, dof = 189), and 324.50 for a z = 11.41 break (k = 2, dof = 194). Nine Abell 2744 lens models at z = 2.60 give median mu = 1.90 (range 1.52 to 2.10, including rescaled UNCOVER v2.0 mu = 2.089).

![UNCOVER DR2 14709 four-band NIRCam fading, historical PRISM fits, and GO 2561 MSA 13805 PRISM spectrum](findings/assets/abell2744-uncover14709-dropout-supernova/abell2744_uncover14709_diagnostic.png)

![UNCOVER DR2 14709 multi-epoch NIRCam light curve and 4-band raw-data fade](findings/assets/abell2744-uncover14709-dropout-supernova/uncover14709_lightcurve_fade.png)

## Discussion
UNCOVER DR2 14709 is best framed as a fading multi-epoch transient, candidate slow or Type II-like transient near z ~ 2.6, with neither redshift nor class secure. First, at z ~ 2.61 bright imaging preceded PRISM by 75-78 rest-frame days (~79 d from the earliest GO 2756 exposure; 75.61 d from GO 2561 at z = 2.60), placing free-phase fits (+48 d and +34 d relative to ~V-band peak) ~27 to 44 rest days before peak, implausibly early for standard Type II templates. In our two-epoch test (five Paris et al. bands plus 196 PRISM bins at z = 2.60), linking phases by 75.61 d raises chi2 from 231.07 to 279.08 for SN 2016X (penalty +48.02, linked +3 / +78.61 d) and from 237.89 to 305.19 for SN 1999em (penalty +67.31, linked +17 / +92.61 d); both penalties exceed the historical 20.92 spectral margin over a flexible galaxy, leaving a slowly evolving Type II, a transient plus host light, or another red transient class viable. Second, at R ~ 64 near 2.36 um, free-profile absorption intervals (2,750 to 9,000 km/s for H-alpha, Delta chi2 = 7.26; 2,000 to 7,750 km/s for Ca II, Delta chi2 = 10.40) are only suggestive, and historical parameter counts are reconstructed conventions. Third, DJA lists grade-2 z = 3.7199, and Price et al. 2025 (J/ApJ/982/51, DR4.1) report blank zspec, q_zspec = 1, and local background warning bkgFl = 1. Fourth, dropout-sample SN contamination has precedent (arXiv:2301.09614; DeCoursey et al. 2024, arXiv:2406.05060; arXiv:2607.18972), and PLATE I (arXiv:2608.20781v1) notes ~70 F444W variables in Abell 2744 whose forthcoming Pang et al. catalog could include 14709, making priority uncertain. Deep post-fade JWST imaging or spectroscopy of any underlying host is the decisive test.

## Corrections
- **2026-12-30 (v1.0.1 alignment):** Withdrew the z ~ 11.4 refutation priority claim after identifying Wang et al. 2023 (*ApJL* 957, L34, arXiv:2308.03745, Table A.1 and Fig. A.1; MSA 13805, z_ML = 2.21); added catalog context from Wang et al. 2024 (`z16 = 1.706`), Merlin et al. 2024 (`zphot = 2.200`), Paris et al. 2023, and PLATE I (arXiv:2608.20781v1); disclosed the 75-78 rest-day imaging-to-PRISM gap (6.7 h / 24,159 s) and linked-phase penalties (+48.02 / +67.31); softened classification to fading multi-epoch / candidate slow or Type II-like transient near z ~ 2.6; replaced the primary diagnostic PNG with the v1.0.1 figure; and linked [GitHub v1.0.1](https://github.com/waydelyle/jwst-abell2744-oa2-dropout-supernova/releases/tag/v1.0.1) (commit `4db9a348abf0d94b8cee5829baebadf35ca5430b`), Zenodo v1.0.1 DOI `10.5281/zenodo.25802277`, and Concept DOI `10.5281/zenodo.25767504` (superseding v1.0.0 DOI `10.5281/zenodo.25767505`).
