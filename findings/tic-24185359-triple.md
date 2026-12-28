---
id: tic-24185359-triple
name: "TIC 24185359"
short_description: "Two red dwarfs eclipse every 1.89 days; a brighter star on a 3.6-year orbit makes them run early and late"
claim: "Candidate hierarchical triple: the 1.8858 d eclipses of TIC 24185359 in four TESS sectors (2020 to 2025) run early and late as expected if the eclipsing pair is the fainter member of the 1,317 d orbit that Gaia DR4 published for this star. A joint fit, which assumes three normal dwarfs, gives a pair of 0.32 and 0.28 solar masses around a single star of 0.566, with an outer period of 1318.2 (+2.5/−2.6) d and eccentricity 0.556 ± 0.014."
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
  figure: findings/assets/tic-24185359-triple/etv_fit.webp
  figure_caption: "Top: eclipse times against a constant period, with the joint fit and the forecast. Middle: each sector enlarged. Bottom: what the fit leaves over."

coords:
  ra_deg: 14.4610829
  dec_deg: -6.0327078
  epoch_mjd: 57936.375

identifiers:
  - "TIC 24185359"
  - "Gaia DR4 2524486363891919616"
  - "Gaia DR3 2524486363891919616"
  - "2MASS J00575068-0601571"
  - "UCAC4 420-001184"
  - "WISE J005750.66-060157.5"

summary_rows:
  - label: status
    value: "Known outer orbit; the eclipses fit it as the inner pair of a triple"
    dim: "no spectra that separate the stars yet; masses rest on relations for normal dwarfs"
  - label: inner pair
    value: "1.8858 d · 0.32 + 0.28 M☉"
    dim: "116 eclipses combined into 20 times · 4 TESS sectors, 2020 to 2025"
  - label: outer orbit
    value: "1318.2 (+2.5/−2.6) d · e = 0.556 ± 0.014"
    dim: "joint fit; Gaia DR4 alone 1317.2 ± 2.6 d (e = 0.559 ± 0.014)"
  - label: single star
    value: "0.566 ± 0.012 M☉, about 82% of the light"
    dim: "distance 183.8 pc"
  - label: tilt between orbits
    value: "At least 31°, otherwise not measured"
    dim: "the two orbits do not lie in one plane"
  - label: timing
    value: "χ² 797 → 12 for 20 times"
    dim: "constant period → joint fit; about 5% of random orbits would match about as well"
  - label: next test
    value: "Single star closest around 2027-08-05 (± 8 d)"
    dim: "eclipse offset from a constant period: −14.6 ± 0.6 min in June 2027, −3.9 ± 0.9 min in March 2028"
  - label: earlier work
    value: "Gaia DR4 · Pinsonneault et al. 2026 (Zenodo 25397634)"
    dim: "outer orbit; both periods in one table, the short one as a rotation period"

viewer_data:
  export_pill: "Triple star · 1.89 d eclipsing pair on a 1,318 d orbit · TESS + Gaia DR4"
  plot:
    mode: scatter
    title: "TIC 24185359: eclipse times against a constant period, 2020 to 2025"
    x_label: "Time (BJD TDB − 2457000)"
    y_label: "Eclipse late by (minutes)"
    y_ref: 0
    series:
      - label: "Even eclipses"
        color: "#257de0"
        style: points
        points:
          - [2120.7, 0.25, 0.90]
          - [2136.7, 0.48, 1.05]
          - [2478.0, 7.44, 1.06]
          - [2493.1, 7.30, 1.41]
          - [3213.5, -9.85, 0.74]
          - [3227.7, -10.02, 0.89]
          - [3941.4, 2.67, 0.73]
          - [3954.6, 3.48, 0.99]
          - [3966.9, 3.10, 0.81]
          - [3981.7, 2.51, 0.76]
      - label: "Odd eclipses"
        color: "#f47230"
        style: points
        points:
          - [2120.7, 0.02, 0.83]
          - [2135.8, 1.39, 0.81]
          - [2477.1, 5.56, 1.17]
          - [2492.2, 7.76, 0.91]
          - [3214.8, -8.82, 1.08]
          - [3227.7, -11.26, 0.85]
          - [3940.2, 0.85, 1.04]
          - [3955.6, 1.88, 0.75]
          - [3968.8, 2.53, 0.74]
          - [3981.7, 2.23, 1.24]
      - label: "Joint fit (median)"
        color: "#191919"
        style: line
        points:
          - [2088.6, -1.32]
          - [2107.5, -0.41]
          - [2126.3, 0.46]
          - [2145.2, 1.27]
          - [2164.1, 2.03]
          - [2182.9, 2.71]
          - [2201.8, 3.34]
          - [2220.6, 3.92]
          - [2239.5, 4.44]
          - [2258.3, 4.90]
          - [2277.2, 5.31]
          - [2296.1, 5.68]
          - [2314.9, 6.01]
          - [2333.8, 6.29]
          - [2352.6, 6.54]
          - [2371.5, 6.74]
          - [2390.4, 6.91]
          - [2409.2, 7.05]
          - [2428.1, 7.16]
          - [2446.9, 7.22]
          - [2465.8, 7.26]
          - [2484.6, 7.27]
          - [2503.5, 7.25]
          - [2522.4, 7.20]
          - [2541.2, 7.13]
          - [2560.1, 7.03]
          - [2578.9, 6.89]
          - [2597.8, 6.74]
          - [2616.7, 6.56]
          - [2635.5, 6.35]
          - [2654.4, 6.12]
          - [2673.2, 5.86]
          - [2692.1, 5.58]
          - [2710.9, 5.29]
          - [2729.8, 4.97]
          - [2748.7, 4.62]
          - [2767.5, 4.25]
          - [2786.4, 3.86]
          - [2805.2, 3.44]
          - [2824.1, 3.00]
          - [2842.9, 2.53]
          - [2861.8, 2.05]
          - [2880.7, 1.54]
          - [2899.5, 1.02]
          - [2918.4, 0.47]
          - [2937.2, -0.10]
          - [2956.1, -0.70]
          - [2975.0, -1.31]
          - [2993.8, -1.93]
          - [3012.7, -2.59]
          - [3031.5, -3.26]
          - [3050.4, -3.95]
          - [3069.2, -4.66]
          - [3088.1, -5.37]
          - [3107.0, -6.08]
          - [3125.8, -6.79]
          - [3144.7, -7.54]
          - [3163.5, -8.25]
          - [3182.4, -8.94]
          - [3201.2, -9.60]
          - [3220.1, -10.15]
          - [3239.0, -10.59]
          - [3257.8, -10.82]
          - [3276.7, -10.77]
          - [3295.5, -10.37]
          - [3314.4, -9.69]
          - [3333.3, -8.85]
          - [3352.1, -7.95]
          - [3371.0, -6.99]
          - [3389.8, -5.97]
          - [3408.7, -5.00]
          - [3427.5, -4.08]
          - [3446.4, -3.21]
          - [3465.3, -2.40]
          - [3484.1, -1.67]
          - [3503.0, -0.99]
          - [3521.8, -0.38]
          - [3540.7, 0.17]
          - [3559.6, 0.68]
          - [3578.4, 1.15]
          - [3597.3, 1.56]
          - [3616.1, 1.93]
          - [3635.0, 2.25]
          - [3653.8, 2.52]
          - [3672.7, 2.77]
          - [3691.6, 2.98]
          - [3710.4, 3.15]
          - [3729.3, 3.28]
          - [3748.1, 3.38]
          - [3767.0, 3.45]
          - [3785.8, 3.48]
          - [3804.7, 3.48]
          - [3823.6, 3.46]
          - [3842.4, 3.41]
          - [3861.3, 3.33]
          - [3880.1, 3.23]
          - [3899.0, 3.10]
          - [3917.9, 2.94]
          - [3936.7, 2.75]
          - [3955.6, 2.54]
          - [3974.4, 2.31]
          - [3993.3, 2.05]
          - [4012.1, 1.77]
          - [4031.0, 1.46]
          - [4049.9, 1.13]
          - [4068.7, 0.78]
          - [4087.6, 0.41]
          - [4106.4, 0.01]
          - [4125.3, -0.41]
          - [4144.1, -0.84]
          - [4163.0, -1.31]
          - [4181.9, -1.79]
          - [4200.7, -2.30]
          - [4219.6, -2.83]
          - [4238.4, -3.38]
          - [4257.3, -3.95]
          - [4276.2, -4.54]
          - [4295.0, -5.15]
          - [4313.9, -5.79]
          - [4332.7, -6.44]
          - [4351.6, -7.11]
          - [4370.4, -7.81]
          - [4389.3, -8.51]
          - [4408.2, -9.22]
          - [4427.0, -9.94]
          - [4445.9, -10.66]
          - [4464.7, -11.37]
          - [4483.6, -12.08]
          - [4502.5, -12.75]
          - [4521.3, -13.41]
          - [4540.2, -13.97]
          - [4559.0, -14.40]
          - [4577.9, -14.63]
          - [4596.7, -14.51]
          - [4615.6, -14.09]
          - [4634.5, -13.40]
          - [4653.3, -12.60]
          - [4672.2, -11.66]
          - [4691.0, -10.69]
          - [4709.9, -9.66]
          - [4728.7, -8.70]
          - [4747.6, -7.78]
          - [4766.5, -6.92]
          - [4785.3, -6.13]
          - [4804.2, -5.38]
          - [4823.0, -4.73]
          - [4841.9, -4.11]
          - [4860.8, -3.55]
          - [4879.6, -3.05]
          - [4898.5, -2.60]
          - [4917.3, -2.19]
          - [4936.2, -1.83]
          - [4955.0, -1.51]
          - [4973.9, -1.24]
          - [4992.8, -1.01]
          - [5011.6, -0.80]
          - [5030.5, -0.64]
          - [5049.3, -0.51]
          - [5068.2, -0.41]
          - [5087.1, -0.34]
          - [5105.9, -0.30]
          - [5124.8, -0.29]
          - [5143.6, -0.33]
          - [5162.5, -0.38]
          - [5181.3, -0.47]
          - [5200.2, -0.58]
          - [5219.1, -0.72]
          - [5237.9, -0.88]
          - [5256.8, -1.07]
          - [5275.6, -1.28]
          - [5294.5, -1.52]
          - [5313.3, -1.78]
          - [5332.2, -2.07]
          - [5351.1, -2.38]
          - [5369.9, -2.71]

reproduce:
  command: "python3 findings/code/tic-24185359-triple/verify_24185359.py"
  files:
    - path: findings/code/tic-24185359-triple/verify_24185359.py
      label: "Compares the printed numbers with the tables and recomputes the main results (numpy, scipy, pandas, PyYAML, Pillow)"
    - path: findings/code/tic-24185359-triple/tic24185359_notes.md
      label: "Full tables: data, posterior, convergence, timing tests, other surveys, forecast, prior-art search"
    - path: findings/code/tic-24185359-triple/tic24185359_fit_triple.py
      label: "The joint fit, runs on its own (command and versions: notes file, section 11)"
    - path: findings/code/tic-24185359-triple/tic24185359_tess_times.json
      label: "Eclipse times, errors and depths"
    - path: findings/code/tic-24185359-triple/tic24185359_gaia_transits.csv
      label: "Gaia DR4 epoch astrometry, one row per transit"
    - path: findings/code/tic-24185359-triple/tic24185359_archival_points.csv
      label: "WISE, ZTF, PTF, ASAS-SN and Gaia photometry"
    - path: findings/code/tic-24185359-triple/tic24185359_posterior.json
      label: "Posterior medians and ranges, best point"
    - path: findings/code/tic-24185359-triple/tic24185359_posterior_draws_1.csv
      label: "Posterior draws, first half"
    - path: findings/code/tic-24185359-triple/tic24185359_diagnostics.json
      label: "Convergence of the chain"
    - path: findings/code/tic-24185359-triple/tic24185359_forecast.csv
      label: "Forecast of every eclipse from December 2026 to March 2028"
    - path: findings/code/tic-24185359-triple/tic24185359_package_checks.py
      label: "Checks made after the fit: timing tests, chance rate, other surveys, other explanations, tilt, depths"
  data_inputs: "TESS full-frame images, Sectors 30, 43, 70 and 97 (MAST); Gaia DR4 epoch astrometry and binary-star table (ESA Gaia Archive); 2MASS, AllWISE, NEOWISE, ZTF, PTF and ASAS-SN"

credit:
  observed_by: "NASA TESS; ESA Gaia; WISE, ZTF, PTF and ASAS-SN"
  measured_by: "Saurabh Prakash (@lightninGod100); outer orbit first by Gaia DPAC"
  found_by: "Outer orbit: Gaia DR4 (published December 2026). Short period, listed as a rotation period: Pinsonneault et al. (2026). Eclipse timing, joint fit and forecast: Saurabh Prakash (@lightninGod100)"

data:
  survey: "TESS; Gaia"
  release: "TESS Sectors 30, 43, 70, 97; Gaia DR4"
  usage_rules: "Public MAST and ESA Gaia Archive data"

known_check:
  date: "2026-12-28"
  sources:
    - "Skydex main branch (commit 9891d55b), pull requests and issues"
    - "SIMBAD (CfA mirror), by position"
    - "Zenodo and DataCite, including the catalogues of Boubée, Roberts, Kadlec, Stasiulis and Dufoing; arXiv; OpenAlex"
    - "Gaia DR3 and DR4 binary-star and variability tables"
    - "VSX, VizieR (CfA mirror), ExoFOP-TESS, GitHub"
  result: "No earlier triple or eclipse-timing analysis found. The outer orbit is Gaia DR4's. Pinsonneault et al. (2026, Zenodo 25397634) list 1.8848 d as a rotation period next to Gaia's orbit, with no mention of eclipses, an inner binary or timing. Not checked: Pate (Zenodo 25662858, under embargo), which tests eclipse times against Gaia DR4 orbits and might include this star; ADS full text; SIMBAD by name. Details: notes file, section 1."

reported_to: "not yet"
---

## Plain-language summary
Two small red stars circle each other every 1.89 days and cover each other twice per lap. The covers should come like clockwork, but over the years they run up to about ten minutes early or late. The likely reason: the pair swings around a brighter third star every 3.6 years, so its light has sometimes a shorter and sometimes a longer way to us. Gaia had already seen that long orbit as a wobble on the sky. We add the pair, and with it estimates of all three masses.

## What was known
**The long orbit is Gaia's discovery, not ours.** Gaia DR4 published 1,317.2 ± 2.6 d and e = 0.559 ± 0.014.

**The short period was in print too.** Pinsonneault et al. (2026, Zenodo 25397634) list 1.8848 d for this star, as a rotation period, in the same row as Gaia's orbit. They mention no eclipses, inner binary or timing. We found no earlier triple or eclipse-timing analysis.

## Methods
**Clocks.** We combined 116 eclipses from 4 TESS sectors into 20 mean times.

**Model.** One fit describes the times, 89 Gaia transits, the eclipse shapes and four magnitudes. It assumes three normal dwarfs and a circular inner orbit. The chain passed our limits (R-hat 1.025, limit 1.05; length 73 autocorrelation times), which are looser than the stricter target of 1.01. Ranges are medians with 68% limits.

## Results
| | Joint fit | Gaia DR4 alone |
|---|---|---|
| Outer period (d) | 1318.2 (+2.5/−2.6) | 1317.2 ± 2.6 |
| Eccentricity | 0.556 ± 0.014 | 0.559 ± 0.014 |
| Outer inclination (°) | 125.3 (+0.6/−0.5) | 125.1 ± 0.6 |
| Single star (M☉) | 0.566 ± 0.012 | n/a |
| Pair, star a and star b (M☉) | 0.320 (+0.026/−0.027), 0.277 (+0.031/−0.040) | n/a |

![Eclipse times against a constant period, with the joint fit](assets/tic-24185359-triple/etv_fit.webp)

**The eclipses shift with the shape and size Gaia's orbit predicts** (Gaia's sky orbit does not predict the sign, which the eclipse times select). A constant period gives χ² = 797 for 20 times. With Gaia's orbit held fixed and only the size and sign of the delay free, it is 11.3. The size, 8.2 ± 0.3 minutes, agrees with what Gaia's orbit and the star's brightness predict without any eclipse (8.6 (+0.7/−0.3)).

**Four dates are not many.** About 5% of random orbits with Gaia's period would match the times and the expected size about as well. The period comes from Gaia, not from the eclipses.

**Older surveys agree.** Points from WISE, ZTF, PTF and ASAS-SN prefer Gaia's orbit to a constant period by Δχ² = 9.3: support, not proof.

![Gaia's orbit of the light centre, and what the fit gives](assets/tic-24185359-triple/gaia_orbit.webp)

**The right star eclipses.** The lost light lies within 1.6″ of our star in every sector.

![Folded eclipses, and their depths by sector](assets/tic-24185359-triple/phase_fold.webp)

## Limits
- **Masses are model results.** Nothing shows the pair's light directly; its 18% share of the G light follows from the masses. Unusual stars or spots would shift them.
- **The two masses in the pair are poorly separated.** In 21% of the draws star b is the heavier one.
- **The eclipse depths change between sectors** (even ones: 2.57 to 3.16%), and the fit does not explain it. Spots or a slowly tipping orbit could.
- The tilt between the orbits is at least 31°. We did not test long-term stability by integration.
- No spectrum separates the stars. Gaia's velocities are too faint to help (typical signal-to-noise 1.9).

## Next test
The single star is closest around 2027-08-05 (± 8 d). From 2027-06-24 to 2028-03-20 the eclipses should slip by 10.7 (+0.7/−0.6) minutes against a constant period. **A few 3% dips timed to 1 to 2 minutes would test this.** Spectra should show the two faint stars moving at about 72 km/s.

| Cycle | UTC, about | Eclipse | Constant period, BJD (TDB) | Offset (min) |
|---|---|---|---|---|
| 2426 | 2026-12-29 21:21 | even (a hidden) | 2461404.3967 | −9.0 ± 0.5 |
| 2613 | 2027-06-24 05:00 | odd (b hidden) | 2461580.7197 | −14.6 ± 0.6 |
| 2720 | 2027-10-03 02:26 | even (a hidden) | 2461681.6103 | −11.2 ± 0.9 |
| 2800 | 2027-12-17 12:52 | even (a hidden) | 2461757.0426 | −7.4 ± 1.0 |
| 2900 | 2028-03-20 19:54 | even (a hidden) | 2461851.3329 | −3.9 ± 0.9 |

Add the offset to the constant-period time. Times are barycentric (on Earth: up to 8 minutes different). All eclipses: forecast file.
