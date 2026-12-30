---
id: jwst-primer-jw1837a
name: "JW1837A"
short_description: "Faint moving Solar System body in eight JWST NIRCam bands with within-exposure trailing and a 3-micron drop"
claim: "An unlisted moving Solar System object (JW1837A, F150W AB 26.22) detected across eight sequential short-wave (F090W to F200W, S/N 21.5 to 37.2) and simultaneous long-wave (F277W S/N 12.7, F356W S/N 8.0) JWST NIRCam exposures over 1.23 hours in PRIMER-UDS (GO 1837, 2023-01-16). It moves at 0.9367 +/- 0.0028 arcsec/hr along PA 350.44 +/- 0.17 deg (4.85 mas short-wave RMS), exhibits within-exposure trailing along that motion vector (delta chi2 = 100.9 over a static point source and 365.3 over a perpendicular trail), and fades by 1.0 to 1.5 mag from 1.50 um to 2.77-3.56 um. The single-visit 1.23-hour arc does not fix distance uniquely (bound orbits span 0.93 to 60.9 au; e < 0.1 from 15.7 to 48.8 au)."
claim_type: candidate-detection
kind: moving-object-tracklet
uat:
  - Small Solar System bodies
  - Trans-Neptunian objects
  - Centaur group
moving: true
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), and Mithil Salunkhe (@mithils3), with Gemini (Google) and Claude (Anthropic)"
discovered_date: "2026-12-30"
viewer: figure
images:
  cutouts:
    - src: findings/assets/jwst-primer-jw1837a/sw1_f090w.webp
      label: "JW1837A · JWST NIRCam F090W, 2023-01-16 05:06 UTC (S/N 13.1, cosmic-ray hit on source)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-primer-jw1837a/sw2_f090w.webp
      label: "JW1837A · JWST NIRCam F090W, 2023-01-16 05:15 UTC (S/N 21.6)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-primer-jw1837a/sw3_f115w.webp
      label: "JW1837A · JWST NIRCam F115W, 2023-01-16 05:27 UTC (S/N 19.9)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-primer-jw1837a/sw4_f115w.webp
      label: "JW1837A · JWST NIRCam F115W, 2023-01-16 05:36 UTC (S/N 17.6)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-primer-jw1837a/sw5_f150w.webp
      label: "JW1837A · JWST NIRCam F150W, 2023-01-16 05:49 UTC (S/N 30.6)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-primer-jw1837a/sw6_f150w.webp
      label: "JW1837A · JWST NIRCam F150W, 2023-01-16 05:58 UTC (S/N 21.6)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-primer-jw1837a/sw7_f200w.webp
      label: "JW1837A · JWST NIRCam F200W, 2023-01-16 06:11 UTC (S/N 18.3)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-primer-jw1837a/sw8_f200w.webp
      label: "JW1837A · JWST NIRCam F200W, 2023-01-16 06:20 UTC (S/N 20.0)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-primer-jw1837a/lw1_f277w.webp
      label: "JW1837A · JWST NIRCam F277W, 2023-01-16 05:06 UTC (S/N 9.8, simultaneous LW)"
      crosshair: [0.5, 0.5]
    - src: findings/assets/jwst-primer-jw1837a/lw4_f356w.webp
      label: "JW1837A · JWST NIRCam F356W, 2023-01-16 05:36 UTC (S/N 6.9, simultaneous LW)"
      crosshair: [0.5, 0.5]
  fov_arcsec: 2.0
  scale_label: '0.5"'
  figure: findings/assets/jwst-primer-jw1837a/figure.webp
  figure_caption: "Static-sky-subtracted JWST NIRCam cutouts centered on JW1837A on 2023-01-16 (north up, east left, 0.5 arcsec bar). Rows 1-2: eight short-wave exposures (F090W to F200W, 1.23 h); a static background galaxy drifts southward at upper left as JW1837A moves north-northwest. Row 3: paired short-wave coadds (S/N 21.5 to 37.2). Row 4: simultaneous long-wave coadds in F277W (S/N 12.7), F356W (S/N 8.0), F410M (S/N 2.5), and F444W (S/N 3.5)."
coords:
  ra_deg: 34.50783803
  dec_deg: -5.25422953
  epoch_mjd: 59960.23836983
identifiers: ["JW1837A"]
summary_rows:
  - label: sky motion
    value: "0.9367 +/- 0.0028 arcsec/hr at PA 350.44 +/- 0.17 deg"
    dim: "8 short-wave epochs over 1.2347 h, 4.85 mas RMS (9.75 mas with 4 long-wave epochs)"
  - label: short-wave brightness (0.9 to 2.0 um)
    value: "F150W AB 26.22 +/- 0.03 (S/N 37.2)"
    dim: "F090W 26.33 (clean frame 2), F115W 26.45, F200W 26.39"
  - label: long-wave drop (2.7 to 4.4 um)
    value: "F277W AB 27.25 (S/N 12.7), F356W AB 27.71 (S/N 8.0)"
    dim: "1.0 to 1.5 mag fainter than F150W; F410M (S/N 2.5) and F444W (S/N 3.5) are marginal"
  - label: within-exposure trailing
    value: "delta chi2 = 100.9 vs point source, 365.3 vs perpendicular trail"
    dim: "418.7 s exposures trail by ~0.11 arcsec (~3.5 SW px) along PA 350 deg"
  - label: distance constraint
    value: "not fixed (single 1.23-hour visit)"
    dim: "bound orbits (e < 1) span 0.93 to 60.9 au; e < 0.1 spans 15.7 to 48.8 au"
reproduce:
  command: python3 findings/code/jwst-primer-jw1837a/verify.py
  files:
    - path: findings/code/jwst-primer-jw1837a/verify.py
      label: Reproduces astrometry, ADES PSV consistency, eight-band photometry, and orbit distance bounds
    - path: findings/code/jwst-primer-jw1837a/objects.csv
      label: Summary astrometry, eight-band AB magnitudes, and orbit distance intervals
    - path: findings/code/jwst-primer-jw1837a/astrometry.csv
      label: Eight short-wave and four long-wave Gaia-tied positions with JWST state vectors
    - path: findings/code/jwst-primer-jw1837a/photometry.csv
      label: Per-frame fluxes (nJy) across all eight NIRCam filters
    - path: findings/code/jwst-primer-jw1837a/astrometry.psv
      label: ADES PSV file for the eight short-wave epochs (observatory code 274)
  repo: null
  data_inputs: "Public JWST NIRCam calibrated exposures from GO 1837 (PRIMER-UDS, observation 001, visit 001, 2023-01-16, detectors nrca4 and nrcalong) at MAST"
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope, NIRCam, GO 1837 (PRIMER, PI J. Dunlop)"
  measured_by: "Wentao Li, Samir Mohammad, and Mithil Salunkhe, on public MAST calibrated exposures tied to Gaia DR3"
  found_by: "Wentao Li, Samir Mohammad, and Mithil Salunkhe, equal credit, with Gemini (Google) and Claude (Anthropic)"
data:
  survey: JWST NIRCam GO 1837 (PRIMER-UDS)
  release: "MAST public calibrated exposures (_cal.fits), 16 January 2023"
  usage_rules: Public data without exclusive access
known_check:
  date: "2026-12-30"
  sources:
    - "IMCCE SkyBoT cone search at 2023-01-16 05:43 UTC (observers 274 and 500, radii up to 1800 arcsec)"
    - "Full MPCORB catalog (1,604,187 objects propagated from JWST; 17 neighbors checked in JPL SBIdent and Horizons)"
    - "Full Minor Planet Center Isolated Tracklet File (8,934,787 lines; 37,089 January 2023 rows)"
    - "Skydex main branch and open pull requests (3,585 entries checked by orbit propagation and position matching)"
    - "Literature check of PRIMER data release (arXiv 2612.27221) and public JWST TNO searches (arXiv 2609.27140, 2609.09044)"
  result: "Zero matches in any checked catalog or paper. Nearest MPCORB body is (36592) 2000 QN132 at 261.3 arcsec, nearest SkyBoT body is 423.0 arcsec away, nearest ITF January 2023 row is 55,315 arcsec away, and nearest Skydex propagated orbit is 3,187 arcsec away."
reported_to: "Not submitted to the Minor Planet Center (single-visit 1.23-hour archival JWST arc; ADES PSV included in code bundle)"
---

## Summary
In archival JWST NIRCam images of PRIMER-UDS (GO 1837, 16 January 2023), we found an unlisted faint Solar System object (`JW1837A`, `F150W AB 26.22`) moving smoothly across eight sequential `418.7 s` exposures over `1.2347` hours (`05:06:15` to `06:20:20 UTC`). It is detected cleanly in six NIRCam bands (`0.9` to `3.6 um`), shows within-exposure trailing aligned along its exact motion vector, and fades by `1.0 to 1.5 mag` beyond `2.7 um`. Because no other archival JWST or Hubble epoch covers its path, distance remains unconstrained by the single visit (bound orbits `0.93 to 60.9 au`; `e < 0.1` orbits `15.7 to 48.8 au`).

## Astrometry and within-exposure trailing
Static-sky-subtracted cutouts from `nrca4` (short wave) and `nrcalong` (long wave) were tied to Gaia DR3 and measured with empirical field-star PSFs. Across all eight short-wave exposures, `JW1837A` moves at `0.9367 +/- 0.0028 arcsec/hr` along `PA 350.44 +/- 0.17 deg` with `4.85 mas` residual RMS (`9.75 mas` including the four secure long-wave detections in `F277W` and `F356W`).

During each `418.7 s` exposure, `0.9367 arcsec/hr` produces a `0.109 arcsec` (`~3.5` short-wave pixel) trail. A motion-trailed PSF fit beats a static point source by `delta chi2 = 100.9` and a perpendicular trail by `delta chi2 = 365.3` (`reduced chi2 = 1.59`), with fitted length `0.8x` expected, angle within `5 to 10 deg` of `PA 350.44 deg`, and cross-track width `1.00 to 1.025x` field stars. This confirms genuine motion inside single exposures and rules out artifacts or chance alignments.

## Eight-band NIRCam photometry
`JW1837A` is nearly flat from `0.9` to `2.0 um` and drops steeply past `2.7 um`. Frame 1 in `F090W` has a cosmic-ray jump-detection cluster on the source (`S/N 13.0`), so `F090W` uses clean frame 2 (`AB 26.325`; including frame 1 gives `26.561`). `F410M` and `F444W` are marginal (`S/N 2.5` and `3.5`).

| Band | Frames | Flux (nJy) | AB mag | S/N |
|---|---:|---:|---:|---:|
| F090W | 1 | 107.1 +/- 5.0 | 26.325 +/- 0.050 | 21.5 |
| F115W | 2 | 95.1 +/- 3.6 | 26.455 +/- 0.041 | 26.7 |
| F150W | 2 | 117.6 +/- 3.2 | 26.224 +/- 0.029 | 37.2 |
| F200W | 2 | 100.5 +/- 3.7 | 26.394 +/- 0.040 | 27.0 |
| F277W | 2 | 45.5 +/- 3.6 | 27.254 +/- 0.086 | 12.7 |
| F356W | 2 | 29.9 +/- 3.7 | 27.709 +/- 0.136 | 8.0 |
| F410M | 2 | 20.4 +/- 8.3 | 28.125 +/- 0.440 | 2.5 |
| F444W | 2 | 18.6 +/- 5.4 | 28.227 +/- 0.313 | 3.5 |

The `1.03 +/- 0.09 mag` drop from `F150W` to `F277W` and `1.48 +/- 0.14 mag` drop to `F356W` match the `3-micron` water-ice absorption common on outer Solar System surfaces.

## Orbit bounds and archival clearance
Using JWST's barycentric state vector, bound (`e < 1`) orbits span observer distances `0.93 to 60.9 au` (plus a narrow solution below `0.5 au`), low-eccentricity (`e < 0.1`) orbits span `15.7 to 48.8 au`, and `e < 0.05` splits into `19.2 to 27.7 au` and `45.3 to 47.6 au` (`verify.py` gives `62.0 au` bound and `15.4 to 49.8 au` for `e < 0.1`). Checking `150` JWST visit-instrument groups across `36` PRIMER-UDS dates and `31` HST observations within `60` days returned zero additional overlapping epochs. SkyBoT, full MPCORB (`1,604,187` objects), full MPC ITF (`8,934,787` lines), Skydex (`3,585` merged and open entries), and PRIMER/JWST TNO papers (`arXiv 2612.27221`, `2609.27140`, `2609.09044`) returned zero matches (NASA ADS was not queried directly).
