---
id: gj806b-jwst-go4931-miri-thermal-emission
name: "GJ 806 b (TOI-4481 b): Three-Visit JWST MIRI LRS 5-12 um Occultations and Dayside Thermal Emission Spectrum with Ramp-Sensitivity Audit"
short_description: "3-visit JWST GO 4931 MIRI LRS 5-12 um emission spectrum of GJ 806 b: 160 ppm occultations, >940 K & ramp audit"
subtitle: "S·E2 [PHYS] (3 visits: 160.0 ppm WL, 14-bin T_day 1145/1108 K > 940 K across all ramps/radii, 0/1000 matched nulls; Quad35+TESS7=1031 K counterexample disclosed) · Astra R3 Certified"
claim: "From all three public JWST Cycle 3 GO 4931 MIRI LRS SLITLESSPRISM secondary eclipse visits of low-density ultra-short-period super-Earth GJ 806 b / TOI-4481 b (PI: Megan Weiner Mansfield; o001, o003, o005; 38,298 integrations across 15 Stage-2 calints and 3 Stage-3 x1dints products, paired with 7 TESS 2-min SPOC sectors, 200 transits, 31,310 cadences; no earlier public numerical GO 4931 eclipse depth, spectrum, or brightness temperature located in accessible archives through 2026-12-29T15:00:00Z), we detect repeatable positive 5.0-11.5 um occultations in all three predicted eclipses (+171.75 +/- 19.87, +155.68 +/- 15.66, +155.80 +/- 18.84 ppm; inter-visit chi2 = 0.475/2, p = 0.789; combined native white-light depth +160.03 +/- 10.30 ppm nominal, 300-draw full-duration empirical SD 13.56 ppm, nominal SNR 15.54, distinct from 14-bin spectral-mean SNR 24.56). Across 14 channels (5.0-12.0 um), the primary exponential reduction yields T_day = 1144.91 +/- 21.98 K nominal (30.28 K empirical SD; Delta chi2 = 78.21 vs 940 K) under Palle et al. (2023) Rp/R* = 0.0294 and 1107.56 +/- 20.85 K (Delta chi2 = 58.92) under correlated 7-sector TESS Rp/R* = 0.03045 ([M/H] = -0.28 BT-Settl photosphere). Every one of 36 extraction, ramp, radius, and stellar-calibration variants fits hotter than the specified 940 K gray template, including both quadratic trims at both radii (Quad 35m: 1063.73 K / Delta chi2 = 20.36 Palle, 1030.56 K / 12.29 TESS7; Quad 50m: 1096.07 K / 26.78 Palle, 1061.13 K / 18.18 TESS7). Fully matched end-to-end block-sign refits (identical 30-grid tau selection, clipping, beta, weighting, and continuous T_day on every draw) return 0/1,000 exceedances at 5-min blocks (CP95 <= 0.003 conditional) and 0/300 at 15-min blocks (CP95 <= 0.010) on both white-light and hot >940 K statistics, while 300-draw full-duration coverage tests measure 82.3% (WL) and 81.7% (T_day) nominal +/-1.96 sigma coverage. Crucial honest bound: under Quad 35m + TESS7, T_day = 1030.56 +/- 25.13 K sits directly on Koll (2022)'s conditional 10-bar CO2 example (Delta chi2 = 5.77e-8) and 2.29 from 10-bar H2O, so universal thick-atmosphere exclusions, physical 95% surface-pressure upper bounds, unique core-free mantle composition, and host-type dichotomies are explicitly withheld. Eclipse timing gives dt = -41.56 +/- 22.95 s (e cos(w) = -0.000816 +/- 0.000450; e sin(w), full eccentricity, and map offsets unconstrained). Audited across 3 rounds and certified by GPT-6.3 Astra (max) R3 (S · E2 · [PHYS], VERDICT: ASTRA_CERTIFIED_P2_EUREKA; 9/9 byte-identical cold replay, 5/5 tamper tests)."
claim_type: characterization
status: candidate
known_host: true
kind: exoplanet-spectroscopy
uat:
  - "Exoplanets"
  - "Super Earths"
  - "Exoplanet atmospheres"
  - "Infrared spectroscopy"
  - "M dwarf stars"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-29"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/gj806b-jwst-go4931-miri-thermal-emission"
coords:
  ra_deg: 311.2700382
  dec_deg: 44.5003857
identifiers:
  - "GJ 806 b"
  - "TOI-4481 b"
  - "TIC 239332587"
  - "JWST GO 4931"
  - "Gaia DR4 2070115588901082368"
images:
  figure: findings/assets/gj806b-jwst-go4931-miri-thermal-emission/fig2_gj806b_emission_spectrum_models.webp
  crosshair: false
  scale_label: "GJ 806 b (TOI-4481 b) JWST GO 4931 3-Visit MIRI LRS 5-12 um Emission Spectrum & Ramp-Sensitivity Audit"
  cutout_label: "3-Visit White-Light Occultations & TESS Timing, 14-Channel Emission Spectrum & Ramp Band, Mass-Radius Context, and Matched Nulls / Coverage Matrix"
  cutouts:
    - src: findings/assets/gj806b-jwst-go4931-miri-thermal-emission/fig1_gj806b_white_light_and_timing.webp
      label: "Fig 1: Three independent MIRI LRS occultations (+160.03 +/- 10.30 ppm nom / 13.56 ppm emp SD), 7-sector TESS O-C scatter, and JWST line-of-sight timing"
    - src: findings/assets/gj806b-jwst-go4931-miri-thermal-emission/fig2_gj806b_emission_spectrum_models.webp
      label: "Fig 2: 14-channel 5-12 um emission spectrum across Pipe B1, Pipe B2 (frozen sec.), and Pipe A (x1dints) with shaded Exp-to-Quad ramp sensitivity band"
    - src: findings/assets/gj806b-jwst-go4931-miri-thermal-emission/fig3_mass_radius_cosmic_shoreline.webp
      label: "Fig 3: Mass-radius context (Zeng+2019) and audited heterogeneous multi-instrument rocky dayside compilation at exact physical T_eq = 940 K"
    - src: findings/assets/gj806b-jwst-go4931-miri-thermal-emission/fig4_red_team_nulls_and_systematics.webp
      label: "Fig 4: Binned-mean residual RMS, matched end-to-end block-sign nulls (0/1000 5m & 0/300 15m), 300-draw full-duration coverage, and 18-row sensitivity summary"
summary_rows:
  - label: certified grade
    value: "S · E2 · [PHYS] (Astra R3)"
    dim: "3-visit ~160 ppm occultations & >940 K continuum across all ramps/radii (Quad35+TESS7=1031 K rival preserved)"
  - label: 3-visit depth
    value: "160.0 +/- 10.3 ppm (emp 13.6)"
    dim: "o001 +171.8, o003 +155.7, o005 +155.8 ppm (chi2=0.48/2, p=0.79); native WL SNR 15.54 (14-bin 24.56)"
  - label: continuum & ramp
    value: "1144.9 / 1107.6 K (Quad 1030.6)"
    dim: "All 36 fits >940 K (Delta chi2 78.2/58.9 Exp; 20.4/12.3 Quad35; 26.8/18.2 Quad50); Quad35+TESS7 = 10-bar CO2"
  - label: nulls & seal
    value: "0/1,000 & 0/300 (9/9 replay)"
    dim: "Matched 30-grid end-to-end refits; 300-draw coverage 82.3%/81.7%; Astra R3 5/5 tamper, 31,310 TESS & 16,808 star exact"
---

## Executive Summary

- **For astronomers:** We present a zero-network, byte-reproducible analysis of all three public **JWST Cycle 3 GO 4931** MIRI LRS `SLITLESSPRISM` (`5.0-12.0 um`) secondary eclipse visits of the low-density ultra-short-period super-Earth **GJ 806 b (`TOI-4481 b`)** (**PI: Megan Weiner Mansfield**; `o001` `2025-06-06`, `o003` `2025-06-14`, `o005` `2025-06-12`; `38,298` integrations across 15 Stage-2 `calints.fits` segments and 3 independent Stage-3 `x1dints.fits`, combined with 7 TESS 2-min SPOC sectors `S41..S83`, `200` transits, `31,310` cadences). Bounded disclosure checks through `2026-12-29T15:00:00Z` located no earlier public numerical `GO 4931` eclipse depth, emission spectrum, or brightness temperature in accessible archives (inaccessible HTTP 403/410 portals and image-only slides stay indeterminate). Direct Stage-2 extraction (`Pipe B1: Box hw=4` with `5.5-9.5 um` centroid/width decorrelation and identical 30-grid `tau` selection across data and simulations) detects a repeatable positive occultation decrement in all three predicted eclipses (`+171.75 +/- 19.87`, `+155.68 +/- 15.66`, `+155.80 +/- 18.84 ppm`; inter-visit `chi2 = 0.475 / 2`, `p = 0.789`), giving a combined native `5.0-11.5 um` white-light depth of **`+160.03 +/- 10.30 ppm` nominal (`300`-draw full-duration empirical SD `13.56 ppm`; nominal SNR `15.54`, distinct from 14-bin spectral-mean SNR `24.56`)**. Across 14 spectral channels (`5.0-12.0 um`), the primary exponential fit yields **`T_day = 1144.91 +/- 21.98 K` nominal (`30.28 K` empirical SD; `Delta chi2 = 78.21` vs `940 K`)** using Palle et al. (2023) `R_p/R_* = 0.0294` and `[M/H] = -0.28` `BT-Settl`, or **`1107.56 +/- 20.85 K` (`Delta chi2 = 58.92`)** under correlated 7-sector TESS `R_p/R_* = 0.03045`. All `18 x 2 = 36` extraction, ramp, radius, and stellar variants fit hotter than the specified `940 K` gray template, including both quadratic trims at both radii (`Quad 35m`: `Delta chi2 = 20.36 / 12.29`; `Quad 50m`: `26.78 / 18.18`), and matched end-to-end block-sign refits return **`0/1,000`** (5-min, `CP95 <= 0.003` conditional) and **`0/300`** (15-min, `CP95 <= 0.010`) exceedances on both white light and `> 940 K`, while 300 full-duration injections reveal `82.3%` / `81.7%` nominal `+/- 1.96 sigma` coverage. **Critical ramp-vs-atmosphere restraint:** under `Quad 35m + TESS7`, **`T_day = 1030.56 +/- 25.13 K`** coincides directly with Koll (2022)'s conditional `10-bar CO2` example (`1030.56 K`, `Delta chi2 = 5.77e-8`) and sits `Delta chi2 = 2.29` from `10-bar H2O` (`992.10 K`), while white-light BIC does not reject the quadratic baseline (`-9.05, +0.24, -9.19`). We therefore explicitly withhold universal thick-atmosphere exclusions, physical 95% surface-pressure bounds, unique core-free mantle composition, and host-type dichotomies. Eclipse timing after `13.97 s` Roemer delay gives `dt = -41.56 +/- 22.95 s` (`e cos(w) = -0.000816 +/- 0.000450`; `e sin(w)`, full eccentricity, and map offsets unconstrained). Audited across 3 rounds and certified by **`GPT-6.3 Astra (max)` R3 (`S · E2 · [PHYS]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** GJ 806 b is a hot, low-density rocky-sized planet whipping around a nearby red dwarf star every `22.2 hours`, raising a big open question: is it unusually puffy because of a thick steam or carbon-dioxide atmosphere, or because it lacks a heavy iron core? Using three public James Webb Space Telescope mid-infrared visits covering `5 to 12 microns`, we detect the planet's own heat glow disappearing behind its star in every single visit (a clean `0.016%` dip) and measure a dayside spectrum that stays consistently hotter than a `940 K` fully mixed atmosphere across every pipeline, star model, and detector-ramp test (`0` of `1,000` matched red-noise simulations mimic it). Crucially, our sensitivity audit also exposes an important trap: switching how we model the detector's initial settling curve alongside the slightly larger 7-sector TESS planet radius cools the inferred temperature to `1,031 K`, right on top of a `10-bar CO2` model. That makes GJ 806 b a clean, reproducible thermal benchmark for future full-orbit observations while keeping the thick-atmosphere vs bare-rock question honestly open.

## Certified Three-Visit & Ramp-Sensitivity Summary (`GPT-6.3 Astra max` R3)

| Reduction / Baseline Model | `T_day` Palle `0.0294` (K) | `T_day` TESS7 `0.03045` (K) | `Delta chi2` vs `940 K` (`P / T`) | `Delta chi2` vs Koll `10-bar CO2` (`P / T`) |
|---|---:|---:|---:|---:|
| **Pipe B1 `Box4+det` (Primary Exp 35m)** | **`1144.91 +/- 21.98` (emp `30.28`)** | **`1107.56 +/- 20.85`** | **`78.21 / 58.92`** | `25.63 / 13.12` |
| **Pipe A STScI Stage-3 `x1dints`** | `1155.15 +/- 23.30` | `1117.29 +/- 22.10` | `76.44 / 58.47` | `26.97 / 14.75` |
| **Pipe B2 `Opt+det` (frozen sec.)** | `1147.37 +/- 25.55` | `1108.57 +/- 24.21` | `59.86 / 44.62` | `19.89 / 10.02` |
| **Weakest extraction (`Pipe B6 bkgR`)** | `1123.84 +/- 23.59` | `1087.49 +/- 22.39` | `55.03 / 39.89` | `14.93 / 6.27` |
| **B1 `Quad+det` (Trim 50m)** | `1096.07 +/- 28.89` | `1061.13 +/- 27.43` | `26.78 / 18.18` | `4.97 / 1.22` |
| **B1 `Quad+det` (Trim 35m, Counterexample)** | `1063.73 +/- 26.47` | **`1030.56 +/- 25.13`** | `20.36 / 12.29` | `1.54 / 0.00` |

## Prior Work, Provenance & Offline Reproducibility

- **Credits:** Public **JWST Cycle 3 GO 4931** (PI: Megan Weiner Mansfield), **TESS SPOC** (`S41..S83`), **Palle et al. (2023, A&A 678, A80)**, **Koll (2022)**, **Zeng et al. (2019)**, **SVO `BT-Settl`/`CIFIST`**, **Gaia DR4**, and speckle contrast limits (`arXiv:2610.07481`).
- **Permanent Zenodo Archive (`v1.0.0`, sealed `bundle_p2_v3/` + verbatim `ASTRA_AUDIT_R1-R3.md`):** [10.5281/zenodo.25764350](https://doi.org/10.5281/zenodo.25764350)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` SHA-256 `94afa7891d8e6a3a44529741ccc19a5aac08498a0bd6d51e4aeddd1908226e3b`):** [https://github.com/Belzedar94/gj806b-jwst-go4931-miri-thermal-emission/releases/tag/v1.0.0](https://github.com/Belzedar94/gj806b-jwst-go4931-miri-thermal-emission/releases/tag/v1.0.0)
