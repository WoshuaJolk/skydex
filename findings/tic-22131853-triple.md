---
id: tic-22131853-triple
name: "TIC 22131853"
short_description: "Two red dwarfs eclipse every 1.76 days while a third star on a stretched 4.0-year orbit swings them around"
claim: "TIC 22131853 (Gaia DR4 4607951737640183296; G 13.9, 101 pc) is a candidate triple of red dwarfs with a known 1.7583 d eclipsing pair. The eclipse times support the eclipsing pair being one member of Gaia's 1,447 d orbit. The 137 TESS times (2020 to 2024) do not fix the outer period alone. A joint three-body fit gives a third star of 0.164 ± 0.011 solar masses if the orbits are nearly aligned, or 0.231 (+0.025/−0.020) if they are nearly at right angles; the data do not choose (both together: 0.185 (+0.057/−0.026)). The outer period is 1447.3 ± 2.8 d and the eccentricity 0.760 (+0.021/−0.020). Headline masses, branch weights, and forecasts are conditional on the sampled side of the 180° photocentre node twin. Not claimed as new: the pair (Hartman et al. 2011) or the outer orbit (Gaia DR4). New here, as far as we could check: the timing support for their link, the joint three-body fit and the forecasts."
claim_type: link
status: candidate
kind: "hierarchical triple star (eclipse timing and astrometry)"
uat:
  - "Trinary stars"
  - "Eclipsing binary stars"
  - "Eclipsing binary minima timing method"
  - "M dwarf stars"
moving: false

discoverer: "Saurabh Prakash (@lightninGod100)"
discovered_date: "2026-12-28"

viewer: data-plot

images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: ["dss2", "ps1"]
  scale_label: null
  figure: findings/assets/tic-22131853-triple/etv_fit.webp
  figure_caption: "Top: eclipse times against a constant period, with the three-body model for low and high tilt, and the 2027 forecast window. Middle: each sector enlarged. Bottom: what the model leaves over."

coords:
  ra_deg: 269.7470382
  dec_deg: 35.9207157
  epoch_mjd: 57936.375

identifiers:
  - "TIC 22131853"
  - "Gaia DR4 4607951737640183296"
  - "Gaia DR3 4607951737640183296"
  - "2MASS J17585932+3555121"
  - "HAT-196-0006238"
  - "1RXS J175859.8+355519"

summary_rows:
  - label: status
    value: "Known pair and known outer orbit; eclipse timing supports their link"
    dim: "no resolved spectra yet; masses rest on an infrared brightness relation"
  - label: inner pair
    value: "1.75826 d · 0.49 + 0.30 M☉"
    dim: "69 primary and 68 secondary eclipses · 6 TESS sectors, 2020 to 2024"
  - label: outer orbit
    value: "1447.3 ± 2.8 d · e = 0.760 (+0.021/−0.020)"
    dim: "joint fit; Gaia DR4 alone 1447.1 ± 2.9 d (e = 0.763 ± 0.020)"
  - label: third star
    value: "0.164 ± 0.011 M☉ (low tilt) or 0.231 (+0.025/−0.020) M☉ (high tilt)"
    dim: "both together 0.185 (+0.057/−0.026); conditional on the sampled side of the node twin"
  - label: tilt between orbits
    value: "Not settled: nearly aligned or nearly 90°, in either sense of rotation"
    dim: "12 (+3/−9)°, 86 (+3/−4)°, 168 (+9/−3)° or 94 (+5/−3)°, about 25% each"
  - label: timing
    value: "χ² 584 → 119 for 137 times"
    dim: "constant period → joint three-body model"
  - label: next test
    value: "Closest approach of the third star around 2027-04-29 (+8 / −8 d)"
    dim: "eclipses then shift by 4.20 (+0.38/−0.30) min (low tilt) or 3.11 (+0.21/−0.25) min (high tilt)"
  - label: earlier work
    value: "Hartman et al. 2011 · VSX · Pribulla et al. 2012 · Gaia DR4"
    dim: "pair; pair; target list for eclipse timing; outer orbit"

viewer_data:
  export_pill: "Triple star · 1.76 d eclipsing pair on a 1447 d orbit · TESS + Gaia DR4"
  plot:
    mode: scatter
    title: "TIC 22131853: eclipse times against a constant period, 2020 to 2024 (four means per sector)"
    x_label: "Time (BJD TDB − 2457000)"
    y_label: "Eclipse late by (minutes)"
    y_ref: 0
    series:
      - label: "Primary eclipses"
        color: "#257de0"
        style: points
        points:
          - [2012.5, 3.34, 0.72]
          - [2019.6, 2.59, 0.71]
          - [2026.1, 3.25, 0.68]
          - [2031.3, 3.40, 0.80]
          - [2393.6, 0.74, 0.40]
          - [2400.6, 0.70, 0.41]
          - [2409.3, 0.56, 0.37]
          - [2415.7, 1.08, 0.46]
          - [2727.5, -2.38, 0.50]
          - [2734.9, -2.24, 0.52]
          - [2740.7, -3.43, 0.70]
          - [2742.5, -3.16, 0.65]
          - [2746.0, -2.44, 0.43]
          - [2755.3, -2.45, 0.41]
          - [2762.4, -2.70, 0.55]
          - [2768.2, -2.10, 0.56]
          - [3455.2, 0.25, 0.30]
          - [3462.6, 0.66, 0.31]
          - [3469.4, 0.88, 0.29]
          - [3476.6, 0.53, 0.29]
          - [3482.7, 0.86, 0.35]
          - [3489.4, -0.05, 0.38]
          - [3496.8, 0.11, 0.34]
          - [3501.2, -0.06, 0.44]
      - label: "Secondary eclipses"
        color: "#f47230"
        style: points
        points:
          - [2017.2, 4.69, 0.92]
          - [2024.8, 3.92, 1.23]
          - [2030.0, 4.45, 1.24]
          - [2033.8, 4.57, 1.09]
          - [2394.2, 0.67, 0.53]
          - [2401.4, 0.23, 0.52]
          - [2408.5, 0.55, 0.49]
          - [2415.6, 0.57, 0.49]
          - [2722.2, -3.87, 0.77]
          - [2728.4, -2.66, 0.65]
          - [2739.8, -2.39, 1.01]
          - [2741.6, -2.54, 0.88]
          - [2748.6, -2.42, 0.58]
          - [2756.6, -2.16, 0.68]
          - [2760.0, -2.10, 0.69]
          - [2767.1, -2.42, 0.67]
          - [3456.0, 0.04, 0.40]
          - [3463.7, 0.71, 0.42]
          - [3470.1, 0.66, 0.40]
          - [3476.6, 0.14, 0.45]
          - [3482.7, 0.75, 0.40]
          - [3489.4, 0.63, 0.48]
          - [3495.3, 0.32, 0.54]
          - [3501.3, -0.12, 0.50]
      - label: "Model, low tilt"
        color: "#191919"
        style: line
        points:
          - [1967.1, 4.04]
          - [1995.2, 3.87]
          - [2023.4, 3.68]
          - [2051.5, 3.49]
          - [2079.6, 3.28]
          - [2107.8, 3.07]
          - [2135.9, 2.85]
          - [2164.0, 2.63]
          - [2192.1, 2.40]
          - [2220.3, 2.16]
          - [2248.4, 1.92]
          - [2276.5, 1.68]
          - [2304.7, 1.43]
          - [2332.8, 1.18]
          - [2360.9, 0.93]
          - [2389.1, 0.68]
          - [2417.2, 0.43]
          - [2445.3, 0.17]
          - [2473.5, -0.08]
          - [2501.6, -0.34]
          - [2529.7, -0.59]
          - [2557.9, -0.85]
          - [2586.0, -1.10]
          - [2614.1, -1.35]
          - [2642.3, -1.59]
          - [2670.4, -1.84]
          - [2698.5, -2.08]
          - [2726.7, -2.31]
          - [2754.8, -2.53]
          - [2782.9, -2.75]
          - [2811.1, -2.95]
          - [2839.2, -3.13]
          - [2867.3, -3.31]
          - [2895.5, -3.45]
          - [2923.6, -3.57]
          - [2951.7, -3.63]
          - [2979.8, -3.62]
          - [2986.9, -3.60]
          - [2993.9, -3.58]
          - [3000.9, -3.54]
          - [3008.0, -3.50]
          - [3015.0, -3.44]
          - [3022.0, -3.36]
          - [3029.1, -3.26]
          - [3036.1, -3.14]
          - [3043.1, -2.98]
          - [3050.2, -2.78]
          - [3057.2, -2.53]
          - [3064.2, -2.22]
          - [3071.3, -1.84]
          - [3078.3, -1.43]
          - [3085.3, -0.99]
          - [3092.4, -0.57]
          - [3099.4, -0.23]
          - [3106.4, 0.07]
          - [3113.5, 0.30]
          - [3120.5, 0.50]
          - [3127.5, 0.66]
          - [3134.6, 0.79]
          - [3141.6, 0.91]
          - [3148.6, 1.00]
          - [3155.7, 1.09]
          - [3162.7, 1.16]
          - [3169.7, 1.22]
          - [3176.8, 1.27]
          - [3204.9, 1.41]
          - [3233.0, 1.46]
          - [3261.2, 1.45]
          - [3289.3, 1.39]
          - [3317.4, 1.30]
          - [3345.6, 1.19]
          - [3373.7, 1.06]
          - [3401.8, 0.91]
          - [3430.0, 0.74]
          - [3458.1, 0.56]
          - [3486.2, 0.37]
          - [3514.4, 0.17]
          - [3542.5, -0.04]
          - [3570.6, -0.25]
          - [3598.8, -0.48]
          - [3626.9, -0.70]
          - [3655.0, -0.94]
          - [3683.2, -1.17]
          - [3711.3, -1.42]
          - [3739.4, -1.66]
          - [3767.6, -1.91]
          - [3795.7, -2.16]
          - [3823.8, -2.41]
          - [3851.9, -2.66]
          - [3880.1, -2.92]
          - [3908.2, -3.18]
          - [3936.3, -3.43]
          - [3964.5, -3.69]
          - [3992.6, -3.94]
          - [4020.7, -4.20]
          - [4048.9, -4.45]
          - [4077.0, -4.69]
          - [4105.1, -4.94]
          - [4133.3, -5.18]
          - [4161.4, -5.41]
          - [4189.5, -5.64]
          - [4217.7, -5.86]
          - [4245.8, -6.07]
          - [4273.9, -6.27]
          - [4302.1, -6.45]
          - [4330.2, -6.61]
          - [4358.3, -6.73]
          - [4386.5, -6.81]
          - [4414.6, -6.83]
          - [4428.7, -6.82]
          - [4435.7, -6.80]
          - [4442.7, -6.77]
          - [4449.8, -6.74]
          - [4456.8, -6.69]
          - [4463.8, -6.62]
          - [4470.9, -6.53]
          - [4477.9, -6.44]
          - [4484.9, -6.30]
          - [4492.0, -6.14]
          - [4499.0, -5.94]
          - [4506.0, -5.67]
          - [4513.1, -5.34]
          - [4520.1, -4.96]
          - [4527.1, -4.54]
          - [4534.2, -4.12]
          - [4541.2, -3.73]
          - [4548.2, -3.37]
          - [4555.3, -3.09]
          - [4562.3, -2.86]
          - [4569.3, -2.67]
          - [4576.4, -2.52]
          - [4583.4, -2.38]
          - [4590.4, -2.28]
          - [4597.5, -2.18]
          - [4604.5, -2.10]
          - [4611.5, -2.04]
          - [4618.6, -1.98]
          - [4625.6, -1.93]
          - [4639.6, -1.85]
      - label: "Model, high tilt"
        color: "#a03cb4"
        style: line
        points:
          - [1967.1, 3.98]
          - [1995.2, 3.83]
          - [2023.4, 3.67]
          - [2051.5, 3.48]
          - [2079.6, 3.29]
          - [2107.8, 3.09]
          - [2135.9, 2.88]
          - [2164.0, 2.66]
          - [2192.1, 2.44]
          - [2220.3, 2.20]
          - [2248.4, 1.96]
          - [2276.5, 1.72]
          - [2304.7, 1.47]
          - [2332.8, 1.22]
          - [2360.9, 0.97]
          - [2389.1, 0.71]
          - [2417.2, 0.46]
          - [2445.3, 0.20]
          - [2473.5, -0.07]
          - [2501.6, -0.33]
          - [2529.7, -0.59]
          - [2557.9, -0.85]
          - [2586.0, -1.11]
          - [2614.1, -1.36]
          - [2642.3, -1.61]
          - [2670.4, -1.86]
          - [2698.5, -2.10]
          - [2726.7, -2.33]
          - [2754.8, -2.56]
          - [2782.9, -2.77]
          - [2811.1, -2.97]
          - [2839.2, -3.15]
          - [2867.3, -3.32]
          - [2895.5, -3.44]
          - [2923.6, -3.53]
          - [2951.7, -3.56]
          - [2979.8, -3.50]
          - [2986.9, -3.46]
          - [2993.9, -3.42]
          - [3000.9, -3.35]
          - [3008.0, -3.27]
          - [3015.0, -3.17]
          - [3022.0, -3.04]
          - [3029.1, -2.88]
          - [3036.1, -2.69]
          - [3043.1, -2.45]
          - [3050.2, -2.16]
          - [3057.2, -1.86]
          - [3064.2, -1.61]
          - [3071.3, -1.48]
          - [3078.3, -1.48]
          - [3085.3, -1.54]
          - [3092.4, -1.50]
          - [3099.4, -1.34]
          - [3106.4, -1.07]
          - [3113.5, -0.77]
          - [3120.5, -0.50]
          - [3127.5, -0.25]
          - [3134.6, -0.04]
          - [3141.6, 0.14]
          - [3148.6, 0.30]
          - [3155.7, 0.43]
          - [3162.7, 0.55]
          - [3169.7, 0.65]
          - [3176.8, 0.74]
          - [3204.9, 0.99]
          - [3233.0, 1.13]
          - [3261.2, 1.19]
          - [3289.3, 1.19]
          - [3317.4, 1.15]
          - [3345.6, 1.08]
          - [3373.7, 0.98]
          - [3401.8, 0.85]
          - [3430.0, 0.71]
          - [3458.1, 0.55]
          - [3486.2, 0.38]
          - [3514.4, 0.19]
          - [3542.5, -0.00]
          - [3570.6, -0.21]
          - [3598.8, -0.43]
          - [3626.9, -0.65]
          - [3655.0, -0.88]
          - [3683.2, -1.12]
          - [3711.3, -1.36]
          - [3739.4, -1.60]
          - [3767.6, -1.85]
          - [3795.7, -2.11]
          - [3823.8, -2.36]
          - [3851.9, -2.62]
          - [3880.1, -2.88]
          - [3908.2, -3.14]
          - [3936.3, -3.40]
          - [3964.5, -3.66]
          - [3992.6, -3.92]
          - [4020.7, -4.18]
          - [4048.9, -4.44]
          - [4077.0, -4.69]
          - [4105.1, -4.94]
          - [4133.3, -5.18]
          - [4161.4, -5.42]
          - [4189.5, -5.65]
          - [4217.7, -5.87]
          - [4245.8, -6.08]
          - [4273.9, -6.27]
          - [4302.1, -6.44]
          - [4330.2, -6.59]
          - [4358.3, -6.70]
          - [4386.5, -6.76]
          - [4414.6, -6.74]
          - [4428.7, -6.69]
          - [4435.7, -6.66]
          - [4442.7, -6.60]
          - [4449.8, -6.53]
          - [4456.8, -6.44]
          - [4463.8, -6.33]
          - [4470.9, -6.20]
          - [4477.9, -6.03]
          - [4484.9, -5.82]
          - [4492.0, -5.57]
          - [4499.0, -5.28]
          - [4506.0, -5.00]
          - [4513.1, -4.78]
          - [4520.1, -4.68]
          - [4527.1, -4.70]
          - [4534.2, -4.72]
          - [4541.2, -4.64]
          - [4548.2, -4.46]
          - [4555.3, -4.20]
          - [4562.3, -3.90]
          - [4569.3, -3.64]
          - [4576.4, -3.40]
          - [4583.4, -3.20]
          - [4590.4, -3.02]
          - [4597.5, -2.87]
          - [4604.5, -2.73]
          - [4611.5, -2.62]
          - [4618.6, -2.52]
          - [4625.6, -2.44]
          - [4639.6, -2.30]

reproduce:
  command: "python3 findings/code/tic-22131853-triple/verify_22131853.py"
  files:
    - path: findings/code/tic-22131853-triple/verify_22131853.py
      label: "Compares the printed numbers with the tables and recomputes the main results (numpy, scipy, pandas, numba, PyYAML, Pillow)"
    - path: findings/code/tic-22131853-triple/tic22131853_notes.md
      label: "Full tables: posterior, convergence, branches, node twin, timing tests, forecasts, prior-art search"
    - path: findings/code/tic-22131853-triple/tic22131853_eclipses.csv
      label: "Eclipse times, errors and depths"
    - path: findings/code/tic-22131853-triple/tic22131853_gaia_epoch_astrometry.csv
      label: "Gaia DR4 epoch astrometry"
    - path: findings/code/tic-22131853-triple/tic22131853_gaia_epoch_rv.csv
      label: "Gaia DR4 epoch velocities (not fitted)"
    - path: findings/code/tic-22131853-triple/tic22131853_fit_triple.py
      label: "The three-body model and sampler, runs on its own (command and versions: notes file, section 14)"
    - path: findings/code/tic-22131853-triple/tic22131853_posterior_summary.json
      label: "Posterior medians and ranges, all and per branch; best points"
    - path: findings/code/tic-22131853-triple/tic22131853_diagnostics.json
      label: "Convergence of the four chains"
    - path: findings/code/tic-22131853-triple/tic22131853_posterior_draws.csv
      label: "Posterior draws"
    - path: findings/code/tic-22131853-triple/tic22131853_stability.json
      label: "REBOUND integrations"
    - path: findings/code/tic-22131853-triple/tic22131853_forecasts.json
      label: "Forecast of every eclipse from March to July 2027"
    - path: findings/code/tic-22131853-triple/tic22131853_package_checks.py
      label: "Checks made after the fit: timing tests, node twin, depths, velocities, sky position, forecast by tilt"
  data_inputs: "TESS-SPOC light curves and target pixels, Sectors 26, 40, 52, 53, 79 and 80 (MAST); Gaia DR4 epoch astrometry, velocities and binary-star table (ESA Gaia Archive); 2MASS Ks"

credit:
  observed_by: "NASA TESS; ESA Gaia"
  measured_by: "Saurabh Prakash (@lightninGod100); outer orbit first by Gaia DPAC"
  found_by: "Eclipsing pair: Hartman et al. (2011), HATNet. Outer orbit: Gaia DR4 (2026-12). Proposed for eclipse timing: Pribulla et al. (2012). Timing support, joint fit and forecasts: Saurabh Prakash (@lightninGod100)"

data:
  survey: "TESS; Gaia"
  release: "TESS Sectors 26, 40, 52, 53, 79, 80; Gaia DR4"
  usage_rules: "Public MAST and ESA Gaia Archive data"

known_check:
  date: "2026-12-28"
  sources:
    - "Skydex main branch (commit 20c2df4c), pull requests and issues"
    - "SIMBAD (CfA mirror): 1RXS J175859.8+355519, two references"
    - "Zenodo and DataCite, including the catalogues of Boubée, Roberts, Kadlec, Stasiulis and Dufoing; arXiv metadata and full texts on triples; OpenAlex"
    - "GitHub code search and public Gaia DR4 projects"
    - "VizieR (CfA mirror), including VSX and the main lists of TESS triples it serves"
    - "Gaia DR3 and DR4 binary-star and variability tables"
    - "ExoFOP-TESS"
  result: "The pair (Hartman et al. 2011) and the outer orbit (Gaia DR4) are both known. SIMBAD lists two papers: Hartman et al. (2011) and Hejazi et al. (2022, chemical abundances, no triple claim). No earlier publication linking the two orbits, eclipse timing or triple solution found. Not checked: Pate (Zenodo 25662858, under embargo), which tests eclipse times against Gaia DR4 orbits and might include this star; CDS VizieR, ADS full text and some triple lists. Details: notes file, section 1."

reported_to: "not yet"
---

## Plain-language summary
Two small red stars eclipse each other every 42 hours. The eclipses should tick like a clock, but they run a few minutes early and late, because a third red star swings the pair around on a long, stretched orbit of 4.0 years. Gaia had already seen that orbit in the star's wobble on the sky. The eclipse times support the eclipsing pair being one member of that orbit, and together with the stars' brightness they give estimates of all three masses.

## What was known
**We were not first to see either orbit.** Hartman et al. (2011) found the eclipsing pair with HATNet, and Pribulla et al. (2012) listed it as a target for eclipse timing. Gaia DR4 published the outer orbit: 1447.1 ± 2.9 d, e = 0.763 ± 0.020.

## Methods
**Clocks.** We timed 137 eclipses in 6 TESS sectors (typical error 50 s), all from TESS-SPOC light curves.

**Model.** One three-body model fits the times, 83 Gaia DR4 transits and the eclipse depths. 2MASS Ks and Mann et al. (2019) set the masses. Tilted orbits have four separate families of solutions; each got its own chain, and their evidences give the weights. All passed our preset limits (R-hat below 1.05, at least 50 autocorrelation times; reached: 1.043 and 50.2), which are looser than the strict R-hat target of 1.01. Ranges are medians with 68% limits.

## Results
**The eclipse times support the eclipsing pair being one member of Gaia's 1,447 d orbit.** Headline masses, branch weights, and forecasts are conditional on the sampled side of the 180° photocentre node twin.

| | Joint fit | Gaia DR4 alone |
|---|---|---|
| Outer period (d) | 1447.3 ± 2.8 | 1447.1 ± 2.9 |
| Eccentricity | 0.760 (+0.021/−0.020) | 0.763 ± 0.020 |
| Pair (M☉) | 0.49 (+0.03/−0.05), 0.30 (+0.10/−0.08) | n/a |
| Third star, low tilt (M☉) | 0.164 ± 0.011 | n/a |
| Third star, high tilt (M☉) | 0.231 (+0.025/−0.020) | n/a |

**Third star.** Low tilt means nearly aligned orbits, high tilt nearly at right angles. Both together give 0.185 (+0.057/−0.026) M☉, a median between the two peaks.

![Gaia's orbit of the light centre, and the masses and tilts](assets/tic-22131853-triple/gaia_orbit.webp)

**The eclipse times shift as Gaia's orbit predicts.** A constant period gives χ² = 584 for 137 times. Holding Gaia's orbit fixed and fitting only the size and sign of the delay gives 119. Both eclipses shift together (r = 0.985 between sector means); starspots usually push them apart.

![Eclipse times against a constant period, with the model for low and high tilt](assets/tic-22131853-triple/etv_fit.webp)

**This is support, not an independent discovery of the period.** The evidence is six sector averages; within a sector we see no drift. 9% of all possible phases of Gaia's orbit fit as well. Other periods fit the times slightly better, such as 479 d (Δχ² = 8.9 for 4 extra parameters), but Gaia rules them out. The period comes from Gaia.

**The right star eclipses.** In every sector the lost light lies within 4.0″ of our star. The nearest star bright enough to matter is 39″ away.

![Folded eclipses and their depths in six sectors](assets/tic-22131853-triple/phase_fold.webp)

## Limits
- **The tilt is not settled.** The four families weigh 25.1, 25.2, 24.9 and 24.7%: aligned or near 90°, same or opposite rotation.
- **The stability test does not settle it either.** All 48 integrated draws stay bound for 5,000 years, but as point masses without tides. In 24 of 24 high-tilt runs the two stars would touch (closest approaches 0.00017 to 0.507 times the sum of their radii; low tilt: above 6.13). Tides may prevent that; we did not test it. So "stable" does not mean that a high-tilt pair survives.
- **A mirror solution was not sampled.** Turning the outer orbit by 180° on the sky, with a third star giving 31% of the G light instead of 6%, fits equally well. We claim neither a unique node nor a unique brightness.
- No spectrum separates the stars. Gaia's 58 velocity epochs are blended and faint (typical signal-to-noise 4.4), so we did not fit them.
- We assume a circular inner orbit and a third star on the main sequence. Starspots can change eclipse depths.

## Next test
The third star passes closest around 2027-04-29 (+8/−8 d). None of our times cover this phase. From March to July the eclipses should shift by 4.20 (+0.38/−0.30) minutes at low tilt, 3.11 (+0.21/−0.25) at high tilt. From June on the two forecasts are about 2σ apart, so **2027 eclipse observations can help settle the mutual tilt.** Spectra should show the two stars moving at 62 (+17/−14) and 101 (+11/−14) km/s.

| UTC, about | Eclipse | Constant period, BJD (TDB) | Low tilt, offset (min) | High tilt, offset (min) | Groups apart |
|---|---|---|---|---|---|
| 2027-03-20 10:00 | primary | 2461484.9219 | −6.30 (+0.41/−0.38) | −5.82 (+0.39/−0.35) | 0.9σ |
| 2027-04-29 20:35 | primary | 2461525.3619 | −4.65 (+0.58/−0.54) | −4.68 (+0.26/−0.27) | 0.1σ |
| 2027-06-07 12:58 | primary | 2461564.0437 | −2.81 ± 0.32 | −3.83 (+0.35/−0.36) | 2.2σ |
| 2027-07-17 23:32 | primary | 2461604.4837 | −2.10 (+0.22/−0.18) | −2.74 ± 0.22 | 2.2σ |

Add the offset to the constant-period time. Times are barycentric (Earth: up to ±8 minutes). Full tables: notes file.
