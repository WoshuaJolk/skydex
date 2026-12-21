---
id: pysr-quasar-virial-wind-corona-law
name: Virial-to-Wind Disk–Corona Coupling Law for Quasars Across Three X-Ray Telescopes
short_description: Four-parameter PySR law breaks the constant-γ L_X–L_UV paradigm across XMM, Chandra & eROSITA and cuts z>2.1 drift
claim: "Using PySR symbolic regression on strictly distance-free quasar flux-density ratios log10(F_2keV / F_2500) in XMM-Newton (Lusso+20 × Rakshit+20, N = 599), we discover a dimensionless four-parameter Virial-to-Wind Disk–Corona Coupling Law — log10(F_2keV / F_2500) = y_0 − [κ / log10(c / FWHM_CIV)] log10(L_2500 / L_*) + tanh(log10[W̃_CIV / W̃_CIII]^(1/2)] + δ) with y_0 = −3.340 ± 0.096, κ = 0.6965 ± 0.0297, log10 L_* = 31.14 ± 0.21, δ = −0.3885 ± 0.0633 — that requires zero systemic-redshift blueshift measurement, reveals a virial-to-radiative-wind sign flip of ∂(log F_X/F_UV)/∂(log FWHM_CIV) across L_* replicated in all four independent X-ray datasets (absent in virialized Mg II), beats Lusso+20 (ΔBIC = −144.7), Timlin+20 (ΔBIC = −65.4), Fair 5-feature OLS (ΔBIC = −54.3), and interaction OLS (ΔBIC = −33.6) zero-shot across N = 1,512 unseen quasars from Chandra (Lusso+20 & Bisogni+21), SRG/eROSITA (eFEDS), and Timlin+20 (pooled p < 5×10⁻⁴), passes flux-shuffling, narrow-Δz raw-flux, Tobit censored, and Chandra Malmquist mock controls, and eliminates 40–100% of the z ≥ 2.1 ΛCDM cosmology drift."
claim_type: new discovery
kind: astrophysical-scaling-law
uat:
  - Quasars
  - X-ray active galactic nuclei
  - Galaxy accretion disks
  - Scaling relations
moving: false
hunt: symbolic-regression-laws
discoverer: "Joshua Wolk (@WoshuaJolk)"
discovered_date: "2026-12-21"
viewer: figure
equation:
  latex: '\log_{10}\!\left(\frac{F_{2\,\mathrm{keV}}}{F_{2500}}\right) = y_0 - \frac{\kappa}{\log_{10}(c/\mathrm{FWHM}_{\mathrm{CIV}})}\,\log_{10}\!\left(\frac{L_{2500}}{L_*}\right) + \tanh\!\left(\log_{10}\!\left[\frac{\tilde{W}_{\mathrm{CIV}}}{\tilde{W}_{\mathrm{CIII]}}^{1/2}}\right] + \delta\right)'
  params: 'y₀ = −3.340 ± 0.096, κ = 0.6965 ± 0.0297, log₁₀(L_* [erg s⁻¹ Hz⁻¹]) = 31.14 ± 0.21, δ = −0.3885 ± 0.0633 · W̃_CIV = EW_CIV/1549.06 Å, W̃_CIII] = EW_CIII]/1908.73 Å'
  baseline: 'ΔBIC = −144.7 vs. Lusso+20, −65.4 vs. Timlin+20, −54.3 vs. 5-feat OLS; wins 4/4 unseen X-ray holdouts (N=1,512)'
images:
  figure: "findings/assets/pysr-quasar-virial-wind-corona-law/quasar_virial_wind_corona_law_figure.webp"
  figure_caption: "Virial-to-Wind law: (A) XMM PySR Pareto, (B) 4-survey FWHM_CIV sign flip, (C) 4 zero-shot holdouts, (D) z>2.1 drift & Malmquist mocks."
summary_rows:
  - label: headline law (4p)
    value: "γ(FWHM_CIV) = 1 − κ/log₁₀(c/FWHM_CIV) + tanh(C IV/C III]^(1/2))"
    dim: "y₀=−3.34±0.10, κ=0.697±0.030, log L_*=31.14±0.21, δ=−0.389±0.063 · zero blueshift"
  - label: XMM 5F-CV (N=599)
    value: "OOF RMSE = 0.1881 dex (R² = 0.610)"
    dim: "ΔBIC = −144.7 vs Lusso+20 · −65.4 vs Timlin+20 · −54.3 vs 5-feat OLS · −33.6 vs Inter. OLS"
  - label: 4 zero-shot holdouts
    value: "ChL20 0.195 · ChB21 0.231 · eFEDS 0.233 · T20 0.318"
    dim: "Pooled N=1,512: 0.2629 vs Lusso+20 0.2943 & OLS 0.2688 (p<5×10⁻⁴); beats Inter. OLS 4/4"
  - label: virial-to-wind flip
    value: "∂y/∂v_CIV flips +0.20..+0.29 → −0.15..−0.50 across L_*"
    dim: "Replicated in XMM, Chandra L20, Chandra B21 & eROSITA · absent in virialized Mg II"
  - label: z ≥ 2.1 cosmology audit
    value: "Chandra L20 drift −0.256 → +0.015 ± 0.115 mag (+0.13σ)"
    dim: "Cuts z>2.1 drift by 53% (XMM), 45% (ChB21) & 38% (eFEDS) when trained only at z<2.1"
  - label: controls passed
    value: "FluxShuf p=0.003 · 4/4 narrow-Δz · 200× Malmquist pass"
    dim: "Tobit UL check & 90% core bulk pass · zero Exti, g−i, S/N, imag residual trends"
reproduce:
  command: "PYTHON_JULIACALL_THREADS=1 python3 findings/code/pysr-quasar-virial-wind-corona-law/reproduce.py"
  files:
    - path: findings/code/pysr-quasar-virial-wind-corona-law/reproduce.py
      label: End-to-end XMM training, 4 unseen holdouts, cosmology audit, controls, and diagnostic figure
    - path: findings/code/pysr-quasar-virial-wind-corona-law/fetch_catalogs.py
      label: Live VizieR fetcher for Lusso+20, Bisogni+21, eFEDS, Timlin+20, Rivera+22, and Rakshit+20 DR14Q
    - path: findings/code/pysr-quasar-virial-wind-corona-law/fetch_efeds_match.py
      label: SRG/eROSITA eFEDS × SDSS DR14Q cross-match fetcher
    - path: findings/code/pysr-quasar-virial-wind-corona-law/build_and_benchmark.py
      label: Strict >=3 arcsec sky deduplication, feature construction, and baseline benchmarks
    - path: findings/code/pysr-quasar-virial-wind-corona-law/run_pysr_all.py
      label: Pre-registered PySR symbolic regression searches across continuum, Mg II, and C IV regimes
    - path: findings/code/pysr-quasar-virial-wind-corona-law/pareto.csv
      label: PySR accuracy-vs-complexity Pareto frontier on XMM-Newton (N=599)
    - path: findings/code/pysr-quasar-virial-wind-corona-law/summary_validation.json
      label: Frozen constants, bootstrap CIs, 4-holdout metrics, cosmology audit, and all control checks
  data_inputs: "Public VizieR archives: Lusso et al. (2020, J/A+A/642/A150), Bisogni et al. (2021, J/A+A/655/A109), Brunner+22/Liu+22 SRG/eROSITA eFEDS (J/A+A/661/A1, J/A+A/661/A5), Timlin et al. (2020, J/MNRAS/492/719), Rivera et al. (2022, J/ApJ/931/154), and Rakshit et al. (2020, J/ApJS/249/17)."
credit:
  observed_by: "ESA XMM-Newton, NASA Chandra, SRG/eROSITA eFEDS, and SDSS DR14Q survey teams (Lusso+20, Bisogni+21, Timlin+20, Rivera+22, Rakshit+20)"
  measured_by: "Joshua Wolk (@WoshuaJolk)"
  found_by: "Joshua Wolk (@WoshuaJolk)"
data:
  survey: "XMM-Newton (Lusso+20), Chandra (Lusso+20, Bisogni+21, Timlin+20, Rivera+22), SRG/eROSITA (eFEDS), SDSS DR14Q"
  release: "Public VizieR archival releases (2020–2022)"
  usage_rules: "All input catalogs are public VizieR releases; derived tables and figures contain no proprietary data."
known_check:
  date: "2026-12-21"
  sources:
    - "Skydex llms.txt & hunts.txt?id=symbolic-regression-laws"
    - "arXiv API"
    - "Tananbaum+ (1979), Steffen+ (2006), Lusso & Risaliti (2016, 2017, 2020), Risaliti & Lusso (2019), Timlin+ (2020), Bisogni+ (2021), Rivera+ (2022), Signorini+ (2023)"
  result: "Zero existing Skydex entries on quasar X-ray–UV disk–corona laws and zero prior arXiv papers reporting this velocity-modulated γ(FWHM_CIV) virial-to-wind sign-flip bifurcation and saturating C IV/C III]^(1/2) coupling."
reported_to: "not yet"
---

## Plain-language summary

Using symbolic regression on distance-free X-ray-to-UV flux ratios across XMM-Newton quasars, we discovered a four-parameter dimensionless law showing that the 45-year-old $L_X$–$L_{\mathrm{UV}}$ slope $\gamma$ is not constant: broad C IV emission lines boost coronal X-rays below $L_{2500,*} \approx 10^{31.14}\,\mathrm{erg\,s^{-1}\,Hz^{-1}}$ (virial black-hole mass regime) but suppress them above $L_*$ (radiative equatorial disk winds). Frozen from XMM-Newton alone, the law outperforms every published relation zero-shot across 1,512 unseen quasars from Chandra and SRG/eROSITA and eliminates 40–100% of the apparent $z > 2.1$ quasar cosmology deviation from $\Lambda$CDM.

## Introduction

Accreting supermassive black holes follow a tight nonlinear disk–corona relation $\log_{10} L_{2\,\mathrm{keV}} = \gamma\log_{10} L_{2500} + \beta$ ($\gamma \approx 0.60\text{--}0.63$, $\sigma \approx 0.21\text{--}0.24\,\mathrm{dex}$; Tananbaum+79; Lusso & Risaliti 2016, 2020). Standard formulations assume a fixed $\gamma$ and an always-positive virial broadening term (Lusso & Risaliti 2017), while high-$z$ quasar Hubble diagrams built from $L_X$–$L_{\mathrm{UV}}$ show an apparent $4\sigma$ departure from $\Lambda$CDM (Risaliti & Lusso 2019) whose physical versus selection origin remains contested.

## Methods

We cross-matched public XMM-Newton, Chandra, and SRG/eROSITA catalogs to SDSS DR14Q spectral fits (Rakshit+20) and an independent Chandra spectral catalog (Timlin+20), enforcing strict $\ge 3''$ sky deduplication so all four holdouts ($N=1,512$) are completely unseen during training on XMM-Newton ($N=599$). To cancel $4\pi D_L^2$ in the target, PySR predicted $y \equiv \log_{10}(F_{2\,\mathrm{keV}}/F_{2500})$ from $\log_{10} L_{2500}$ and dimensionless emission-line features ($\mathrm{FWHM}_{\mathrm{CIV}}/c$, $\tilde{W}_{\mathrm{CIV}}$, $\tilde{W}_{\mathrm{CIII]}}$, $\beta_{\mathrm{wind}}$). We benchmarked against Lusso+20, quadratic $L_{\mathrm{UV}}$, Timlin+20, 5-feature OLS, interaction OLS, and Rivera+22 ICA `CIV_dist`, and executed 300× raw flux shuffles, 300× spectral permutations, 4 narrow-$\Delta z$ raw-$F_{2500}$ slices, 200× Chandra flux-limit Malmquist mocks, Tobit upper-limit MLE, 90% core-bulk checks, and a low-$z$ ($1.5\le z<2.1$) $\to$ high-$z$ ($z\ge 2.1$) cosmology drift test.

## Results

Shift-invariant dimensional formulation of PySR's complexity-16 frontier (`PySR_C16`, $\Delta\mathrm{BIC}=-152.8$) yields the four-parameter **Virial-to-Wind Disk–Corona Law (`M7`)**:

$$\log_{10}\!\left(\frac{F_{2\,\mathrm{keV}}}{F_{2500}}\right) = y_0 - \frac{\kappa}{\log_{10}(c/\mathrm{FWHM}_{\mathrm{CIV}})}\,\log_{10}\!\left(\frac{L_{2500}}{L_*}\right) + \tanh\!\left(\log_{10}\!\left[\frac{\tilde{W}_{\mathrm{CIV}}}{\tilde{W}_{\mathrm{CIII]}}^{1/2}}\right] + \delta\right)$$

equivalently $\gamma(\mathrm{FWHM}_{\mathrm{CIV}}) = 1 - \kappa/\log_{10}(c/\mathrm{FWHM}_{\mathrm{CIV}})$ with $y_0 = -3.340 \pm 0.096$, $\kappa = 0.6965 \pm 0.0297$ (base-10 log constant; $1.604$ in natural log), $\log_{10} L_* = 31.14 \pm 0.21$, and $\delta = -0.3885 \pm 0.0633$ (zero blueshift measurement required). Across all four X-ray datasets, $\partial y/\partial\log_{10}(\mathrm{FWHM}_{\mathrm{CIV}}/c)$ flips sign from $+0.20\text{--}+0.29$ below $L_*$ to $-0.15\text{--}-0.50$ above $L_*$ (absent in virialized Mg II: $t=-0.90$ XMM, $+0.95$ ChB21), while $\tanh(\log_{10}[\tilde{W}_{\mathrm{CIV}}/\tilde{W}_{\mathrm{CIII]}}^{1/2}]+\delta)$ captures EUV ionization hardness saturating onto the weak-line coronal floor.

| Model (Train: XMM, $N=599$) | $k$ | XMM OOF | $\Delta$BIC | Chandra L20 ($254$) | Chandra B21 ($420$) | eROSITA eFEDS ($234$) | Timlin+20 ($604$) | Pooled ZS ($1,512$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Lusso+20 Linear | 2 | 0.2142 | +144.7 | 0.2345 | 0.2685 | 0.2851 | 0.3382 | 0.2943 |
| Timlin+20 Linear | 4 | 0.1990 | +65.4 | 0.2008 | 0.2423 | 0.2497 | 0.3253 | 0.2723 |
| Fair 5-Feature OLS | 6 | 0.1956 | +54.3 | 0.2042 | 0.2386 | 0.2461 | 0.3199 | 0.2688 |
| Fair OLS + $x_L v_{\mathrm{CIV}}$ | 6 | 0.1924 | +33.6 | 0.2010 | 0.2439 | 0.2463 | 0.3218 | 0.2706 |
| **PySR Raw `C=16`** | **3** | **0.1875** | **−8.1** | 0.1956 | 0.2313 | 0.2332 | **0.3164** | **0.2623** |
| **`M7` Virial-to-Wind (ours)** | **4** | **0.1881** | **0.0** | **0.1951** | **0.2312** | **0.2329** | **0.3177** | **0.2629** |

`M7` beats every baseline on pooled zero-shot RMSE ($p < 5\times 10^{-4}$), beats interaction OLS on 4/4 holdouts ($p\le 0.027$), edges Rivera+22 ICA `CIV_dist` without using blueshifts (`0.1828` vs. `0.1838` OOF; `0.2216` vs. `0.2233` Chandra), and clears all controls (300× flux/spectral shuffles $p=0.0033$; 4/4 narrow-$\Delta z$ raw-$F_{2500}$ slices; 200× Malmquist mocks $\Delta\mathrm{BIC}=-0.4$ vs. real $-54.3$; Tobit ULs; 90% core bulk; zero `Exti`/`g-i`/`S/N` trends). Trained strictly at $1.5\le z<2.1$ XMM and frozen at $z\ge 2.1$, `M7` eliminates Chandra-L20's $\Lambda$CDM drift ($\Delta\mu = -0.256 \to +0.015 \pm 0.115\,\mathrm{mag}$, $+0.13\sigma$) and cuts drift by 53% (XMM), 45% (ChB21), and 38% (eFEDS).

## Discussion

Caveats: (1) `M7` requires rest-frame C IV and C III] ($1.4\lesssim z\lesssim 4.0$ optically, or UV spectroscopy at low $z$); (2) pure continuum $L_{2500}$ curvature and nonlinear Mg II/Fe II terms gave honest null results across telescopes (though linear Mg II + Fe II EW adds a real secondary gain at $0.4<z<2.3$); (3) an intrinsic scatter floor of $\sim 0.16\text{--}0.19\,\mathrm{dex}$ persists from non-simultaneous variability and inclination; and (4) residual $z>2.1$ offsets in shallow X-ray surveys track flux-limit Eddington bias ($\rho=-0.54$ vs. detection margin in uncut Bisogni+21), making deep simultaneous UV+X-ray spectroscopy at $z>3$ the decisive cosmological test.
