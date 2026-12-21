---
id: pysr-asteroseismic-scale-height-law
name: Scale-Height and Thermal-Opacity Law for Asteroseismic Stellar Radii
short_description: Two-parameter PySR law beats Kjeldsen & Bedding (1995) by ΔBIC = −1887 and 4D stellar grids without EvolSt
claim: "Using PySR symbolic regression on 5,200 Kepler stars spanning four decades in ν_max (0.39–4197 μHz) with spectroscopic-T_eff-free Gaia DR3 + 2MASS interferometric surface-brightness-color radii (R_SBCR), we discover a solar-exact, zero-intercept two-parameter law — log10(R / R_KB95) = α(1/n_max² − 1/n_max,⊙²) − β e^(−[Fe/H]) (log10(T_eff / T_eff,⊙))² with n_max ≡ ν_max / Δν, α = 2.947 ± 0.118, β = 4.618 ± 0.156 (free-exponent check: p = 1.975 ± 0.070, c = 1.024 ± 0.067), plus a one-parameter partner (A = 3.110 ± 0.097) — that requires zero evolutionary-state labels or stellar-model lookup tables, beats Kjeldsen & Bedding (1995) by ΔBIC = −1887 (OOF RMSE 0.02315 vs 0.02780 dex, p = 0.0005), beats 4D stellar grids (Sharma+16, GARSTEC, 2025 APOKASC-3 Full) on clean APOKASC-3 giants and cross-pipeline SYD→COR checks, extrapolates zero-shot into luminous tip-of-RGB giants (R² = +0.257 vs −0.35 to −0.64), transfers zero-shot to K2+GALAH (N = 538), 15 distance-free eclipsing binaries (1p: 7.28% → 5.04%), M4 (N = 75), and TESS SCVZ (1p ΔBIC = −39.5), and clears EIV (32–82× above null), Malmquist (1300×), and parallax zero-point controls."
claim_type: new discovery
kind: astrophysical-scaling-law
uat:
  - Asteroseismology
  - Red giant stars
  - Stellar radii
  - Scaling relations
moving: false
hunt: symbolic-regression-laws
discoverer: "Joshua Wolk (@WoshuaJolk)"
discovered_date: "2026-12-21"
viewer: figure
equation:
  latex: '\log_{10}\!\left(\frac{R}{R_{\mathrm{KB95}}}\right) = \alpha\left(\frac{1}{n_{\max}^2} - \frac{1}{n_{\max,\odot}^2}\right) - \beta\,e^{-[\mathrm{Fe/H}]}\left(\log_{10}\frac{T_{\mathrm{eff}}}{T_{\mathrm{eff},\odot}}\right)^2'
  params: 'α = 2.947 ± 0.118, β = 4.618 ± 0.156 · n_max ≡ ν_max / Δν (n_max,⊙ = 22.872), T_eff,⊙ = 5772 K · 1p partner: A = 3.110 ± 0.097'
  baseline: 'ΔBIC = −1887 vs. KB95 (N=5,200); beats Sharma+16, GARSTEC & 2025 APOKASC-3 4D grids with zero EvolSt'
images:
  figure: "findings/assets/pysr-asteroseismic-scale-height-law/asteroseismic_scale_height_law_figure.webp"
  figure_caption: "Scale-height asteroseismic law: (A) PySR Pareto front, (B) 4-decade scaling & RC/RGB split, (C) zero-shot surveys, (D) EIV & null controls."
summary_rows:
  - label: headline law (2p / 1p)
    value: "α(n_max⁻² − n_max,⊙⁻²) − β e^(−[Fe/H])(log₁₀ T/T_⊙)²"
    dim: "α=2.95±0.12, β=4.62±0.16 (free exp: p=1.98±0.07, c=1.02±0.07) · 1p A=3.11±0.10"
  - label: Kepler 5F spatial CV
    value: "OOF = 0.02315 dex (5.36% · MAD 0.01589)"
    dim: "ΔBIC = −1887 vs KB95 (0.02780) · −1208 vs Guggenberger+16 · −61 vs 5p power law"
  - label: vs 4D stellar grids
    value: "APOKASC-3 Giants: 0.02136 dex (R²=+0.308)"
    dim: "Beats Sharma+16 (0.0244), GARSTEC (0.0251) & APOKASC-3 Full (0.0240) with zero EvolSt"
  - label: luminous RGB extrap
    value: "ν_max≥15 → <15 μHz: 0.0382 dex (R²=+0.257)"
    dim: "4D grids collapse: Sharma+16 R²=−0.38, GARSTEC −0.64, APOKASC-3 Full −0.35"
  - label: zero-shot surveys
    value: "K2 7.45% · 15 EBs 5.04% (1p) · M4 16.3%"
    dim: "K2 ΔBIC=−179 (beats Sharma+16) · 15 EBs −31% · M4 ΔBIC=−31 · TESS 1p ΔBIC=−39.5"
  - label: EIV & null controls
    value: "32–82× above EIV · 1300× above Malmquist"
    dim: "Cross-pipeline SYD→COR beats APOKASC-3 Full · ±15 μas ZP & high-A_V holdouts pass"
reproduce:
  command: "PYTHON_JULIACALL_THREADS=1 python3 findings/code/pysr-asteroseismic-scale-height-law/reproduce.py"
  files:
    - path: findings/code/pysr-asteroseismic-scale-height-law/reproduce.py
      label: End-to-end Kepler CV, 4D grid benchmarks, 4 zero-shot surveys, controls, and diagnostic figure
    - path: findings/code/pysr-asteroseismic-scale-height-law/build_datasets.py
      label: Live public VizieR/Gaia/APOGEE fetcher & spectroscopic-Teff-free Gaia+2MASS SBCR radius pipeline
    - path: findings/code/pysr-asteroseismic-scale-height-law/physics_baselines.py
      label: Canonical baselines (KB95, Mosser+13, Guggenberger+16, Viani+17, Fair 5p power law)
    - path: findings/code/pysr-asteroseismic-scale-height-law/controls_suite.py
      label: EIV, Malmquist, permutation, flux/parallax shuffle, parallax ZP, and nuisance residual controls
    - path: findings/code/pysr-asteroseismic-scale-height-law/run_pysr_search.py
      label: Pre-registered PySR symbolic regression searches across Kepler unified catalog
    - path: findings/code/pysr-asteroseismic-scale-height-law/pareto.csv
      label: Final PySR accuracy-vs-complexity Pareto frontier on Kepler unified (N=5,200)
    - path: findings/code/pysr-asteroseismic-scale-height-law/pareto_initial.csv
      label: Initial exploratory PySR Pareto frontier across balanced and unweighted runs
    - path: findings/code/pysr-asteroseismic-scale-height-law/summary_validation.json
      label: Frozen constants, bootstrap CIs, 4D grid & zero-shot benchmarks, and all control audits
  data_inputs: "Public VizieR & Gaia archives: APOKASC-3 (Pinsonneault+25, J/ApJS/276/69), Serenelli+17 Kepler dwarfs/subgiants (J/ApJS/233/23), K2 GAP DR3 + GALAH (Zinn+22, J/ApJ/926/191), TESS SCVZ (Stello+22, J/MNRAS/512/1677), 15 dynamical eclipsing binaries (Gaulme+16, Brogaard+18, Benbakoura+21), M4 cluster giants (Tailo+22), Gaia DR3, and 2MASS."
credit:
  observed_by: "NASA Kepler/K2 & TESS missions, APOKASC-3, APOGEE, GALAH, ESA Gaia DR3, and 2MASS teams"
  measured_by: "Joshua Wolk (@WoshuaJolk)"
  found_by: "Joshua Wolk (@WoshuaJolk)"
data:
  survey: "Kepler (APOKASC-3 & Serenelli+17), K2 GAP DR3 + GALAH, TESS SCVZ, Dynamical EBs, M4, Gaia DR3, 2MASS"
  release: "Public archival releases (2016–2025)"
  usage_rules: "All input catalogs are public archival releases; derived tables and figures contain no proprietary data."
known_check:
  date: "2026-12-21"
  sources:
    - "Skydex llms.txt & hunts.txt?id=symbolic-regression-laws"
    - "arXiv API & CrossRef API"
    - "Brown (1991), Kjeldsen & Bedding (1995), Mosser+ (2013), Guggenberger+ (2016), Sharma+ (2016), Viani+ (2017), Bellinger+ (2019), Zinn+ (2019, 2022), Pinsonneault+ (2025)"
  result: "Zero existing Skydex entries on asteroseismic scaling laws and zero prior arXiv/CrossRef papers reporting this solar-exact 1–2 parameter Δ(n_max⁻²) − e^(−[Fe/H]) (log T_eff/T_⊙)² law."
reported_to: "not yet"
---

## Plain-language summary

Using symbolic regression on 5,200 Kepler stars measured with independent Gaia DR3 + 2MASS geometric radii, we found a zero-intercept, one-to-two-parameter equation correcting the 35-year-old Kjeldsen & Bedding (1995) asteroseismic radius scaling law across four decades of stellar gravity. Without evolutionary-state labels or 4D stellar-model lookup tables, it beats every classic closed-form law and modern 4D stellar-evolution grids (`Sharma+16`, `GARSTEC`, `2025 APOKASC-3`), extrapolates cleanly into luminous tip-of-RGB giants where 4D grids collapse, and transfers zero-shot across K2, TESS, metal-poor globular cluster M4, and distance-free eclipsing binaries.

## Introduction

Asteroseismic radii and masses across Kepler, K2, TESS, PLATO, and Roman rely on Brown (1991) and Kjeldsen & Bedding (1995): $R_{\mathrm{KB95}}/R_\odot = (\nu_{\max}/\nu_{\max,\odot})(\Delta\nu/\Delta\nu_\odot)^{-2}(T_{\mathrm{eff}}/T_{\mathrm{eff},\odot})^{1/2}$. Because $\nu_{\max}$ lacks a first-principles derivation and $\Delta\nu$ departs from asymptotic theory, KB95 suffers 5–15% systematic biases across metallicity, surface gravity, and evolutionary state (RGB vs. Red Clump), pushing surveys toward 4D numerical grids (`Sharma+16`, `GARSTEC`, `APOKASC-3`) requiring prior evolutionary-state classification.

## Methods

To eliminate spectroscopic-$T_{\mathrm{eff}}$ error-in-variables (EIV) covariance, we built a strictly $T_{\mathrm{eff}}$-free geometric benchmark radius $R_{\mathrm{SBCR}}$ from Gaia DR3 parallaxes ($\varpi/\sigma_\varpi > 20$, $\mathrm{RUWE}<1.2$, Lindegren+21 zero-point) and 2MASS/Gaia interferometric surface-brightness-color relations (cross-checked against MIST $K_s$ bolometric radii) for $N=5,200$ Kepler stars ($0.39$–$4197\,\mu\mathrm{Hz}$: APOKASC-3 giants + Serenelli+17 dwarfs/subgiants). We ran PySR in dimensionless solar-referenced observables $(n_{\max}\equiv\nu_{\max}/\Delta\nu, T_{\mathrm{eff}}/T_\odot, [\mathrm{Fe/H}])$, evaluated 5-fold spatial-block CV, cross-pipeline (`SYD` $\to$ `COR`), and zero-shot luminous-giant extrapolation ($\nu_{\max}\ge 15 \to <15\,\mu\mathrm{Hz}$), and tested frozen parameters zero-shot on K2+GALAH ($538$), 15 distance-free dynamical eclipsing binaries, globular cluster M4 ($75$, $[\mathrm{Fe/H}]=-1.16$), and TESS SCVZ ($834$), alongside 150× EIV mocks, 80× Malmquist mocks, 400× permutations, 200× flux/parallax shuffles, and $\pm 15\,\mu\mathrm{as}$ parallax-ZP shifts.

## Results

PySR's raw complexity-10 frontier snapped onto $\Delta(n_{\max}^{-2}) - ([\mathrm{Fe/H}]-1.43)^2 x_T^2$; rationalizing the metallicity factor to the physically positive power law $e^{-[\mathrm{Fe/H}]} = (Z/Z_\odot)^{-1/\ln 10}$ (confirmed by free-exponent bootstrap: $p = 1.975 \pm 0.070$, $0.36\sigma$ from $2$; $c = 1.024 \pm 0.067$, $0.36\sigma$ from $1$) yields the solar-exact **Scale-Height & Thermal-Opacity Law (`ScaleHeight_2p`)**:

$$\log_{10}\!\left(\frac{R}{R_{\mathrm{KB95}}}\right) = \alpha\left(\frac{1}{n_{\max}^2} - \frac{1}{n_{\max,\odot}^2}\right) - \beta\,e^{-[\mathrm{Fe/H}]}\left(\log_{10}\frac{T_{\mathrm{eff}}}{T_{\mathrm{eff},\odot}}\right)^2$$

with $\alpha = 2.947 \pm 0.118$, $\beta = 4.618 \pm 0.156$, and single-constant partner `ScaleHeight_1p` $A[(n_{\max}^{-1}-n_{\max,\odot}^{-1})^2 - e^{-[\mathrm{Fe/H}]}x_T^2]$ ($A = 3.110 \pm 0.097$). Physically, $n_{\max}^{-2} \equiv (\Delta\nu/\nu_{\max})^2 \propto H_p/R$ tracks both photospheric scale-height sphericity and 2nd-order Tassoul (1980) non-asymptotic p-mode shifts, while $-e^{-[\mathrm{Fe/H}]} x_T^2$ captures metallicity-amplified convective-envelope thermal shifts — automatically reproducing the 7.1% Red-Clump-vs-RGB split with zero `EvolSt` labels.

| Model | $k$ | Kepler OOF RMSE (MAD) | $\Delta$BIC vs KB95 | APOKASC-3 Giants ($4,838$) | Lum. RGB Extrap ($384$) | K2+GALAH ZS ($538$) | 15 Dyn. EBs ZS | M4 Cluster ZS ($75$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| KB95 (1995) | 0 | 0.02780 (0.02205) | 0.0 | 0.02687 | 0.04613 | 0.03673 | 0.03303 (7.3%) | 0.09571 |
| Mosser+13 (asymptotic) | 0 | 0.02713 (0.02185) | −254.6 | 0.02587 | — | 0.03296 | 0.02329 (5.2%) | — |
| Guggenberger+16 | 0 | 0.02604 (0.02062) | −678.8 | 0.02507 | — | 0.03291 | 0.02644 (6.1%) | 0.08811 |
| Sharma+16 / APOKASC-3 4D* | Grid | — | — | 0.02436 / 0.02399 | 0.0521 / 0.0514 | 0.03175 | — | — |
| Fair Power-Law | 5 | 0.02323 (0.01764) | −1826.0 | — | — | — | — | — |
| **`ScaleHeight_1p` (ours)** | **1** | **0.02395 (0.01681)** | **−1542.0** | **0.02214** | **0.03846** | **0.03115** | **0.02269 (5.0%)** | **0.07894** |
| **`ScaleHeight_2p` (ours)** | **2** | **0.02315 (0.01589)** | **−1887.1** | **0.02136** | **0.03821** | **0.03111** | 0.02612 (5.8%) | **0.07802** |

*\*4D grids require evolutionary-state classification (`EvolSt`). Cross-pipeline zero-EIV `SYD`$\to$`COR` ($N=4,397$): `1p` `0.01931` and `2p` `0.01970` both beat `APOKASC-3 Full` (`0.01981`) and `Sharma+16` (`0.01999`).*

All controls pass: `2p` / `1p` reach $31.9\times$ / $81.5\times$ above 150× EIV null mocks ($R^2 = 0.262/0.210$ vs. $0.0082/0.0026$; 5p power law suffers $7\times$ more EIV bias at $0.0582$), $1,300\times$ above Malmquist mocks ($0.0002$), $p=0.0025$ on 400× permutations, $p=0.005$ on 200× flux/parallax shuffles, and hold across $\pm 15\,\mu\mathrm{as}$ ZP shifts, distance bins, MIST BC radii, and held-out $A_V \ge 0.30$ ($N=4,856$).

## Discussion

Caveats: (1) on TESS SCVZ ($N=834$) with noisy photometric SkyMapper $[\mathrm{Fe/H}]$, `ScaleHeight_2p` improves robust MAD by $-7.4\%$ (`0.0363 -> 0.0336`) but metallic-tail outliers raise RMSE (`0.0581` vs. KB95 `0.0572`), whereas `ScaleHeight_1p` beats KB95 in both MAD and RMSE ($\Delta\mathrm{BIC} = -39.5, p=0.0495$); (2) Kepler subgiants ($\nu_{\max}\sim 350$–$1000\,\mu\mathrm{Hz}$) show a $+0.015\,\mathrm{dex}$ excess beneath the solar-stationary quadratic curve (`0.038` vs. KB95 `0.035`); (3) the law predicts the combined radius factor $f_{\Delta\nu}^2/f_{\nu_{\max}}$ rather than separate $f_{\Delta\nu}$ and $f_{\nu_{\max}}$; and (4) future PLATO/Roman dynamical binaries spanning metal-poor giants will decisively test separate mass and radius corrections.
