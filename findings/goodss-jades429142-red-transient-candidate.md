---
id: goodss-jades429142-red-transient-candidate
name: "GDS J033210.11-274920.7: High-Significance Archival Red Transient in JADES DR5 429142 (Provisional z ~ 4.06 Supernova Candidate)"
short_description: "Archival red transient (16.48s MAD) in GOODS-S JADES DR5 429142 (z ~ 4.06 complex; provisional SN candidate)"
claim: "An unreported archival high-significance red transient (GDS J033210.11-274920.7; RA 53.042143 deg, Dec -27.822406 deg) faded across six long-wavelength JWST NIRCam bands between Jan 2024 and Jan 2025 in PID 1287 (combined 6-band LW significance 16.48 sigma empirical MAD, 25.32 sigma quadrature, 11.78 sigma ordinary SD; F356W 13.26 sigma across 9 bright vs 3 faded individual exposures with zero overlap) within a likely z ~ 4.06 galaxy complex (JADES DR5 429142 at 0.024 arcsec, z_EAZY = 4.29; MUSE-Wide 158025115 at 0.244 arcsec, z_LyA = 4.0565 +/- 0.0035, confidence 2/3), framed as a provisional supernova candidate without transient spectroscopy."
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
  figure: "findings/assets/goodss-jades429142-red-transient-candidate/diagnostics_sed_exposures_host.png"
  figure_caption: "GDS J033210.11-274920.7 diagnostics: (A) 7-band 0.125 arcsec photometry comparing Jan 2024 bright, Jan 2025 faded, and difference fluxes; (B) all 9 Jan 2024 vs 3 Jan 2025 individual F356W Level-2 exposures showing complete separation; (C) Jan 2025 UV stack with F356W difference contours, JADES DR5 429142, and MUSE-Wide 158025115."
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
    value: "16.48s MAD / 25.32s quad"
    dim: "11.78s ordinary SD across F277W to F444W (0.125\" ap)"
  - label: "F356W exposures"
    value: "9 bright vs 3 faded"
    dim: "16.49-20.05 nJy (Jan 2024) vs 5.54-8.09 nJy (Jan 2025)"
  - label: "Host complex"
    value: "JADES DR5 429142 (0.024\")"
    dim: "z_EAZY = 4.29; UV stack peaks near ~25 mas and ~125 mas"
  - label: "MUSE-Wide LyA"
    value: "z = 4.0565 +/- 0.0035"
    dim: "ID 158025115 (0.244\"), conf 2/3, EW_0 = 169.91 +/- 84.17 A"
  - label: "X-ray & novelty"
    value: "0 TNS / 0 Skydex matches"
    dim: "Chandra 7 Ms nearest 23.193\"; DeCoursey+24 nearest 231.718\""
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
          [[1.989, 9.97], [2.762, 20], [2.996, 13.22], [3.362, 23.57], [3.568, 18.12], [4.082, 13.16], [4.421, 13.2]]
      - label: "Jan 2025 faded (0.125\" ap)"
        style: points
        points:
          [[1.989, 6.67], [2.762, 8.64], [2.996, 2.07], [3.362, 10.16], [3.568, 6.62], [4.082, 3.2], [4.421, 3.12]]
      - label: "Difference (2024 minus 2025)"
        style: points
        points:
          [[1.989, 3.3, 1.33], [2.762, 11.36, 0.99], [2.996, 11.15, 1.51], [3.362, 13.41, 1.4], [3.568, 11.5, 0.87], [4.082, 9.96, 1.29], [4.421, 10.08, 0.89]]
reproduce:
  command: "python3 findings/code/goodss-jades429142-red-transient-candidate/verify.py"
  files:
    - path: "findings/code/goodss-jades429142-red-transient-candidate/verify.py"
      label: "Standalone stdlib verifier for 6-band LW significance, F356W exposure separation, and catalog offsets"
    - path: "findings/code/goodss-jades429142-red-transient-candidate/jades429142_nircam_photometry.csv"
      label: "Seven-band 0.125 arcsec Jan 2024 vs Jan 2025 NIRCam photometry table"
  repo: null
  data_inputs: "Public STScI MAST JWST NIRCam Level-2 _cal.fits exposures and Level-3 _i2d.fits mosaics from PID 1287 (Jan 2024 bright visit o001 and Jan 2025 faded visit o003), JADES DR5 GOODS-S catalog (ID 429142), MUSE-Wide catalog (Kerutt et al., VizieR J/A+A/659/A183, ID 158025115), Chandra 7 Ms CDF-S catalog (VizieR J/ApJS/228/2), and DeCoursey et al. (arXiv:2406.05060)."
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (NIRCam PID 1287); ESO VLT/MUSE-Wide; NASA Chandra X-ray Observatory"
  measured_by: "Wayde Lyle (@waydelyle)"
  found_by: "Wayde Lyle (@waydelyle)"
data:
  survey: "JWST NIRCam GOODS-S multi-epoch imaging (PID 1287)"
  release: "Public STScI MAST Level-2 _cal.fits and Level-3 _i2d.fits products (Jan 2024 and Jan 2025)"
  usage_rules: "Public NASA/ESA/CSA STScI MAST archival observations; cite JWST PID 1287, JADES DR5, Kerutt et al. (J/A+A/659/A183), and Luo et al. (Chandra 7 Ms CDF-S)."
known_check:
  date: "2026-12-29"
  sources:
    - "IAU Transient Name Server (15 arcsec and 60 arcsec cones)"
    - "Skydex repository and open PRs"
    - "DeCoursey et al. (arXiv:2406.05060; 79 JADES transients + 4 marginal)"
    - "SIMBAD, NED, VizieR (B/sn, B/vsx, J/A+A/659/A183, J/ApJS/228/2), arXiv, Crossref, and Europe PMC"
  result: "Zero transient reports in TNS (0 within 15 arcsec and 60 arcsec), zero duplicates in Skydex, and nearest published JADES transient in DeCoursey et al. (arXiv:2406.05060) is 231.718 arcsec away. SIMBAD, NED, and VizieR list only the underlying galaxy complex (MUSE-Wide 158025115 at 0.244 arcsec and JADES DR5 429142 at 0.024 arcsec), with nearest Chandra 7 Ms X-ray source 23.193 arcsec away."
reported_to: "not yet"
---

## Plain-language summary
Repeated deep James Webb Space Telescope observations of the GOODS-South field reveal a bright infrared point of light inside a distant galaxy complex (JADES DR5 429142) in January 2024 that faded markedly by January 2025 across six long-wavelength filters. Because the transient has no spectrum and lies inside a clumpy likely z ~ 4.06 galaxy complex, it is classified as a high-significance archival red transient and provisional supernova candidate pending spectroscopic follow-up.

## Introduction
Multi-epoch JWST NIRCam observations in GOODS-South provide sensitive baselines for finding distant extragalactic transients beyond z ~ 2. At RA = 53.042143 deg, Dec = -27.822406 deg (GDS J033210.11-274920.7), PID 1287 observed the same field in seven overlapping NIRCam filters in January 2024 and January 2025, revealing a prominent red fading source coincident with the multi-component galaxy JADES DR5 429142 (0.024 arcsec offset, z_EAZY = 4.29) and adjacent to the Ly-alpha emitter MUSE-Wide 158025115 (0.244 arcsec offset; Kerutt et al., VizieR J/A+A/659/A183, z_LyA = 4.0565 +/- 0.0035, confidence 2/3, rest EW = 169.91 +/- 84.17 A).

## Methods
We measured 0.125 arcsec radius aperture photometry on public STScI MAST PID 1287 NIRCam mosaics across seven filters (F200W, F277W, F300M, F335M, F356W, F410M, and F444W) comparing January 2024 against January 2025, and audited all 12 individual Level-2 calibrated `_cal.fits` F356W exposures (`nrcalong`) to rule out cosmic rays, hot pixels, or mosaic artifacts. Combined long-wavelength significance was evaluated three ways: per-band quadrature, empirical blank-sky median absolute deviation (MAD), and ordinary blank-sky standard deviation (SD). Prior-art checks queried the Transient Name Server (15 arcsec and 60 arcsec cones), all merged Skydex findings and open PRs, the DeCoursey et al. (arXiv:2406.05060) JADES transient sample (79 transients plus 4 marginal), SIMBAD, NED, VizieR, arXiv, Crossref, and Europe PMC.

## Results
| Filter | Wavelength (um) | Jan 2024 (nJy) | Jan 2025 (nJy) | Difference (nJy) | Fade Significance |
|---|---:|---:|---:|---:|---:|
| F200W | 1.989 | 9.97 | 6.67 | +3.30 +/- 1.33 | 2.48 sigma |
| F277W | 2.762 | 20.00 | 8.64 | +11.36 +/- 0.99 | 11.43 sigma |
| F300M | 2.996 | 13.22 | 2.07 | +11.15 +/- 1.51 | 7.38 sigma |
| F335M | 3.362 | 23.57 | 10.16 | +13.41 +/- 1.40 | 9.58 sigma |
| F356W | 3.568 | 18.12 | 6.62 | +11.50 +/- 0.87 | 13.26 sigma |
| F410M | 4.082 | 13.16 | 3.20 | +9.96 +/- 1.29 | 7.73 sigma |
| F444W | 4.421 | 13.20 | 3.12 | +10.08 +/- 0.89 | 11.33 sigma |

Across all six long-wavelength NIRCam bands (F277W through F444W), the source faded cleanly with a combined significance of 25.32 sigma in quadrature, 16.48 sigma under empirical blank-sky MAD noise, and 11.78 sigma under ordinary blank-sky SD noise, accompanied by a 2.48 sigma fade in F200W. In F356W, all 9 individual January 2024 exposures span 16.49 to 20.05 nJy while all 3 January 2025 exposures span 5.54 to 8.09 nJy, yielding an 8.40 nJy non-overlapping gap that excludes single-frame detector artifacts. Novelty checks return 0 matches in TNS (15 arcsec cone), 0 duplicates in Skydex, and a nearest DeCoursey et al. (arXiv:2406.05060) JADES transient 231.718 arcsec away.

![GDS J033210.11-274920.7 multi-band photometry, F356W single-exposure consistency, and host field](findings/assets/goodss-jades429142-red-transient-candidate/diagnostics_sed_exposures_host.png)

## Discussion
Three substantive caveats require presenting GDS J033210.11-274920.7 as a provisional supernova candidate without spectroscopic classification. First, no spectrum of the transient exists, and the MUSE-Wide Ly-alpha redshift (z = 4.0565 +/- 0.0035 at 0.244 arcsec) carries confidence 2/3, leaving both exact subtype and spectroscopic host lock provisional. Second, the faded-epoch UV stack shows host emission peaks near roughly 25 mas and 125 mas from the transient position, so obscured nuclear or active galactic nucleus (AGN) variability cannot be excluded by astrometric position alone. Third, while the nearest Chandra 7 Ms CDF-S X-ray source lies 23.193 arcsec away, this non-detection provides an X-ray upper limit rather than a complete exclusion of heavily obscured low-luminosity AGN activity. Deep JWST NIRSpec spectroscopy of the JADES DR5 429142 host complex is the decisive test to confirm z = 4.06 and check for narrow-line AGN signatures.
