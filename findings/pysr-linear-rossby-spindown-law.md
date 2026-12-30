---
id: pysr-linear-rossby-spindown-law
name: Linear Rossby Spin-Down Relation for Slow-Sequence FGK Stars (0.12–4 Gyr)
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
viewer: data-plot
equation:
  latex: '\mathrm{Ro} \equiv \frac{P_{\mathrm{rot}}}{\tau_c} = \mathrm{Ro}_0 + \left(\frac{t}{\mathrm{Gyr}}\right)\exp\!\left(-\frac{\tau_c}{\tau_*}\right)'
  params: 'Ro₀ = 0.2592 ± 0.0022, τ_* = 17.14 ± 0.12 d · t [Gyr], τ_c(T_eff) [days] from Cranmer & Saar (2011)'
  baseline: '6-ep LOCO ΔBIC = −889.7 vs. Barnes+07, −318.5 vs. Barnes+10, −323.4 vs. Angus+19'
images:
  figure: "findings/assets/pysr-linear-rossby-spindown-law/rossby_spindown_law_figure.webp"
  figure_caption: "Linear Rossby law: (A) Pareto & 6-epoch LOCO-CV, (B) 0.12–4 Gyr isochrones, (C) Rossby collapse & >4 Gyr limit, (D) stalling & [Fe/H]."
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
    - path: findings/code/pysr-linear-rossby-spindown-law/stars.csv
      label: The numbers in the chart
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
viewer_data:
  plot:
    made_from: {"file": "findings/code/pysr-linear-rossby-spindown-law/stars.csv", "x": "x", "y": ["fit", "held_out", "older_field_stars"], "line": ["law"]}
    mode: "scatter"
    x_label: "Effective age, t exp(−τc / 17.14 d) (billion years)"
    y_label: "Spin period / convective turnover time"
    series:
      - label: "Stars used to fit"
        style: points
        points:
          [[0.011, 0.221], [0.011, 0.222], [0.013, 0.245], [0.015, 0.235], [0.017, 0.24], [0.019, 0.275], [0.019, 0.302], [0.019, 0.272],
           [0.019, 0.268], [0.02, 0.26], [0.02, 0.273], [0.021, 0.285], [0.022, 0.274], [0.023, 0.319], [0.023, 0.274], [0.024, 0.282],
           [0.024, 0.272], [0.024, 0.304], [0.024, 0.28], [0.025, 0.281], [0.025, 0.295], [0.025, 0.354], [0.025, 0.286], [0.025, 0.284],
           [0.026, 0.291], [0.027, 0.276], [0.028, 0.302], [0.028, 0.309], [0.028, 0.283], [0.029, 0.287], [0.029, 0.297], [0.029, 0.265],
           [0.029, 0.343], [0.029, 0.26], [0.029, 0.324], [0.03, 0.292], [0.03, 0.328], [0.03, 0.295], [0.03, 0.291], [0.03, 0.282],
           [0.031, 0.293], [0.031, 0.282], [0.031, 0.329], [0.032, 0.314], [0.032, 0.338], [0.032, 0.317], [0.032, 0.311], [0.033, 0.317],
           [0.034, 0.302], [0.034, 0.33], [0.034, 0.321], [0.034, 0.281], [0.034, 0.308], [0.035, 0.29], [0.035, 0.293], [0.037, 0.267],
           [0.037, 0.333], [0.037, 0.273], [0.037, 0.318], [0.037, 0.293], [0.037, 0.3], [0.038, 0.344], [0.038, 0.329], [0.039, 0.305],
           [0.039, 0.3], [0.039, 0.292], [0.04, 0.313], [0.04, 0.311], [0.042, 0.316], [0.042, 0.291], [0.042, 0.292], [0.042, 0.312],
           [0.042, 0.305], [0.042, 0.326], [0.042, 0.306], [0.042, 0.306], [0.043, 0.308], [0.043, 0.284], [0.043, 0.297], [0.043, 0.287],
           [0.045, 0.304], [0.045, 0.315], [0.045, 0.313], [0.045, 0.301], [0.045, 0.293], [0.046, 0.308], [0.046, 0.292], [0.046, 0.315],
           [0.046, 0.327], [0.048, 0.323], [0.048, 0.322], [0.048, 0.334], [0.049, 0.328], [0.049, 0.344], [0.049, 0.312], [0.049, 0.279],
           [0.049, 0.359], [0.049, 0.362], [0.05, 0.345], [0.05, 0.349], [0.05, 0.264], [0.05, 0.33], [0.05, 0.336], [0.05, 0.288],
           [0.051, 0.355], [0.051, 0.364], [0.052, 0.317], [0.052, 0.333], [0.052, 0.307], [0.053, 0.379], [0.053, 0.353], [0.053, 0.297],
           [0.053, 0.364], [0.053, 0.289], [0.053, 0.306], [0.054, 0.354], [0.054, 0.351], [0.054, 0.367], [0.055, 0.317], [0.055, 0.31],
           [0.056, 0.341], [0.057, 0.363], [0.057, 0.345], [0.057, 0.322], [0.057, 0.3], [0.057, 0.361], [0.058, 0.35], [0.058, 0.295],
           [0.058, 0.33], [0.059, 0.299], [0.059, 0.348], [0.059, 0.311], [0.06, 0.317], [0.06, 0.358], [0.06, 0.343], [0.061, 0.358],
           [0.061, 0.371], [0.061, 0.358], [0.061, 0.327], [0.062, 0.289], [0.062, 0.292], [0.062, 0.332], [0.062, 0.383], [0.062, 0.322],
           [0.062, 0.268], [0.063, 0.25], [0.063, 0.311], [0.064, 0.289], [0.064, 0.363], [0.064, 0.336], [0.065, 0.359], [0.065, 0.345],
           [0.065, 0.335], [0.065, 0.354], [0.066, 0.349], [0.067, 0.336], [0.067, 0.302], [0.068, 0.315], [0.068, 0.322], [0.068, 0.347],
           [0.068, 0.312], [0.069, 0.249], [0.069, 0.242], [0.069, 0.3], [0.069, 0.302], [0.069, 0.291], [0.069, 0.346], [0.069, 0.383],
           [0.069, 0.344], [0.07, 0.362], [0.07, 0.315], [0.07, 0.358], [0.07, 0.317], [0.071, 0.324], [0.071, 0.285], [0.072, 0.31],
           [0.072, 0.328], [0.073, 0.355], [0.073, 0.354], [0.073, 0.31], [0.074, 0.261], [0.074, 0.363], [0.075, 0.318], [0.075, 0.316],
           [0.075, 0.353], [0.076, 0.375], [0.077, 0.346], [0.077, 0.387], [0.077, 0.317], [0.077, 0.368], [0.077, 0.306], [0.077, 0.298],
           [0.078, 0.335], [0.078, 0.365], [0.079, 0.351], [0.08, 0.323], [0.08, 0.35], [0.081, 0.333], [0.082, 0.55], [0.082, 0.349],
           [0.082, 0.47], [0.082, 0.333], [0.082, 0.41], [0.084, 0.351], [0.084, 0.28], [0.085, 0.219], [0.086, 0.4], [0.087, 0.348],
           [0.087, 0.259], [0.087, 0.356], [0.09, 0.342], [0.09, 0.345], [0.091, 0.314], [0.091, 0.346], [0.091, 0.352], [0.092, 0.37],
           [0.092, 0.344], [0.092, 0.294], [0.093, 0.314], [0.094, 0.288], [0.095, 0.342], [0.096, 0.404], [0.097, 0.299], [0.097, 0.332],
           [0.097, 0.361], [0.099, 0.348], [0.099, 0.364], [0.099, 0.365], [0.1, 0.342], [0.1, 0.361], [0.101, 0.369], [0.101, 0.308],
           [0.102, 0.358], [0.103, 0.325], [0.107, 0.325], [0.107, 0.373], [0.108, 0.295], [0.108, 0.354], [0.108, 0.348], [0.109, 0.362],
           [0.109, 0.361], [0.11, 0.33], [0.11, 0.35], [0.112, 0.374], [0.112, 0.363], [0.113, 0.38], [0.114, 0.375], [0.117, 0.388],
           [0.118, 0.362], [0.12, 0.309], [0.121, 0.4], [0.123, 0.368], [0.124, 0.389], [0.124, 0.357], [0.124, 0.343], [0.124, 0.377],
           [0.126, 0.37], [0.126, 0.349], [0.127, 0.361], [0.128, 0.401], [0.129, 0.394], [0.129, 0.369], [0.132, 0.388], [0.132, 0.386],
           [0.134, 0.359], [0.134, 0.383], [0.135, 0.399], [0.136, 0.392], [0.138, 0.39], [0.138, 0.382], [0.139, 0.342], [0.14, 0.407],
           [0.14, 0.377], [0.14, 0.4], [0.141, 0.419], [0.142, 0.387], [0.146, 0.348], [0.149, 0.408], [0.149, 0.416], [0.151, 0.377],
           [0.155, 0.411], [0.161, 0.38], [0.163, 0.395], [0.163, 0.471], [0.164, 0.398], [0.166, 0.383], [0.167, 0.423], [0.167, 0.405],
           [0.167, 0.416], [0.167, 0.426], [0.17, 0.38], [0.171, 0.394], [0.172, 0.401], [0.172, 0.398], [0.172, 0.385], [0.174, 0.407],
           [0.174, 0.414], [0.176, 0.37], [0.178, 0.406], [0.178, 0.478], [0.18, 0.424], [0.182, 0.42], [0.183, 0.405], [0.188, 0.424],
           [0.19, 0.418], [0.193, 0.429], [0.2, 0.516], [0.205, 0.416], [0.208, 0.419], [0.209, 0.456], [0.21, 0.451], [0.21, 0.401],
           [0.214, 0.448], [0.216, 0.426], [0.216, 0.395], [0.22, 0.509], [0.223, 0.477], [0.226, 0.484], [0.226, 0.479], [0.23, 0.444],
           [0.234, 0.5], [0.237, 0.514], [0.238, 0.438], [0.238, 0.447], [0.242, 0.449], [0.243, 0.427], [0.246, 0.539], [0.246, 0.534],
           [0.247, 0.494], [0.248, 0.526], [0.252, 0.471], [0.257, 0.474], [0.258, 0.471], [0.26, 0.482], [0.261, 0.465], [0.266, 0.44],
           [0.267, 0.471], [0.268, 0.45], [0.268, 0.489], [0.269, 0.453], [0.271, 0.497], [0.271, 0.477], [0.274, 0.471], [0.279, 0.507],
           [0.281, 0.55], [0.286, 0.568], [0.291, 0.551], [0.292, 0.527], [0.293, 0.603], [0.293, 0.528], [0.302, 0.641], [0.308, 0.606],
           [0.309, 0.663], [0.312, 0.64], [0.314, 0.558], [0.318, 0.558], [0.321, 0.549], [0.322, 0.593], [0.323, 0.627], [0.324, 0.706],
           [0.337, 0.673], [0.337, 0.536], [0.337, 0.651], [0.337, 0.592], [0.346, 0.619], [0.347, 0.65], [0.35, 0.692], [0.359, 0.651],
           [0.36, 0.656], [0.364, 0.67], [0.367, 0.681], [0.367, 0.613], [0.37, 0.654], [0.371, 0.584], [0.381, 0.615], [0.384, 0.677],
           [0.387, 0.737], [0.387, 0.629], [0.391, 0.65], [0.391, 0.59], [0.391, 0.58], [0.391, 0.673], [0.402, 0.775], [0.403, 0.833],
           [0.406, 0.71], [0.406, 0.628], [0.407, 0.782], [0.41, 0.728], [0.411, 0.667], [0.411, 0.672], [0.411, 0.639], [0.412, 0.706],
           [0.413, 0.771], [0.415, 0.654], [0.417, 0.622], [0.418, 0.728], [0.421, 0.758], [0.426, 0.679], [0.428, 0.789], [0.429, 0.761],
           [0.429, 0.742], [0.43, 0.672], [0.43, 0.721], [0.43, 0.665], [0.433, 0.695], [0.433, 0.685], [0.435, 0.745], [0.436, 0.732],
           [0.438, 0.659], [0.442, 0.762], [0.444, 0.724], [0.446, 0.765], [0.447, 0.7], [0.448, 0.706], [0.449, 0.706], [0.45, 0.737],
           [0.451, 0.745], [0.452, 0.774], [0.457, 0.796], [0.461, 0.73], [0.462, 0.681], [0.468, 0.647], [0.47, 0.752], [0.47, 0.808],
           [0.471, 0.789], [0.471, 0.777], [0.471, 0.751], [0.478, 0.653], [0.479, 0.818], [0.479, 0.663], [0.48, 0.836], [0.485, 0.797],
           [0.49, 0.812], [0.498, 0.773], [0.499, 0.689], [0.511, 0.729], [0.512, 0.752], [0.512, 0.647], [0.514, 0.782], [0.52, 0.897],
           [0.524, 0.82], [0.526, 0.782], [0.53, 0.904], [0.531, 0.905], [0.54, 0.798], [0.542, 0.894], [0.544, 0.89], [0.555, 0.777],
           [0.563, 0.816], [0.571, 0.815], [0.573, 0.734], [0.577, 0.98], [0.581, 0.958], [0.593, 0.944], [0.601, 0.714], [0.604, 0.861],
           [0.63, 0.903], [0.63, 0.947], [0.635, 0.858], [0.638, 0.847], [0.639, 0.919], [0.655, 1.003], [0.666, 0.964], [0.68, 0.958],
           [0.691, 1.012], [0.696, 0.945], [0.699, 0.845], [0.701, 0.966], [0.702, 1.163], [0.702, 1.042], [0.716, 1.018], [0.719, 0.704],
           [0.74, 0.988], [0.807, 1.108], [0.828, 1.137], [0.855, 1.146], [0.856, 1.136], [0.864, 1.314], [0.883, 1.324], [0.886, 1.169],
           [0.886, 1.254], [0.899, 1.158], [0.902, 1.274], [0.902, 1.183], [0.909, 1.206], [0.936, 1.269], [1.004, 1.325], [1.009, 1.36],
           [1.009, 1.299], [1.014, 1.322], [1.049, 1.338], [1.07, 1.336], [1.114, 1.405], [1.114, 1.446], [1.114, 1.474], [1.187, 1.431],
           [1.318, 1.603], [1.353, 1.405], [1.358, 1.431], [1.385, 1.595], [1.401, 1.58], [1.418, 1.638], [1.439, 1.535], [1.479, 1.688],
           [1.489, 1.63], [1.509, 1.879], [1.527, 1.739], [1.551, 1.958], [1.558, 1.54], [1.745, 1.885], [1.774, 0.959], [1.822, 1.995],
           [1.848, 2.357], [1.982, 2.235], [2.023, 2.147], [2.08, 2.169], [2.08, 2.088], [2.081, 2.178], [2.213, 2.256], [2.814, 3.004],
           [2.838, 3.215]]
      - label: "Held-out clusters NGC 752 and 6819"
        style: points
        points:
          [[0.206, 0.464], [0.207, 0.435], [0.209, 0.441], [0.217, 0.532], [0.239, 0.44], [0.621, 0.889], [0.676, 1.039], [0.702, 1.009],
           [0.737, 0.994], [0.782, 1.088], [0.795, 1.084], [0.859, 1.161], [0.875, 1.198], [0.919, 1.144], [0.92, 1.242], [0.96, 1.326],
           [0.983, 1.168], [1.007, 1.176], [1.009, 1.16], [1.067, 1.246], [1.11, 1.293], [1.117, 1.258], [1.137, 1.356], [1.144, 1.358],
           [1.287, 1.53], [1.368, 1.345], [1.756, 1.051], [1.789, 0.854]]
      - label: "Older Kepler stars, where the law breaks"
        style: points
        points:
          [[1.263, 1.175], [1.319, 1.2], [1.383, 3.846], [1.482, 4.627], [1.5, 0.492], [1.548, 2.22], [1.795, 2.24], [1.894, 1.985],
           [1.936, 1.604], [1.988, 1.018], [2.017, 1.224], [2.046, 1.691], [2.101, 2.523], [2.218, 2.013], [2.252, 1.784], [2.458, 1.708],
           [2.702, 3.116], [2.733, 1.395], [2.82, 1.606], [2.845, 1.797], [2.866, 1.842], [2.984, 2.642], [3.037, 3.4], [3.049, 1.672],
           [3.089, 1.91], [3.131, 3.583], [3.167, 2.431], [3.226, 2.064], [3.376, 1.977], [3.416, 1.601], [3.575, 2.322], [3.587, 3.31],
           [3.684, 1.734], [3.698, 1.948], [3.76, 2.234], [3.836, 1.751], [3.967, 1.677], [3.995, 2.348], [4.117, 2.355], [4.125, 1.993],
           [4.881, 1.757], [5.86, 2.125]]
      - label: "Formula"
        style: line
        points:
          [[0.011, 0.27], [5.86, 6.119]]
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
- 2026-12-28: Added an interactive chart of the 521 fitted stars, the held-out clusters NGC 752 and NGC 6819, and the 42 older Kepler stars, made from the same public catalogs and frozen parameters. The young held-out clusters, which include fast rotators, are not shown. No result changed.
