---
id: wasp103b-jwst-go5022-reproducible-benchmark
name: "Open Offline-Reproducible Five-Pillar Joint Benchmark of Ultra-Hot Jupiter WASP-103 b from Public JWST Cycle 3 GO 5022 NIRSpec/PRISM Observations"
short_description: "Open 5-pillar JWST GO 5022 NIRSpec/PRISM benchmark of WASP-103 b: dual eclipses, 2D deblending, LD & 12-yr timing"
subtitle: "S·E2 [PHYS] (29.7 h PRISM: 2D companion deblending, 0/1000 dual-eclipse IR null, +6.58 deg phase shift, +1.47 LD h_f audit, 12.1-yr timing) · Astra R3 Certified"
claim: "From 29.69 continuous hours of public JWST Cycle 3 GO 5022 NIRSpec/PRISM (0.65-5.20 um) observations of ultra-hot Jupiter WASP-103 b (PI: Susana C. C. Barros; 77,373 raw integrations across 15 Stage-2 calints and 6 Stage-3 x1dints segments, verified at 10 live STScI S3 byte offsets), we provide an open, end-to-end offline-reproducible five-pillar joint benchmark (0 refereed papers, arXiv preprints, or SkyDex findings through 2026-12-29; prior conference disclosures by Akinsanmi, Lendl & Barros EGU26-10042 and Barros & Akinsanmi Exoplanets 6 Zenodo 21474648 explicitly credited, plus Kreidberg et al. 2018 and Changeat 2022). (1) Direct 2D OOT minus InTransit deblending recovers visual companion WASP-103 B at Ks dy = -1.867 +/- 0.024 px and F_B/F_A = 0.1458 +/- 0.0039, with a -0.0120 red decline from 3.0-3.6 to 4.3-5.1 um (cause open), matched-mask 1/f minus B shifts of +19.51, +87.03, +773.68 ppm in the final three bins, and +433.7 to +436.7 ppm residual vs Kreidberg+2018 Spitzer Ch2 (dilution-only explanation retracted). (2) Two broadband eclipses agree tightly (E1 3693.2 +/- 32.1 ppm, E2 3712.0 +/- 26.2 ppm, 19-bin r = 0.99302); isolating repeated IR eclipse structure (A·E2 [PHYS]), the 2.640 minus 1.645 um brightness-temperature contrast (+202.55 +/- 30.84 K in E1, +150.49 +/- 31.03 K in E2, min_z = 4.851) and the 19-bin positive-contrast template (dchi2 = +227.86, full 19x19 simulated covariance exported) return 0/1,000 exceedances (p_95 <= 0.003) under matched synchronized 10-minute block-sign nulls running the identical clipping, regression, and 2-start optimizer (2,000/2,000 starts converged) for both common-T and event-specific-IR-T hypotheses, while disclosing poor M2a absolute GoF (53.02/13), H-minus/albedo optical degeneracy (dchi2 = 3.17), and exploratory single-transit limb contrast (B·E1 [PHYS]). (3) First-harmonic phase shifts by +6.480 +/- 1.807 deg (30-min clustered, z = 3.59; eclipse-visibility-weighted +6.576 +/- 1.815 deg, z = 3.62) from 1.55-2.00 to 4.50-5.15 um, while freeing exposure intercepts moves broadband F_night from +296.99 to -35.92 ppm (pedestal non-identifiable). (4) Exact analytic-chord quadrature (5.33e-9 ppm vs Mandel-Agol) demonstrates that fixed illustrative 1D reference limb darkening raises fitted fluid Love number h_f by +1.470 relative to a relaxed +/-0.02 LD prior (+2.185 vs +0.715; free LD +0.331), showing that this single PRISM transit cannot reliably constrain h_f without external calibrated LD and multi-transit red-noise calibration. (5) Joint 73-transit 12.06-year weighted timing with Alvarado et al. (2024) gives Pdot = -1.121 +/- 0.979 ms/yr (conditional 95% Q'_star > 2.23e6, 3-sigma > 1.50e6, disfavoring -29 ms/yr at 28.5 sigma nominal without establishing decay), while two-event dayside gradient scenarios (g in [-0.10, +0.10]) span e cos(w) = +0.000003 to -0.000541 (4.20x full span of fixed-template error). Audited across 3 rounds and certified by GPT-6.3 Astra (max) R3 (S · E2 · [PHYS], VERDICT: ASTRA_CERTIFIED_P2_EUREKA; 8/8 byte-identical cold replay, 6/6 tamper tests)."
claim_type: characterization
status: candidate
known_host: true
kind: exoplanet-spectroscopy
uat:
  - "Exoplanets"
  - "Hot Jupiters"
  - "Exoplanet atmospheres"
  - "Infrared spectroscopy"
  - "Tidal interaction"
moving: false
discoverer: "David Jiménez Alba (@Belzedar94)"
discovered_date: "2026-12-29"
viewer: figure
reproduce:
  repo: "https://github.com/Belzedar94/wasp103b-jwst-go5022-reproducible-benchmark"
coords:
  ra_deg: 249.31483
  dec_deg: 7.18338
identifiers:
  - "WASP-103 b"
  - "WASP-103"
  - "JWST GO 5022"
  - "TIC 339672028"
images:
  figure: findings/assets/wasp103b-jwst-go5022-reproducible-benchmark/WASP103_JWST_GO5022_Master_Plate.webp
  crosshair: false
  scale_label: "WASP-103 b JWST Cycle 3 GO 5022 Five-Pillar Joint Benchmark (NIRSpec PRISM 0.65-5.20 um, 29.69 h)"
  cutout_label: "Pillar 1 2D Companion Deblending, Pillar 2 Repeated Dual-Eclipse Spectrum & Matched Null, Pillar 3 Chromatic Phase Shift, and Pillars 4-5 Exact-Chord LD h_f Audit & 12.06-Yr Timing"
  cutouts:
    - src: findings/assets/wasp103b-jwst-go5022-reproducible-benchmark/fig1_2d_companion_deblending.webp
      label: "Fig 1: Direct 2D OOT-InTransit deblending of visual companion WASP-103 B (Ks dy = -1.867 px, F_B/F_A = 0.1458) and matched-mask 1/f minus Pipe-B diagnostics"
    - src: findings/assets/wasp103b-jwst-go5022-reproducible-benchmark/fig2_dual_eclipse_thermal_inversion.webp
      label: "Fig 2: Repeated dual-eclipse emission spectrum (E1 vs E2 r = 0.9930) and 1,000-trial matched synchronized 10-min block-sign null (0/1,000 exceedances)"
    - src: findings/assets/wasp103b-jwst-go5022-reproducible-benchmark/fig3_3d_phase_curve_hotspot_gradient.webp
      label: "Fig 3: Chromatic first-harmonic phase shift (+6.48 deg / +6.58 deg visibility-weighted, 30-min clustered) and nightside pedestal sensitivity"
    - src: findings/assets/wasp103b-jwst-go5022-reproducible-benchmark/fig4_love_number_ld_audit_and_ephemeris.webp
      label: "Fig 4: Exact analytic-chord multi-band LD sensitivity on fluid Love number h_f (+1.470 shift fixed vs 0.02 prior) and 73-transit 12.06-yr joint timing"
summary_rows:
  - label: certified grade
    value: "S · E2 · [PHYS] (Astra R3)"
    dim: "5-pillar open benchmark (A·E2 repeated IR eclipse structure; B·E1 exploratory limb contrast)"
  - label: dual eclipses
    value: "0/1,000 null (4.85z IR pair)"
    dim: "E1 3693 & E2 3712 ppm (r=0.993); 2.640-1.645 um (+203/+150 K) beats common-T & event-T nulls; 19x19 cov exported"
  - label: ld & phase audit
    value: "+1.470 h_f LD | +6.58 deg 1H"
    dim: "Fixed LD +2.185 vs 0.02 prior +0.715 (single transit insufficient); 1H vis-weighted +6.58+/-1.81 deg (z=3.62)"
  - label: timing & seal
    value: "Pdot -1.12+/-0.98 ms/yr (8/8)"
    dim: "73 transits (12.06 yr, 95% Q'>2.23e6); Astra R3 8/8 byte-identical cold replay, 6/6 tamper, 10/10 S3 pixels"
---

## Executive Summary

- **For astronomers:** From `29.69` continuous hours of public **JWST Cycle 3 GO 5022** NIRSpec BOTS `CLEAR/PRISM` (`0.65-5.20 um`) observations of ultra-hot Jupiter **WASP-103 b** (**PI: Susana C. C. Barros**; `77,373` raw integrations across 15 Stage-2 `calints` and 6 Stage-3 `x1dints` segments, verified against 10 live STScI S3 raw pixel/DQ/timestamp byte offsets), this release establishes an open, warning-free, 100% offline-reproducible five-pillar quantitative benchmark. Prior public conference disclosures on GO 5022 (**Akinsanmi, Lendl & Barros, EGU26-10042**; **Barros & Akinsanmi, Exoplanets 6 Zenodo 21474648**) and prior HST/Spitzer studies (**Kreidberg et al. 2018, AJ 156, 17** for likely dayside inversion and partial water dissociation; single-author **Changeat 2022, AJ 163, 106** for H2 dissociation) are explicitly credited; no refereed paper, arXiv preprint, or SkyDex finding on GO 5022 existed through the `2026-12-29 UTC` cutoff. Across the five coupled pillars: (1) direct 2D `OOT - InTransit` deblending measures visual companion WASP-103 B directly on the detector at Ks `dy = -1.867 +/- 0.024 px` and `F_B/F_A = 0.1458 +/- 0.0039` (with a `-0.0120` red turnover from `3.0-3.6` to `4.3-5.1 um`, cause left open), quantifies matched-mask `1/f - Pipe-B` red-edge sensitivity (`+19.51, +87.03, +773.68 ppm`), and retracts a dilution-only explanation of the `+433.7 to +436.7 ppm` Spitzer Ch2 offset; (2) isolating repeated dual-eclipse IR spectral structure (**`A · E2 · [PHYS]`**), `E1` (`3693.2 +/- 32.1 ppm`) and `E2` (`3712.0 +/- 26.2 ppm`, 19-bin `r = 0.99302`) repeat a `2.640 - 1.645 um` brightness-temperature contrast (`+202.55 +/- 30.84 K` in E1, `+150.49 +/- 31.03 K` in E2, `min_z = 4.851`) with **`0/1,000` exceedances (`p_95 <= 0.003`)** in matched synchronized 10-minute block-sign nulls running the identical clipping, regression, and 2-start optimizer (`2,000/2,000` starts converged) under both common-T and event-specific-IR-T hypotheses, while archiving the full `19x19` covariance and disclosing poor `M2a` absolute GoF (`53.02 / 13`) and optical `H-`/albedo degeneracy (`dchi2 = 3.17`); (3) the first-harmonic phase shifts by `+6.480 +/- 1.807 deg` (`z = 3.59`, 30-min clustered; eclipse-visibility-weighted **`+6.576 +/- 1.815 deg`**, `z = 3.62`) from `1.55-2.00` to `4.50-5.15 um`, whereas freeing exposure intercepts shifts broadband `F_night` from `+296.99` to `-35.92 ppm` (pedestal non-identifiable); (4) exact analytic-chord quadrature (`5.33e-9 ppm` vs analytic Mandel-Agol) demonstrates that fixed illustrative 1D reference limb darkening raises the fitted tidal fluid Love number `h_f` by **`+1.470`** relative to a relaxed `+/- 0.02` prior (`+2.185` vs `+0.715`; free LD `+0.331`), showing that this single PRISM transit cannot reliably constrain `h_f` without external calibrated LD and multi-transit red-noise calibration; and (5) a true joint 73-transit `12.06`-year weighted timing fit with **Alvarado et al. (2024)** yields **`Pdot = -1.121 +/- 0.979 ms/yr`** (`dchi2 = 1.31`, conditional `95% Q'_star > 2.23e6`, `3-sigma > 1.50e6`, disfavoring `-29 ms/yr` fast decay at `28.5 sigma` nominal without establishing secular decay), while two-event linear dayside gradient scenarios (`g in [-0.10, +0.10]`) span `e cos(w) = +0.000003` to `-0.000541` (`4.20x` full span / `2.10x` half-span of the fixed-template timing error). Independently audited across 3 rounds and certified by **`GPT-6.3 Astra (max)` R3 (`S · E2 · [PHYS]`, `VERDICT: ASTRA_CERTIFIED_P2_EUREKA`)**.
- **Plain-language summary:** WASP-103 b is a tidally stretched, ultra-hot gas giant whipped around its star every `22.2 hours`, visually blended with a faint neighbor star only a quarter-arcsecond away. Using `29.7 hours` of continuous public James Webb Space Telescope prism spectra covering two eclipses and one full transit, we built an open, fully reproducible five-part benchmark that cleanly untangles the neighbor star on the detector, confirms a repeatable infrared brightness-temperature contrast across both eclipses against 1,000 matched red-noise simulations, tracks how the planet's brightest face shifts with wavelength, and anchors a 12-year orbital clock showing the planet is not spiraling rapidly into its star. Crucially, our exact geometric transit audit proves that tiny assumptions about how the host star's brightness fades near its edge shift the inferred tidal deformation parameter (`h_f`) by `+1.47`, far larger than the formal error bar, showing that measuring the planet's interior stiffness from a single prism transit alone requires externally calibrated star-limb models.

## Certified Five-Pillar Summary (`GPT-6.3 Astra max` R3)

| Pillar | Primary Certified Quantity | Control / Sensitivity Benchmark | Scope & Restraint |
|---|---|---|---|
| **1. 2D Deblending** | Ks `dy = -1.867 +/- 0.024 px`, `F_B/F_A = 0.1458 +/- 0.0039` | Red decline `-0.0120` (`95% CI [+0.0005, +0.0308]`); matched `1/f - B` `+19.5, +87.0, +773.7 ppm` | Cause of red decline open; Spitzer Ch2 dilution-only claim retracted (`+433.7 ppm` gap) |
| **2. Dual Eclipses (`A·E2`)** | `E1 = 3693.2`, `E2 = 3712.0 ppm` (`r = 0.99302`); `2.640 - 1.645 um` `+202.6 / +150.5 K` | **`0 / 1,000`** matched synchronized 10-min nulls (`2,000/2,000` starts converged; common-T & event-T, `p_95 <= 0.003`) | `M2a` GoF `53.02/13`; `H-`/albedo degenerate (`dchi2 = 3.17`); no single-species claim; limb `B·E1` |
| **3. Chromatic Phase** | 1st-harmonic contrast `+6.480 +/- 1.807 deg` (`z = 3.59`, 30-min clustered) | Visibility-weighted **`+6.576 +/- 1.815 deg` (`z = 3.62`)**; broadband `F_night` `+297.0` vs `-35.9 ppm` | Nightside pedestal non-identifiable; pressure-level / cloud inversions withheld |
| **4. Exact-Chord `h_f` LD** | Fixed 1D LD `+2.185 +/- 0.202` vs `0.02` prior **`+0.715 +/- 0.356`** (`+1.470` shift) | `5.33e-9 ppm` vs Mandel-Agol; free LD `+0.331`; `n_sub=4` shifts `-0.017..-0.141`; 52 nodes archived | Single PRISM transit insufficient to constrain `h_f`; interior exclusion withheld |
| **5. Joint 12.06-Yr Timing** | `73` transits: **`Pdot = -1.121 +/- 0.979 ms/yr`** (`dchi2 = 1.31`) | Conditional `95% Q'_star > 2.23e6` (`3-sigma > 1.50e6`); `-29 ms/yr` disfavored `28.5 sigma`; `g in [-0.1, +0.1]` spans `4.20x` `ecosw` err | Neither secular decay nor positive-hint reversal established; map-timing degeneracy disclosed |

## Prior Work, Provenance & Offline Reproducibility

- **Credits:** Public **JWST Cycle 3 GO 5022** (PI: Susana C. C. Barros), **Akinsanmi, Lendl & Barros (EGU26-10042)**, **Barros & Akinsanmi (Exoplanets 6, Zenodo `21474648`)**, **Kreidberg et al. (2018, AJ 156, 17)**, **Changeat (2022, AJ 163, 106)**, **Wollert & Brandner (2015)**, **Ngo et al. (2016, ApJ 827, 8)**, **Barros et al. (2022)**, and **Alvarado et al. (2024)**.
- **Permanent Zenodo Archive (`v1.0.0`, sealed `bundle_p2_wasp103_go5022_v3/` + verbatim `ASTRA_AUDIT_R1-R3.md`):** [10.5281/zenodo.25758151](https://doi.org/10.5281/zenodo.25758151)
- **Reproducible GitHub Release (`v1.0.0`, `MANIFEST_SHA256.json` SHA-256 `546ef4e5a4961b8cd525380493831375c32667c012db752f4ca572cef7d9f9b9`):** [https://github.com/Belzedar94/wasp103b-jwst-go5022-reproducible-benchmark/releases/tag/v1.0.0](https://github.com/Belzedar94/wasp103b-jwst-go5022-reproducible-benchmark/releases/tag/v1.0.0)
