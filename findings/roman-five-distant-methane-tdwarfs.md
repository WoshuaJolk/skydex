---
id: roman-five-distant-methane-tdwarfs
name: "Roman J092225.08+264816.6"
batch_count: 5
short_description: "Five distant ultracool T4–T6 methane brown dwarfs (150–276 pc) with deep 1.84 μm H2O+CH4 troughs in Roman"
claim: "Across 5,335 five-to-eight band public NASA Roman Space Telescope WFI skycells (Programs 1020, 1089, and 1009; |b| = 38 to 58 deg), a multi-band methane-absorption funnel isolates 5 unreported, optically blank (DES/Legacy-undetected) ultracool T4-T6 brown dwarfs (F129 = 22.36-23.05 AB, photometric distances ~150-276 pc, Teff ~ 950-1,150 K). Every candidate displays the unmistakable substellar molecular spectrum: a sharp 1.29 um J-band peak (Y-J = +0.42 to +0.64), blue CH4 J-H absorption (F129-F158 = -0.37 to -0.47), a deep 1.84 um H2O+CH4 absorption trough (F129-F184 = -1.08 to -1.95 mag), and K-band recovery (F184-F213 = +0.42 to +1.02 mag), rejecting power-law galaxies/quasars by delta-AICc = +74.5 to +384.8 and blackbodies by delta-AICc = +65.8 to +268.2. All five are strictly point-like (r50 = 0.108-0.114 arcsec, ellipticity 0.03-0.09), verified across 48 individual dithered Level-4 _wfi exposures (up to 21 exposures across 2 detectors, 0 extended flags), raw LZ4 float32 Level-3 F129/F184 ASDF null controls (F129 z = 42.2 to 140.4 sigma collapsing to F184 z = 11.0 to 26.5 sigma, 0 NaNs), and absent from Gaia DR3, 2MASS, AllWISE/CatWISE, VHS, DES, Legacy/PS1, SDSS, and all 3,496 SkyDex findings."
claim_type: new discovery
kind: brown dwarf
uat:
  - Brown dwarfs
  - T dwarfs
  - Substellar companion stars
  - Milky Way disk
moving: false
discoverer: "Kevin (@kevingil)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/roman-five-distant-methane-tdwarfs/td1_before_legacy.webp"
      label: "TD-1 Before: Legacy DR10 RGB (8″, N up, E left · blank optical sky)"
    - src: "findings/assets/roman-five-distant-methane-tdwarfs/td1_roman_f129.webp"
      label: "TD-1 Roman F129 J-Peak (22.89 AB · z=140.4σ · T5 ~262 pc)"
    - src: "findings/assets/roman-five-distant-methane-tdwarfs/td1_roman_f184.webp"
      label: "TD-1 Roman F184 H2O+CH4 Dip (24.33 AB · −1.44m collapse · z=23.2σ)"
    - src: "findings/assets/roman-five-distant-methane-tdwarfs/td2_roman_f129.webp"
      label: "TD-2 P1089 F129 (22.50 AB · T4 ~274 pc · 21 L4 exp, 2 dets)"
    - src: "findings/assets/roman-five-distant-methane-tdwarfs/td3_roman_f129.webp"
      label: "TD-3 P1009 F129 (22.36 AB · T6 ~150 pc · −1.95m F184 dip)"
    - src: "findings/assets/roman-five-distant-methane-tdwarfs/td4_roman_f129.webp"
      label: "TD-4 P1020 F129 (22.85 AB · T5 ~245 pc · −1.08m F184 dip)"
    - src: "findings/assets/roman-five-distant-methane-tdwarfs/td5_roman_f129.webp"
      label: "TD-5 P1020 F129 (23.05 AB · T5 ~276 pc · 2 skycells)"
  crosshair: true
  fov_arcsec: 8
  scale_label: "8″ field (point-like substellar sources, r50 = 0.108–0.114″; sharp F184 CH4/H2O drop)"
coords:
  ra_deg: 140.604482
  dec_deg: 26.804618
  epoch_mjd: 61378.5
identifiers:
  - "Roman J092225.08+264816.6"
  - "Roman J034319.18-470552.4"
  - "Roman J045632.57-571414.2"
  - "Roman J212817.95-245308.3"
  - "Roman J151354.66+393140.4"
summary_rows:
  - {label: "Spectral types & distances", value: "T4–T6 (150–276 pc)", dim: "Teff ≈ 950–1,150 K · Milky Way thick disk (|b| = 38–58°, Z = 93–234 pc)"}
  - {label: "1.84 μm H2O+CH4 trough", value: "J−F184 = −1.08 to −1.95m", dim: "Plus K-band recovery F184−F213 = +0.42 to +1.02m and blue J−H = −0.37 to −0.47m"}
  - {label: "Non-stellar rejection", value: "ΔAICc +75 to +385", dim: "Rejects power-law galaxies/QSOs (+75..+385) and blackbodies (+66..+268)"}
  - {label: "L4 dither & raw ASDF", value: "48 L4 exp · 42–140σ → 11–27σ", dim: "0 NaNs · 0/48 extended · 3/5 repeated in 2 skycells/epochs · r50 = 0.108–0.114″"}
  - {label: "Archival novelty", value: "0 counterparts (9+ archives)", dim: "Optically blank in DES/Legacy; absent from Gaia, 2MASS, WISE, VHS, SDSS, SkyDex"}
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-five-distant-methane-tdwarfs/sed_plot.csv", "x": "wavelength_um", "y": ["abmag"], "err": "abmag_err", "by": "object"}
    mode: "scatter"
    x_label: "Observed wavelength (μm)"
    y_label: "AB magnitude"
    invert_y: true
    series:
      - label: "TD-1 (T5V, 262 pc)"
        color: "#e879f9"
        style: points
        points: [[0.869, 25.675, 0.132], [1.06, 23.306, 0.054], [1.293, 22.89, 0.052], [1.577, 23.324, 0.055], [1.842, 24.327, 0.081], [2.125, 23.912, 0.088]]
      - label: "TD-2 (T4V, 274 pc)"
        color: "#38bdf8"
        style: points
        points: [[1.06, 23.121, 0.053], [1.293, 22.499, 0.051], [1.577, 22.864, 0.055], [1.842, 23.63, 0.065], [2.125, 23.039, 0.071]]
      - label: "TD-3 (T6V, 150 pc)"
        color: "#f43f5e"
        style: points
        points: [[1.06, 22.995, 0.054], [1.293, 22.358, 0.051], [1.464, 22.679, 0.051], [1.577, 22.825, 0.052], [1.842, 24.308, 0.063], [2.125, 23.285, 0.055]]
      - label: "TD-4 (T5V, 245 pc)"
        color: "#f97316"
        style: points
        points: [[0.869, 25.182, 0.193], [1.06, 23.31, 0.077], [1.293, 22.847, 0.064], [1.577, 23.299, 0.075], [1.842, 23.932, 0.14], [2.125, 23.332, 0.142]]
      - label: "TD-5 (T5V, 276 pc)"
        color: "#22c55e"
        style: points
        points: [[1.06, 23.639, 0.057], [1.293, 23.053, 0.053], [1.577, 23.465, 0.058], [1.842, 24.285, 0.071], [2.125, 23.656, 0.08]]
      - label: "Empirical T5V Template (1,050 K ref)"
        color: "#94a3b8"
        style: line
        points: [[0.869, 25.75, 0.08], [1.06, 23.37, 0.08], [1.293, 22.85, 0.08], [1.464, 23.4, 0.08], [1.577, 23.33, 0.08], [1.842, 24.3, 0.08], [2.125, 23.5, 0.08]]
reproduce:
  command: "python3 findings/code/roman-five-distant-methane-tdwarfs/reproduce.py"
  data_inputs: "Public NASA Roman Space Telescope WFI Programs 1020, 1089, and 1009 Level-3 _coadd.asdf & Level-4 _cat.parquet products on AWS S3 stpubdata; DES DR2, Legacy Survey DR10, Gaia DR3, CatWISE2020, AllWISE, 2MASS, VISTA VHS DR5, Pan-STARRS DR1, SDSS DR16, and UKIDSS."
  files:
    - {path: findings/code/roman-five-distant-methane-tdwarfs/reproduce.py, label: "Reproduce 5-to-6 band photometry, H2O+CH4 trough depths, L4 dithering, and AICc assertions"}
    - {path: findings/code/roman-five-distant-methane-tdwarfs/catalog.csv, label: "Complete 5-candidate T-dwarf photometry, spectral types, distances, L4 & ASDF null table"}
    - {path: findings/code/roman-five-distant-methane-tdwarfs/sed_plot.csv, label: "Multi-band Roman AB magnitudes for all 5 T-dwarfs plus empirical T5V reference"}
    - {path: findings/code/roman-five-distant-methane-tdwarfs/l4_exposures.csv, label: "All 48 individual Level-4 _wfi exposure detections across F106/F129/F158"}
    - {path: findings/code/roman-five-distant-methane-tdwarfs/results.json, label: "Machine-readable photometry, raw ASDF null controls, and Gaia WCS ties"}
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (WFI Programs 1020, 1089, 1009); DES DR2; DESI Legacy DR10; ESA Gaia DR3"
  measured_by: "Kevin (@kevingil)"
  found_by: "Kevin (@kevingil), multi-program Roman 1.29 μm / 1.84 μm methane-absorption sweep"
data:
  survey: "NASA Roman Space Telescope WFI (Programs 1020, 1089, 1009)"
  release: "STScI MAST / AWS S3 stpubdata public Level-3 _coadd.asdf & Level-4 _cat.parquet (Oct–Dec 2026)"
  usage_rules: "All NASA Roman, DES DR2, Legacy DR10, Gaia DR3, WISE, 2MASS, and VHS data are public open-access archives."
known_check:
  date: "2026-12-29"
  sources: ["SkyDex (all 3,496 findings, HEAD f47d56d)", "Gaia DR3 (4 arcsec)", "CatWISE2020 & AllWISE (5 arcsec)", "2MASS (5 arcsec)", "VISTA VHS DR5 (4 arcsec)", "DES DR2 & Legacy DR10 (4 arcsec + cutouts)", "Pan-STARRS DR1 (4 arcsec)", "SDSS DR16 (4 arcsec)", "UKIDSS LAS9 (4 arcsec)"]
  result: "0/5 candidates have any counterpart in SkyDex (nearest 213.6 to 4,126.9 arcsec), Gaia DR3, 2MASS, VHS, PS1, SDSS, or UKIDSS. All 5 are blank in deep DES/Legacy optical cutouts (nearby DES galaxies 3.04 arcsec S of TD-2 and 2.97 arcsec S of TD-3 are clearly distinct background objects in the Roman F129 cutouts)."
---

## Summary

Searching **5,335** multi-band (`>= 5` filters covering `F087` to `F213`) public NASA Roman Space Telescope WFI skycells across Programs `1020`, `1089`, and `1009` ($|b| = 38^\circ	ext{–}58^\circ$), we discovered **five** unreported, optically blank, distant ultracool **T4–T6 methane brown dwarfs** (`F129 = 22.36–23.05 AB`, photometric distances `~150–276 pc`, vertical heights $|Z| pprox 93	ext{–}234\,\mathrm{pc}$ in the Milky Way thick disk). Unlike red galaxies or quasars, Roman's narrow `F184` (`1.84 μm`) bandpass sits directly inside the combined `H2O + CH4` molecular absorption band, revealing an unmistakable **`−1.08` to `−1.95 mag` flux collapse** relative to the `1.29 μm` J-band peak followed by a **`+0.42` to `+1.02 mag` K-band (`F213`) recovery**.

## Photometry, Spectral Typing & Raw ASDF Verification

All five candidates pass strict point-source isolation (`<= 4` sources within `5″`), diffraction-limited `F129` half-light radii (`r50 = 0.108–0.114″`, ellipticity `0.03–0.09`, pooled stellar concentration `MAD = 0.0068` across `301` stars), and multi-exposure Level-4 `_wfi` dithering (`48` total individual exposures across `F106/F129/F158`, `0/48` extended flags), with `TD-1`, `TD-2`, and `TD-5` independently recovered across two separate Roman skycells/epochs (`TD-1` separated by `7.7 d`).

| ID | Designation (PID) | SpT ($T_{m eff}$, $d$) | `F106` / `F129` / `F158` / `F184` / `F213` | `J−F184` / `F184−K` | L4 Exp (Span px) | ASDF `F129` → `F184` $z$ | $\Delta\mathrm{AICc}_{m PL/BB}$ |
|---|---|---|---:|---:|---|---:|---:|
| **TD-1** | `Roman J092225.08+264816.6` (1020) | **T5** (1050 K, 262 pc) | 23.31 / **22.89** / 23.32 / **24.33** / 23.91 | **−1.44** / +0.42 | 6 (`1.5×1989`) | **140.4σ → 23.2σ** | +385 / +268 |
| **TD-2** | `Roman J034319.18-470552.4` (1089) | **T4** (1150 K, 274 pc) | 23.12 / **22.50** / 22.87 / **23.63** / 23.04 | **−1.13** / +0.59 | 21 (2 dets, `2301×3970`) | **112.4σ → 26.5σ** | +75 / +66 |
| **TD-3** | `Roman J045632.57-571414.2` (1009) | **T6** (950 K, 150 pc) | 23.00 / **22.36** / 22.83 / **24.31** / 23.29 | **−1.95** / +1.02 | 12 (`15×25`) | **181.3σ → 25.7σ** | +194 / +186 |
| **TD-4** | `Roman J212817.95-245308.3` (1020) | **T5** (1050 K, 245 pc) | 23.31 / **22.85** / 23.30 / **23.93** / 23.33 | **−1.08** / +0.60 | 3 (`5.8×10.0`) | **42.2σ → 11.0σ** | +130 / +80 |
| **TD-5** | `Roman J151354.66+393140.4` (1020) | **T5** (1050 K, 276 pc) | 23.64 / **23.05** / 23.47 / **24.29** / 23.66 | **−1.23** / +0.63 | 6 (`1882×20`) | **78.5σ → 21.6σ** | +75 / +68 |

Raw LZ4-decompressed `float32` Level-3 `_coadd.asdf` arrays confirm `0` NaN pixels in the `5×5` core across all `10` `F129`/`F184` coadds, with shifted-sky null detections collapsing by `3.6×` to `6.1×` from `F129` (`42.2–140.4σ`, `0–1/300` exceedances) into the `F184` absorption trough (`11.0–26.5σ`), visually evident in the cutouts where adjacent galaxies stay constant. Proper-motion-propagated Gaia DR3 astrometric ties across `7–22` stars per skycell are `<= 12.6 mas`.

## Model Comparison & Follow-Up

Small-sample `AICc` fitting (`0.08 mag` template floor) decisively favors empirical `T4–T6` methane brown dwarfs ($\chi^2 = 5.5	ext{–}29.1$) over both power-law extragalactic SEDs ($\Delta\mathrm{AICc} = +74.5	ext{–}+384.8$) and single-temperature blackbodies ($\Delta\mathrm{AICc} = +65.8	ext{–}+268.2$). Because `F129 ~ 22.4–23.1 AB` lies ~3–5 mag below 2MASS/VHS and all five are blank in DES/Legacy optical imaging, second-epoch Roman astrometry (testing for thick-disk proper motions `~20–100 mas/yr`) and Roman WFI grism or JWST NIRSpec spectroscopy will confirm exact spectral subtypes, metallicities, and space motions.
