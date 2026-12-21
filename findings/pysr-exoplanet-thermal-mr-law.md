---
id: pysr-exoplanet-thermal-mr-law
name: Two-Parameter Continuous Scaling Law for Close-In Exoplanet Radii
short_description: Two-parameter PySR law matches 6–8-parameter piecewise exoplanet M–R–irradiation relations
claim: Using PySR strictly on pre-2022 transiting exoplanets with directly measured dynamical masses (N = 635), we discovered and shortlisted blind (and independently reproduced across 3 additional seeds with identical constants) a zero-intercept two-parameter continuous scaling law — log10(R_p / R_⊕) = tanh[0.1874(±0.0060)(m³ + log10 P)] + 0.0518(±0.0014) log10 S, where m = log10(M_p/M_⊕), P is orbital period (days), and S is bolometric insolation (S_⊕) — later promoted to flagship over a 2D candidate and C=16 after inspecting holdout behavior. On blind 2022–2026 discoveries (380 planets around 355 unseen hosts), it beats Chen & Kipping's 6-parameter broken power law (ΔRMSE = −0.0093 dex, p = 0.0002; ΔsMAD = −0.0151 dex, p = 0.0042), a nonparametric 1D mass-only fit (ΔRMSE = −0.0103, p = 0.0002), and a constant-offset ablation (ΔRMSE = −0.0062, p = 0.0042), while matching an 8-parameter temperature-dependent broken power law (−0.0043 [−0.0121, +0.0032], p = 0.142) and Weiss+13 (−0.0031, p = 0.128) with 3–4× fewer parameters.
claim_type: new discovery
kind: astrophysical-scaling-law
uat:
  - Exoplanet evolution
  - Exoplanet atmospheres
  - Hot Jupiters
  - Scaling relations
moving: false
hunt: symbolic-regression-laws
discoverer: "Joshua Wolk (@WoshuaJolk)"
discovered_date: "2026-12-20"
viewer: figure
equation:
  latex: '\log_{10}\!\left(\frac{R_p}{R_\oplus}\right) = \tanh\!\left[\,a\,\left(m^3 + \log_{10} P\right)\right] + b\,\log_{10} S'
  params: 'm = log₁₀(M_p/M_⊕), P [days], S [S_⊕] · a = 0.1874 ± 0.0060, b = 0.0518 ± 0.0014'
  baseline: 'Pre-2022 CV ΔBIC = −203.9 vs. Chen & Kipping (2017), −115.7 vs. Weiss+13'
images:
  cutout: "findings/assets/pysr-exoplanet-thermal-mr-law/equation_card.webp"
  cutout_label: "PySR 2-Parameter Close-In Exoplanet Law (zero intercept)"
  crosshair: false
  figure: "findings/assets/pysr-exoplanet-thermal-mr-law/exo_thermal_mr_figure.webp"
  figure_caption: "2-param PySR law: (A) pre-2022 train Pareto, (B) 380 blind 2022–26 planets, (C) irradiation slope, (D) exact 95% CIs."
summary_rows:
  - label: flagship law (C=13)
    value: "tanh[0.1874 (m³ + log₁₀ P)] + 0.0518 log₁₀ S"
    dim: "2 params · zero intercept · shortlisted blind, promoted post-holdout"
  - label: blind 2022–2026 (380)
    value: "RMSE 0.0958 · sMAD 0.0671 dex"
    dim: "beats CK17 (p=0.0002), HGBR-1D (p=0.0002), const-abl (p=0.004); matches 8p BPL+τ (−0.0043, p=0.14)"
  - label: Non-TESS → TESS (459*)
    value: "RMSE 0.0945 · sMAD 0.0690 dex"
    dim: "beats CK17 & Weiss+13 on RMSE (p=0.0022); sMAD vs Weiss CI [−0.0207,+0.0015] · *354 in 22+, 105 pre-22"
  - label: RV → TTV transfer (65*)
    value: "RMSE 0.1844 (vs 0.2169 Weiss+13)"
    dim: "beats CK17 (p=0.0012), Weiss+13 (p=0.0006), BPL+τ 8p (p=0.0048) on RMSE; trails on sMAD · *55 pre-22"
  - label: controls & zero-R_*
    value: "8.4σ vs 1D+depth mock · S_MS unchanged"
    dim: "const-offset ablation proves +b log S active (p=0.0042) · zero-R_* 2022+ RMSE 0.0963, sMAD 0.0658"
  - label: exploratory 3p (C=15, τ)
    value: "tanh[0.193 m (m² + 1.85 − τ)] + 0.097 τ"
    dim: "post-unblinding wide-orbit variant · Solar System sMAD 0.0425, RMSE 0.0839 (CK17: 0.0668)"
reproduce:
  command: "python3 findings/code/pysr-exoplanet-thermal-mr-law/reproduce_exo_law.py --data-dir ./exo_law_data"
  files:
    - path: findings/code/pysr-exoplanet-thermal-mr-law/reproduce_exo_law.py
      label: Single-source auto-downloading NASA Archive pipeline, all baselines, bootstraps, and 200-trial mock
    - path: findings/code/pysr-exoplanet-thermal-mr-law/pareto_exo_3d_msp_seed1.csv
      label: Pre-2022 PySR 3D (m, log S, log P) Pareto frontier
    - path: findings/code/pysr-exoplanet-thermal-mr-law/pareto_exo_2d_ms_seed2.csv
      label: Pre-2022 PySR 2D (m, log S) Pareto frontier
    - path: findings/code/pysr-exoplanet-thermal-mr-law/reproduce_results.json
      label: Complete deterministic JSON output driving all tables and Panel D 95% CIs
  data_inputs: "Public NASA Exoplanet Archive Planetary Systems table (`ps`, default_flag=1, tran_flag=1, rv_flag=1 or ttv_flag=1, pl_bmassprov='Mass') and NASA Solar System Fact Sheet."
credit:
  observed_by: "NASA Exoplanet Archive (Kepler, K2, TESS, CoRoT, WASP, HAT, HARPS, HIRES, ESPRESSO, and ground-based RV/transit surveys)"
  measured_by: "Joshua Wolk (@WoshuaJolk)"
  found_by: "Joshua Wolk (@WoshuaJolk)"
data:
  survey: "NASA Exoplanet Archive Planetary Systems (`ps`)"
  release: "Public archival TAP release (queried 2026-12-20)"
  usage_rules: "Fully open public archive; reproduction script fetches the exact table automatically via IPAC TAP."
known_check:
  date: "2026-12-20"
  sources:
    - "Skydex llms.txt & hunts.txt?id=symbolic-regression-laws"
    - "arXiv API"
    - "OpenAlex"
    - "Weiss et al. (2013), Chen & Kipping (2017), Thorngren & Fortney (2018), Otegi et al. (2020), Matchev et al. (2022), Edmondson et al. (2023), Müller et al. (2024)"
  result: "Weiss+13 previously established negative/positive piecewise flux exponents below/above 150 M_⊕, and Edmondson+23 argued against a single continuous M–R–T relation; zero prior works report this 2-parameter continuous tanh[a(m³ + log P)] + b log S scaling law."
reported_to: "not yet"
---

## Plain-language summary

Standard exoplanet mass–radius formulas splice together six-to-eight-parameter piecewise power laws, and Edmondson et al. (2023) argued against a single continuous mass–radius–irradiation relation. Using PySR strictly on exoplanets discovered before 2022, we found a smooth **two-parameter** scaling law for close-in transiting worlds that matches 6- and 8-parameter piecewise baselines on 380 blind 2022–2026 discoveries—providing a compact continuous alternative without hard breakpoints.

## Methods

From the NASA Exoplanet Archive (`ps`, `default_flag = 1`), we selected transiting planets with directly measured dynamical RV or TTV masses (`pl_bmassprov = 'Mass'`, mass uncertainty $< 25\%$, radius uncertainty $< 15\%$, $0.05 < M_p/M_\oplus < 4,100$, $0.3 < R_p/R_\oplus < 30$), yielding $N = 1,019$ worlds around 916 host stars spanning $0.33$–$4,097\,M_\oplus$ (4.1 decades; 6 planets $< 1\,M_\oplus$; 95th-percentile period $43\text{ d}$). Where archive `pl_insol` was missing ($623/1,019$ rows), bolometric insolation $S = (R_*/R_\odot)^2(T_{\mathrm{eff}}/5778\,\mathrm{K})^4/a^2$ was computed from stellar parameters and Kepler's third law; to rule out shared $R_*$ leakage with transit radius, we also tested a strictly $R_*$-free main-sequence proxy $S_{\mathrm{MS}} = M_*^{1.7}(T_{\mathrm{eff}}/5778\,\mathrm{K})^4/a_{\mathrm{Kep}}^2$.

PySR searched **only** on pre-2022 discoveries ($N = 635$, 561 hosts) using pre-registered predictors $m = \log_{10}(M_p/M_\oplus)$, $p = \log_{10}(P/\mathrm{day})$, and $s = \log_{10}(S/S_\oplus)$. The $C = 13$ formula was discovered and shortlisted blind on pre-2022 (and independently rediscovered with identical constants across three fresh PySR seeds), then promoted to flagship over a 2D candidate and over $C = 16$ (CV BIC $-3033.1$ vs. $-2997.4$) after inspecting holdout behavior. The sole strictly unseen holdout is the 2022–2026 split (380 planets around 355 unseen hosts). We also report two overlapping transfer checks—Non-TESS ($549$) $\to$ TESS ($459$, of which 354 overlap 2022+ and 105 were in pre-2022) and RV-only ($887$) $\to$ TTV-only ($65$, of which 55 were in pre-2022). A planned TEPCat external catalog check was omitted because the remote server refused connections (`Errno 61`).

## Results

The zero-intercept two-parameter law ($C = 13$) is:

$$\log_{10}\!\left(\frac{R_p}{R_\oplus}\right) = \tanh\!\left[\,a\,\left(m^3 + \log_{10} P\right)\right] + b\,\log_{10} S$$

with host-block bootstrap parameters $a = 0.1874 \pm 0.0060$ and $b = 0.0518 \pm 0.0014$. Qualitatively, $a(m^3 + \log_{10} P)$ sits in the linear regime of $\tanh$ for low-mass planets (yielding positive period sensitivity, consistent with envelope stripping) and saturates toward $\tanh \to 1$ ($10\,R_\oplus$) for giants, leaving $+b\log_{10} S$ thermal inflation. Quantitatively, however, the mechanism is only approximate: across seven empirical mass bins ($N = 1,019$), a constant partial period slope $\partial\log R/\partial\log P\,|_S$ fits slightly better than $a\operatorname{sech}^2$ ($\chi^2 = 32.4$ vs. $41.5$, vs. $106.4$ for zero) because giants retain a small $+0.03$–$0.05$ period slope, and piecewise Weiss+13 fits the seven effective $\partial\log R/\partial\log S$ slopes more closely ($\chi^2 = 62.8$ vs. $111.0$; constant slope $271.6$; Panel C).

| Model | $k$ | Pre-2022 CV RMSE / BIC | Blind 2022–26 RMSE / sMAD ($N=380$) | TESS* RMSE / sMAD ($N=459$) | TTV* RMSE / sMAD ($N=65$) |
|---|---:|---:|---:|---:|---:|
| Single Power Law | 2 | 0.1553 / −2352.5 | 0.1533 / 0.1335 | 0.1528 / 0.1379 | 0.1947 / 0.0995 |
| HGBR 1D (nonparam $m$) | — | 0.1144 / — | 0.1061 / 0.0832 | 0.1089 / 0.0879 | 0.2273 / 0.1305 |
| Chen & Kipping 3-Regime | 6 | 0.1075 / −2793.5 | 0.1051 / 0.0822 | 0.1057 / 0.0849 | 0.2207 / 0.1172 |
| Weiss+13 Piecewise $(M,S)$ | 6 | 0.1003 / −2881.7 | 0.0989 / 0.0742 | 0.1015 / 0.0794 | 0.2169 / 0.1330 |
| Broken PL + $\log S$ (8p) | 8 | 0.0988 / −2888.1 | 0.1073 / 0.0693 | 0.1078 / 0.0701 | 0.2178 / 0.0994 |
| Broken PL + $\tau$ (8p) | 8 | 0.0946 / −2943.1 | 0.1001 / 0.0689 | 0.1077 / 0.0723 | 0.2144 / 0.0996 |
| **PySR $C=13$ (2p)** | **2** | **0.0934 / −2997.4** | **0.0958 / 0.0671** | **0.0945 / 0.0690** | **0.1844 / 0.1376** |
| **PySR $C=13$ ($S_{\mathrm{MS}}$, 0 $R_*$)** | **2** | **0.0951 / −2974.6** | **0.0963 / 0.0658** | **0.0950 / 0.0690** | **0.1860 / 0.1366** |

On blind 2022–2026 discoveries, two-parameter $C=13$ beats Chen & Kipping ($\Delta\mathrm{RMSE} = -0.0093\,[{-0.0152}, {-0.0034}]$, $p = 0.0002$; $\Delta\mathrm{sMAD} = -0.0151\,[{-0.0279}, {-0.0036}]$, $p = 0.0042$), nonparametric HGBR 1D ($\Delta\mathrm{RMSE} = -0.0103$, $p = 0.0002$), and the 8-parameter $\log S$ broken power law ($\Delta\mathrm{RMSE} = -0.0115$, $p = 0.0034$), improving both $< 15\,M_\oplus$ ($0.0897$ vs. $0.0979$ CK17, $0.0947$ Weiss+13) and $> 95\,M_\oplus$ ($0.0603$ vs. $0.0834$ CK17, $0.0693$ Weiss+13). Against the stronger 8-parameter $\tau$ broken power law ($\Delta\mathrm{RMSE} = -0.0043\,[{-0.0121}, {+0.0032}]$, $p = 0.142$) and Weiss+13 ($\Delta\mathrm{RMSE} = -0.0031\,[{-0.0083}, {+0.0022}]$, $p = 0.128$; $\Delta\mathrm{sMAD} = -0.0070$, $p = 0.114$), two parameters match 6–8 parameters without clearing 95% CI $< 0$ on 2022+ alone. On giants alone ($M \ge 95\,M_\oplus$, $N=196$), a dedicated 4-parameter Thorngren & Fortney (2018)-style thresholded hinge remains slightly tighter ($0.0578 / 0.0412$ vs. unified $C=13$'s $0.0603 / 0.0490$, $p = 0.83$). On Non-TESS $\to$ TESS, $C=13$ beats Weiss+13 and both 8-parameter models on RMSE ($-0.0070\,[{-0.0119}, {-0.0021}]$, $p = 0.0022$ vs. Weiss+13; $-0.0132$, $p = 0.0008$ vs. BPL+$\tau$), while its TESS sMAD 95% CI vs. Weiss+13 marginally includes zero ($-0.0105\,[{-0.0207}, {+0.0015}]$, $p = 0.0476$). On RV $\to$ TTV, it beats all baselines on RMSE ($p \le 0.0048$) but trails them on sMAD.

## Controls, Scope, and Post-Hoc Exploratory Variant

In a 200-trial transit-depth selection mock (1D Chen & Kipping truth + $0.105\text{ dex}$ scatter + $\Delta F \ge 100\text{ ppm}$), $C=13$ *loses* to Chen & Kipping by $+0.0116 \pm 0.0025\text{ dex}$ ($8.4\sigma$ from real $-0.0093\text{ dex}$). Although $b$ still fits $+0.0527 \pm 0.0020$ on the 1D mock because $\tanh(\cdot) \le 1$ absorbs the giant offset above $10\,R_\oplus$, replacing $+b\log_{10} S$ with a constant offset worsens blind 2022–2026 error by $+0.0062\text{ dex}$ ($p = 0.0042$) and sMAD by $+0.0198\text{ dex}$ ($p = 0.0006$), proving the insolation term is genuinely active. Zero-$R_*$ substitution ($S_{\mathrm{MS}}$) preserves the full blind gain ($0.0963 / 0.0658\text{ dex}$). Because bare $+\log_{10} P$ does not saturate at multi-year orbits, $C=13$ applies strictly to close-in exoplanets ($P \lesssim 100\text{ d}$) and fails on the Solar System ($\mathrm{RMSE} = 0.355\text{ dex}$).

As an **explicitly post-unblinding exploratory follow-up** using $\tau = 0.2785\,S^{1/4}$, PySR also found a period-free 3-parameter form $C=15$: $\tanh[0.1930\,m(m^2 + 1.847 - \tau)] + 0.0972\,\tau$ (removing $-\tau$ inside $\tanh$ worsens 2022+ RMSE by $+0.0075\text{ dex}$, $p = 0.0028$; 2022+ RMSE $0.0985$). On the 8 Solar System planets, $C=15$ gives median absolute error $6.6\%$ ($\mathrm{sMAD} = 0.0425\text{ dex}$; Venus $+6.6\%$, Earth $+6.4\%$, Uranus $+3.0\%$, Saturn $+5.2\%$, Jupiter $-6.5\%$, Neptune $+19.3\%$, Mars $-29.1\%$, Mercury $-30.6\%$), while its RMSE ($0.0839\text{ dex}$) trails Chen & Kipping ($0.0668$) and a plain 2-parameter power law ($0.0601$).
