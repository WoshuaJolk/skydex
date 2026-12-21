---
id: pysr-linear-rossby-spindown-law
name: Linear Rossby Spin-Down Relation for Slow-Sequence FGK Stars (0.12–4 Gyr)
batch_count: 1336
short_description: Two-parameter PySR Rossby relation beats Barnes (2007, 2010) and Angus+19 on held-out cluster ages (0.12–4 Gyr)
claim: "Using PySR symbolic regression on 9 benchmark open clusters (6 distinct age epochs, 0.115–4.0 Gyr, N = 521 slow-sequence FGK dwarfs), we find a two-parameter relation linear in Rossby number — Ro ≡ P_rot / τ_c(T_eff) = 0.2592(±0.0022) + (t / Gyr) exp(−τ_c / 17.14 d) (using Cranmer & Saar 2011 τ_c), plus a T⁴ sibling and a three-parameter self-contained zero-τ_c form — that achieves 0.0450 dex 6-fold leave-one-epoch-out RMSE, beating Barnes (2007) by ΔBIC = −889.7, Barnes (2010) by ΔBIC = −318.5, and 6-parameter Angus+ (2019) by ΔBIC = −323.4 (zero-τ_c 3p beats Angus+19 by ΔBIC = −219.0), while trailing Bouma+23's 56-parameter empirical interpolator gyro-interp on interior epochs (0.0471 vs 0.0323 dex) and breaking down beyond ~4 Gyr (uncapped Sun: 31.1 d vs 25.4 d observed)."
claim_type: new discovery
kind: astrophysical-scaling-law
uat:
  - Stellar rotation
  - Open star clusters
  - Stellar ages
  - Scaling relations
moving: false
hunt: symbolic-regression-laws
discoverer: "Joshua Wolk (@WoshuaJolk)"
discovered_date: "2026-12-20"
viewer: figure
equation:
  latex: '\mathrm{Ro} \equiv \frac{P_{\mathrm{rot}}}{\tau_c} = \mathrm{Ro}_0 + \left(\frac{t}{\mathrm{Gyr}}\right)\exp\!\left(-\frac{\tau_c}{\tau_*}\right)'
  params: 'Ro₀ = 0.2592 ± 0.0022, τ_* = 17.14 ± 0.12 d · t [Gyr], τ_c(T_eff) [days] from Cranmer & Saar (2011)'
  baseline: '6-ep LOCO ΔBIC = −889.7 vs. Barnes+07, −318.5 vs. Barnes+10, −323.4 vs. Angus+19'
images:
  cutout: "findings/assets/pysr-linear-rossby-spindown-law/equation_card.webp"
  cutout_label: "PySR 2-Parameter Linear Rossby Spin-Down Law (0.12–4 Gyr)"
  crosshair: false
  figure: "findings/assets/pysr-linear-rossby-spindown-law/rossby_spindown_law_figure.webp"
  figure_caption: "Four-panel summary of the Linear Rossby Spin-Down Relation: (A) PySR Pareto frontier and 6-fold leave-one-epoch-out CV benchmarks against Skumanich (1972), Barnes (2007, 2010), Angus+19, and Bouma+23's 5-epoch LOCO gyro-interp; (B) headline two-parameter Rossby-Exp isochrones across 0.12–4.0 Gyr with held-out NGC 752 (1.34 Gyr) and NGC 6819 (2.50 Gyr); (C) collapse of Ro = P_rot/τ_c in effective spin-down time t exp(−τ_c/17.14 d) over 0.12–4 Gyr, showing departure beyond ~4 Gyr for the Sun and Hall+21 seismic dwarfs; (D) Praesepe (0.67 Gyr) to NGC 6811 (1.0 Gyr) K-dwarf stalling audit, age-error-propagated q, and [Fe/H] residual sensitivity."
summary_rows:
  - label: headline law (PySR C=7)
    value: "Ro = P_rot/τ_c = 0.2592 + t·exp(−τ_c/17.14 d)"
    dim: "2 fitted params + published CS11 τ_c · T⁴ sibling: 0.2582 + 0.4512(T/T_⊙)⁴t"
  - label: 6-epoch LOCO-CV (N=521)
    value: "OOF = 0.0450 dex (0.0375 ≤ 5900 K)"
    dim: "ΔBIC = −889.7 vs Barnes+07 · −318.5 vs Barnes+10 · −323.4 vs Angus+19"
  - label: self-contained zero-τ_c
    value: "P = 22.32(1.147−T/T_⊙)[1+1.733(T/T_⊙)⁴t]"
    dim: "3 params, no τ_c formula · OOF = 0.0494 dex · ΔBIC = −219.0 vs Angus+19"
  - label: vs gyro-interp (Bouma+23)
    value: "5-ep LOCO: 0.0471 vs 0.0323 dex (48p)"
    dim: "Beats gyro-interp on NGC 752 (0.0369 vs 0.0523); extrapolates M67 (0.0324)"
  - label: curvature & stalling
    value: "q = 1.01 ± 0.14 (10% age err; 6.9σ vs q=2)"
    dim: "q(T_eff) varies 0.50–1.35 · softens 0.67→1.0 Gyr stalling but does not flatten it"
  - label: domain limit & controls
    value: "Valid 0.12–4 Gyr · uncapped Sun 31.1 d"
    dim: "Dist p=0.86 · A_V p=0.61 · [Fe/H] ρ=+0.89 (+0.76, p=0.05 w/o Pr & 6811)"
reproduce:
  command: "python3 findings/code/pysr-linear-rossby-spindown-law/reproduce_rossby_spindown.py --data-dir ./gyro_data --out-dir ./out --run-pysr"
  files:
    - path: findings/code/pysr-linear-rossby-spindown-law/reproduce_rossby_spindown.py
      label: End-to-end public-archive fetch, PySR search, LOCO-CV, gyro-interp/Barnes10 benchmarks, and controls
    - path: findings/code/pysr-linear-rossby-spindown-law/pareto_rossby_pysr.csv
      label: PySR accuracy-vs-complexity Pareto frontier in dimensionless Rossby space
    - path: findings/code/pysr-linear-rossby-spindown-law/cluster_summary.csv
      label: Per-cluster ages, metallicities, distances, A_V, and frozen model residuals
    - path: findings/code/pysr-linear-rossby-spindown-law/summary_validation.json
      label: Frozen parameters, bootstrap/LOCO/age-error uncertainties, all holdouts, stalling audit, and null controls
  data_inputs: "Public archives: benchmark open-cluster catalogs compiled in Bouma+23 (gyro-interp), Curtis+20, Godoy-Rivera+21, Boyle+23, and Kepler asteroseismic dwarfs from Hall+21 (Nature Astronomy)."
credit:
  observed_by: "Kepler/K2, TESS, NGTS, ZTF, Gaia (ESA), and ground-based open-cluster monitoring teams (Rebull+16, Gillen+20, Curtis+19/20, Fritzewski+21, Rampalli+21, Messina+22, Meibom+11/15, Agueros+18, Dungee+22, Hall+21)"
  measured_by: "Joshua Wolk (@WoshuaJolk)"
  found_by: "Joshua Wolk (@WoshuaJolk)"
data:
  survey: "Kepler/K2, TESS, NGTS, Gaia DR2/DR3 open-cluster & asteroseismic compilations"
  release: "Public archival releases (2011–2023)"
  usage_rules: "All input catalogs are public archival compilations; derived summary tables and figures contain no proprietary data."
known_check:
  date: "2026-12-20"
  sources:
    - "Skydex llms.txt & hunts.txt?id=symbolic-regression-laws"
    - "arXiv API"
    - "OpenAlex"
    - "Skumanich (1972), Barnes (2007, 2010), Mamajek & Hillenbrand (2008), van Saders+ (2016), Angus+ (2019), Curtis+ (2020), Spada & Lanzafame (2020), Hall+ (2021), Märtens & Izzo (2022), Bouma+ (2023)"
  result: "Zero existing Skydex entries on stellar spin-down laws and zero arXiv/OpenAlex papers reporting this two-parameter linear-in-Rossby relation across 0.12–4 Gyr open clusters."
reported_to: "not yet"
---

## Plain-language summary

Using symbolic regression in Rossby-number space, we found a two-parameter equation describing how slow-sequence sun-like and cooler stars spin down from 0.12 to 4 Gyr. Across six held-out cluster ages, it beats every classic closed-form gyrochronology law (Skumanich 1972, Barnes 2007/2010, and six-parameter Angus+ 2019), though it trails Bouma+23's 56-parameter `gyro-interp` interpolator on interior ages and breaks down beyond ~4 Gyr.

## Introduction

Classic closed-form gyrochronology laws (Skumanich 1972; Barnes 2007, 2010; Angus et al. 2019) fail to match modern open clusters from $0.12$ to $4\text{ Gyr}$, where K dwarfs show slowed spin-down ("stalled braking"; Curtis et al. 2019, 2020), pushing recent tools toward numerical two-zone ODEs (Spada & Lanzafame 2020) or empirical interpolators (`gyro-interp`, Bouma et al. 2023).

## Methods

We constructed a fixed four-tier benchmark of distance-independent observables ($P_{\mathrm{rot}}$, age $t$, $T_{\mathrm{eff}} \in [3800, 6200]\text{ K}$): Tier 1 training/6-fold Leave-One-Epoch-Out CV across 9 benchmark clusters (6 age epochs, $0.115\text{--}4.0\text{ Gyr}$, $N = 521$); Tier 2 held-out clusters ($N = 772$: NGC 752, NGC 6819, M37, M34, $\alpha$ Per, NGC 2516); Tier 3 uncapped domain-boundary checks on the Sun and Hall+ (2021) Kepler seismic dwarfs ($N = 42$, $2\text{--}13\text{ Gyr}$); and Tier 4 raw cluster members ($N = 932$). We ran PySR in Rossby space ($\mathrm{Ro} = P_{\mathrm{rot}}/\tau_c$, Cranmer & Saar 2011 $\tau_c$), benchmarked against Skumanich (1972), Barnes (2007, 2010), Angus+ (2019), and `gyro-interp`, and ran independent-$\tau_c$, zero-$\tau_c$, 10% age-error, mock, permutation, and residual controls.

## Results

PySR's direct complexity-7 hit yields a two-parameter **Linear Rossby–Exponential Relation** (using Cranmer & Saar 2011's published $\tau_c$):

$$\mathrm{Ro} \equiv \frac{P_{\mathrm{rot}}(t, T_{\mathrm{eff}})}{\tau_c(T_{\mathrm{eff}})} = \mathrm{Ro}_0 + \left(\frac{t}{\mathrm{Gyr}}\right)\exp\!\left(-\frac{\tau_c}{\tau_*}\right)$$

with $\mathrm{Ro}_0 = 0.2592 \pm 0.0022$ and $\tau_* = 17.14 \pm 0.12\text{ d}$ ($\tau_{c,\odot}/\tau_* = 0.7510 \pm 0.0052$). At $C=9$, PySR finds $\mathrm{Ro} = 0.2598 + 0.4696\,(T_{\mathrm{eff}}/T_\odot)^{4.36} t$; hand-rounding the exponent to $4$ gives the $T^4$ sibling $\mathrm{Ro} = 0.2582 + 0.4512\,(T_{\mathrm{eff}}/T_\odot)^4 t$ ($0.0458\text{ dex}$ OOF). Without any external $\tau_c$, the three-parameter self-contained form $P_{\mathrm{rot}} = 22.32\,(1.147 - T_{\mathrm{eff}}/T_\odot)[1 + 1.733\,(T_{\mathrm{eff}}/T_\odot)^4 t]$ reaches $0.0494\text{ dex}$ OOF. In 6-fold LOCO-CV, the headline law achieves $0.0450\text{ dex}$ ($0.0375\text{ dex}$ for $T_{\mathrm{eff}} \le 5900\text{ K}$, vs. the $0.0339\text{ dex}$ floor), beating Barnes (2007) by $\Delta\mathrm{BIC} = -889.7$, Barnes (2010, $\mathrm{Ro}_0$ refit) by $\Delta\mathrm{BIC} = -318.5$, and Angus+ (2019) by $\Delta\mathrm{BIC} = -323.4$ ($p < 10^{-4}$; zero-$\tau_c$ 3p beats Angus+19 by $\Delta\mathrm{BIC} = -219.0$). Against `gyro-interp` (56 polynomial parameters), `gyro-interp` wins in 5-interior-epoch LOCO-CV ($0.0323$ vs. $0.0471\text{ dex}$) and all-23 NGC 6819 ($0.0425\text{ dex}$, where NGC 6819 enters its 2.6 Gyr knot), whereas our two-parameter law beats `gyro-interp` on zero-shot NGC 752 ($0.0369$ vs. $0.0523\text{ dex}$) and extrapolates to M67 out-of-fold ($0.0324\text{ dex}$).

| Model (Tier 1, $N=521$) | $k$ | 6-Ep OOF | 5-Int OOF | OOF BIC | NGC 752 | NGC 6819 All / $<6000$ K | M37 / M34 MedAbs | Raw $\ge 0.67$ Gyr RMSE / MedAbs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Skumanich (1972) [$n=0.5$] | 3 | 0.1035 | 0.1019 | −2344.4 | 0.103 | **0.066** / 0.027 | 0.105 / 0.130 | 0.146 / 0.059 |
| Barnes (2007) / MH08 | 4 | 0.1044 | 0.0901 | −2329.7 | 0.084 | 0.085 / 0.078 | 0.110 / 0.103 | 0.146 / 0.055 |
| Barnes (2010) [$\mathrm{Ro}_0$ refit] | 3+$\tau_c$ | 0.0607 | 0.0546 | −2901.0 | **0.035** | 0.121 / 0.047 | **0.047** / 0.092 | 0.138 / 0.043 |
| Angus+ (2019) 2D Quadratic | 6 | 0.0599 | 0.0625 | −2896.0 | 0.051 | 0.127 / 0.035 | 0.066 / 0.089 | 0.134 / 0.038 |
| Self-Contained (zero $\tau_c$) | 3 | 0.0494 | 0.0521 | −3115.1 | 0.042 | 0.095 / **0.023** | 0.066 / 0.087 | 0.134 / 0.035 |
| **Rossby-Flux ($T^4$ sibling)** | **2+$\tau_c$** | **0.0458** | **0.0473** | **−3201.1** | 0.039 | 0.082 / 0.024 | 0.066 / **0.085** | 0.134 / 0.032 |
| **Rossby-Exp (PySR C=7)** | **2+$\tau_c$** | **0.0450** | **0.0471** | **−3219.4** | **0.037** | 0.103 / 0.030 | 0.065 / 0.086 | **0.133 / 0.029** |
| `gyro-interp` (Bouma+23)* | 56 | — | 0.0323 | — | 0.052 | 0.042* / 0.022* | 0.060 / 0.093 | 0.130 / 0.016 |

*\*`gyro-interp` does not extrapolate above M67 and includes NGC 6819 in its 2.6 Gyr knot. Raw young clusters (M37, M34, $\alpha$ Per, NGC 2516) include rapid rotators (all models RMSE 0.28–0.85 dex; see `summary_validation.json`).*

## Discussion

Controls pass: $q=2$ mocks recover $q=2.03$ (PySR recovers $\sqrt{t}$), Barnes mocks favor Barnes ($0.034$ vs. $0.077\text{ dex}$), age permutations give $0.218 \pm 0.020\text{ dex}$, linear $\mathrm{Ro}$ beats $q=2$ on Wright+18 ($0.0409$ vs. $0.0603\text{ dex}$) and Noyes+84 ($0.0661$ vs. $0.0762\text{ dex}$), and residuals ignore distance ($p=0.86$) and $A_V$ ($p=0.61$). Limits: (1) with 10% age errors, $q = 1.01 \pm 0.14$ ($6.9\sigma$ vs. $q=2$) and $q(T_{\mathrm{eff}})$ varies $0.50\text{--}1.35$, so linear $\mathrm{Ro}(t)$ is an effective global scaling rather than one torque law; (2) from $0.67$ to $1.0\text{ Gyr}$, it softens K-dwarf slowing vs. Skumanich ($+22\%$) but still overpredicts growth ($+10\text{--}18\%$ vs. $-3\%$ to $+8\%$ across $3800\text{--}5100\text{ K}$, $N=11\text{--}37$/bin); (3) $[\mathrm{Fe/H}]$ residuals ($\rho=+0.89, p=0.001$) weaken without Praesepe/NGC 6811 ($\rho=+0.76, p=0.046$; $T^4$ $\rho=+0.65, p=0.11$); (4) Skumanich wins all-23 NGC 6819 RMSE ($0.066$ vs. $0.082\text{--}0.103\text{ dex}$) due to two $>6160\text{ K}$ stars, and raw-cluster gains are in MedAbs, not RMSE; and (5) beyond ~4 Gyr, the uncapped law overpredicts the Sun ($31.1\text{ d}$ Rossby-Exp / $29.9\text{ d}$ $T^4$ vs. $25.4\text{ d}$) and Hall+21 $>5\text{ Gyr}$ dwarfs ($0.25\text{--}0.28\text{ dex}$).

## Corrections

- 2026-12-20: Added LaTeX `equation:` frontmatter block and 1024×1024 black-on-white `equation_card.webp` preview cutout matching sibling `symbolic-regression-laws` entries.
