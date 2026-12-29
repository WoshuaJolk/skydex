---
id: roman-five-compact-red-f213-candidates
name: "Roman J033034.82-523417.2"
batch_count: 5
short_description: "Five diffraction-limited red F213 point-like galaxy/LRD candidates across 36.1 deg² of Roman P1061, P1020 & P1009"
claim: "Across 6,939 >=5-band F213+F158 NASA Roman Space Telescope WFI skycells (~36.1 deg² outside XMM-LSS spanning Programs 1061, 1020, and 1009), an explicit funnel isolates 5 unreported, optically blank (DES/Legacy/PS1-undetected), diffraction-limited compact red F213 point-like galaxy / Little Red Dot candidates (F213 = 22.06-23.23 AB, F158-F213 = +1.49 to +2.00, r50 = 0.154-0.166 arcsec, ellipticity 0.02-0.07, all >=0.04 sigma above the stellar aperture-concentration median). Every candidate is verified across 6 to 42 individual dithered Level-4 _wfi exposures (up to 4 detectors and 2,595 x 3,016 px span; 0 extended flags in F213), raw LZ4 float32 Level-3 ASDF shifted-sky null controls (z = 24.2 to 185.2 sigma, 0 NaNs, 0-1/300 exceedances), Gaia DR3 astrometric ties (<=16.5 mas), and 10-12 archival catalogs plus all 3,494 SkyDex findings (nearest 253 to 6,024 arcsec). Empirical M8-T6 brown dwarfs are rejected by delta-AICc = +136.9 to +500.2 for all five, while broadband photometry remains degenerate between V-shaped LRDs and compact Balmer-break quenched galaxies (requiring NIR spectroscopy)."
claim_type: new discovery
kind: galaxy
uat:
  - Active galactic nuclei
  - High-redshift galaxies
  - Supermassive black holes
  - Infrared galaxies
moving: false
discoverer: "Kevin (@kevingil)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/roman-five-compact-red-f213-candidates/crd1_before_des_rgb.webp"
      label: "CRD-1 Before: DES DR2 RGB (8″, N up, E left · blank optical sky)"
    - src: "findings/assets/roman-five-compact-red-f213-candidates/crd1_roman_f158.webp"
      label: "CRD-1 Roman F158 (25.00 AB · z=35.6σ · 14 L4 exp, 4 dets)"
    - src: "findings/assets/roman-five-compact-red-f213-candidates/crd1_roman_f213.webp"
      label: "CRD-1 Roman F213 (23.22 AB · F158−F213=+1.77 · z=62.8σ)"
    - src: "findings/assets/roman-five-compact-red-f213-candidates/crd2_roman_f213.webp"
      label: "CRD-2 P1020 F213 (22.83 AB · F158−F213=+2.00 · z=52.4σ)"
    - src: "findings/assets/roman-five-compact-red-f213-candidates/crd3_roman_f213.webp"
      label: "CRD-3 P1020 F213 (22.74 AB · F158−F213=+1.66 · 2 dets)"
    - src: "findings/assets/roman-five-compact-red-f213-candidates/crd4_roman_f213.webp"
      label: "CRD-4 P1020 F213 (23.12 AB · F158−F213=+1.53 · 2 dets)"
    - src: "findings/assets/roman-five-compact-red-f213-candidates/crd5_roman_f213.webp"
      label: "CRD-5 P1009 F213 (22.06 AB · F146−F213=+1.92 · z=185.2σ)"
  crosshair: true
  fov_arcsec: 8
  scale_label: "8″ field (all 5 are diffraction-limited F213 point sources, r50 = 0.154–0.166″)"
coords:
  ra_deg: 52.645090
  dec_deg: -52.571450
  epoch_mjd: 61340.5
identifiers:
  - "Roman J033034.82-523417.2"
  - "Roman J201848.69-294108.1"
  - "Roman J214354.28-383948.7"
  - "Roman J201915.22-294136.7"
  - "Roman J045649.25-561212.8"
summary_rows:
  - {label: "Search footprint", value: "6,939 skycells (~36.1 deg²)", dim: "Multi-program Roman WFI >=5-band F213+F158 outside XMM-LSS (P1061, P1020, P1009)"}
  - {label: "Red NIR break", value: "F158−F213 = +1.49 to +2.00", dim: "F213 = 22.06–23.23 AB · F146−F213 = +1.85 (CRD-1) & +1.92 (CRD-5)"}
  - {label: "F213 compactness", value: "r50 = 0.154–0.166″ (ell ≤ 0.07)", dim: "All 5 point-like (z_local = +0.04 to +3.49σ; pooled MAD 0.0092 across 762 stars)"}
  - {label: "L4 dither & ASDF", value: "6–42 L4 exp · ASDF 24–185σ", dim: "Up to 4 detectors (2,595×3,016 px) · 0 NaNs · 0–1/300 nulls · Gaia WCS ≤ 16.5 mas"}
  - {label: "SED & brown dwarfs", value: "BD rejected (ΔAICc +137..+500)", dim: "3/5 favor V-LRD, 2/5 favor quenched Balmer-break; NIR spectroscopy required"}
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-five-compact-red-f213-candidates/sed_plot.csv", "x": "wavelength_um", "y": ["flux_nJy"], "err": "err_nJy", "by": "object", "log": "xy"}
    mode: "scatter"
    x_label: "Observed wavelength (μm)"
    y_label: "Flux density (nJy)"
    x_log: true
    y_log: true
    series:
      - label: "CRD-1 (J033034.82-523417.2)"
        color: "#f43f5e"
        style: points
        points: [[0.62, 121.3, 6.8], [1.06, 165.1, 11.2], [1.464, 339.5, 16.8], [1.577, 364.1, 19.4], [2.125, 1862.2, 93.7]]
      - label: "CRD-2 (J201848.69-294108.1)"
        color: "#f97316"
        style: points
        points: [[0.62, 84.6, 18.0], [0.869, 113.2, 19.6], [1.06, 189.5, 23.7], [1.293, 278.5, 26.6], [1.577, 426.2, 33.8], [1.842, 1189.1, 68.8], [2.125, 2681.8, 146.6]]
      - label: "CRD-3 (J214354.28-383948.7)"
        color: "#eab308"
        style: points
        points: [[0.62, 63.6, 15.2], [1.06, 102.2, 20.3], [1.293, 148.7, 29.6], [1.577, 632.7, 58.0], [1.842, 1128.3, 99.8], [2.125, 2913.6, 205.5]]
      - label: "CRD-4 (J201915.22-294136.7)"
        color: "#22c55e"
        style: points
        points: [[0.62, 129.5, 25.2], [0.869, 100.2, 17.8], [1.06, 174.6, 23.8], [1.293, 248.7, 27.7], [1.577, 500.8, 37.8], [1.842, 803.9, 55.0], [2.125, 2045.6, 124.3]]
      - label: "CRD-5 (J045649.25-561212.8)"
        color: "#38bdf8"
        style: points
        points: [[0.869, 321.2, 45.9], [1.06, 464.8, 50.6], [1.293, 491.2, 34.6], [1.464, 929.0, 51.3], [1.577, 1380.5, 72.2], [1.842, 1917.9, 92.7], [2.125, 5430.3, 254.1]]
      - label: "RUBIES-BLAGN-1 (JWST z=3.103 ref)"
        color: "#a78bfa"
        style: points
        points: [[0.869, 49.1, 6.6], [1.06, 68.3, 9.5], [1.293, 108.6, 12.6], [1.464, 199.6, 20.2], [2.125, 1320.5, 132.9]]
reproduce:
  command: "python3 findings/code/roman-five-compact-red-f213-candidates/reproduce.py"
  data_inputs: "Public NASA Roman Space Telescope WFI Programs 1061, 1020, and 1009 Level-3 _coadd.asdf & Level-4 _cat.parquet products on AWS S3 stpubdata; DES DR2, DESI Legacy DR10, Pan-STARRS DR1, Gaia DR3, AllWISE, CatWISE2020, Milliquas v8, VISTA VHS DR5, 2MASS, 4XMM-DR13, and eROSITA eRASS1 via VizieR CfA and CDS HiPS2FITS."
  files:
    - {path: findings/code/roman-five-compact-red-f213-candidates/reproduce.py, label: "Reproduce summary metrics, pooled PSF MAD, L4 dithering, and AICc assertions"}
    - {path: findings/code/roman-five-compact-red-f213-candidates/catalog.csv, label: "Complete 5-candidate photometry, compactness, L4 dither, ASDF null, WCS & AICc table"}
    - {path: findings/code/roman-five-compact-red-f213-candidates/sed_plot.csv, label: "Observed multi-band flux densities (nJy) for all 5 candidates + RUBIES-BLAGN-1 reference"}
    - {path: findings/code/roman-five-compact-red-f213-candidates/l4_exposures.csv, label: "All 77 individual Level-4 _wfi exposure detections across F213/F184/F158/F146"}
    - {path: findings/code/roman-five-compact-red-f213-candidates/results.json, label: "Machine-readable per-band catalogs, Gaia WCS ties, and AICc SED fit grids"}
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (WFI Programs 1061, 1020, 1009); DES DR2; Legacy Survey DR10; Pan-STARRS DR1; ESA Gaia DR3"
  measured_by: "Kevin (@kevingil)"
  found_by: "Kevin (@kevingil), multi-program Roman F213 compact-red sweep"
data:
  survey: "NASA Roman Space Telescope WFI (Programs 1061, 1020, 1009)"
  release: "STScI MAST / AWS S3 stpubdata public Level-3 _coadd.asdf & Level-4 _cat.parquet (Oct–Dec 2026)"
  usage_rules: "All NASA Roman, DES DR2, Legacy DR10, Pan-STARRS, Gaia DR3, WISE, VHS, 4XMM, and eRASS1 data are public open-access archives."
known_check:
  date: "2026-12-29"
  sources: ["SkyDex (all 3,494 findings, HEAD a72d683, including #5276 & #5352 in XMM-LSS)", "Gaia DR3 (3 arcsec)", "AllWISE & CatWISE2020 (6 arcsec)", "Milliquas v8 (5 arcsec)", "DES DR2 & Pan-STARRS DR1 & Legacy DR10 (3 arcsec + cutouts)", "VISTA VHS DR5 (3 arcsec)", "2MASS (5 arcsec)", "4XMM-DR13 (8 arcsec)", "eROSITA eRASS1 (15 arcsec)"]
  result: "0/5 candidates have any counterpart in SkyDex (nearest 253 to 6,024 arcsec; all 5 lie completely outside XMM-LSS / Ma+2026), Gaia DR3, Milliquas v8, DES DR2, PS1, VHS, 2MASS, 4XMM-DR13, or eRASS1. Nearest WISE entries for CRD-3 (CatWISE 4.35 arcsec SW) and CRD-4 (AllWISE 3.09 arcsec W) correspond to distinct adjacent galaxies visible in the Roman F213 cutouts."
---

## Summary

Searching **6,939** multi-band (`>= 5` filters including `F213 + F158`) public NASA Roman Space Telescope WFI skycells (`~36.1 deg²` completely outside XMM-LSS across Programs `1061`, `1020`, and `1009`), we isolated **five** unreported, optically blank, diffraction-limited compact red `2.13 μm` point-like galaxy / Little Red Dot (LRD) candidates (`F213 = 22.06–23.23 AB`, `F158 - F213 = +1.49` to `+2.00`, Galactic latitude $|b| = 31^\circ	ext{--}51^\circ$). All five are undetected in deep archival optical imaging (DES DR2, Legacy DR10, or Pan-STARRS DR1), have stellar half-light radii (`r50 = 0.154–0.166″`, ellipticity `0.02–0.07`), and strongly reject Galactic brown dwarfs while requiring near-infrared spectroscopy to distinguish V-shaped broad-line AGN (LRDs) from compact Balmer-break quenched galaxies.

## Selection Funnel & Forensic Verification

Starting from `802` red `F213` sources (`F158 - F213 >= +1.45`, $|b| >= 25^\circ$, `> 30″` from prior SkyDex entries), requiring smooth monotonic `>= 5`-band optical-to-NIR SEDs leaves `55` candidates. Enforcing interior skycell positions, `aper02/aper04` aperture concentration `z >= -2.5σ` relative to local `19–23 mag` field stars, physical PSF half-light radius (`0.12″ <= r50 <= 0.18″`, eliminating sub-PSF hot pixels/spikes), and multi-exposure Level-4 `_wfi` dithering yields **five** verified candidates (`77` total L4 detections across `F213/F184/F158/F146`, `0` extended flags in `F213`).

| ID | Designation (PID) | Bands | F158 / F213 | F158−F213 | `r50` / `ell` | $z_c$ (loc / pool) | L4 Exp (Dets, Span px) | ASDF `F213` $z$ (Nulls) | Best AICc ($\Delta\mathrm{AICc}_{m BD}$) |
|---|---|---:|---|---:|---|---|---|---:|---|
| **CRD-1** | `J033034.82-523417.2` (1061) | 5B | 25.00 / 23.22 | **+1.77** | 0.155″ / 0.07 | +1.75 / +1.81σ | 42 (4 dets, 2595×3016) | **62.8σ** (1/300) | `v_lrd` (+500.2) |
| **CRD-2** | `J201848.69-294108.1` (1020) | 7B | 24.83 / 22.83 | **+2.00** | 0.155″ / 0.06 | +0.31 / +0.26σ | 7 (`wfi03`, 1888×2013) | **52.4σ** (0/300) | `quenched` (+265.7) |
| **CRD-3** | `J214354.28-383948.7` (1020) | 6B | 24.40 / 22.74 | **+1.66** | 0.154″ / 0.05 | +1.34 / +3.26σ | 6 (2 dets, 1400×2235) | **24.2σ** (1/300) | `v_lrd` (+153.6) |
| **CRD-4** | `J201915.22-294136.7` (1020) | 7B | 24.65 / 23.12 | **+1.53** | 0.155″ / 0.06 | +3.49 / +3.38σ | 6 (2 dets, 2604×920) | **34.4σ** (0/300) | `v_lrd` (+136.9) |
| **CRD-5** | `J045649.25-561212.8` (1009) | 7B | 23.55 / 22.06 | **+1.49** | 0.166″ / 0.02 | +0.04 / +0.04σ | 16 (`wfi01`, 26×80) | **185.2σ** (0/300) | `quenched` (+260.5) |

Raw LZ4-decompressed `float32` Level-3 `F213` `_coadd.asdf` arrays confirm `0` NaN pixels in the `5×5` core and `z = 24.2–185.2σ` (`0–1/300` shifted-sky null exceedances) for all five; `F158` coadds independently confirm `CRD-1` (`35.6σ`), `CRD-2` (`21.4σ`), `CRD-4` (`18.8σ`), and `CRD-5` (`54.5σ`). Proper-motion-propagated Gaia DR3 astrometric ties across `9–59` field stars per skycell are `<= 16.5 mas` (`<= 0.30 px`). Positive $z_c$ values for `CRD-3` and `CRD-4` reflect slightly tighter concentration than the `762`-star pooled median (`MAD = 0.0092`), confirming strict point-source morphology.

## SED Modeling & Limitations

Fitting `5–7`-band Roman photometry (`0.05 mag` systematic floor) under small-sample `AICc` strongly rejects empirical `M8–T6` brown dwarfs for every candidate (`ΔAICc = +136.9` to `+500.2`), because late-type dwarfs exhibit flat or blue `F158 - F213 <= +0.4` colors rather than `+1.5` to `+2.0 mag` rises. Consistent with XMM-LSS LRD studies (e.g. `RUBIES-BLAGN-1`), broadband `0.6–2.1 μm` photometry alone cannot decisively separate V-shaped obscured AGN (`CRD-1, CRD-3, CRD-4`, best $z_{m phot} pprox 2.2	ext{--}2.6$) from compact Balmer-break quenched galaxies (`CRD-2, CRD-5`, $z_{m phot} pprox 3.9	ext{--}5.1$) without mid-IR `3–5 μm` detections or NIR spectroscopy targeting broad `Hα/Hβ` emission.
