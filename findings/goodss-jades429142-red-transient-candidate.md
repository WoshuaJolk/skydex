---
id: goodss-jades429142-red-transient-candidate
name: "GDS J033210.11-274920.7: High-Significance Archival Red Transient in JADES DR5 429142 (Provisional z ~ 4.06 Candidate)"
short_description: "Archival red transient (25.31s LW quad, 16.48s MAD) in GOODS-S JADES DR5 429142 (provisional z ~ 4.06 candidate)"
claim: "An archival high-significance red transient (GDS J033210.11-274920.7; RA 53.042143 deg, Dec -27.822406 deg) faded across six long-wavelength JWST NIRCam bands between Jan 2024 and Jan 2025 in GO 1287 (combined 6-band LW significance 25.31 sigma in quadrature [25.3145 unrounded], 16.48 sigma empirical blank-sky MAD, 11.78 sigma ordinary SD; F356W 13.26 sigma across 9 bright vs 3 faded individual exposures with zero overlap) within a possible z ~ 4.06 galaxy complex (JADES DR5 429142 at 0.024 arcsec, z_EAZY = 4.29; MUSE-Wide 158025115 at 0.244 arcsec, z_LyA = 4.0565 +/- 0.0035, confidence 2/3), framed as a provisional red transient candidate without transient spectroscopy."
claim_type: new discovery
kind: transient
status: candidate
uat:
  - "Transient sources"
  - "Supernovae"
  - "High-redshift galaxies"
  - "James Webb Space Telescope"
moving: false
discoverer: "Wayde Lyle (@waydelyle)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: "findings/assets/goodss-jades429142-red-transient-candidate/f356w_2024_01_bright.webp"
  cutout_label: "2024-01-11 JWST NIRCam F356W (PID 1287): 18.12 nJy bright (N up, E left)"
  cutouts:
    - src: "findings/assets/goodss-jades429142-red-transient-candidate/f277w_2024_01_bright.webp"
      label: "2024-01-11 JWST F277W (PID 1287): 20.00 nJy bright"
    - src: "findings/assets/goodss-jades429142-red-transient-candidate/f277w_2025_01_faded.webp"
      label: "2025-01-13 JWST F277W (PID 1287): 8.64 nJy faded (11.43 sigma)"
    - src: "findings/assets/goodss-jades429142-red-transient-candidate/f356w_2024_01_bright.webp"
      label: "2024-01-11 JWST F356W (PID 1287): 18.12 nJy bright"
    - src: "findings/assets/goodss-jades429142-red-transient-candidate/f356w_2025_01_faded.webp"
      label: "2025-01-13 JWST F356W (PID 1287): 6.62 nJy faded (13.26 sigma)"
    - src: "findings/assets/goodss-jades429142-red-transient-candidate/f444w_2024_01_bright.webp"
      label: "2024-01-11 JWST F444W (PID 1287): 13.20 nJy bright"
    - src: "findings/assets/goodss-jades429142-red-transient-candidate/f444w_2025_01_faded.webp"
      label: "2025-01-12 JWST F444W (PID 1287): 3.12 nJy faded (11.33 sigma)"
  crosshair: true
  fov_arcsec: 3.0
  scale_label: '3.0" field (N up, E left)'
  survey: auto
  figure: "findings/assets/goodss-jades429142-red-transient-candidate/goodss_jades429142_candidate.png"
  figure_caption: "GDS J033210.11-274920.7 (JADES DR5 429142) v1.0.1 diagnostics: (A) seven-band 0.125 arcsec radius aperture photometry (no aperture correction) comparing Jan 2024 bright, Jan 2025 faded, and difference fluxes (25.31 sigma six-LW quadrature); (B) all 9 Jan 2024 vs 3 Jan 2025 individual GO 1287 F356W Level-2 exposures with a 0.40 to 0.80 arcsec sky annulus (8.59 nJy non-overlapping gap)."
coords:
  ra_deg: 53.042143
  dec_deg: -27.822406
  epoch_mjd: 60320.47
identifiers:
  - "GDS J033210.11-274920.7"
  - "JADES DR5 429142"
  - "MUSE-Wide 158025115"
summary_rows:
  - label: "6-band LW fade"
    value: "25.31s quad / 16.48s MAD"
    dim: "11.78s ordinary SD across F277W to F444W (0.125\" radius, no ap corr)"
  - label: "F356W exposures"
    value: "9 bright vs 3 faded"
    dim: "16.65-20.09 vs 5.78-8.06 nJy annulus (16.49-20.05 vs 5.54-8.09 ref)"
  - label: "Host complex"
    value: "JADES DR5 429142 (0.024\")"
    dim: "z_EAZY = 4.29; UV stack peaks near ~25 mas and ~125 mas"
  - label: "MUSE-Wide LyA"
    value: "z = 4.0565 +/- 0.0035"
    dim: "ID 158025115 (0.244\"), conf 2/3, EW_0 = 169.91 +/- 84.17 A"
  - label: "Archive & DOI"
    value: "v1.0.1 / 10.5281/zenodo.25802277"
    dim: "Concept DOI 10.5281/zenodo.25767504; Chandra 7 Ms nearest 23.193\""
viewer_data:
  plot:
    made_from: {"file": "findings/code/goodss-jades429142-red-transient-candidate/jades429142_nircam_photometry.csv", "x": "wavelength_um", "y": ["flux_njy"], "err": "err_njy", "by": "epoch_group"}
    mode: "scatter"
    x_label: "Observed wavelength (um)"
    y_label: "Aperture flux density (nJy)"
    series:
      - label: "Jan 2024 bright (0.125\" ap)"
        style: points
        points:
          [[1.988, 9.97], [2.762, 20], [2.989, 13.22], [3.362, 23.57], [3.568, 18.12], [4.082, 13.16], [4.404, 13.2]]
      - label: "Jan 2025 faded (0.125\" ap)"
        style: points
        points:
          [[1.988, 6.67], [2.762, 8.64], [2.989, 2.07], [3.362, 10.16], [3.568, 6.62], [4.082, 3.2], [4.404, 3.12]]
      - label: "Difference (2024 minus 2025)"
        style: points
        points:
          [[1.988, 3.3, 1.33], [2.762, 11.36, 0.99], [2.989, 11.15, 1.51], [3.362, 13.41, 1.4], [3.568, 11.5, 0.87], [4.082, 9.96, 1.29], [4.404, 10.08, 0.89]]
reproduce:
  command: "python3 findings/code/goodss-jades429142-red-transient-candidate/verify.py"
  files:
    - path: "findings/code/goodss-jades429142-red-transient-candidate/verify.py"
      label: "Standalone stdlib verifier for 6-band LW significance (25.31 sigma), F356W exposure separation, and catalog offsets"
    - path: "findings/code/goodss-jades429142-red-transient-candidate/jades429142_nircam_photometry.csv"
      label: "Seven-band 0.125 arcsec radius Jan 2024 vs Jan 2025 NIRCam photometry table"
  repo: "https://github.com/waydelyle/jwst-abell2744-oa2-dropout-supernova"
  data_inputs: "Public STScI MAST JWST NIRCam Level-2 _cal.fits exposures and Level-3 _i2d.fits mosaics from GO 1287 (Jan 2024 bright visit o001 and Jan 2025 faded visit o003), JADES DR5 GOODS-S catalog (ID 429142), MUSE-Wide catalog (Kerutt et al., VizieR J/A+A/659/A183, ID 158025115), Chandra 7 Ms CDF-S catalog (Luo et al., VizieR J/ApJS/228/2), and DeCoursey et al. 2024 (arXiv:2406.05060). Full v1.0.1 verification package archived at GitHub release v1.0.1 (commit 4db9a348abf0d94b8cee5829baebadf35ca5430b), Zenodo v1.0.1 DOI 10.5281/zenodo.25802277 (Concept DOI 10.5281/zenodo.25767504)."
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (NIRCam GO 1287); ESO VLT/MUSE-Wide; NASA Chandra X-ray Observatory"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "JWST NIRCam GOODS-S multi-epoch imaging (GO 1287)"
  release: "Public STScI MAST Level-2 _cal.fits and Level-3 _i2d.fits products (Jan 2024 and Jan 2025); v1.0.1 archive DOI 10.5281/zenodo.25802277"
  usage_rules: "Public NASA/ESA/CSA STScI MAST archival observations; cite JWST GO 1287, JADES DR5, Kerutt et al. (J/A+A/659/A183), and Luo et al. (J/ApJS/228/2)."
known_check:
  date: "2026-12-30"
  sources:
    - "IAU Transient Name Server (15 arcsec and 60 arcsec cones)"
    - "Skydex repository and open PRs (5,691 PRs through #5723)"
    - "DeCoursey et al. 2024 (arXiv:2406.05060; 79 JADES transients + 4 marginal); JADES Transient Survey II (arXiv:2607.12018) and III (arXiv:2607.12028)"
    - "SIMBAD, NED, VizieR (B/sn, B/vsx, J/A+A/659/A183, J/ApJS/228/2), arXiv, Crossref, and Europe PMC"
  result: "Zero transient reports in the original TNS cones (15 arcsec and 60 arcsec), zero duplicates in Skydex beyond the author's own merged PR #5356, nearest DeCoursey et al. 2024 (arXiv:2406.05060) transient 231.718 arcsec away, and no corresponding JADES 429142 transient in JADES Transient Survey II (arXiv:2607.12018) or III (arXiv:2607.12028). SIMBAD, NED, and selected VizieR checks list only the underlying galaxy complex (MUSE-Wide 158025115 at 0.244 arcsec and JADES DR5 429142 at 0.024 arcsec), with nearest Chandra 7 Ms X-ray source 23.193 arcsec away. These are historical search results with incomplete all-catalog coverage, not absolute guarantees of novelty."
reported_to: "not yet"
---

## Plain-language summary
Repeated deep James Webb Space Telescope observations of the GOODS-South field reveal a bright infrared point of light inside a distant galaxy complex (JADES DR5 429142) in January 2024 that faded markedly by January 2025 across six long-wavelength filters. Because no transient spectrum exists and the host complex has multiple ultraviolet peaks, it is presented as a provisional archival red transient candidate pending spectroscopic follow-up.

## Introduction
Multi-epoch JWST NIRCam observations in GOODS-South provide sensitive baselines for finding distant extragalactic transients beyond z ~ 2. At RA = 53.042143 deg, Dec = -27.822406 deg (GDS J033210.11-274920.7), GO 1287 observed the same field in seven overlapping NIRCam filters in January 2024 and January 2025, revealing a prominent red fading source coincident with the multi-component galaxy JADES DR5 429142 (0.024 arcsec offset, z_EAZY = 4.29) and adjacent to the Ly-alpha emitter MUSE-Wide 158025115 (0.244 arcsec offset; Kerutt et al., VizieR J/A+A/659/A183, z_LyA = 4.0565 +/- 0.0035, confidence 2/3, rest EW = 169.91 +/- 84.17 A).

## Methods
We measured 0.125 arcsec radius aperture photometry (with no aperture correction to total flux) on public STScI MAST GO 1287 NIRCam mosaics across seven filters (F200W, F277W, F300M, F335M, F356W, F410M, and F444W) comparing January 2024 against January 2025, and audited all 12 individual Level-2 calibrated `_cal.fits` F356W exposures (`nrcalong`) to rule out cosmic rays, hot pixels, or mosaic artifacts. Combined long-wavelength significance was evaluated via per-band quadrature (using unrounded difference-to-error ratios before rounding), empirical blank-sky median absolute deviation (MAD), and ordinary blank-sky standard deviation (SD), supplemented in v1.0.1 by an independent 396-position local sky grid test (0.25 arcsec spacing between 1 and 3 arcsec) and independent fixed-WCS 0.40 to 0.80 arcsec sky-annulus measurements. Quadrature assumes independent errors, and empirical ratios describe local scatter rather than Gaussian tail probabilities. Prior-art checks queried TNS, 5,691 Skydex PRs through #5723, DeCoursey et al. 2024 (arXiv:2406.05060), JADES Transient Survey II (arXiv:2607.12018) and III (arXiv:2607.12028), SIMBAD, NED, and selected VizieR catalogs.

## Results
| Filter | Wavelength (um) | Jan 2024 (nJy) | Jan 2025 (nJy) | Difference (nJy) | Fade Significance |
|---|---:|---:|---:|---:|---:|
| F200W | 1.988 | 9.97 | 6.67 | +3.30 +/- 1.331 | 2.48 sigma |
| F277W | 2.762 | 20.00 | 8.64 | +11.36 +/- 0.994 | 11.43 sigma |
| F300M | 2.989 | 13.22 | 2.07 | +11.15 +/- 1.511 | 7.38 sigma |
| F335M | 3.362 | 23.57 | 10.16 | +13.41 +/- 1.400 | 9.58 sigma |
| F356W | 3.568 | 18.12 | 6.62 | +11.50 +/- 0.867 | 13.26 sigma |
| F410M | 4.082 | 13.16 | 3.20 | +9.96 +/- 1.288 | 7.73 sigma |
| F444W | 4.404 | 13.20 | 3.12 | +10.08 +/- 0.890 | 11.33 sigma |

Across all six long-wavelength NIRCam bands (F277W through F444W), the source faded cleanly with a combined significance of 25.31 sigma in quadrature (25.3145 unrounded, excluding F200W), 16.48 sigma under empirical blank-sky MAD noise, and 11.78 sigma under ordinary blank-sky SD noise (independent 396-position sky check: 16.352 MAD and 11.273 SD), accompanied by a 2.48 sigma fade in F200W. In F356W, all 9 individual January 2024 exposures are cleanly separated from all 3 January 2025 exposures under both background conventions: 16.65 to 20.09 nJy vs 5.78 to 8.06 nJy (8.59 nJy minimum gap) with a 0.40 to 0.80 arcsec sky annulus, and 16.49 to 20.05 nJy vs 5.54 to 8.09 nJy (8.40 nJy minimum gap) under the historical local reference background. Novelty checks found 0 matches in the original TNS cones, 0 duplicates in Skydex beyond the author's merged PR #5356, a nearest DeCoursey et al. 2024 (arXiv:2406.05060) transient 231.718 arcsec away, and no corresponding transient in JADES Transient Survey II (arXiv:2607.12018) or III (arXiv:2607.12028).

![GDS J033210.11-274920.7 multi-band photometry and individual F356W Level-2 exposures](findings/assets/goodss-jades429142-red-transient-candidate/goodss_jades429142_candidate.png)

## Discussion
Three substantive caveats require presenting GDS J033210.11-274920.7 as a provisional red transient candidate without spectroscopic classification. First, no spectrum of the transient exists, and the nearby MUSE-Wide Ly-alpha source (z = 4.0565 +/- 0.0035 at 0.244 arcsec) carries confidence 2/3, leaving both redshift association and physical class uncertain. Second, the faded-epoch UV stack shows host peaks near roughly 25 mas and 125 mas from the transient position, so obscured nuclear or active galactic nucleus (AGN) variability cannot be excluded by astrometric position alone. Third, while the nearest Chandra 7 Ms CDF-S X-ray source lies 23.193 arcsec away (Luo et al., VizieR J/ApJS/228/2), this non-detection provides an X-ray upper limit rather than excluding heavily obscured low-luminosity AGN activity. Deep JWST NIRSpec spectroscopy of the JADES DR5 429142 host complex is the decisive test to confirm the host redshift and check for narrow-line AGN signatures.

## Corrections
- **2026-12-30 (v1.0.1 alignment):** Corrected the six-band long-wavelength quadrature significance rounding typo from 25.32 sigma to 25.31 sigma (25.3145 unrounded, 25.3147 from rounded band SNRs), updated filter wavelengths and 3-decimal difference uncertainties to match the v1.0.1 tables, clarified the 0.125 arcsec radius (no aperture correction) convention and both F356W single-exposure background ranges (8.59 nJy annulus gap and 8.40 nJy reference gap), added the independent 396-position sky-grid check and JADES Transient Survey II/III literature checks, replaced the diagnostic PNG with the regenerated v1.0.1 figure, and linked the v1.0.1 archive ([GitHub v1.0.1](https://github.com/waydelyle/jwst-abell2744-oa2-dropout-supernova/releases/tag/v1.0.1), commit `4db9a348abf0d94b8cee5829baebadf35ca5430b`; Zenodo v1.0.1 DOI `10.5281/zenodo.25802277`; Concept DOI `10.5281/zenodo.25767504`, superseding v1.0.0 DOI `10.5281/zenodo.25767505`).
