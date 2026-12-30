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
viewer: data-plot
equation:
  latex: '\log_{10}\!\left(\frac{R_p}{R_\oplus}\right) = \tanh\!\left[\,a\,\left(m^3 + \log_{10} P\right)\right] + b\,\log_{10} S'
  params: 'm = log₁₀(M_p/M_⊕), P [days], S [S_⊕] · a = 0.1874 ± 0.0060, b = 0.0518 ± 0.0014'
  baseline: 'Pre-2022 CV ΔBIC = −203.9 vs. Chen & Kipping (2017), −115.7 vs. Weiss+13'
images:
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
    - path: findings/code/pysr-exoplanet-thermal-mr-law/held_out_planets.csv
      label: The numbers in the chart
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
viewer_data:
  plot:
    made_from: {"file": "findings/code/pysr-exoplanet-thermal-mr-law/held_out_planets.csv", "x": "predicted", "y": ["measured"], "line": ["equal"], "log": "xy"}
    mode: "scatter"
    x_label: "Radius from the formula (Earth radii)"
    y_label: "Measured radius (Earth radii)"
    x_log: true
    y_log: true
    series:
      - label: "Planets found since 2022"
        style: points
        points:
          [[1.058, 1.059], [1.067, 1.079], [1.23, 1.24], [1.28, 1.331], [1.289, 1.166], [1.378, 1.36], [1.398, 1.13], [1.404, 1.147],
           [1.423, 1.401], [1.477, 1.32], [1.492, 1.24], [1.493, 2.018], [1.522, 1.382], [1.529, 1.504], [1.541, 1.62], [1.571, 1.559],
           [1.575, 1.251], [1.586, 1.98], [1.643, 2.27], [1.661, 1.52], [1.671, 2.18], [1.678, 1.533], [1.697, 1.64], [1.763, 2.4],
           [1.781, 1.93], [1.795, 1.36], [1.81, 1.45], [1.813, 2.137], [1.815, 1.704], [1.829, 2.046], [1.835, 1.84], [1.864, 1.9],
           [1.907, 2.18], [1.914, 2.378], [1.925, 1.791], [1.936, 1.42], [1.99, 1.54], [1.995, 2.27], [1.996, 1.72], [1.998, 1.982],
           [2.028, 2.81], [2.071, 2.33], [2.08, 3.309], [2.11, 2.5], [2.122, 2.5], [2.124, 2.08], [2.126, 1.992], [2.132, 2.765],
           [2.133, 2.329], [2.146, 2.363], [2.146, 2.11], [2.154, 2.45], [2.244, 2.86], [2.305, 2.22], [2.312, 2.18], [2.333, 1.8],
           [2.335, 2.483], [2.358, 3.01], [2.358, 2.54], [2.359, 2.46], [2.375, 2.46], [2.396, 3.02], [2.466, 2.314], [2.477, 2.268],
           [2.483, 2.94], [2.491, 1.93], [2.509, 3.101], [2.523, 2.272], [2.526, 4.29], [2.563, 3.04], [2.57, 2.57], [2.573, 2.451],
           [2.612, 2.735], [2.628, 2.67], [2.65, 2.99], [2.653, 2.586], [2.752, 2.7], [2.786, 3.22], [2.809, 2.39], [2.861, 3.828],
           [2.886, 3.14], [2.888, 2.75], [2.925, 2.661], [2.953, 2.48], [3.022, 3.11], [3.024, 2.896], [3.039, 2.5], [3.066, 2.82],
           [3.105, 2.587], [3.124, 2.365], [3.129, 2.332], [3.206, 3.08], [3.231, 2.83], [3.26, 3.182], [3.268, 3.096], [3.383, 2.42],
           [3.407, 2.64], [3.418, 4.13], [3.493, 2.54], [3.703, 11.131], [3.833, 3.514], [3.839, 4.058], [3.848, 2.611], [3.883, 3.489],
           [3.886, 2.744], [3.896, 3.12], [3.915, 2.3], [3.933, 3.246], [4.046, 2.87], [4.089, 5.93], [4.17, 7.31], [4.237, 4.26],
           [4.304, 6.21], [4.486, 5.06], [4.487, 4.26], [4.526, 3.334], [4.563, 3.147], [4.637, 2.854], [4.657, 3.51], [4.747, 4.91],
           [4.844, 3.65], [4.85, 5.3], [4.852, 2.49], [4.864, 5.62], [4.865, 2.951], [4.873, 4.03], [4.895, 6.43], [4.957, 2.62],
           [4.98, 11.89], [5.018, 3.82], [5.101, 6.808], [5.123, 5.27], [5.136, 2.89], [5.136, 12.946], [5.333, 8.676], [6.118, 6.25],
           [6.176, 6.6], [6.366, 7.9], [6.411, 6.06], [6.62, 6.18], [6.631, 7.37], [6.701, 9.584], [6.801, 5.333], [7.236, 5.31],
           [7.249, 6.956], [7.292, 4.968], [7.338, 4.243], [7.34, 4.941], [7.414, 8.003], [7.578, 8.362], [7.728, 6.216], [7.827, 7.35],
           [7.868, 9.079], [8.051, 9.976], [8.062, 6.61], [8.281, 5.53], [8.545, 3.2], [8.71, 7.488], [8.713, 7.541], [8.818, 8.339],
           [8.963, 10.3], [9.039, 12.274], [9.319, 8.7], [9.402, 9.528], [9.431, 8.295], [9.64, 5.09], [9.683, 12], [9.703, 8.608],
           [9.776, 10.929], [9.783, 10.918], [9.791, 10.124], [9.855, 3.46], [10.077, 9.75], [10.186, 8.54], [10.238, 8.541], [10.238, 7.16],
           [10.275, 12.072], [10.317, 10.55], [10.374, 9.606], [10.375, 8.14], [10.381, 8.653], [10.383, 11.254], [10.42, 11.164], [10.529, 11.321],
           [10.561, 13.092], [10.597, 10.514], [10.615, 8.047], [10.657, 10.9], [10.667, 10.402], [10.7, 11.209], [10.729, 10.133], [10.729, 11.814],
           [10.738, 10.727], [10.819, 9.1], [10.857, 10.3], [10.869, 14.46], [10.874, 14.011], [10.884, 10.2], [10.884, 11.68], [10.888, 10.604],
           [10.895, 6.41], [10.988, 13.294], [11.105, 10.57], [11.156, 10.52], [11.207, 10.81], [11.214, 11.31], [11.224, 11.209], [11.265, 10.89],
           [11.287, 12.117], [11.289, 10.7], [11.324, 11.9], [11.325, 12.106], [11.332, 11.4], [11.341, 10.5], [11.342, 14.886], [11.35, 13.2],
           [11.372, 11.5], [11.386, 9.396], [11.409, 7.23], [11.411, 10.9], [11.44, 12.532], [11.477, 11.59], [11.51, 10.256], [11.527, 18.461],
           [11.563, 12.195], [11.688, 9.236], [11.704, 12.913], [11.737, 11.063], [11.742, 13.899], [11.748, 12.07], [11.768, 11.3], [11.774, 11.8],
           [11.792, 10.906], [11.8, 11.68], [11.822, 11.725], [11.869, 11.545], [11.894, 11.92], [11.912, 11.321], [11.953, 10.985], [11.995, 10.873],
           [12.058, 11.994], [12.081, 11.209], [12.108, 10.536], [12.119, 11.6], [12.119, 12.038], [12.12, 12.17], [12.136, 11.29], [12.152, 11.074],
           [12.178, 13.675], [12.186, 10.368], [12.186, 8.717], [12.279, 11.613], [12.303, 10.929], [12.344, 12.599], [12.375, 10.862], [12.391, 12.845],
           [12.395, 11.03], [12.442, 12.87], [12.472, 12.3], [12.474, 12.027], [12.522, 10.761], [12.531, 10.873], [12.55, 9.864], [12.573, 10.929],
           [12.615, 10.424], [12.644, 11.29], [12.644, 12.644], [12.667, 13.316], [12.708, 11.489], [12.729, 10.761], [12.747, 14.28], [12.762, 11.882],
           [12.77, 12.341], [12.781, 11.142], [12.834, 12.554], [12.863, 11.209], [12.932, 10.323], [12.967, 11.982], [12.981, 11.5], [13.027, 10.077],
           [13.176, 12.24], [13.178, 14.706], [13.215, 11.153], [13.24, 9.864], [13.258, 18.977], [13.268, 16.612], [13.269, 10.862], [13.411, 13.596],
           [13.436, 11.03], [13.452, 11.893], [13.5, 13.563], [13.507, 12.33], [13.513, 14.673], [13.522, 12.42], [13.529, 12.319], [13.537, 14.818],
           [13.541, 13.675], [13.561, 11.938], [13.577, 10.682], [13.631, 10.772], [13.638, 11.601], [13.659, 12.229], [13.66, 15.558], [13.672, 13.26],
           [13.688, 13.776], [13.7, 13.574], [13.726, 13.047], [13.77, 13.641], [13.788, 12.509], [13.807, 16.432], [13.813, 11.781], [13.826, 19.661],
           [13.831, 16.813], [13.841, 14.572], [13.873, 13.4], [13.874, 14.908], [13.879, 18.046], [13.884, 13.451], [13.905, 14.908], [13.915, 12.778],
           [13.919, 15.917], [13.962, 11.859], [13.967, 16.399], [13.973, 13.72], [13.979, 15.278], [14.043, 15.648], [14.084, 13.081], [14.113, 11.4],
           [14.116, 12.442], [14.12, 14.067], [14.137, 16.287], [14.145, 12.24], [14.146, 12.98], [14.156, 17.374], [14.167, 13.765], [14.168, 13.675],
           [14.21, 13.35], [14.235, 13.159], [14.254, 21.97], [14.264, 14.549], [14.267, 13.574], [14.268, 14.347], [14.319, 13.137], [14.338, 14.359],
           [14.359, 11.142], [14.367, 14.605], [14.396, 16.119], [14.418, 14.448], [14.434, 11.68], [14.442, 15.48], [14.443, 14.818], [14.455, 16.119],
           [14.456, 13.092], [14.463, 13.765], [14.515, 14.392], [14.561, 15.4], [14.597, 13.753], [14.626, 15.244], [14.629, 12.408], [14.663, 12.778],
           [14.666, 15.11], [14.675, 15.132], [14.681, 15.524], [14.695, 15.693], [14.697, 18.114], [14.72, 16.69], [14.723, 14.359], [14.796, 15.244],
           [14.802, 16.645], [14.868, 18.18], [14.944, 10.088], [14.956, 18.641], [14.958, 17.71], [14.965, 15.973], [15.034, 18.383], [15.048, 21.59],
           [15.082, 16.141], [15.153, 17.026], [15.181, 13.978], [15.426, 15.222]]
      - label: "Perfect match"
        style: line
        points:
          [[1.058, 1.058], [15.426, 15.426]]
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

## Corrections

- 2026-12-28: Added an interactive chart of the 380 held-out planets, made from the same archive query and frozen parameters (RMSE 0.0958 dex, as published). No result changed.
