---
id: roman-j215444-475048
name: "Roman J215444.31-475048.1"
short_description: "A 21.3-mag 7-band nuclear outburst (Δr = −2.05 mag) in an extended DES DR2 galaxy in Roman P1020"
claim: "Unreported seven-band optical-to-infrared nuclear outburst Roman J215444.31-475048.1 (F062 = 21.261 +/- 0.009 AB raw, 20.944 +/- 0.069 AB calibrated against 45 DES DR2 field stars; F087 = 21.350 raw / 20.950 calibrated; F106 = 21.226; F129 = 21.270; F158 = 21.146; F184 = 20.997; F213 = 20.674) discovered in NASA Roman Space Telescope WFI Program 1020 (skycell 327m50x37y74, 2026-11-30, MJD 61373.62-61373.94). Astrometrically locked within 0.050 arcsec (49.8 mas after field-star tie; Roman-Gaia WCS offset +1.6/-2.3 mas across 28 stars) of the nucleus of extended archival galaxy DES J215444.30-475048.0 (ClCoad=3, ClWavg=3, Legacy DR9 EXP; DES DR2 r = 22.997 +/- 0.074, z = 22.406 +/- 0.125; Legacy DR10 3.0 arcsec r = 23.15, 1.8 arcsec r = 23.73), representing a Δr = -2.05 mag (6.6x) optical brightening independently confirmed at Δ(Target-NB1)_r = -2.01 mag relative to the static r = 23.10 neighbor 2.1 arcsec SE. Verified across 7/7 individual Level-4 wfi03 exposures spanning 19.6 x 8.8 detector pixels (9.5 mas RMS), raw LZ4 float32 ASDF shifted-sky null controls z = 111.3 to 412.0 sigma with 0 NaNs and 0/249-268 exceedances across all 7 bands, and absent from TNS, Milliquas v8, Gaia DR3, AllWISE/CatWISE2020, VISTA VHS DR5, 4XMM-DR13, eRASS1, SkyMapper DR4, ALeRCE/ZTF, and all 3,493 prior SkyDex findings (nearest 798.5 arcsec)."
claim_type: new discovery
kind: nuclear transient
uat:
  - Active galactic nuclei
  - Tidal disruption
  - Supernovae
  - Time domain astronomy
moving: false
discoverer: "Kevin (@kevingil)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/roman-j215444-475048/before_des_dr2_rgb.webp"
      label: "Before: DES DR2 RGB (15″, N up, E left · host r=23.00 ≈ 2.1″ SE neighbor r=23.10)"
    - src: "findings/assets/roman-j215444-475048/before_legacy_dr10_r.webp"
      label: "Before: Legacy DR10 r-band (host 3.0″ r=23.15, 1.8″ core r=23.73)"
    - src: "findings/assets/roman-j215444-475048/now_roman_f062.webp"
      label: "Now: Roman WFI F062 · 2026-11-30 (21.26 raw / 20.94 cal · Δr=−2.05m, z=412σ)"
    - src: "findings/assets/roman-j215444-475048/now_roman_f087.webp"
      label: "Now: Roman WFI F087 · 2026-11-30 (21.35 raw / 20.95 cal · Δz=−1.46m, z=303σ)"
    - src: "findings/assets/roman-j215444-475048/now_roman_f106.webp"
      label: "Now: Roman WFI F106 · 2026-11-30 (21.23 AB, z=293σ)"
    - src: "findings/assets/roman-j215444-475048/now_roman_f158.webp"
      label: "Now: Roman WFI F158 · 2026-11-30 (21.15 AB, z=229σ)"
    - src: "findings/assets/roman-j215444-475048/now_roman_f213.webp"
      label: "Now: Roman WFI F213 · 2026-11-30 (20.67 AB, z=111σ · underlying host halo visible)"
  crosshair: true
  fov_arcsec: 15
  scale_label: "15″ field (2.1″ SE control star r=23.10 stays static while center galaxy surges 6.6×)"
coords:
  ra_deg: 328.684606
  dec_deg: -47.846703
  epoch_mjd: 61373.78
identifiers:
  - "Roman J215444.31-475048.1"
  - "DES J215444.30-475048.0"
  - "Roman PID 1020 skycell 327m50x37y74"
summary_rows:
  - {label: "Nuclear brightening", value: "Δr = −2.05 mag (6.6×)", dim: "F062_cal = 20.94 vs DES r = 23.00 · Δ(Target−NB1) = −2.01 mag vs 2.1″ SE neighbor"}
  - {label: "Roman 7-band SED", value: "F062 21.26 → F213 20.67 AB", dim: "Flat optical–NIR continuum (α_ν = −0.38, 10.5–12.6 μJy) + F213 host/dust rise (19.5 μJy)"}
  - {label: "Archival host galaxy", value: "DES J215444.30-475048.0", dim: "Extended galaxy (ClCoad=3, ClWavg=3, Legacy EXP) · offset 0.050″ (49.8 mas) after tie"}
  - {label: "Dither & WCS lock", value: "7/7 L4 · 19.6×8.8 px · 9.5 mas", dim: "Roman–Gaia tie +1.6/−2.3 mas (28 stars) · raw ASDF z = 111–412σ, 0 NaNs, 0 nulls"}
  - {label: "Archival AGN / X-ray", value: "0 prior matches (10 archives)", dim: "Absent in TNS, Milliquas v8, AllWISE, Gaia DR3, VHS, 4XMM-DR13, eRASS1, SkyDex"}
viewer_data:
  plot:
    mode: "spectrum"
    x_label: "Observed wavelength (μm)"
    y_label: "AB magnitude"
    invert_y: true
    series:
      - label: "Roman J215444.31-475048.1 (2026-11-30, 7-band)"
        color: "#38bdf8"
        style: "points"
        points: [[0.62, 21.261], [0.869, 21.35], [1.06, 21.226], [1.293, 21.27], [1.577, 21.146], [1.842, 20.997], [2.125, 20.674]]
      - label: "Roman DES-ZP-calibrated (F062, F087)"
        color: "#22c55e"
        style: "points"
        points: [[0.62, 20.944], [0.869, 20.95]]
      - label: "Pre-2026 Host Galaxy (DES DR2 g, r, i, z, Y)"
        color: "#f97316"
        style: "line"
        points: [[0.473, 23.258], [0.642, 22.997], [0.784, 23.05], [0.926, 22.406], [1.009, 22.351]]
      - label: "Pre-2026 Legacy DR10 1.8″ Core (g, r, i, z)"
        color: "#ef4444"
        style: "points"
        points: [[0.477, 24.005], [0.623, 23.726], [0.784, 22.789], [0.913, 23.094]]
reproduce:
  command: "python3 findings/code/roman-j215444-475048/analyze.py"
  data_inputs: "Public NASA Roman Space Telescope WFI Program 1020 Level-3 _coadd.asdf & Level-4 _cat.parquet products on AWS S3 stpubdata (skycell 327m50x37y74, 2026-11-30), DES DR2 (VizieR II/371/des_dr2), DESI Legacy Imaging Surveys DR10/DR9, Milliquas v8, AllWISE/CatWISE2020, Gaia DR3, VISTA VHS DR5, 4XMM-DR13, eROSITA eRASS1, SkyMapper DR4, ALeRCE/ZTF, and IAU TNS."
  files:
    - {path: findings/code/roman-j215444-475048/analyze.py, label: "7-band photometry, differential neighbor control, L4 dither & SED verifier"}
    - {path: findings/code/roman-j215444-475048/photometry.csv, label: "7-band Roman WFI photometry, DES ZP calibration, neighbor controls & ASDF nulls"}
    - {path: findings/code/roman-j215444-475048/l4_exposures.csv, label: "7 individual Level-4 wfi03 dithered exposure detections"}
    - {path: findings/code/roman-j215444-475048/catalog_checks.csv, label: "10-archive novelty and pre-outburst host ledger"}
    - {path: findings/code/roman-j215444-475048/null_control.json, label: "Raw LZ4 ASDF shifted-sky null controls across all 7 bands"}
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (WFI Program 1020), Dark Energy Survey (DES DR2), and DESI Legacy Imaging Surveys DR10/DR9"
  measured_by: "Kevin (@kevingil)"
  found_by: "Kevin (@kevingil), archival-vs-Roman nuclear-outburst sweep"
data:
  survey: "NASA Roman Space Telescope WFI Program 1020 (CAR-168 Backgrounds)"
  release: "STScI MAST / AWS S3 stpubdata public Level-3 _coadd.asdf & Level-4 _cat.parquet (2026-11-30); DES DR2 & Legacy DR10/DR9"
  usage_rules: "All NASA Roman, DES DR2, Legacy DR10/DR9, Gaia DR3, AllWISE, VHS, 4XMM, and eRASS1 data are public open-access archives."
known_check:
  date: "2026-12-29"
  sources: ["SkyDex (all 3,493 findings, HEAD 5439dfa)", "IAU TNS (10 arcsec)", "DES DR2 (II/371/des_dr2)", "Legacy Survey DR10/DR9", "Milliquas v8 (VII/294)", "AllWISE & CatWISE2020", "Gaia DR3", "VISTA VHS DR5", "4XMM-DR13", "eROSITA eRASS1", "SkyMapper DR4", "ALeRCE/ZTF"]
  result: "0 prior transient, QSO/AGN, X-ray, or SkyDex reports at this position (nearest SkyDex finding 798.5 arcsec away; nearest AllWISE source 4.4 arcsec NW is unrelated). Archival counterpart is the quiescent extended galaxy DES J215444.30-475048.0 (r = 23.00)."
---

## Summary

**Roman J215444.31-475048.1** is an unreported seven-band optical-to-infrared nuclear outburst discovered in public NASA Roman Space Telescope WFI Program 1020 (`CAR-168`, skycell `327m50x37y74`, observed `2026-11-30`, MJD `61373.62–61373.94`, Galactic latitude $b = -50.6^\circ$). Locked within **`0.050″` (`49.8 mas`)** of the center of the extended archival galaxy `DES J215444.30-475048.0` ($r = 22.997 \pm 0.074$, $z = 22.406 \pm 0.125$; `ClCoad = 3`, `ClWavg = 3`; Legacy DR9 `EXP`), the nucleus brightened by **`Δr = -2.05 mag` (`6.6×` flux surge)** and **`Δz = -1.46 mag`**, transforming from a diffuse red galaxy ($r - z = +0.59$) into a crisp, point-dominated blue-to-NIR nuclear source (`is_extended = False` across `F062–F184`).

## Seven-Band Photometry, Neighbor Control & Raw ASDF Verification

All seven bands were verified directly on LZ4-decompressed raw `float32` Level-3 `_coadd.asdf` arrays (`0` NaN pixels in the `5×5` core and `0` shifted-sky null exceedances across `249–268` valid interior positions per band). Field-star photometric zero points against DES DR2 (`45` stars in `F062`: $+0.317 \pm 0.069\,\mathrm{mag}$; `70` stars in `F087`: $+0.400 \pm 0.107\,\mathrm{mag}$) and two adjacent static DES sources (`NB1` `2.1″` SE, DES $r=23.104, z=23.270$; `NB2` `4.7″` S, DES $r=24.382, z=24.193$) independently confirm the outburst:

| Filter | $\lambda$ (μm) | Roman Kron AB | DES-Cal AB | Raw ASDF $z$ (Nulls) | FWHM (″) | `ext` | `NB1` (`2.1″` SE) | `NB2` (`4.7″` S) |
|---|---:|---:|---:|---:|---:|:---:|---:|---:|
| **F062** | 0.620 | $21.261 \pm 0.009$ | **20.944** | **412.0σ** (`0/261`) | 0.330 | `False` | 23.377 | 24.417 |
| **F087** | 0.869 | $21.350 \pm 0.012$ | **20.950** | **302.8σ** (`0/249`) | 0.351 | `False` | 23.295 | 24.175 |
| **F106** | 1.060 | $21.226 \pm 0.012$ | — | **292.6σ** (`0/263`) | 0.367 | `False` | 23.054 | 23.849 |
| **F129** | 1.293 | $21.270 \pm 0.013$ | — | **255.0σ** (`0/268`) | 0.415 | `False` | 22.786 | 23.759 |
| **F158** | 1.577 | $21.146 \pm 0.012$ | — | **228.6σ** (`0/261`) | 0.483 | `False` | 22.672 | 23.656 |
| **F184** | 1.842 | $20.997 \pm 0.017$ | — | **145.4σ** (`0/259`) | 0.510 | `False` | 22.306 | 23.655 |
| **F213** | 2.125 | $20.674 \pm 0.020$ | — | **111.3σ** (`0/264`) | 0.516 | `True` | 22.113 | 23.571 |

In DES DR2, the target ($r = 23.00$) and `NB1` ($r = 23.10$) differed by only `-0.11 mag`; in Roman `F062`, the target outshines `NB1` by **`-2.12 mag`** ($\Delta(\mathrm{Target} - \mathrm{NB1})_r = -2.01\,\mathrm{mag}$, $\Delta_z = -1.08\,\mathrm{mag}$), while `NB2` remains constant within `0.04 mag`. Direct Legacy DR10 FITS aperture photometry independently gives pre-outburst $r = 23.15$ ($3.0″$ host) and $r = 23.73$ ($1.8″$ core, $\Delta r_{\rm core} = -2.79\,\mathrm{mag}$).

## Dither Verification & Physical Interpretation

Across all seven filters (`7.6 h` span on `2026-11-30`), the source is detected in every Level-4 `wfi03` exposure (`7/7`), stepping across **`19.6 × 8.8` detector pixels** (`x = 301.7 → 321.3`, `y = 1042.2 → 1051.1`) with **`9.5 mas` sky RMS** and Gaia DR3 astrometric accuracy `+1.6 / -2.3 mas` (`28` stars), ruling out detector artifacts and Solar System bodies.

Its flat optical-to-NIR continuum (`10.5–12.6 μJy` from `0.62` to `1.58 μm`, power-law $\alpha_\nu = -0.38$) plus rising `F213` emission (`19.5 μJy`, where `is_extended = True` reveals the underlying red host/dust component) in a previously uncataloged, X-ray- and WISE-quiet galaxy is consistent with an **extreme nuclear transient**: a changing-look AGN turn-on, a tidal disruption event (TDE), or a luminous nuclear supernova. Optical/NIR spectroscopy or second-epoch imaging is needed to establish the redshift and distinguish these channels.
