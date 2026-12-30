---
id: euclid-dr1-j234459-lensed-quasar
name: "J234459.37-593859.5: Doubly-Imaged Lensed Quasar Candidate with Red Deflector in Euclid DR1"
batch_count: null
short_description: "Doubly-imaged lensed quasar candidate in Euclid DR1 (sep=2.125\", achrom=0.04s, G H-SNR=181.8, theta_E=1.36\")"
subtitle: "Gaia DR3 x AllWISE x Euclid DR1 Wide (VIS, J, H) | sep = 2.125\" | W1-W2 = 0.751 | z_qsoc = 3.828 | dBIC = +32,466 vs binary"
claim: >-
  Identifies J234459.37-593859.5 (Gaia DR3 6488505710812820864; RA = 356.247392 deg, Dec = -59.649848 deg; G = 20.534,
  AllWISE W1-W2 = 0.751, Gaia QSOC z = 3.828) in ESA Euclid DR1 Wide (Tile 102011935) as a
  doubly-imaged lensed quasar candidate. High-resolution Euclid imaging resolves two sharp, point-like sources (VIS FWHM
  = 0.230" and 0.231", MER point_like_prob = 0.992 and 0.988) separated by 2.125" with near-exact optical-to-NIR
  achromaticity (VIS-H = -0.520 vs -0.524, 0.04 sigma; J-H = -0.424 vs -0.416, 0.10 sigma). Joint VIS+NIR_H PSF+Sersic
  decomposition isolates an optically faint, ultra-red deflector galaxy G (VIS = 24.71 at 3.0 sigma, J = 21.22 at 122.2
  sigma, H = 20.85 at 181.8 sigma; VIS-H = +3.861, 4.38 mag redder than Image A), outperforming a 2-PSF binary model by
  dBIC = +32,466.1 and a 1-PSF+galaxy model by dBIC = +62,744.6. A lenstronomy SIE+shear model yields theta_E = 1.356",
  e = 0.424, |gamma| = 0.031, and opposite-parity magnifications (mu_A = -0.56, mu_B = +2.14, mu_tot = 2.70x). Graded
  A key caveat is that G is offset by d_perp = 0.62" from the A-B chord (t_proj = 0.20), and spatially resolved spectroscopy is
  required to rule out a projected binary quasar.
claim_type: new discovery
status: candidate
kind: lensed-quasar-candidate
uat:
  - Strong gravitational lensing
  - Quasars
  - Gravitational lensing
author: "@seryn33"
date: "2026-12-20"
known_host: false
moving: false
discoverer: "Samuel De Queiroz (@seryn33)"
discovered_date: "2026-12-20"
viewer: data-plot
images:
  crosshair: false
  fov_arcsec: 6.1
  scale_label: "ESA Euclid DR1 Wide (VIS 0.10\"/px, NISP J/H) · 6.1\" x 6.1\" (N up, E left)"
  cutout_label: "Euclid DR1 H/J/VIS RGB cutout and 4-panel VIS / NIR_H / PSF-subtracted deflector / SED breakdown"
  cutouts:
    - src: findings/assets/euclid-dr1-j234459-lensed-quasar/euclid_rgb_cutout.webp
      label: "Euclid DR1 H/J/VIS RGB cutout (6.1\" x 6.1\", N up, E left): achromatic point sources A and B (sep = 2.125\"), ultra-red deflector G (red cross), and dashed Einstein circle (theta_E = 1.356\")"
    - src: findings/assets/euclid-dr1-j234459-lensed-quasar/j234459_4band_deflector.webp
      label: "Four-panel breakdown (5.1\" x 5.1\" fit crop): Euclid VIS, Euclid NIR_H, NIR_H - (PSF_A + PSF_B) isolating the 181.8 sigma ultra-red deflector G (d_perp = 0.62\"), and 3-band VIS/J/H AB SED"
coords:
  ra_deg: 356.247392
  dec_deg: -59.649848
  epoch_mjd: null
identifiers:
  - EUCL-DR1 J234459.37-593859.5
  - Gaia DR3 6488505710812820864
  - Euclid MER -3562473846596498400
  - Euclid MER -3562472335596493000
  - WISEA J234459.36-593859.9
summary_rows:
  - label: image pair (VIS)
    value: "sep = 2.125\""
    dim: "FWHM = 0.230\" (A) & 0.231\" (B); MER point_like_prob = 0.992 & 0.988"
  - label: achromaticity (A vs B)
    value: "0.04 sigma (VIS-H)"
    dim: "VIS-H: -0.520 vs -0.524; J-H: -0.424 vs -0.416 (0.10 sigma)"
  - label: ultra-red deflector G
    value: "H = 20.85 (181.8 sigma)"
    dim: "VIS = 24.71 (3.0 sigma); VIS-H = +3.861 (4.38 mag redder than A)"
  - label: model selection (VIS+H)
    value: "dBIC = +32,466.1"
    dim: "H_lens vs H0_binary (+62,744.6 vs H0_1psf_gal; 2,934 pixels)"
  - label: lenstronomy SIE+shear
    value: "theta_E = 1.356\""
    dim: "e = 0.424, |gamma| = 0.031, mu_A = -0.56, mu_B = +2.14 (mu_tot = 2.70x)"
  - label: quasar selection & caveat
    value: "W1-W2 = 0.751 (z_qsoc = 3.828)"
    dim: "Caveat: G off-axis d_perp = 0.62\" (t_proj = 0.20); spectroscopy needed"
viewer_data:
  export_pill: "J234459.37-593859.5: Euclid DR1 VIS, J, H AB magnitudes for Images A, B, and Deflector G"
  plot:
    mode: scatter
    title: "J234459.37-593859.5: Euclid Optical-to-NIR AB SED (VIS, J, H)"
    x_label: "Effective wavelength (microns: VIS=0.71, J=1.37, H=1.77; NIR_Y unavailable)"
    y_label: "Model-decomposed AB magnitude"
    invert_y: true
    x_min: 0.55
    x_max: 1.95
    y_min: 20.0
    y_max: 25.4
    legend_pos: bottom-right
    series:
      - label: "Image A (VIS-H = -0.520)"
        color: "#38bdf8"
        style: line
        points:
          - [0.71, 20.619]
          - [1.37, 20.715]
          - [1.77, 21.139]
      - label: "Image B (VIS-H = -0.524, 0.04 sigma)"
        color: "#60a5fa"
        style: line
        points:
          - [0.71, 20.859]
          - [1.37, 20.967]
          - [1.77, 21.383]
      - label: "Ultra-red deflector G (VIS-H = +3.861)"
        color: "#f87171"
        style: line
        points:
          - [0.71, 24.707]
          - [1.37, 21.221]
          - [1.77, 20.846]
reproduce:
  data_inputs: "Public ESA Euclid DR1 Wide cutouts (Tile 102011935; VIS, NIR_J, NIR_H; NIR_Y unavailable), Gaia DR3 6488505710812820864, AllWISE, and Euclid MER catalog counterparts. Machine-readable photometry, BIC duel, lenstronomy fit, and novelty receipt: findings/code/euclid-dr1-j234459-lensed-quasar/j234459_results.json."
reported_to: "not yet"
---

## Summary & Novelty

**Author:** Samuel De Queiroz (ORCID [0009-0003-7113-7784](https://orcid.org/0009-0003-7113-7784), @seryn33).

From a Gaia DR3 x AllWISE x ESA Euclid DR1 lensed-quasar search scanning **932** high-resolution VIS+NIR_H cutouts (out of **1,325** astrometric-excess and close-pair quasar candidates in the Euclid DR1 footprint), **J234459.37-593859.5** (Gaia DR3 6488505710812820864, RA = 356.247392 deg, Dec = -59.649848 deg, Euclid DR1 Wide Tile 102011935) is evaluated as a **doubly-imaged lensed quasar candidate**. Selected via the close-pair quasar channel (CH2_PAIR), the system exhibits mid-IR AGN colors (AllWISE W1 - W2 = 0.751), Gaia G = 20.534, and a Gaia QSOC redshift estimate of z_qsoc = 3.828.

**Novelty checks (30" cone):** Completely absent from Lemon et al. (2023) known lensed quasars (0 hits), our 29,465-object master known-lens catalog (nearest known lens at 137.7"), VizieR strong-lens catalogs (0 hits), NASA ADS (0 hits), Skydex (0 matches), SDSS spectroscopy (0 hits), and DESI DR1 spectroscopy (0 hits). A 30" SIMBAD cone search returns only an unrelated foreground star (UCAC4 152-215143 at 20.86"), and NED returns only unreferenced WISEA/GALEXASC detections (closest WISEA J234459.36-593859.9, UvS, no redshift).

![J234459.37-593859.5 4-panel Euclid VIS, NIR_H, PSF-subtracted deflector, and SED](findings/assets/euclid-dr1-j234459-lensed-quasar/j234459_4band_deflector.webp)

## Multi-Band Decomposition, Achromaticity, and Lenstronomy Model Comparison

In Euclid VIS (0.10"/px), J234459.37-593859.5 resolves into two crisp point sources separated by **2.125"** with identical point-like morphologies (FWHM = 0.230" for A and 0.231" for B; Euclid MER point_like_prob = 0.992 and 0.988). Simultaneous Moffat-PSF + elliptical Sersic decomposition across the available Euclid bands (VIS, NIR_J, NIR_H; NIR_Y is unavailable on Tile 102011935) reveals both near-exact achromaticity between A and B and a prominent, optically faint ultra-red deflector galaxy G (Re = 1.80", n_sersic = 0.94):

| Component | VIS (AB, SNR) | NIR_J (AB, SNR) | NIR_H (AB, SNR) | VIS - H (mag) | J - H (mag) |
|---|---:|---:|---:|---:|---:|
| **Image A** | 20.619 +/- 0.048 (42.1) | 20.715 +/- 0.040 (424.7) | 21.139 +/- 0.040 (325.9) | -0.520 | -0.424 |
| **Image B** | 20.859 +/- 0.049 (37.7) | 20.967 +/- 0.040 (377.0) | 21.383 +/- 0.040 (291.1) | -0.524 | -0.416 |
| **Deflector G** | 24.707 +/- 0.366 (3.0) | 21.221 +/- 0.041 (122.2) | 20.846 +/- 0.040 (181.8) | +3.861 | +0.375 |

- **Achromaticity (A vs B):** Delta(VIS - H) = +0.004 +/- 0.089 mag (**0.04 sigma**) and Delta(J - H) = -0.008 +/- 0.080 mag (**0.10 sigma**), with a constant flux ratio B/A = 0.80 across all three bands.
- **Ultra-red deflector:** G is barely detected in VIS (24.71 mag, 3.0 sigma) yet rises to H = 20.85 (**181.8 sigma**), making it **4.381 mag redder** in VIS - H than Image A, consistent with a massive early-type deflector at z_d ~ 1.

We tested the lens hypothesis against two unlensed null models jointly across 2,934 VIS + NIR_H pixels (1,467 pixels per band; full receipt in findings/code/euclid-dr1-j234459-lensed-quasar/j234459_results.json):

| Model | Free params (k) | chi2 | BIC | dBIC (H_lens vs null) |
|---|---:|---:|---:|---:|
| H0_binary (2 PSFs only, no deflector) | 8 | 84,559.0 | 84,622.8 | **+32,466.1** |
| H0_1psf_gal (1 PSF + 1 Sersic galaxy) | 12 | 114,805.5 | 114,901.3 | **+62,744.6** |
| **H_lens (2 PSFs + 1 Sersic deflector)** | **16** | **52,029.0** | **52,156.7** | **baseline** |

Point-source mass modeling with lenstronomy (SIE + external shear) yields theta_E = 1.356", e = 0.424, external shear |gamma| = 0.031, mass-to-light centroid offset 0.078", and opposite-parity magnifications mu_A = -0.56 and mu_B = +2.14 (mu_tot = 2.70x).

## Limitations and Recommended Follow-Up

1. **Off-axis deflector geometry (d_perp = 0.62"):** The fitted NIR_H centroid of G sits at projected coordinate t_proj = 0.203 along the A-B chord with a perpendicular offset of d_perp = 0.617" (0.62"), exceeding our 0.55" collinearity threshold and leaving a source-plane RMS of 0.252" under a single SIE+shear mass model. While strong external shear or a nearby group perturber can shift a lens configuration off-axis, this geometry is also compatible with a projected binary quasar passing near an unrelated foreground red galaxy.
2. **Three Euclid bands only (NIR_Y unavailable):** NIR_Y was not available for Tile 102011935, so achromaticity is verified across VIS, NIR_J, and NIR_H.
3. **Spectroscopy required:** Gaia z_qsoc = 3.828 is a low-resolution XP estimate, and Euclid MER phz_median (0.09-0.10) uses galaxy templates unsuitable for quasars. Spatially resolved spectroscopy of A, B, and G is required to confirm identical broad-line redshifts (gravitational lensing) versus a physical or projected dual quasar.

*Catalog-check note:* Absence from automated full-text and catalog queries does not exclude appearance under an unlisted cross-identifier or in unpublished follow-up lists.
