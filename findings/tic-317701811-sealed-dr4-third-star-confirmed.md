---
id: tic-317701811-sealed-dr4-third-star-confirmed
name: "TIC 317701811: Gaia DR4 confirms a sealed pre-release prediction of a third star"
short_description: "Gaia DR4 finds the third-star orbit a pre-release sealed forecast predicted, and it fits the eclipse timing"
claim: "Before Gaia DR4, Meads sealed by hash (doi:10.5281/zenodo.24771367) predictions that the 0.6765-day eclipsing binary TIC 317701811, whose eclipses run up to 15-20 minutes early or late, orbits a brighter third star every several years. Gaia DR4 meets every testable prediction: an astrometric orbit with a0 = 0.69 +/- 0.05 mas (predicted 0.60) and P = 4.53 +/- 0.25 yr (predicted 5.6, 68% range 4.4-8.1), and a radial-velocity orbit with P = 4.67 +/- 0.16 yr and K = 14 +/- 6 km/s (predicted 11). Ten new ZTF and TESS eclipse times fit a light-travel-time curve with the DR4 period, eccentricity and periastron fixed (chi2 = 4.1 for 7 dof, against 56 for a constant period), with a 13 +/- 2 minute amplitude, as the DR4 masses require."
claim_type: link
uat:
  - Eclipsing binary stars
  - Trinary stars
  - Astrometric binary stars
  - Spectroscopic binary stars
kind: "independent test of a sealed prediction (hierarchical triple star, eclipse timing)"
moving: false
discoverer: "Dimitrios Kapsoulis (@jimkaps), with Claude (Anthropic); prediction by Josh Meads"
discovered_date: "2026-12-28"
viewer: data-plot
viewer_data:
  plot:
    mode: scatter
    x_label: "Year"
    y_label: "Eclipse O-C (minutes, vs BJD 2458504.38648 + 0.6764915 E)"
    series:
      - label: "TESS sectors 7, 33, 87"
        points: [[2019.053, 7.6], [2020.998, -11.6], [2025.001, -18.4]]
      - label: "ZTF seasons"
        points: [[2018.989, 10.0], [2019.942, -21.4], [2020.979, -10.3], [2021.902, 13.9], [2022.910, 18.5], [2023.931, 0.1], [2025.017, -18.1]]
      - label: "Light-travel-time curve fixed to the Gaia DR4 RV orbit (amplitude fitted)"
        points: [[2018.084, 7.9], [2018.258, 8.8], [2018.432, 9.4], [2018.606, 9.7], [2018.780, 9.6], [2018.954, 9.1], [2019.128, 8.0], [2019.303, 6.2], [2019.477, 3.5], [2019.651, -0.2], [2019.825, -4.9], [2019.999, -9.8], [2020.173, -13.5], [2020.346, -15.3], [2020.520, -15.5], [2020.694, -14.7], [2020.867, -13.4], [2021.041, -11.7], [2021.215, -9.9], [2021.389, -7.9], [2021.564, -5.9], [2021.738, -4.0], [2021.912, -2.1], [2022.086, -0.3], [2022.260, 1.3], [2022.434, 2.8], [2022.608, 4.2], [2022.782, 5.3], [2022.957, 6.1], [2023.131, 6.7], [2023.305, 6.9], [2023.479, 6.8], [2023.653, 6.1], [2023.827, 4.9], [2024.001, 3.0], [2024.175, 0.1], [2024.349, -3.7], [2024.522, -8.6], [2024.696, -13.4], [2024.870, -16.8], [2025.043, -18.2], [2025.218, -18.2], [2025.392, -17.3], [2025.566, -15.9], [2025.740, -14.2], [2025.914, -12.3], [2026.088, -10.3], [2026.262, -8.4], [2026.437, -6.4], [2026.611, -4.5], [2026.785, -2.8], [2026.959, -1.2], [2027.133, 0.3], [2027.307, 1.6], [2027.481, 2.7], [2027.656, 3.5], [2027.830, 4.0], [2028.004, 4.2], [2028.177, 3.9], [2028.351, 3.2]]
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 110.26903
  dec_deg: 3.25397
  epoch_mjd: null
identifiers: ["TIC 317701811", "Gaia DR4 3139169816871390976", "Gaia DR3 3139169816871390976", "2MASS J07210456+0315143"]
summary_rows:
  - label: "Eclipsing pair"
    value: "0.6764865 d, G = 14.5, about 4% deep in G"
  - label: "Gaia DR4 astrometric orbit"
    value: "P 1655 +/- 90 d, a0 0.688 +/- 0.052 mas, e 0.57 +/- 0.15 (predicted a0 0.60, P 5.6 yr)"
  - label: "Gaia DR4 RV orbit"
    value: "P 1704 +/- 60 d, K 14.1 +/- 6.4 km/s, e 0.47 +/- 0.09 (predicted K 11 km/s)"
  - label: "Phase test"
    value: "chi2 4.1 / 7 dof with DR4 elements fixed; constant period 56 / 8"
  - label: "Forecast, TESS sector 111"
    value: "primary eclipse O-C -4 min (68% -18 to +11); the sealed forecast was -40 min"
reproduce:
  command: "cd findings/code/tic-317701811-sealed-dr4-third-star-confirmed && python3 ltt.py && python3 forecast.py"
  files:
    - path: findings/code/tic-317701811-sealed-dr4-third-star-confirmed/times.csv
      label: "10 eclipse times (TESS sectors and ZTF seasons)"
    - path: findings/code/tic-317701811-sealed-dr4-third-star-confirmed/timing.py
      label: "Measures the eclipse times from TESScut cutouts and the ZTF light curve"
    - path: findings/code/tic-317701811-sealed-dr4-third-star-confirmed/ltt.py
      label: "Phase test: light-travel-time fits with the Gaia DR4 elements fixed"
    - path: findings/code/tic-317701811-sealed-dr4-third-star-confirmed/forecast.py
      label: "Eclipse-timing forecasts for TESS sector 111 and later"
    - path: findings/code/tic-317701811-sealed-dr4-third-star-confirmed/ltt_result.json
      label: "Fit results"
    - path: findings/code/tic-317701811-sealed-dr4-third-star-confirmed/forecast.json
      label: "Forecasts"
    - path: findings/code/tic-317701811-sealed-dr4-third-star-confirmed/dr4_nss_two_body_orbit.csv
      label: "Gaia DR4 astrometric orbit"
    - path: findings/code/tic-317701811-sealed-dr4-third-star-confirmed/dr4_rvs_two_body_orbit.csv
      label: "Gaia DR4 radial-velocity orbit"
    - path: findings/code/tic-317701811-sealed-dr4-third-star-confirmed/dr4_nss_masses.csv
      label: "Gaia DR4 mass estimates"
    - path: findings/code/tic-317701811-sealed-dr4-third-star-confirmed/eb42_dr4.csv
      label: "The author's 42 eclipsing binaries matched to Gaia DR4 variability results"
  repo: "https://doi.org/10.5281/zenodo.25712560"
  data_inputs: "Gaia DR4 (ESA Gaia Archive); TESS full-frame-image cutouts (MAST TESScut); ZTF light curve (IRSA)"
credit:
  observed_by: "ESA Gaia; NASA TESS; ZTF"
  measured_by: "Gaia DPAC (orbits); eclipse times measured by Claude (Anthropic) for Dimitrios Kapsoulis"
  found_by: "Josh Meads found the binary and its timing variation and sealed the prediction; this entry is the independent test"
data:
  survey: "Gaia; TESS; ZTF"
  release: "Gaia DR4; TESS full-frame images; ZTF public light curves"
  usage_rules: "Public data"
known_check:
  date: "2026-12-28"
  sources: ["Zenodo (TIC 317701811, Gaia 3139169816871390976, 2MASS J07210456+0315143, record 24771367)", "GitHub code search", "Skydex repository"]
  result: "The binary and its timing variation were reported by Meads (Zenodo 24771338 and 24771367). No other check of the sealed prediction against Gaia DR4 was found. The revealed prediction file matches the hash published on 2026-11-12."
reported_to: "Zenodo doi:10.5281/zenodo.25712560 (2026-12-28, not peer reviewed)"
---

## Evidence
- The revealed prediction file matches the hash the author published before DR4 (release v1.1.1, 2026-11-12).
- Gaia DR4 has an Orbital solution (significance 13.3) and an rvs_two_body_orbit solution for source 3139169816871390976. None of the author's falsification conditions (no NSS solution with RUWE < 1.2; a0 > 1.2 mas or P > 12 yr; failure of the phase test) is met.
- Eclipse times: TESS and ZTF agree where they overlap (-11.6 +/- 1.6 and -10.3 +/- 4.6 min in 2020-21; -18.4 +/- 1.6 and -18.1 +/- 5.6 min in 2024-25).
- The author's rule (omega of the pair = photocentre omega + 180 deg) gives a negative amplitude, because an astrometry-only orbit fixes omega only up to 180 deg. The RV orbit (omega 29 deg for the bright star, 209 deg for the pair) gives A = +13.3 +/- 1.9 min; the DR4 masses imply 10-16.5 min.

## Caveats
- One star; the predictions were conditional on the author's mass prior.
- The eclipse-timing method is simpler than the author's, and its errors may be slightly underestimated.
- The sector 111 dates are estimated.
