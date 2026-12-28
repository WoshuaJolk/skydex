---
id: orcus-vanth-jwst-resolved-water-ice-contrast
name: "Spatially Resolved JWST NIRSpec and 2024 NIRCam Water-Ice Contrast Between (90482) Orcus and Vanth"
short_description: "Resolved JWST NIRSpec + NIRCam spectra of (90482) Orcus & Vanth: shallower water-ice bands on Vanth (A·E2 [PHYS])"
subtitle: "A·E2 [PHYS] (12/12 paired PRISM & 4/4 G235H shallower H2O bands on Vanth; 5.94x NIRCam F300M/F115W surge) · Astra R3 Certified"
claim: "Deterministic 3-start 2D Moffat PSF deblending (1,277/1,277 converged fits, 0 solver failures) of archival JWST Cycle 1 GTO PID 1231 NIRSpec IFU cubes (2022-12-03, sep 221.7 mas; PI Aurelie Guilbert-Lepoutre, Co-I Pierre Ferruit) and independent Cycle 3 GO PID 6064 6-filter NIRCam imaging (2024-12-09, sep 257.3 mas, ~90 deg orbital rotation; PI Ana Carolina de Souza Feliciano & 12 Co-Is) resolves the satellite Vanth from (90482) Orcus and reveals systematically shallower apparent water-ice absorption on Vanth across all 12/12 paired PRISM dithers: 1.52 um (8.84 +/- 0.63% vs 20.89 +/- 0.25%, paired O-V = +12.05 +/- 0.74 pp; PRISM-only and E1 alone), 2.01 um (13.42 +/- 2.35% vs 35.25 +/- 0.71%, +21.83 +/- 2.47 pp; independently repeated in 4/4 G235H dithers at 15.82 +/- 3.09% vs 35.41 +/- 1.77%, +19.59 +/- 4.12 pp), and 3.01 um (77.60 +/- 0.93% vs 91.32 +/- 0.53%, +13.73 +/- 1.27 pp). Inside Orcus's 3 um trough, the Vanth-to-Orcus flux ratio surges by 2.256 +/- 0.214x (PRISM 3.01/3.585 um) and 2.509 +/- 0.498x (G395H, V/O_3.01 = 0.588 PRISM / 0.621 G395H), implying non-negligible Vanth contamination (~37% for equal throughput vs ~10% at 1.15 um) in unresolved primary-centered extractions near 3 um. Independent 2024 NIRCam photometry replicates the 3 um contrast surge at F300M = 0.5566 +/- 0.0760 (5.94x F115W = 0.0937, 2.08x F360M = 0.2675; +0.25 and +0.12 scatter vs 2022 synthetic PRISM; F115W astrometry lock 5.87 mas), while all four shorter filters (F070W..F250M) measure lower V/O by -3.53 to -0.92 scatter units (disclosed as cross-instrument/PSF or rotational/phase offset). Matched +90/-90/180 deg controls at 3.01 um lie 27.0x (mean) and 9.0x (worst individual dither) below Vanth, and single-body control 2002 AW197 (PID 1191, 1.97 deg PA match) yields +0.0077/+0.0070/+0.0196. Planted 10% companion recovery bounds the 5 sampled bin means across 1.15-4.27 um within ~20%; 4.27 um CO2 stays provisional E1 only, no detection is claimed for NH3, CH4, or CH3OH, and relative spectra do not uniquely separate water-ice abundance from grain size, dark mixing, or absolute albedo. Independently audited across 3 rounds and certified by GPT-6.3 Astra (max) R3 (A · E2 · [PHYS], VERDICT: ASTRA_CERTIFIED_P2_EUREKA)."
claim_type: characterization
status: candidate
known_host: true
kind: trans-neptunian-binary-spectroscopy
uat:
  - "Trans-Neptunian objects"
  - "Kuiper belt"
  - "Binary asteroids"
  - "Outer solar system"
  - "Infrared spectroscopy"
moving: true
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-27"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/orcus-vanth-jwst-resolved-water-ice-contrast"
coords:
  ra_deg: 158.399741
  dec_deg: -12.43719
  epoch_mjd: 59916.65806
identifiers:
  - "(90482) Orcus"
  - "Vanth"
  - "JWST PID 1231"
  - "JWST PID 6064"
  - "2002 AW197 (PID 1191)"
images:
  figure: findings/assets/orcus-vanth-jwst-resolved-water-ice-contrast/fig1_orcus_vanth_reflectance_and_bands.webp
  crosshair: false
  scale_label: "Spatially Resolved JWST NIRSpec (PRISM + G235H + G395H) Spectra and Water-Ice Band Depths of (90482) Orcus and Vanth"
  cutout_label: "Resolved Spectra, 2D PSF Deblending, Matched Nulls & 2002 AW197 Control, and 2024 NIRCam Cross-Instrument Audit"
  cutouts:
    - src: findings/assets/orcus-vanth-jwst-resolved-water-ice-contrast/fig1_orcus_vanth_reflectance_and_bands.webp
      label: "Fig 1: Resolved JWST NIRSpec PRISM, G235H, and G395H spectra and V/O flux ratios of (90482) Orcus and Vanth (12/12 paired PRISM & 4/4 G235H shallower H2O bands on Vanth)"
    - src: findings/assets/orcus-vanth-jwst-resolved-water-ice-contrast/fig2_spatial_psf_deblending_prism_nircam.webp
      label: "Fig 2: 2D Moffat PSF deblending maps across 2022 NIRSpec PRISM (221.7 mas, PA 142 deg) and 2024 NIRCam (257.3 mas, PA 233 deg, ~90 deg orbital rotation)"
    - src: findings/assets/orcus-vanth-jwst-resolved-water-ice-contrast/fig3_null_controls_planted_bias_and_aw197.webp
      label: "Fig 3: Matched +90/-90/180 deg null controls (27.0x mean / 9.0x worst individual margin at 3.01 um), single-body 2002 AW197 control, planted 10% companion recovery, and PSF/astrometry sensitivity"
    - src: findings/assets/orcus-vanth-jwst-resolved-water-ice-contrast/fig4_nircam_cross_instrument_and_co2_audit.webp
      label: "Fig 4: 2024 NIRCam 6-filter V/O ratios vs covered 0.02 um synthetic 2022 PRISM (F300M 5.94x F115W surge + disclosed blue-filter offsets) and provisional E1 4.27 um CO2 / null molecular audit"
summary_rows:
  - label: certified grade
    value: "A · E2 · [PHYS] (Astra R3)"
    dim: "Multi-instrument resolved water-ice contrast (1.52 um alone & 4.27 um CO2 kept at E1; no NH3/CH4/CH3OH claim)"
  - label: h2o contrast
    value: "12/12 PRISM · 4/4 G235H"
    dim: "Vanth shallower than Orcus: 2.01 um +21.8 pp (PRISM) & +19.6 pp (G235H); 3.01 um +13.7 pp; 1.52 um +12.1 pp"
  - label: 3 um surge
    value: "2.26x PRISM · 2.51x G395H · 5.94x"
    dim: "V/O surges inside 3 um trough (NIRCam F300M = 0.557 = 5.94x F115W, 2.08x F360M; blue filters -3.53 to -0.92)"
  - label: astra r3 seal
    value: "CERTIFIED (24/24 · 55 probes)"
    dim: "3-round GPT-6.3 Astra (max) audit: 2x cold Win32 jobs (282.6/282.7 MiB, 25/25 identical), 59/59 upstream files"
---

## Executive Summary

- **For astronomers:** Deterministic 3-start 2D Moffat PSF deblending (`1,277/1,277` converged fits, `0` solver failures, `0` active centroid bounds on all nominal water-ice and NIRCam fits) of archival **JWST Cycle 1 GTO PID 1231** NIRSpec IFU cubes (`2022-12-03 UTC`, `sep = 221.7 mas`, `PA = 142.8 deg`; PI Aurelie Guilbert-Lepoutre, Co-I Pierre Ferruit) and independent **JWST Cycle 3 GO PID 6064** 6-filter NIRCam imaging (`2024-12-09 UTC`, `sep = 257.3 mas`, `PA = 233.5 deg`, ~`90 deg` orbital rotation; PI Ana Carolina de Souza Feliciano & 12 Co-Is) resolves the large satellite **Vanth** (`D ~ 443 km`) from **(90482) Orcus** (`D ~ 910 km`) and establishes systematically shallower apparent water-ice absorption on Vanth across **`12/12` paired PRISM dithers** and **`4/4` `G235H` dithers**: `1.52 um` (`8.84 +/- 0.63%` vs `20.89 +/- 0.25%`, `O - V = +12.05 +/- 0.74 pp`, PRISM-only and `E1` alone), `2.01 um` (`13.42 +/- 2.35%` vs `35.25 +/- 0.71%`, `+21.83 +/- 2.47 pp`; repeated in `G235H` at `15.82 +/- 3.09%` vs `35.41 +/- 1.77%`, `+19.59 +/- 4.12 pp`), and `3.01 um` (`77.60 +/- 0.93%` vs `91.32 +/- 0.53%`, `+13.73 +/- 1.27 pp`). Inside Orcus's deep `3 um` trough, `V/O(3.01 um) / V/O(3.585 um)` surges by **`2.256 +/- 0.214x` in PRISM** and **`2.509 +/- 0.498x` in `G395H`** (`V/O_3.01 = 0.588` PRISM / `0.621` G395H), implying that unresolved primary-centered spectra of Orcus near `3 um` (such as Wong et al. 2025, `PSJ 6, 281`) contain substantial Vanth flux (~`37%` for equal throughput vs ~`10%` at `1.15 um`). Independent 2024 NIRCam photometry replicates the `3 um` contrast jump at `F300M = 0.5566 +/- 0.0760` (`5.94x F115W = 0.0937`, `2.08x F360M = 0.2675`, matching 2022 covered `0.02 um` synthetic PRISM within `+0.25` and `+0.12` scatter; `F115W` astrometry locks to `5.87 mas`), while all four shorter filters (`F070W..F250M`) sit lower by `-3.53 to -0.92` scatter units (disclosed as cross-instrument/PSF or rotational/phase variation). Matched `+90/-90/180 deg` controls (`27.0x` mean / `9.0x` worst individual margin at `3.01 um`), single-body `2002 AW197` (`+0.0077/+0.0070/+0.0196`), and planted `10%` companion recovery (`~20%` mean bound across 5 bins `1.15-4.27 um`) rule out PSF leakage. `4.27 um` CO2 stays strictly provisional `E1`, no detection is claimed for `NH3`, `CH4`, or `CH3OH`, and relative spectra do not uniquely separate water-ice abundance from grain size, dark mixing, or absolute geometric albedo. Independently audited across 3 rounds and certified by **`GPT-6.3 Astra (max)` R3 (`A · E2 · [PHYS]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** Out beyond Neptune, the dwarf-planet candidate Orcus orbits together with a huge moon named Vanth, nearly half its width, yet separated by only a fifth of an arcsecond on the sky. By modeling the exact 2D shape of the James Webb Space Telescope's light across both 2022 infrared spectra and 2024 camera images taken after Vanth moved a quarter of the way around Orcus, we cleanly separated the moon's light from Orcus's across every exposure. Vanth shows consistently shallower water-ice absorption than Orcus at `1.5`, `2.0`, and `3.0` microns, making Vanth nearly six times brighter relative to Orcus inside the `3`-micron ice band than at `1.15` microns. Because these relative spectra alone cannot tell whether Vanth truly holds less water ice or simply has smaller grains or darker dust masking its surface, we publish the full offline-reproducible spectra and controls for future radiative-transfer modeling.

## Key Certified Multi-Instrument Measurements (`GPT-6.3 Astra max` R3)

| Diagnostic | Instrument / Epoch | Orcus (Primary) | Vanth (Satellite) | Paired Contrast / Cross-Check |
|---|---|---:|---:|---|
| **`1.52 um` H2O** *(E1 alone)* | NIRSpec PRISM (`2022`) | `20.89 +/- 0.25%` | `8.84 +/- 0.63%` | `4/4` positive paired `O - V = +12.05 +/- 0.74 pp` |
| **`2.01 um` H2O** | NIRSpec PRISM (`2022`) | `35.25 +/- 0.71%` | `13.42 +/- 2.35%` | `4/4` positive paired `O - V = +21.83 +/- 2.47 pp` |
| **`2.01 um` H2O** | NIRSpec `G235H` (`2022`) | `35.41 +/- 1.77%` | `15.82 +/- 3.09%` | `4/4` positive paired `O - V = +19.59 +/- 4.12 pp` |
| **`3.01 um` H2O** | NIRSpec PRISM (`2022`) | `91.32 +/- 0.53%` | `77.60 +/- 0.93%` | `4/4` positive (`12/12` PRISM); `O - V = +13.73 +/- 1.27 pp` |
| **`3.01 / 3.585 um` V/O Surge** | `PRISM` & `G395H` (`2022`) | `2.256 +/- 0.214x` (PRISM) | `2.509 +/- 0.498x` (`G395H`) | `V/O_3.01 = 0.588` (PRISM) / `0.621` (`G395H`) |
| **NIRCam `F300M` / `F360M`** | NIRCam (`2024`, 5 fr) | `0.5566 +/- 0.0760` / `0.2675 +/- 0.0371` | Syn `0.5321` / `0.2614` | `F300M = 5.94x F115W` (`2.08x F360M`); `+0.25` / `+0.12` scatter |
| **NIRCam Blue (`F070W..F250M`)** | NIRCam (`2024`, 5 fr) | `0.0881, 0.0937, 0.1559, 0.1601` | Syn `0.1063..0.1983` | Systematically lower (`-3.53` to `-0.92` scatter); `F115W` lock `5.87 mas` |
| **Controls & `2002 AW197`** | Rotated / `PID 1191` | `3.01 um` worst mean `+0.0218` (`27.0x`) | Worst ind. `0.0655` (`9.0x`) | `2002 AW197`: `+0.0077 / +0.0070 / +0.0196` (`1.97 deg` PA match) |
| **`4.27 um` CO2 & Others** | `PRISM` / `G395H` | `+37.8 +/- 13.9%` / `+50.4 +/- 50.6%` | **Provisional `E1` ONLY** | No detection claimed for `NH3`, `CH4`, or `CH3OH` |

## Prior Work, Provenance & Offline Reproducibility

- **Observational Credits & Prior Art:** JWST Cycle 1 GTO PID 1231 (PI Aurelie Guilbert-Lepoutre, Co-I Pierre Ferruit; combined Orcus spectrum analyzed in Wong et al. 2025, `PSJ 6, 281`, `10.3847/PSJ/ae1d63`), JWST Cycle 3 GO PID 6064 (PI Ana Carolina de Souza Feliciano & 12 Co-Is; `EPSC-DPS 2025-848`, `10.5194/epsc-dps2025-848`), and JWST Cycle 1 GTO PID 1191 (PI John A. Stansberry; `2002 AW197`). Builds on Brown et al. (2010), Carry et al. (2011), Brown & Butler (2018, 2023), Sickafoose et al. (2019), de Souza Feliciano et al. (2024), and complements Maia Karpovich's SkyDex HST outer-moon null (`orcus-vanth-hst-circumbinary-null`, 2026-12-16).
- **Permanent Zenodo Archive (`v1.0.0`, `24`-payload sealed `bundle_p2_orcus_vanth_v3/` + verbatim `ASTRA_AUDIT_R1-R3.md`):** [10.5281/zenodo.25699983](https://doi.org/10.5281/zenodo.25699983)
- **Reproducible GitHub Release (`v1.0.0`, manifest SHA-256 `248150adb2671f6857f8fe1f45b5841c4e59db8f42a50d6a8dad11266e4fc539`):** [https://github.com/Belzedar94/orcus-vanth-jwst-resolved-water-ice-contrast/releases/tag/v1.0.0](https://github.com/Belzedar94/orcus-vanth-jwst-resolved-water-ice-contrast/releases/tag/v1.0.0)
