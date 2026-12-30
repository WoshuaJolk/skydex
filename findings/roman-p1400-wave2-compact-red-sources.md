---
id: roman-p1400-wave2-compact-red-sources
name: "W2-LRD-02 (Roman P1400 Wave 2 Compact Red Sources)"
batch_count: 11
short_description: "11 pixel-verified compact red galaxy/LRD candidates and TNO audit across 60 Roman Program 1400 skycells"
claim: "Across 60 edge-connected strictly-dithered (>=350 s) NASA Roman Program 1400 XMM-LSS skycells (0.3225 deg^2 grid area, 568 catalogs, 132,285 grouped sources), subpixel-centroided ASDF pixel verification isolates 11 compact extreme-red photometric candidates (9 new Wave 2 + 2 Wave 1 controls; 6 compact in both F146 and F213, 5 compact in F213 / resolved in F146; raw yield 34.1 +13.7/-10.1 per deg^2) while rejecting 1 +7.97-sigma F213 profile anomaly (W2-LRD-01), and a parallel moving-object audit recovers 2 published Skydex TNOs (R1400-S027, R1400-K003) with 0 unmatched survivors and 0 velocity-flipped null false positives."
claim_type: new discovery
kind: galaxy
uat:
  - High-redshift galaxies
  - Infrared galaxies
  - Trans-Neptunian objects
moving: false
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 12
  survey: legacy
  blink_surveys:
    - legacy
    - ps1
    - unwise
  scale_label: '2" (W2-LRD-02 field)'
coords:
  ra_deg: 34.843402
  dec_deg: -3.824250
  epoch_mjd: 61399.5
identifiers:
  - "W2-LRD-02"
  - "W2-LRD-03"
  - "W2-LRD-04"
  - "W2-LRD-05"
  - "W2-LRD-06"
  - "W2-LRD-07"
  - "W2-LRD-08"
  - "W2-LRD-09"
  - "W2-LRD-10"
  - "W2-LRD-11"
  - "W2-LRD-12"
  - "doi:10.5281/zenodo.25755605"
summary_rows:
  - label: survey area
    value: "60 skycells (0.3225 deg^2)"
    dim: "568 dithered catalogs (>=350 s) · 132,285 grouped sources"
  - label: compact red yield
    value: "11 retained (9 new + 2 W1)"
    dim: "6 compact F146+F213 · 5 compact F213 only · 1 rejected (+7.97s)"
  - label: dual-cut subsample
    value: "9 sources > +1.30 mag"
    dim: "F146-F213 in both Kron and 0.30\" aperture (27.9 / deg^2)"
  - label: Track 1 TNO audit
    value: "2 Skydex TNOs recovered"
    dim: "R1400-S027 & R1400-K003 · 0 unmatched · 0 null survivors"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-p1400-wave2-compact-red-sources/wave2_lrd_chart.csv", "x": "f213_z_clean", "y": ["ap030_f146_f213"], "by": "pixel_class"}
    mode: "scatter"
    x_label: "F213 compactness z-score vs clean stars"
    y_label: "0.30 arcsec aperture F146 - F213 color (mag)"
    series:
      - label: "Rejected +7.97s F213 anomaly (1)"
        style: points
        points:
          [[7.97, 3.355]]
      - label: "Compact in F146 and F213 (6)"
        style: points
        points:
          [[-0.43, 1.67], [-0.04, 1.839], [0.43, 1.419], [1.27, 1.492], [0.06, 1.369], [-0.41, 1.015]]
      - label: "Compact F213, resolved F146 (5)"
        style: points
        points:
          [[-1.44, 1.511], [-0.82, 1.529], [-2.59, 1.497], [0.48, 1.611], [0.01, 1.199]]
reproduce:
  command: "python3 scripts/10_unified_final_rebuild.py (in external repository)"
  files:
    - path: findings/code/roman-p1400-wave2-compact-red-sources/wave2_lrd_chart.csv
      label: F213 compactness z-scores and 0.30-arcsec F146-F213 colors for all 12 pixel-audited candidates
    - path: findings/code/roman-p1400-wave2-compact-red-sources/wave2_lrd_master_table.csv
      label: Complete 5-band Kron and 0.30-arcsec aperture photometry, PSF compactness z-scores, and archival audit
    - path: findings/code/roman-p1400-wave2-compact-red-sources/wave2_clean_psf_controls.csv
      label: Per-skycell clean bright stellar PSF compactness controls in F146 and F213
    - path: findings/code/roman-p1400-wave2-compact-red-sources/track1_null_control.json
      label: Velocity-sign-flipped moving-object null control and fast-mover search summary
  repo: "https://github.com/rpinho/space/tree/main/roman_program1400_wave2_2026"
  data_inputs: "STScI MAST NASA Roman WFI Program 1400 (60 skycells in XMM-LSS 035m03, 568 dithered *_cat.parquet catalogs, 30 calibrated *_coadd.asdf images, romancal 1.2.0)."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (WFI Program 1400, PI Thomas Barclay)"
  measured_by: "Ricardo Pinho (@rpinho), with AI-assisted coding and dual blind cross-lab verification"
  found_by: "Ricardo Pinho (@rpinho)"
data:
  survey: "NASA Roman WFI High-Latitude Wide-Area Survey (Program 1400, XMM-LSS)"
  release: "MAST Program 1400 public release (December 2026, romancal 1.2.0)"
  usage_rules: "Public NASA/STScI MAST archival data"
known_check:
  date: "2026-12-29"
  sources:
    - "MAST Gaia DR3"
    - "MAST CAOM JWST/HST footprints"
    - "Pan-STARRS DR2 (6/12 clear, 6/12 query failures)"
    - "Skydex objects.csv (245 rows for Track 1 TNO cross-check)"
    - "Wave 1 baseline (DOI 10.5281/zenodo.25735908)"
  result: "0/11 retained compact red candidates appear in Gaia DR3 or MAST CAOM JWST/HST footprints (rejected W2-LRD-01 has 7 HST overlaps). W2-LRD-03 and W2-LRD-10 are Wave 1 positive controls. SIMBAD TAP failed on 12/12 queries and Pan-STARRS DR2 failed on 6/12, so archival novelty awaits full VIDEO/SERVS/HSC/XMM cross-matching. Track 1 recovered 2/4 overlapping Skydex TNOs (R1400-S027, R1400-K003) and 0 unmatched tracklets."
reported_to: "Zenodo, DOI 10.5281/zenodo.25755605"
---

## Plain-language summary
Scaling our NASA Roman Space Telescope XMM-LSS audit 10x to 60 skycells (132,285 grouped objects), we verified 11 compact, extremely red infrared sources directly on calibrated pixels while catching and rejecting a sharp detector anomaly that survived catalog cuts. In parallel, a multi-epoch moving-object audit across the same 568 dithered catalogs independently recovered two published Skydex Kuiper Belt objects with zero false survivors in a velocity-flipped null control.

## Introduction
Wide-field Roman `F146` and `F213` imaging efficiently selects compact extreme-red sources (dusty high-redshift galaxies, reddened AGN, and Little Red Dot candidates) while tracking slow outer Solar System bodies across multi-day visits. Following our 6-skycell Wave 1 audit (DOI `10.5281/zenodo.25735908`), we scaled to 60 strictly-dithered (`exposure_time >= 350 s`) skycells (`0.3225 deg^2`) to test pixel-level artifact rejection and areal yields.

## Methods
From 1,284,126 clean interior catalog rows (`SNR >= 6`, `warning_flags == 0`), 0.25" clustering yielded 132,285 `>= 4`-row groups. Compact red cuts (`ext_frac < 0.35`, `fwhm_med < 0.40"`, `SNR_F213 >= 15`, `F146 - F213 > 1.3` Kron, `>= 2` visits per band) returned 12 candidates across 10 skycells. All 12 candidates and local clean bright stars (`20.5 < mag < 23.0`) were remeasured identically on 30 calibrated ASDF coadds (`14.82 GB`) using subpixel-centroided, 8x-oversampled circular apertures (`r = 0.15"`, `0.30"`, `0.40"`). Track 1 searched 27,392 compact retrograde orphans and 36,440 fast orphans against a velocity-sign-flipped null control (`+v_ra in [+0.4, +4.0]"/h`).

## Results
Pixel verification rejects `W2-LRD-01` (`C_F213 = 0.932`, `+7.97 sigma` sharper than clean `F213` stars) and retains 11 candidates (`|z_F213| <= 2.59 sigma`; 9 new Wave 2 + 2 Wave 1 controls `W2-LRD-03`/`10`), split into 6 `COMPACT_BOTH_BANDS` (`|z_F146| <= 3.0`) and 5 `COMPACT_F213_RESOLVED_F146` (`z_F146 = -3.06` to `-9.26`). Nine exceed `F146 - F213 > +1.30` in both Kron and `0.30"` apertures (`27.9 +12.7/-9.1 per deg^2`, or `34.1 +13.7/-10.1 per deg^2` for all 11):

| Lead IDs | Pixel Class | `F146-F213` (`0.30"`) | `F087-F146` (`0.30"`) | `z_F213` / `z_F146` |
|---|---|---:|---:|---|
| `W2-LRD-02` | `COMPACT_BOTH_BANDS` | +1.67 | +0.17 | `-0.43s` / `+0.70s` |
| `W2-LRD-03` (W1) | `COMPACT_BOTH_BANDS` | +1.84 | +1.22 | `-0.04s` / `-2.09s` |
| `W2-LRD-04` | `COMPACT_F213_RESOLVED_F146` | +1.51 | `>+2.14` (`3s`) | `-1.44s` / `-3.06s` |
| `W2-LRD-09` | `COMPACT_BOTH_BANDS` | +1.49 | +0.47 | `+1.27s` / `+0.68s` |
| `W2-LRD-01` (Rej) | `REJECTED_ANOMALOUS_F213` | +3.35 | -0.24 | `+7.97s` / `-1.33s` |

Track 1 independently recovered 2 of 4 overlapping Skydex TNOs (`R1400-S027` at `0.0129"` RMS and `R1400-K003`/`XMM35B` across an `82.53 h` 4-pass arc including `F213`), 0 unmatched tracklets, 0 fast tracklets, and 0/6 velocity-flipped null survivors.

## Discussion
Broadband Roman photometry alone cannot separate Little Red Dots from compact dusty or quenched galaxies (`9/11` retained sources are red across `0.87-2.13 um`, with only `W2-LRD-02` and `W2-LRD-09` showing flat/mildly red short-wavelength slopes). Two overlapping faint Skydex TNOs (`R1400-S033`, `R1400-S024`, `26.5-26.7 mag`) were not recovered by our single-catalog orphan cuts, and SIMBAD/Pan-STARRS had query timeouts. Cross-matching against VISTA VIDEO, Spitzer SERVS, HSC-DR3, and XMM-Newton plus near-IR spectroscopy is the decisive next test.
