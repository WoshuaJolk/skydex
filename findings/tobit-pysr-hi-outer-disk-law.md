---
id: tobit-pysr-hi-outer-disk-law
name: Outer-Disk Quenching-Decoupling Law for Galaxy Neutral Hydrogen (HI)
short_description: Two-parameter PySR law predicts galaxy HI gas across 3 surveys and beats Catinella+18 by ΔBIC = −165
claim: Using custom Tobit left-censored symbolic regression (PySR) on unbiased stellar-mass-selected xGASS galaxies (N = 1,045; 727 detections, 318 upper limits) matched to SGA-2020, we discover a zero-intercept, strictly distance-independent, model-free two-parameter law — log10(M_HI / L_W1) = −0.4121(±0.0034)(NUV − r)_0 + (μ̄_26,r − 23)/[(NUV − r)_0 + 1.441(±0.177)] + log10(R_50,g / R_50,z) — that beats Catinella et al. (2018) by ΔOOF NLL = −79.2 (ΔBIC = −165.3, p < 10⁻⁴) on xGASS (and edges out a 5-parameter linear fit in the same features by ΔOOF NLL = −3.3, p = 0.176, ΔBIC = −20.5) while transferring zero-shot across 10,452 independent ALFALFA galaxies (−0.0165 dex vs. 5-param linear, p < 10⁻⁴) and 1,101 independent FAST FASHI 500-m galaxies (−0.0231 dex vs. 5-param linear, p < 10⁻⁴).
claim_type: new discovery
kind: astrophysical-scaling-law
uat:
  - H I line emission
  - Galaxy evolution
  - Galaxy quenching
  - Scaling relations
moving: false
hunt: symbolic-regression-laws
discoverer: "Joshua Wolk (@WoshuaJolk)"
discovered_date: "2026-12-20"
viewer: figure
equation:
  latex: '\log_{10}\!\left(\frac{M_{\mathrm{HI}}}{L_{W1}}\right) = -\alpha\,(\mathrm{NUV}-r)_0 + \frac{\bar{\mu}_{26,r} - 23}{(\mathrm{NUV}-r)_0 + c} + \log_{10}\!\left(\frac{R_{50,g}}{R_{50,z}}\right)'
  params: 'α = 0.4121 ± 0.0034, c = 1.441 ± 0.177, σ = 0.350 ± 0.011 dex'
  baseline: 'ΔBIC = −165.3 vs. Catinella+18 (xGASS, N = 1,045)'
images:
  cutout: "findings/assets/tobit-pysr-hi-outer-disk-law/equation_card.webp"
  cutout_label: "Tobit-PySR HI Outer-Disk Law (2 params, zero intercept)"
  crosshair: false
  figure: "findings/assets/tobit-pysr-hi-outer-disk-law/hi_outer_disk_law_figure.webp"
  figure_caption: "Tobit-PySR HI law: (A) xGASS Pareto front, (B) 1,045 galaxies + 318 upper limits, (C) 5-bin slope check, (D) 3-survey transfer."
summary_rows:
  - label: flagship law (C=11)
    value: "−0.412(NUV−r) + (μ̄₂₆−23)/(NUV−r+1.44) + log₁₀(R₅₀,g/R₅₀,z)"
    dim: "2 structural params · zero intercept · exact D_L² cancellation"
  - label: xGASS 5-fold CV
    value: "ΔBIC = −165.3 vs Catinella+18"
    dim: "ΔNLL = −79.2 (p < 10⁻⁴) · vs 5-param linear: ΔNLL = −3.3 (p = 0.176, ΔBIC = −20.5)"
  - label: ALFALFA zero-shot
    value: "ΔRMSE = −0.0182 dex (p < 10⁻⁴)"
    dim: "N = 10,452 non-xGASS galaxies · −0.0165 dex vs 5-param linear μ₂₆+grad"
  - label: FAST FASHI zero-shot
    value: "ΔRMSE = −0.0102 dex (p = 0.0035)"
    dim: "N = 1,101 independent 500-m galaxies · −0.0231 dex vs 5-param linear μ₂₆+grad"
  - label: optical-only Outer4
    value: "beats Zhang+09 & Li+22 across 4 surveys"
    dim: "N_test = 14,367 (ALFALFA Fall, FASHI N+S, WALLABY, xGASS)"
  - label: null & bias controls
    value: "0 distance leak · selection mock passed"
    dim: "xGASS resid vs M_W1 ρ=+0.006 (p=0.87) · D₂₆,kpc ρ=−0.021 (p=0.57)"
reproduce:
  command: "python3 findings/code/tobit-pysr-hi-outer-disk-law/reproduce_hi_law.py --data-dir ./hi_law_data"
  files:
    - path: findings/code/tobit-pysr-hi-outer-disk-law/reproduce_hi_law.py
      label: End-to-end auto-downloading SGA-2020 cross-match, 5-fold CV, and 3-survey transfer script
    - path: findings/code/tobit-pysr-hi-outer-disk-law/pareto_tobit_uv.csv
      label: Tobit-PySR accuracy-vs-complexity Pareto table on xGASS 5-fold spatial CV
    - path: findings/code/tobit-pysr-hi-outer-disk-law/binned_quench_slope.csv
      label: Empirical binned outer-disk slope d(log M_HI/L_W1)/d(mu_26) vs (NUV-r)_0
    - path: findings/code/tobit-pysr-hi-outer-disk-law/summary_validation.json
      label: Frozen parameters, bootstrap 95% CIs, multi-survey metrics, and null controls
  data_inputs: "Public archives: xGASS (Catinella+18), ALFALFA a.100 (Haynes+18), FAST FASHI DR1 (Zhang+24), ASKAP WALLABY PDR2 (CASDA), SGA-2020 (Moustakas+23), and NASA-Sloan Atlas v1_0_1."
credit:
  observed_by: "Arecibo Observatory (ALFALFA, xGASS), FAST (FASHI), ASKAP (WALLABY), DECaLS/BASS/MzLS & unWISE (SGA-2020), GALEX & SDSS (NSA)"
  measured_by: "Joshua Wolk (@WoshuaJolk)"
  found_by: "Joshua Wolk (@WoshuaJolk)"
data:
  survey: "xGASS, ALFALFA a.100, FAST FASHI DR1, ASKAP WALLABY PDR2, SGA-2020, NSA v1_0_1"
  release: "Public archival releases (2018–2024)"
  usage_rules: "All input catalogs are fully open public releases; derived summary tables and figures contain no proprietary data."
known_check:
  date: "2026-12-20"
  sources:
    - "Skydex llms.txt & hunts.txt?id=symbolic-regression-laws"
    - "arXiv API"
    - "OpenAlex"
    - "Kannappan (2004), Zhang et al. (2009), Wang et al. (2011), Eckert et al. (2015), Catinella et al. (2018), Li et al. (2022)"
  result: "Zero existing Skydex entries for symbolic-regression-laws and zero arXiv/OpenAlex papers reporting a Tobit-PySR outer-disk HI law or deprojected mu_26 surface-brightness formulation."
reported_to: "not yet"
---

## Plain-language summary

Using symbolic regression tailored for censored radio data, we found a compact two-parameter equation that predicts how much cold neutral hydrogen gas a galaxy holds using only distance-independent ultraviolet and optical imaging—without needing distances or stellar-mass modeling. On the unbiased xGASS sample ($N = 1,045$), replacing central stellar surface density with the deprojected outer optical disk ($\bar{\mu}_{26,r}$) and adding the $g$-to-$z$ size gradient drives a large gain over the published Catinella+18 relation, while the compact nonlinear $1/[(\mathrm{NUV}-r)_0 + c]$ term delivers consistent zero-shot improvements across 11,553 independent galaxies from ALFALFA and FAST FASHI (with a companion optical-only law also tested across all four surveys including ASKAP WALLABY).

## Introduction

Photometric gas-fraction estimators (Kannappan 2004; Zhang et al. 2009; Eckert et al. 2015; Catinella et al. 2018; Li et al. 2022) traditionally fit linear hyperplanes in galaxy color and bulge-contaminated half-light surface brightness ($\mu_{50}$ or SED-derived $\mu_*$) with $\sim 0.30$–$0.38\text{ dex}$ scatter. However, neutral hydrogen follows a universal HI size–mass scaling ($M_{\mathrm{HI}} \propto \pi R_{\mathrm{HI}}^2$) rooted in the outer disk, suggesting that deprojected outer-disk surface brightness and compact nonlinear terms may outperform standard linear planes once survey selection effects are controlled.

## Methods

We cross-matched public 21-cm radio catalogs—unbiased stellar-mass-selected xGASS ($N = 1,045$: 727 detections + 318 upper limits), ALFALFA $\alpha.100$ ($N = 14,957$ SGA matches; $10,452$ non-xGASS with NSA GALEX NUV), and FAST FASHI DR1 ($N = 9,337$ non-ALFALFA; $1,101$ DECam galaxies with NSA GALEX NUV), plus ASKAP WALLABY PDR2 ($N = 126$) for the optical-only companion law (total $25,465$ unique SGA-matched catalog entries; $12,598$ galaxies in the main 3-survey UV benchmark)—to the homogeneous Siena Galaxy Atlas 2020 (SGA-2020) and NSA v1\_0\_1 extended GALEX NUV photometry. To eliminate shared-distance leakage and SED/$M/L$ tautologies, our primary target is the model-free flux ratio $\log_{10}(M_{\mathrm{HI}}/L_{W1})$ (where $D_L^2$ cancels analytically), predicted strictly from $W1$-disjoint, distance-independent imaging observables. We ran PySR with a custom smooth Tobit left-censored log-likelihood on xGASS (`N = 1,045`), then refitted constants inside 5-fold spatial-RA cross-validation on xGASS (note: because PySR searched on the full xGASS table, xGASS 5-fold CV tests parameter refitting rather than formula discovery; true out-of-sample generalization of the functional form is evaluated zero-shot on the 11,553 independent ALFALFA and FAST FASHI galaxies). We also executed four pre-registered controls: target permutation, ALFALFA flux-limit and xGASS censoring mocks, a $+30\%$ distance perturbation check, and residual audits against $z$, $E(B-V)$, $M_{W1}$, and physical size $D_{26,\mathrm{kpc}}$.

## Results

At Pareto elbow complexity $C = 11$ (only two fitted structural parameters and zero additive intercept), Tobit-PySR discovered:

$$\log_{10}\!\left(\frac{M_{\mathrm{HI}}}{L_{W1}}\right) = -\alpha\,(\mathrm{NUV}-r)_0 + \frac{\bar{\mu}_{26,r} - 23}{(\mathrm{NUV}-r)_0 + c} + \log_{10}\!\left(\frac{R_{50,g}}{R_{50,z}}\right)$$

with $\alpha = 0.4121 \pm 0.0034$, $c = 1.441 \pm 0.177$, and intrinsic scatter $\sigma = 0.3496 \pm 0.0109\text{ dex}$, where $\bar{\mu}_{26,r} = m_{r,0} + 2.5\log_{10}(\pi R_{26}^2) - 10\log_{10}(1+z)$ is the inclination-invariant deprojected outer-disk surface brightness (using circular semi-major axis area $\pi R_{26}^2$; elliptical $\pi R_{26}^2 b/a$ degrades scatter by $+0.032\text{ dex}$). In flux ratios, $M_{\mathrm{HI}}/L_{W1} = (R_{50,g}/R_{50,z})(F_{\mathrm{NUV}}/F_r)^{1.030 \pm 0.009}(\Sigma_{r,26}/\Sigma_{23})^{-2.5/[(\mathrm{NUV}-r)_0 + 1.44]}$.

On unbiased xGASS ($N = 1,045$), the law beats Catinella et al. (2018) by $\Delta\mathrm{OOF\,NLL} = -79.17$ ($[-99.81, -57.49]$, $\Delta\mathrm{BIC} = -165.3$, $p < 10^{-4}$), beats linear $(\mathrm{NUV}-r, \bar{\mu}_{26,r})$ by $\Delta\mathrm{OOF\,NLL} = -15.08$ ($\Delta\mathrm{BIC} = -37.1$, $p = 0.0005$), and cuts Catinella+18's own $\log_{10}(M_{\mathrm{HI}}/M_*)$ target by $\Delta\mathrm{BIC} = -121.0$ without using $M_*$. Against the 5-parameter linear hyperplane using the exact same three features $(\mathrm{NUV}-r, \bar{\mu}_{26,r}, \mathrm{grad}_{gz})$, the raw likelihood gain on xGASS alone is modest and not individually significant ($\Delta\mathrm{OOF\,NLL} = -3.30$ $[-10.05, +3.37]$, $p = 0.176$; $\Delta\mathrm{BIC} = -20.5$ comes mostly from using 3 parameters instead of 5). Similarly, in the 5-bin empirical slope check on xGASS (Panel C), the outer-disk slope is nearly flat across star-forming bins ($0.26$–$0.27$) and drops only in the heavily censored reddest bin ($-0.08 \pm 0.14$, 42/228 detections), so a constant slope fits those five binned points at least as well as $1/[(\mathrm{NUV}-r)_0 + 1.44]$ ($\chi^2 = 6.3$ vs. $9.8$); any physical quenching-decoupling interpretation on xGASS alone is therefore tentative.

The decisive evidence favoring the compact nonlinear coupling over the 5-parameter linear plane appears in **zero-shot external transfer** of the frozen xGASS parameters across two independent telescopes: on non-xGASS ALFALFA ($N = 10,452$), $C=11$ improves over linear $\mu_{50}$ by $\Delta\mathrm{RMSE} = -0.0182\text{ dex}$ ($p < 10^{-4}$) and over the 5-parameter linear $(\mathrm{NUV}-r, \bar{\mu}_{26,r}, \mathrm{grad}_{gz})$ plane by $-0.0165\text{ dex}$ ($p < 10^{-4}$); on independent FAST FASHI DECam ($N = 1,101$), it improves over linear $\mu_{50}$ by $-0.0102\text{ dex}$ ($p = 0.0035$) and over the 5-parameter linear plane by $-0.0231\text{ dex}$ ($p < 10^{-4}$). Unbiased xGASS residuals show zero correlation with absolute luminosity $M_{W1}$ ($\rho = +0.0063$, $p = 0.87$) or physical diameter $D_{26,\mathrm{kpc}}$ ($\rho = -0.0210$, $p = 0.57$), and a $+30\%$ $D_L$ perturbation shifts predictions by exactly $0.00\text{ dex}$. For UV-free surveys (Rubin LSST), a companion $(g,r)$-only law adding $-0.040(\ln n)^2$ (peaking at pure exponential disks $n=1$) beats Zhang+09 and Li+22 across all four surveys ($N_{\mathrm{test}} = 14,367$; $\Delta\mathrm{BIC} = -123.9$ on ALFALFA Fall, $-166.1$ on FAST FASHI N+S, $-12.6$ on xGASS, plus ASKAP WALLABY).

| Benchmark (Target = $\log_{10} M_{\mathrm{HI}}/L_{W1}$) | Params ($k$) | xGASS OOF NLL | xGASS OOF BIC | xGASS Det RMSE | ALFALFA Zero-Shot ($N=10,452$) | FAST FASHI Zero-Shot ($N=1,101$) |
|---|---:|---:|---:|---:|---:|---:|
| Catinella+18 ($\mathrm{NUV}-r$, SED $\mu_*$) | 4 | 523.69 | 1075.2 | 0.3836 | — | — |
| Linear ($\mathrm{NUV}-r$, $\mu_{50}$) | 4 | 481.20 | 990.2 | 0.3600 | 0.3407 | 0.3994 |
| Linear ($\mathrm{NUV}-r$, $\bar{\mu}_{26,r}$) | 4 | 459.61 | 947.0 | 0.3471 | 0.3297 | 0.3955 |
| Linear ($\mathrm{NUV}-r$, $\bar{\mu}_{26,r}$, $\mathrm{grad}_{gz}$) | 5 | 447.83 | 930.4 | 0.3436 | 0.3390 | 0.4123 |
| **Tobit-PySR $C=11$ (this work)** | **3** | **444.53** | **909.9** | **0.3438** | **0.3225** | **0.3892** |

## Discussion

Our selection-bias controls uncovered two critical systematics left out of the primary UV test: (1) naive PySR trained on HI-flux-limited ALFALFA hallucinates red-end $-\tanh(3.49(g-r)^2)$ saturation that passes ALFALFA Fall ($\Delta\mathrm{BIC}=-269$) and WALLABY ($\Delta\mathrm{BIC}=-33$) holdouts yet fails on unbiased xGASS and is reproduced by our linear-truth + $S_{21}>0.72\text{ Jy km s}^{-1}$ mock, whereas Tobit-PySR on a censored linear-truth mock recovers the linear truth with no spurious terms; (2) SGA-2020 exhibits a $-0.14\text{ mag}$ $(r-z)$ and $+0.077\text{ dex}$ $\log_{10}(R_{50,g}/R_{50,z})$ offset between DECam ($\mathrm{DEC} < 32.375^\circ$) and BASS/MzLS ($\mathrm{DEC} > 32.375^\circ$), so UV+$\mathrm{grad}_{gz}$ FASHI transfer was restricted to DECam while our $(g,r)$-only law transferred cleanly across all 9,337 FAST FASHI galaxies. The decisive next test of whether the outer-disk slope genuinely decouples during quenching is applying this frozen two-parameter law to upcoming deep mass-selected SKA/WALLABY+ULTRASAT and Rubin LSST+FASHI DR2 samples with far more quenched detections.

## Corrections

- **2026-12-20:** Added rendered LaTeX equation hero card (`images.cutout`, `crosshair: false`) and structured `equation:` frontmatter (`latex`, `params`, `baseline`) so the discovered law displays as the lead visual panel alongside the 4-panel validation figure.
- **2026-12-20 (Audit rigor fixes):** Removed `batch_count` from frontmatter (fixes title suffix and inaccurate total); corrected main UV law scope from "4 surveys" to "3 surveys" (xGASS, ALFALFA, FAST FASHI, $N = 12,598$; reserving "4 surveys" for the optical-only companion); reported the $p = 0.176$ xGASS likelihood test vs. 5-parameter linear $(\mathrm{NUV}-r, \bar{\mu}_{26,r}, \mathrm{grad}_{gz})$ directly in the main text; softened the Panel C quenching-decoupling claim ($\chi^2 = 6.3$ flat vs. $9.8$ curve on the 5 binned points); clarified that xGASS 5-fold CV tests parameter refitting while ALFALFA/FASHI test out-of-sample formula generalization; and completed `reproduce_hi_law.py` with automatic data downloads, all 5 xGASS CV baselines + paired bootstraps, and zero-shot ALFALFA + FAST FASHI validation.
