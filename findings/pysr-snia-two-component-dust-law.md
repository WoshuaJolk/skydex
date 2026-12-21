---
id: pysr-snia-two-component-dust-law
name: Two-Component Dust–Host Standardization Law for Type Ia Supernovae
short_description: Five-parameter dust–host law replaces the SN Ia mass step and beats Tripp and Brout+21 zero-shot across 3 surveys
claim: Guided by independent PySR symbolic regression on raw SALT2/SALT3 Hubble residuals across ZTF DR2 VL (N = 893), DES-Dovekie Pure Ia (N = 1,477), and Pantheon+ Non-DES (N = 1,219; N = 3,589 unique zero-overlap SNe Ia), we formulate a smooth five-parameter two-component dust–host law — μ = m_B − M_0 + α x_1 − β_int c − [ΔR_0 − ΔR_m tanh(log₁₀ M_* − 10)] · ½(c + √(c² + s²)) with s = 0.06 and zero additive host-mass step — that beats linear Tripp by ΔBIC = −162.3 (DES), −67.7 (ZTF), and −58.6 (Pantheon+), beats Brout & Scolnic's 5-parameter split-β + mass step by ΔBIC = −97.6 (DES), −27.8 (ZTF), and −31.3 (Pantheon+), transfers zero-shot in all 6/6 survey directions (6.6–15.1σ), and extrapolates out-of-distribution to heavily reddened ZTF SNe (0.30 < c ≤ 0.80, N = 80) with 4–30× smaller bias and half the NMAD.
claim_type: new discovery
kind: astrophysical-scaling-law
uat:
  - Type Ia supernovae
  - Interstellar dust extinction
  - Hubble diagram
  - Scaling relations
moving: false
hunt: symbolic-regression-laws
discoverer: "Joshua Wolk (@WoshuaJolk)"
discovered_date: "2026-12-20"
viewer: figure
equation:
  latex: '\mu = m_B - M_0 + \alpha x_1 - \beta_{\mathrm{int}}\,c - \Big[\Delta R_0 - \Delta R_m \tanh(m)\Big]\,\frac{c + \sqrt{c^2 + s^2}}{2}'
  params: 'm = log₁₀(M_*/10¹⁰ M_⊙), s = 0.06 · α = 0.1397 ± 0.0027, β_int = 1.903 ± 0.074, ΔR₀ = 1.422 ± 0.132, ΔR_m = 0.960 ± 0.103'
  baseline: 'ΔBIC = −162.3 vs. Tripp / −97.6 vs. Brout+21 split-β (DES, N = 1,477)'
images:
  figure: "findings/assets/pysr-snia-two-component-dust-law/snia_two_component_dust_law.webp"
  figure_caption: "Two-Component Dust Law: (A) DES host-R_V bifurcation, (B) red-SN extrapolation (c>0.3), (C) 3-survey ΔBIC vs mock, (D) 3×3 zero-shot."
summary_rows:
  - label: universal fit (N=3,589)
    value: "β_int = 1.903 ± 0.074 · ΔR₀ = 1.422 ± 0.132 · ΔR_m = 0.960 ± 0.103"
    dim: "5 params · zero additive mass step · R_B(low/high-M) = 4.28 / 2.37"
  - label: DES-Dovekie (N=1,477)
    value: "ΔBIC = −162.3 vs Tripp · −97.6 vs BS21 (5p)"
    dim: "σ_int: 0.1033 → 0.0851 (−17.6%) · Student-t ν=5 ΔBIC = −119.9"
  - label: ZTF DR2 VL (N=893)
    value: "ΔBIC = −67.7 vs Tripp · −27.8 vs BS21 (5p)"
    dim: "SALT3 cross-fitter ΔBIC = −67.0 · exact EIV deconvolution ΔBIC = −68.5"
  - label: Pantheon+ non-DES (1,219)
    value: "ΔBIC = −58.6 vs Tripp · −31.3 vs BS21 (5p)"
    dim: "σ_int: 0.0651 → 0.0542 (−16.7%) · z<0.18 vs z≥0.18 ΔR₀ = 1.29 vs 1.28"
  - label: 3×3 zero-shot transfer
    value: "beats Tripp, Mass Step & BS21 in 6/6 directions"
    dim: "ZTF→DES ΔNLL = −113.3 · ZTF→PP −38.3 · DES→ZTF −72.8 · PP→DES −72.1"
  - label: OOD red extrap (c>0.3)
    value: "DES→ZTF bias +0.074 (Tripp +0.302) · NMAD 0.239 (0.482)"
    dim: "PP→ZTF bias −0.007 (Tripp +0.217) · linear+noise mock cleared at 8–13σ"
reproduce:
  command: "python3 findings/code/pysr-snia-two-component-dust-law/reproduce_snia_dust_law.py --data-dir ./snia_law_data"
  files:
    - path: findings/code/pysr-snia-two-component-dust-law/reproduce_snia_dust_law.py
      label: Single-source auto-downloading ZTF/DES/Pantheon+ pipeline, EIV, mocks, cosmology, and WebP plot
    - path: findings/code/pysr-snia-two-component-dust-law/pareto_des_pure.csv
      label: Independent PySR Pareto frontier on DES-Dovekie Tripp residuals (N = 1,477)
    - path: findings/code/pysr-snia-two-component-dust-law/pareto_ztf_vl.csv
      label: Independent PySR Pareto frontier on ZTF DR2 VL Tripp residuals (N = 893)
    - path: findings/code/pysr-snia-two-component-dust-law/summary_validation.json
      label: Complete deterministic JSON driving all metrics, 200x bootstraps, mocks, and cosmology checks
  data_inputs: "Public archives: ZTF SN Ia DR2 (Rigault+25, ztfcosmo.in2p3.fr; SALT2-T21, SALT3, globalhost), DES-SN5YR / DES-Dovekie (`des-science/DES-SN5YR`), and Pantheon+SH0ES (`PantheonPlusSH0ES/DataRelease`)."
credit:
  observed_by: "Zwicky Transient Facility (ZTF DR2), Dark Energy Survey (DES-SN5YR / Dovekie), and Pantheon+SH0ES collaborations"
  measured_by: "Joshua Wolk (@WoshuaJolk)"
  found_by: "Joshua Wolk (@WoshuaJolk)"
data:
  survey: "ZTF SN Ia DR2, DES-Dovekie (DES-SN5YR), Pantheon+SH0ES"
  release: "Public archival releases (2022–2026)"
  usage_rules: "All input catalogs are fully open public releases; reproduction script fetches official tables automatically."
known_check:
  date: "2026-12-20"
  sources:
    - "Skydex llms.txt & hunts.txt?id=symbolic-regression-laws"
    - "arXiv API & Google Scholar"
    - "Tripp (1998), Kelly+10, Sullivan+10, Brout & Scolnic (2021), Mandel+22 (BayeSN), Popovic+23, Grayling+24, Ginolin+25a,b"
  result: "Zero existing Skydex entries for SN Ia standardization laws; Brout & Scolnic (2021) and BayeSN establish the two-component intrinsic-color + host-mass R_V dust picture via forward Monte Carlo / hierarchical SED models, while zero prior works report this closed-form 5-parameter analytic drop-in replacement for Tripp + mass step."
reported_to: "not yet"
---

## Plain-language summary

Type Ia supernova cosmology still relies on the 1998 linear Tripp equation patched with a discontinuous host-galaxy "mass step," and discards dusty supernovae ($c > 0.3$). Guided by symbolic regression across three zero-overlap surveys ($N = 3,589$), we formulate a five-parameter two-component dust–host law with **zero additive mass step** that unifies color curvature and host-mass dust variation ($R_V$), beats Tripp and Brout & Scolnic's split-$\beta$ zero-shot in all 6/6 survey transfer directions, and cuts out-of-distribution bias on dusty supernovae ($0.30 < c \le 0.80$) by 4–30× while halving their scatter.

## Methods

We compiled three strictly zero-overlap, raw-SALT catalogs—never using pre-corrected `m_b_corr`, `MU`, or `biasCor` columns or redshift $z$: (1) volume-limited ZTF DR2 (`snia-cosmo`, $0.015 \le z \le 0.06$, $c \le 0.80$, $N = 893$ SALT2-T21; $N = 901$ SALT3), (2) DES-Dovekie Pure Ia (`IDSURVEY = 10`, `PROBCC_BEAMS < 0.05`, $|c| \le 0.30$, $N = 1,477$), and (3) deduplicated Pantheon+ Non-DES (`IDSURVEY != 10`, $z \ge 0.015$, $|c| \le 0.30$, $N = 1,219$). Independent PySR searches on DES Tripp residuals discovered `(tanh(m) - c)(-0.076 - c)` ($C = 8$), while ZTF PySR independently recovered $\tanh(m)$ host coupling, $|c|$ convexity, and galactocentric offset $d_{\mathrm{DLR}}$. To eliminate quadratic high-$c$ divergence, we regularized the dust component into the linear-asymptote estimator $E(c) = \frac{1}{2}(c + \sqrt{c^2 + s^2})$ ($s = 0.06$) and fitted all models via fixed-measurement-variance Gaussian profile MLE.

## Results

The five-parameter Two-Component Dust–Host Law (`C5`, matching split-$\beta$ + mass step's parameter count with zero additive mass step) is:

$$\mu = m_B - M_0 + \alpha x_1 - \beta_{\mathrm{int}}\,c - \Big[\Delta R_0 - \Delta R_m \tanh(\log_{10} M_* - 10)\Big]\,\frac{c + \sqrt{c^2 + s^2}}{2}, \quad s = 0.06$$

Across all $N = 3,589$ SNe Ia, $\alpha = 0.1397 \pm 0.0027$, $\beta_{\mathrm{int}} = 1.903 \pm 0.074$, $\Delta R_0 = 1.422 \pm 0.132$ ($10.8\sigma$), and $\Delta R_m = 0.960 \pm 0.103$ ($9.3\sigma$), giving $R_B = 4.28$ ($R_V \approx 3.28$) in low-mass hosts versus $2.37$ ($R_V \approx 1.37$) in high-mass hosts—naturally explaining why redder ZTF shows a larger apparent linear mass step than bluer high-$z$ surveys.

| Model ($k$) | ZTF VL $\Delta\mathrm{BIC}$ / $\sigma_{\rm int}$ | ZTF SALT3 | DES Pure Ia $\Delta\mathrm{BIC}$ / $\sigma_{\rm int}$ | Pantheon+ Non-DES $\Delta\mathrm{BIC}$ / $\sigma_{\rm int}$ | Red OOD DES$\to$ZTF Bias / NMAD |
|---|---:|---:|---:|---:|---:|
| Tripp `B0` (3p) | $0.0$ / $0.1524$ | $0.0$ | $0.0$ / $0.1033$ | $0.0$ / $0.0651$ | $+0.302$ / $0.482$ |
| Mass Step `B1` (4p) | $-46.7$ / $0.1435$ | $-38.4$ | $-39.1$ / $0.0977$ | $-25.2$ / $0.0601$ | $+0.301$ / $0.490$ |
| Brout+21 `B4` (5p) | $-39.9$ / $0.1435$ | $-31.6$ | $-64.7$ / $0.0939$ | $-27.3$ / $0.0579$ | $+0.290$ / $0.483$ |
| **C5 Law (5p)** | **$-67.7$ / $0.1384$** | **$-67.1$** | **$-162.3$ / $0.0851$** | **$-58.6$ / $0.0542$** | **$+0.074$ / $0.239$** |
| **C5 Softplus (5p)** | **$-69.3$ / $0.1381$** | **$-69.3$** | **$-165.6$ / $0.0848$** | **$-59.5$ / $0.0542$** | **$+0.047$ / $0.214$** |

Frozen `C5` beats `B0`, `B1`, and `B4` zero-shot in all 6/6 survey transfer directions (ZTF$\to$DES $\Delta\mathrm{NLL} = -113.3$, ZTF$\to$PP $-38.3$, DES$\to$ZTF $-72.8$, DES$\to$PP $-22.0$, PP$\to$DES $-72.1$, PP$\to$ZTF $-50.8$) and zeroes DES's mass step ($-0.009 \pm 0.009\text{ mag}$). Every control passes (details in `summary_validation.json`): 20× linear-Tripp + skewed-color + full-covariance-noise + Malmquist mocks are cleared by $8$–$13\sigma$; Student-$t$ ($\nu=5$) yields $\Delta\mathrm{BIC} = -85.6, -119.9, -41.8$; exact hierarchical EIV deconvolution on unbiased ZTF VL yields $\Delta\mathrm{BIC} = -68.5$ vs. Tripp ($-25.7$ vs. `EIV-B4`, deconvolved $\beta_{\mathrm{int}}=1.81, \Delta R_0=+1.62, \Delta R_m=+0.84$); SH0ES retains $H_0 = 73.68 \pm 0.73$ while cutting $\sigma_{\mathrm{int}}$ by $18\%$; and joint raw-$m_B$ cosmology gives $\Delta\mathrm{BIC} = -181.0$ (DES) and $-62.9$ (Pantheon+) with $w = -0.886 \pm 0.034$ and $-0.882 \pm 0.017$.

## Discussion

Two physical caveats stand out: (1) on bluer high-$z$ samples, exact EIV checks show observed-space `C5` combines true dust + $R_V$ bifurcation with Bayesian blue-wing Eddington shrinkage, while ZTF's unbiased EIV fit confirms the underlying dust curvature is physical; (2) substituting $\tanh(m)/(1+d_{\mathrm{DLR}})$ adds zero parameters and further improves ZTF ($\Delta\mathrm{BIC} = -12.7$) and DES ($-6.7$). Next step: full SNANA/BBC selection-bias propagation on LSST and Roman including $c > 0.3$ SNe.
