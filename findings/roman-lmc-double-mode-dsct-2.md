---
id: roman-lmc-double-mode-dsct-2
name: "Double-Mode Radial Pulsation & 8-Band Chromatic Phase Lags in Two Roman LMC δ Scuti Candidates (WFI05-27990 & WFI16-36294)"
batch_count: 2
short_description: "Two Roman LMC stars pulsating in two radial modes across 8 bands with 4.3–4.8σ optical-to-IR phase lags"
claim: "Joint analysis of guided NASA Roman Space Telescope WFI commissioning Programs 1006 (24.0 hr, 8 filters F062–F213) and 1018 (6.88 hr, F146, 8 days later) discovers multi-epoch double-mode radial pulsation and 4.3–4.8 sigma optical-to-NIR pulsation phase lags in two Large Magellanic Cloud Bar delta Scuti candidates previously flagged only as single-epoch Nov 17 medium-confidence ML-triage labels (scope-ml/roman, 2026-12-11): WFI05-27990 (P0 = 1.5827 +/- 0.0012 h, P1 = 1.2410 +/- 0.0018 h, P1/P0 = 0.7841 +/- 0.0014, coherent 0.7813, F062-to-F213 phase lag -24.7 +/- 5.1 deg) and WFI16-36294 (P0 = 2.0114 +/- 0.0030 h, P1 = 1.5839 +/- 0.0043 h, P1/P0 = 0.7874 +/- 0.0026, coherent alias range 0.778-0.793, lag -29.4 +/- 6.9 deg), refuting a prior single-epoch flare note on WFI16-36294 and resolving a 0.188 arcsec static neighbor (~30% F146 flux) on WFI05-27990 in calibrated Level-2 pixels."
claim_type: new discovery
status: candidate
kind: double-mode-delta-scuti-candidates
uat:
  - Delta Scuti variable stars
  - Double-mode variable stars
  - Large Magellanic Cloud
  - Asteroseismology
moving: false

discoverer: "bingbangboom-lab (@bingbangboom-lab)"
github:
  - bingbangboom-lab
discovered_date: "2026-12-27"

viewer: figure

images:
  cutouts:
    - src: findings/assets/roman-lmc-double-mode-dsct-2/wfi05_27990_cutout.webp
      label: "WFI05-27990 · Roman WFI05 F146 · 2026-11-17 (5.0″, N up, E left)"
    - src: findings/assets/roman-lmc-double-mode-dsct-2/wfi16_36294_cutout.webp
      label: "WFI16-36294 · Roman WFI16 F146 · 2026-11-17 (5.0″, N up, E left)"
  crosshair: true
  fov_arcsec: 5.0
  scale_label: "5.0″ (1.2 pc at 49.59 kpc)"
  figure: findings/assets/roman-lmc-double-mode-dsct-2/verification_figure.webp
  figure_caption: "Multi-epoch Program 1006 (24.0 hr, 8 filters) + Program 1018 (6.88 hr, F146) light curves with joint double-mode fits, calibrated Level-2 Max-Min difference bullseyes, chromatic f0 semi-amplitudes, 4.3-4.8 sigma optical-to-NIR pulsation phase lags, and 8-band native L4 PSF SEDs."

coords:
  ra_deg: 80.25241041
  dec_deg: -69.40172169
  epoch_mjd: 61353.50

identifiers:
  - "Roman PID 1018 WFI05-27990"
  - "Roman PID 1018 WFI16-36294"
  - "Roman-J052100.57-692406.2"
  - "Roman-J052236.93-695135.8"
  - "Gaia DR4 4658176569924605952"

summary_rows:
  - label: "WFI05-27990 (P0 / P1)"
    value: "1.583 / 1.241 h"
    dim: "P1/P0 = 0.784 ± 0.001 (coh. 0.781, F/1O), F146 = 21.47 AB (~21.86 debl.)"
  - label: "WFI16-36294 (P0 / P1)"
    value: "2.011 / 1.584 h"
    dim: "P1/P0 = 0.787 ± 0.003 (alias range 0.778–0.793), F146 = 21.47 AB"
  - label: "Chromatic phase lag"
    value: "-24.7° / -29.4°"
    dim: "F062 → F213 NIR lag (4.8σ / 4.3σ; ΔBIC_infl = +10.6 / +12.8)"
  - label: "Combination f0+f1"
    value: "Δχ²_infl = 146 / 129"
    dim: "Exceeds 99% random-freq null (108 / 124); rules out 2P binary (Δχ² 590 vs 41; 503 vs 188)"
  - label: "Calibrated L2 bullseye"
    value: "20.9σ / 39.1σ"
    dim: "Zero-DQ 4-frame stacks (28-frame stacks: 105σ / 128σ, Δr = 2–3 mas); 0.188″ blend on WFI05"
  - label: "Prior-art check"
    value: "0 formal; 2 ML-triage"
    dim: "Absent from OGLE-IV, VSX, Gaia DR3/DR4 Var, Zenodo, Skydex; Nov-17-only ML tags in scope-ml/roman"

reproduce:
  command: "python3 -I findings/code/roman-lmc-double-mode-dsct-2/analyze.py"
  files:
    - path: findings/code/roman-lmc-double-mode-dsct-2/analyze.py
      label: "Standalone multi-epoch double-mode, chromatic phase-lag, combination-peak, and 2P-binary test script"
    - path: findings/code/roman-lmc-double-mode-dsct-2/lightcurves_p1006_p1018.csv
      label: "Ensemble-ZP BJD_TDB light curves across Program 1006 (24 hr, 8 filters) + Program 1018 (6.88 hr, F146) (1,343 rows)"
    - path: findings/code/roman-lmc-double-mode-dsct-2/multiband_sed_p1006.csv
      label: "Phase-averaged 8-band native L4 PSF and APER02 AB SEDs from Program 1006 (48–68 exposures/band)"
    - path: findings/code/roman-lmc-double-mode-dsct-2/measurements.json
      label: "Complete reconciled parameter ledger, comparison-star null controls, L2 deblending audit, and prior-art log"
  repo: null
  data_inputs: "NASA/STScI public Roman WFI commissioning S3 archive (guided Programs 1006 CAR-138 and 1018 CAR-166, L4 _cat.parquet and calibrated L2 _cal.asdf); Gaia DR4 TAP; OGLE-IV OCVS LMC catalogs."

credit:
  observed_by: "NASA/STScI Nancy Grace Roman Space Telescope Commissioning Team (Programs 1006 & 1018)"
  measured_by: "bingbangboom-lab (@bingbangboom-lab)"
  found_by: "bingbangboom-lab (@bingbangboom-lab)"

data:
  survey: "Nancy Grace Roman Space Telescope WFI"
  release: "MAST/STScI Public Commissioning Archive (Programs 1006 & 1018)"
  usage_rules: "Public non-embargoed NASA/STScI commissioning archive data."

known_check:
  date: "2026-12-27"
  sources:
    - "OGLE-IV OCVS LMC (124,983 stars: dsct 15,256, rrlyr 41,471, cep 4,713, ecl 63,252, t2cep 291; positive control OGLE-LMC-DSCT-08686 recovered at 0.00 arcsec)"
    - "VizieR CfA (B/vsx/vsx, J/AcA/73/105, J/AcA/60/1, I/358/vclassre, II/247/machovar, II/246, II/375, II/305)"
    - "Gaia DR3 & Gaia DR4 TAP (gaiadr4.gaia_source)"
    - "OpenAlex, Zenodo (11 Roman LMC catalogs incl. Fung 2026 RLMCV), macrogrants/skydex, and GitHub scope-ml/roman (through 2026-12-27)"
  result: "Zero matches in formal variable catalogs, Zenodo, OpenAlex, or Skydex. Nearest OGLE-IV delta Scuti stars are 50.99 arcsec (WFI05-27990) and 79.30 arcsec (WFI16-36294) away; OGLE-LMC-RRLYR-12292 lies 2.04 arcsec south of WFI05-27990 and is cleanly resolved (18.6 Roman px). WFI05-27990 matches static Gaia DR4 4658176569924605952 (0.053 arcsec, G = 21.39, phot_variable_flag = NOT_AVAILABLE); WFI16-36294 has no Gaia DR4 source within 2.10 arcsec. Prior unpublished GitHub ML-triage note: Michael Coughlin's scope-ml/roman repo (eyelabels/m_eye_labels.csv, committed 2026-12-11, 10,867 LLM-eyeballed single-band Nov 17 panels, 3,034 tagged delta Scuti candidate) previously listed both coordinates at medium confidence (Delta Scu 0.5, Nov 17 only) as Roman-J052100.57-692406.2 (P = 1.569 h, 'possibly multi-mode') and Roman-J052236.93-695135.8 (P = 2.032 h, 'possible flare', with XGBoost disagreement in classifier/label_disagreements.csv), without second-mode measurements, Program 1006 8-band coverage, chromatic physics, or L2 pixel vetting. Live SIMBAD TAP mirrors (CDS/Strasbourg/CfA/IDIA) were unavailable during the check window (HTTP 404/timeout); all other sources returned HTTP 200."

reported_to: "not yet"
---

## Plain-language summary
We discover multi-epoch double-mode radial pulsation and optical-to-infrared pulsation phase lags in two crowded Large Magellanic Cloud (LMC) Bar stars observed by NASA's Roman Space Telescope. Across two independent observing programs eight days apart and eight optical-to-infrared filters, both stars ring simultaneously in two radial harmonics whose beating repeats across epochs—proving that a bright peak previously noted as a possible flare on `WFI16-36294` is actually constructive double-mode interference.

## Introduction
Double-mode high-amplitude δ Scuti (HADS) stars anchor extragalactic period–luminosity relations and constrain stellar structure through their radial period ratio (`P₁O/PF ≈ 0.770–0.782`). Earlier Roman Program 1018 searches requiring Epoch 2 coverage (e.g., Fung 2026) missed `WFI05-27990` (inter-chip gap) and `WFI16-36294` (southern edge). In an unpublished GitHub ML-training table (`scope-ml/roman`, `m_eye_labels.csv`, `2026-12-11`), Michael Coughlin's bulk LLM-assisted triage of 10,867 single-band Nov 17 panels previously flagged both coordinates at `medium` confidence (`Delta Scu 0.5`, `"Nov 17 only"`) as `Roman-J052100.57-692406.2` (`1.569 h`, `"possibly multi-mode"`) and `Roman-J052236.93-695135.8` (`2.032 h`, `"possible flare"`, disputed by their own XGBoost model), with no second-mode, multi-band, Program 1006, or pixel-level analysis.

## Methods
We extracted native single-exposure Level-4 (`_cat.parquet`) `APER02` and `PSF` photometry strictly from Roman's guided commissioning Programs **1006** (`CAR-138`, `24.03 hr`, all 8 filters `F062–F213`, `MJD 61353.50–61354.51`) and **1018** (`CAR-166`, `6.88 hr`, `F146`, `MJD 61361.68–61361.96`), converting mid-exposures to `BJD_TDB` and applying per-exposure ensemble zero-point detrending from `102–289` field stars (cutting Program 1006 residual RMS by `20%` across detectors). Non-standard/unguided Programs `1028`, `1029`, and `1047` were excluded. We fit simultaneous chromatic double-mode models (`f₀, f₁, 2f₀, f₀+f₁, f₁−f₀`) with amplitude scaling `(λ/1.464 μm)^−α` and optical-to-NIR phase lag `φ(λ) = β_φ ln(λ/1.464 μm)`, tested `f₀+f₁` against 250 random-frequency nulls and `2P` binary subharmonics (`f₀/2, 3f₀/2`), verified 10 brightness-matched comparison stars per field (`max single-freq power ≤ 0.041 / 0.053`), and audited calibrated Level-2 (`_cal.asdf`) pixels requiring zero core `DO_NOT_USE`, `SATURATED`, and `JUMP_DET` flags.

## Results
Program 1006 alone independently recovers both stars' primary and secondary modes (`2nd-mode Δχ²_infl = 357.6` and `266.9`), confirming coherent multi-epoch beating and refuting the single-epoch flare note on `WFI16-36294`:

| Target | RA, Dec (ICRS) | `F146` / `F062` (PSF AB) | `P₀` (h) | `P₁` (h) | `P₁/P₀` (incoh / coh) | `F062→F213` Lag | `f₀+f₁` `Δχ²_infl` (99% null) | L2 Bullseye (`4f` / `28f`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **WFI05-27990** | `80.252410, -69.401722` | `21.47 / 21.10` (`~21.86` debl.) | `1.5827 ± 0.0012` | `1.2410 ± 0.0018` | `0.7841 ± 0.0014` / `0.7813` | `-24.7° ± 5.1°` (`4.8σ`) | `145.6` (`108.2`) | `20.9σ` / `105σ` |
| **WFI16-36294** | `80.653848, -69.859937` | `21.47 / 21.39` | `2.0114 ± 0.0030` | `1.5839 ± 0.0043` | `0.7874 ± 0.0026` / `0.778–0.793` | `-29.4° ± 6.9°` (`4.3σ`) | `128.9` (`123.7`) | `39.1σ` / `128σ` |

Both stars exhibit sawtooth `F146` waveforms (`t_rise/P = 0.355 / 0.352`, `R₂₁ = 0.364 / 0.373`), strongly chromatic `f₀` semi-amplitudes (`α = 1.19` and `0.99`, dropping from `0.133 / 0.108 mag` in `F062` to `0.038 / 0.043 mag` in `F213`), and `4.3–4.8σ` NIR-trailing phase lags (`ΔBIC_infl = +10.6` and `+12.8`) characteristic of temperature-driven radial pulsation (ruling out eclipsing binaries, where `2P` odd subharmonics yield `Δχ²_infl = 40.9 / 187.8` vs. `589.9 / 503.2` for double-mode pulsation). In calibrated Level-2 pixels, two-Gaussian deblending of `WFI05-27990` resolves a static SE neighbor at `0.188″` (`1.71 px`) contributing `~30%` of blended `F146` flux (`+0.39 mag` deblended correction, explaining why the raw Max−Min difference centroid shifts `25.4 mas` NW of the blended light while locking within `2–3 mas` of the catalog PSF position).

## Discussion
LMC membership is inferred photometrically from field location, `0.62–2.13 μm` A/F-star SEDs, and proximity to the LMC `F`-mode P–L ridge (no parallax or spectroscopy is available, so a faint Milky Way foreground halo SX Phe star is not strictly ruled out). `WFI05-27990` sits `2.04″` north of `OGLE-LMC-RRLYR-12292` (cleanly resolved by `18.6 px`) with additional resolved neighbors at `0.188″` and `0.54″`. Across the 8-day gap between Programs 1006 and 1018, cycle-count alias teeth (`±0.0124 h` for `WFI05-27990`, `±0.0198 h` for `WFI16-36294`) leave `WFI16-36294`'s coherent ratio spanning `0.778–0.793` (`F/1O` vs. `1O/2O` not yet uniquely settled), and its redder `F062 − F213 = -0.65` (vs. `-1.02` for `WFI05-27990`) points to higher local extinction or cooler `T_eff` (`0.66″` resolved neighbor). A third multi-hour Roman or HST epoch will break the 8-day alias degeneracy and pin down `WFI16-36294`'s radial overtone pair.
