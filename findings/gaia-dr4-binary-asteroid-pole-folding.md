---
id: gaia-dr4-binary-asteroid-pole-folding
name: "Northern-Hemisphere Pole Folding (242/242 = 100%) and 0.35 mas Astrometric Wobble Selection Bias in Gaia DR4 Binary Asteroids"
short_description: "All 242 Gaia-solved binary-asteroid poles fold north (+11.4 sigma fake excess); 0.35 mas wobble floor biases k1"
batch_count: 719
claim: >-
  Auditing all 719 binary-asteroid physical models (718 unique minor planets; 494 with solved orbital poles) in ESA Gaia DR4 AstrometricSatellitePhysModel cross-matched against 1,200 rows of astrometric_satellite_detections exposes two catalog systematics that dominate naive population analyses. First, splitting the 494 solved poles by coordinate quantization shows that the 252 integer-grid literature/DAMIT priors span [-90 deg, +87 deg] nearly symmetrically (132/252 = 52.4% prograde, median +5.0 deg), whereas all 242 Gaia-derived non-integer poles (242/242 = 100.0%) are folded into the northern ecliptic hemisphere (pole_lat in [+0.01 deg, +90.00 deg], median +65.0 deg) by the unbroken astrometric mirror-plane sign degeneracy. Mixing both subsets produces a spurious +11.43 sigma prograde asymmetry (374/494 = 75.7%). Restricting to the unbiased 252 signed DAMIT poles still recovers strong YORP bipolar obliquity clustering (<|sin(beta)|> = 0.6581 +/- 0.0174 vs. 0.5000 isotropic, KS D = 0.2883, p = 4.84e-19). Second, the steep raw size trend in light-center offset k1 (p = 1.17e-27) is driven primarily by a nearly flat ~0.35 mas astrometric wobble detection floor as apparent diameter shrinks 19x from 48.0 mas (D > 80 km) to 2.51 mas (D < 5 km) (Spearman rho(k1, wobble/app_diam) = +0.450, p = 4.8e-26), while the upper decile p90(k1) stays flat across 0-40 km (0.301-0.312) and drops only above 40 km (0.259-0.263).
claim_type: catalogue audit
status: confirmed
kind: binary-asteroid-catalogue-systematics-audit
uat:
  - Binary asteroids
  - Asteroid dynamics
  - Astrometry
  - Main belt asteroids
  - Gaia
moving: true
discoverer: "Ayan Mitra, Phuong M. Cao (@pmcao)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: "findings/assets/gaia-dr4-binary-asteroid-pole-folding/fig1_binary_asteroid_yorp_and_folding.webp"
  figure_caption: "Three-panel audit of ESA Gaia DR4 AstrometricSatellitePhysModel: separation of symmetric integer-grid DAMIT poles (52.4% prograde) from 100% northern-hemisphere-folded Gaia non-integer poles, bipolar |sin(beta)| YORP obliquity clustering, and k1 evolution across asteroid size regimes."
summary_rows:
  - label: Catalog audited
    value: "719 models (718 MPs · 494 poles)"
    dim: "100% of ESA Gaia DR4 AstrometricSatellitePhysModel cross-matched with 1,200 detections"
  - label: Spurious prograde bias
    value: "242/242 (100.0%) folded North"
    dim: "Non-integer Gaia poles lie in [+0.01, +90.00] deg vs. 132/252 (52.4%) integer DAMIT poles -> fake +11.43 sigma excess"
  - label: Unbiased YORP clustering
    value: "<|sin(beta)|> = 0.6581 +/- 0.0174"
    dim: "Within the 252 signed DAMIT poles (KS D = 0.2883, p = 4.84e-19; 49.2% at |beta| > 45 deg)"
  - label: Wobble detection floor
    value: "~0.35 mas floor (rho = +0.450)"
    dim: "Apparent diameter shrinks 19x (48.0 -> 2.51 mas); p90(k1) flat 0-40 km (0.301-0.312), drops >40 km"
  - label: Usage guidance
    value: "Use |sin(beta)| or DAMIT subset"
    dim: "Model ~0.35 mas wobble floor before interpreting k1 size trends (Mitra & Cao 2026)"
reproduce:
  command: "python3 findings/code/gaia-dr4-binary-asteroid-pole-folding/verify.py"
  files:
    - path: findings/code/gaia-dr4-binary-asteroid-pole-folding/verify.py
      label: Offline deterministic verification of hemisphere folding, DAMIT YORP clustering, and wobble-floor correlation
    - path: findings/code/gaia-dr4-binary-asteroid-pole-folding/astrometric_satellite_phys_model_719.csv
      label: All 719 rows of ESA Gaia DR4 AstrometricSatellitePhysModel (poles, k1, k2, relative separation)
    - path: findings/code/gaia-dr4-binary-asteroid-pole-folding/astrometric_satellite_detections_1200.csv
      label: All 1,200 rows of ESA Gaia DR4 astrometric_satellite_detections (radius, apparent diameter, wobble amplitude)
  repo: null
  data_inputs: "ESA Gaia DR4 gaiadr4.astrometric_satellite_phys_model (719 rows) and gaiadr4.astrometric_satellite_detections (1,200 rows)."
credit:
  observed_by: "ESA Gaia"
  measured_by: "ESA/Gaia/DPAC (DR4); Mitra & Cao (2026)"
  found_by: "Ayan Mitra and Phuong M. Cao (@pmcao)"
data:
  survey: "ESA Gaia DR4"
  release: "Gaia DR4 (2026)"
  usage_rules: "Public ESA Gaia DR4 Solar System binary-asteroid tables."
known_check:
  date: "2026-12-26"
  sources:
    - ESA Gaia DR4 archive
    - NASA ADS
    - SkyDex catalog & PRs
  result: "Distinct from B. Jordan\x27s Gaia DR4 SSO wobble/dark-comet/GR survey (gaia-dr4-3d-icrs-binary-asteroids-phase-gr-yukawa) and H. Wasserbaech\x27s stellar-binary turning-sense audit (gaia-binary-orbit-turning-sense, PR #4005) and single-system TNO moon notes (PR #4016, #4032). No prior SkyDex or ADS audit documents the 242/242 northern-hemisphere pole folding or 0.35 mas wobble-floor k1 bias in gaiadr4.astrometric_satellite_phys_model."
---

## Summary

We audited all **719** physical binary-asteroid solutions (**718** unique minor planets, **494** with solved orbital poles) in ESA Gaia DR4 `AstrometricSatellitePhysModel`, cross-matched against all **1,200** rows of `astrometric_satellite_detections`. Two catalog-level systematics dominate naive population analyses and must be accounted for before drawing physical conclusions about binary-asteroid spin-orbit alignment or formation channels.

## 1. 100% Northern-Hemisphere Folding of Gaia-Solved Poles (+11.43σ Spurious Prograde Excess)

Pooling all 494 solved poles yields **374/494 (75.7%)** with `pole_lat > 0` ($z = +11.43\sigma$; 164 above $+60^\circ$ vs. 40 below $-60^\circ$). Splitting by coordinate quantization exposes the exact mechanism:

- **252 integer-grid literature/DAMIT poles:** span $[-90^\circ, +87^\circ]$ nearly symmetrically (**132/252 = 52.4%** prograde, median $+5.0^\circ$).
- **242 non-integer Gaia-solved poles:** **242/242 (100.0%)** lie strictly in $[+0.01^\circ, +90.00^\circ]$ (median $+65.0^\circ$) because astrometric orbit fitting alone leaves the mirror-plane sign degenerate and folds all solutions into the northern ecliptic hemisphere.

Because hemisphere folding preserves $|\sin\beta|$, testing bipolar obliquity clustering strictly inside the unbiased 252 signed DAMIT poles confirms genuine YORP alignment: $\langle|\sin\beta|\rangle = 0.6581 \pm 0.0174$ vs. $0.5000$ isotropic (KS $D = 0.2883$, $p = 4.84 \times 10^{-19}$; $49.2\%$ at $|\beta| > 45^\circ$, $27.4\%$ at $|\beta| > 60^\circ$).

## 2. The ~0.35 mas Wobble Floor Drives the Raw $k_1$–Size Trend

Cross-matching against `astrometric_satellite_detections` shows that Gaia\x27s astrometric wobble floor is nearly flat at **~0.35 mas** ($p_{10} = 0.31$–$0.38$ mas across $D = 1$–$80$ km), while apparent diameter shrinks **$19\times$** from $48.0$ mas ($D > 80$ km) to $2.51$ mas ($D < 5$ km). Consequently, the lower envelope $p_{10}(k_1)$ jumps from $0.107$ ($D = 20$–$40$ km) to $0.248$ ($D < 5$ km) directly from `wobble_amplitude / average_apparent_diam` (Spearman $\rho = +0.450$, $p = 4.8 \times 10^{-26}$). By contrast, the upper decile $p_{90}(k_1)$ stays flat across $0$–$40$ km ($0.301$–$0.312$) and drops only above $40$ km ($0.259$–$0.263$), cleanly isolating the physical transition from YORP-fission pairs to large-body impact moons.

## Usage Guidance

Population studies using Gaia DR4 `AstrometricSatellitePhysModel` should (1) analyze $|\sin\beta|$ or isolate integer-grid literature poles before testing prograde-retrograde balance, and (2) forward-model the $\sim 0.35$ mas astrometric wobble floor before interpreting $k_1$ size trends.
