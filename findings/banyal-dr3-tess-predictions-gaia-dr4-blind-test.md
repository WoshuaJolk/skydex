---
id: banyal-dr3-tess-predictions-gaia-dr4-blind-test
name: "Blind test of pre-DR4 orbit predictions for 121 TESS eclipsing binaries"
short_description: "Gaia DR4 tests orbits predicted before its release: most hold, but 12 miss, all with only 1-3 TESS eclipses"
claim: "Joint TESS + Gaia DR3 orbits that Banyal et al. deposited before Gaia DR4 (doi:10.5281/zenodo.24547891) mostly agree with the DR4 orbits of 114 of the 121 systems: inclinations agree within 2 sigma for 91%, and periods, eccentricities and periastron angles for 80-85% (95% expected). Twelve systems disagree by more than 5 sigma, two with entirely different DR4 periods; all five large eccentricity misses have the prediction more eccentric than DR4, and all twelve rest on only one to three TESS eclipses, while none of the 36 systems with four or more eclipses disagrees (Fisher p = 0.017)."
claim_type: link
uat:
  - Eclipsing binary stars
  - Spectroscopic binary stars
  - Astrometric binary stars
  - Orbit determination
kind: "independent test of published orbit predictions (eclipsing binaries, Gaia DR4)"
moving: false
discoverer: "Dimitrios Kapsoulis (@jimkaps), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
viewer_data:
  plot:
    mode: scatter
    x_label: "Eccentricity predicted before DR4 (TESS + Gaia DR3 joint fit)"
    y_label: "Eccentricity in Gaia DR4"
    series:
      - label: "Agrees (all |z| <= 5), 102 systems"
        points: [[0.608, 0.593], [0.516, 0.527], [0.402, 0.384], [0.360, 0.390], [0.265, 0.278], [0.581, 0.661], [0.475, 0.467], [0.433, 0.460], [0.461, 0.488], [0.412, 0.415], [0.313, 0.305], [0.247, 0.258], [0.555, 0.542], [0.355, 0.364], [0.509, 0.504], [0.567, 0.545], [0.306, 0.318], [0.522, 0.532], [0.652, 0.655], [0.521, 0.538], [0.556, 0.539], [0.428, 0.417], [0.720, 0.660], [0.501, 0.497], [0.003, 0.012], [0.000, 0.006], [0.005, 0.027], [0.001, 0.020], [0.003, 0.010], [0.039, 0.005], [0.460, 0.249], [0.072, 0.076], [0.625, 0.622], [0.363, 0.370], [0.079, 0.137], [0.552, 0.550], [0.437, 0.445], [0.511, 0.514], [0.148, 0.143], [0.610, 0.601], [0.132, 0.124], [0.299, 0.252], [0.400, 0.398], [0.151, 0.347], [0.249, 0.244], [0.589, 0.531], [0.361, 0.379], [0.351, 0.335], [0.228, 0.269], [0.534, 0.512], [0.804, 0.821], [0.365, 0.416], [0.347, 0.197], [0.451, 0.405], [0.392, 0.405], [0.211, 0.374], [0.255, 0.266], [0.473, 0.470], [0.185, 0.215], [0.536, 0.620], [0.338, 0.157], [0.700, 0.698], [0.041, 0.203], [0.749, 0.723], [0.831, 0.742], [0.476, 0.324], [0.033, 0.139], [0.744, 0.698], [0.328, 0.328], [0.059, 0.061], [0.783, 0.766], [0.269, 0.185], [0.415, 0.470], [0.464, 0.390], [0.334, 0.363], [0.046, 0.164], [0.464, 0.486], [0.319, 0.320], [0.522, 0.602], [0.205, 0.136], [0.548, 0.527], [0.404, 0.387], [0.440, 0.424], [0.074, 0.110], [0.616, 0.521], [0.604, 0.562], [0.617, 0.650], [0.508, 0.630], [0.936, 0.821], [0.553, 0.604], [0.091, 0.129], [0.567, 0.517], [0.794, 0.765], [0.752, 0.701], [0.840, 0.853], [0.527, 0.623], [0.714, 0.702], [0.602, 0.625], [0.071, 0.061], [0.820, 0.847], [0.030, 0.033], [0.794, 0.789]]
      - label: "Disagrees (some |z| > 5), 12 systems"
        points: [[0.870, 0.091], [0.266, 0.136], [0.201, 0.424], [0.032, 0.008], [0.464, 0.577], [0.842, 0.588], [0.781, 0.686], [0.426, 0.387], [0.795, 0.662], [0.737, 0.657], [0.778, 0.478], [0.342, 0.260]]
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords: null
identifiers: ["TIC 123993015", "TIC 178942976", "TIC 235202923", "TIC 54494046", "TIC 267694283", "TIC 178539190", "TIC 371799572", "TIC 301863175", "TIC 395412263", "TIC 371840569", "TIC 306666151", "TIC 231725460"]
summary_rows:
  - label: "Systems tested"
    value: "114 of 121 have a Gaia DR4 orbit (7 have none)"
  - label: "Within 2 sigma of DR4"
    value: "period 85%, eccentricity 82%, periastron angle 80%, inclination 91% (95% expected)"
  - label: "Large misses"
    value: "12 systems beyond 5 sigma; 2 with a different DR4 period (28.95 vs 121.8 d; 32.44 vs 7.74 d)"
  - label: "Pattern"
    value: "all 12 have 1-3 TESS eclipses; 0 of 36 with 4 or more (Fisher p = 0.017)"
reproduce:
  command: "cd findings/code/banyal-dr3-tess-predictions-gaia-dr4-blind-test && python3 analysis.py  (first download eclipsing_systems.csv from doi:10.5281/zenodo.24547891 into this folder)"
  files:
    - path: findings/code/banyal-dr3-tess-predictions-gaia-dr4-blind-test/analysis.py
      label: "Matches each system to its DR4 orbit, computes the pulls and draws the figures"
    - path: findings/code/banyal-dr3-tess-predictions-gaia-dr4-blind-test/comparison.csv
      label: "One row per system: prediction, Gaia DR3 and DR4 values, errors and pulls"
    - path: findings/code/banyal-dr3-tess-predictions-gaia-dr4-blind-test/summary.json
      label: "Summary numbers quoted here"
    - path: findings/code/banyal-dr3-tess-predictions-gaia-dr4-blind-test/dr4.csv
      label: "Gaia DR4 nss_two_body_orbit rows for the 127 source ids"
    - path: findings/code/banyal-dr3-tess-predictions-gaia-dr4-blind-test/dr3.csv
      label: "Gaia DR3 nss_two_body_orbit rows for the same ids"
  repo: "https://doi.org/10.5281/zenodo.25614174"
  data_inputs: "Banyal et al. 2026 predictions (Zenodo 24547891); Gaia DR3 and DR4 nss_two_body_orbit (ESA Gaia Archive); TESS light curves (MAST) for two systems"
credit:
  observed_by: "ESA Gaia; NASA TESS"
  measured_by: "Gaia DPAC (orbits); predictions by Banyal, Surya, Navaneeth and Banerjee (2026)"
  found_by: "Dimitrios Kapsoulis, with Claude (Anthropic)"
data:
  survey: "Gaia; TESS"
  release: "Gaia DR3; Gaia DR4"
  usage_rules: "Public data; the predictions file is not redistributed here"
known_check:
  date: "2026-12-28"
  sources: ["Zenodo (searches for 24547891, Banyal, blind test DR4, deposited before Gaia DR4; 24 and 28 Dec)", "Skydex repository (code search and pull requests)"]
  result: "No other test of these predictions found. Zenodo 25637048 (Juenemann) and the skydex entry gaia-dr4-astrometric-eclipses only cite the record or use its star list. The authors' own paper is in preparation and may include its own DR4 comparison."
reported_to: "Zenodo doi:10.5281/zenodo.25614174 (2026-12-28, not peer reviewed)"
---

## Evidence
- Rules fixed before comparing: the DR4 solution with the period closest to the prediction (Alternative solutions ignored); z = (DR4 - prediction) / combined error, using the mean of the lower and upper prediction errors; periastron angle taken modulo 180 degrees for astrometry-only solutions; "disagrees" means |z| > 5 in period, eccentricity or periastron angle.

| Quantity | n | median abs z | within 2 sigma | within 3 sigma | beyond 5 sigma |
|---|---|---|---|---|---|
| Period | 114 | 0.67 | 85% | 91% | 5 |
| Eccentricity | 114 | 1.00 | 82% | 89% | 5 |
| Periastron angle | 114 | 0.91 | 80% | 89% | 6 |
| Inclination | 92 | 0.50 | 91% | 99% | 0 |

- The largest misses: TIC 123993015 (predicted e = 0.87, DR3 0.28, DR4 0.09); TIC 178539190 (0.84 against 0.59); TIC 306666151 (period 604.7 d against 620.5 d, e 0.78 against 0.48).
- In 9 of the 12 disagreeing systems the DR4 eccentricity is closer to Gaia DR3 alone than to the joint fit. DR4 contains the DR3 measurements, so this is weaker evidence than it looks.
- TIC 178942976 and TIC 235202923 have DR4 periods of 121.80 d and 7.740 d against predicted 28.95 d and 32.44 d. Their TESS light curves each show one eclipse and cannot settle which period is right.

## Caveats
- Gaia DR4 is a measurement, not the truth; some misses may be DR4 errors.
- The Fisher test was run after the outlier list was seen, so its p-value is a guide only.
