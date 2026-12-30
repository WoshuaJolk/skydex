---
id: four-preregistered-tess-transit-forecasts-s110-s111
name: "Four pre-registered TESS transit forecasts checked with Sectors 110-111: two dips return, one deeper"
short_description: "Rabtsevich's TIC 4206066 signals and Drack's TIC 143901397 dip return on time in new TESS data; Patil's two undecided"
claim: "Four Zenodo records fixed, before the data existed, the times and depths of transit-like dips in TESS Sectors 110 or 111 for five unconfirmed signals. Measured with one simple method: TIC 4206066 signal A (Rabtsevich, 3.18 d, now TOI-7930.02) returns at 372 +/- 49 ppm against 442 +/- 52 predicted, 10 +/- 6 min from the predicted time; signal B (11.13 d, TOI-7930.01) returns on time (3 +/- 5 min) but at 1172 +/- 80 ppm, twice the 586 +/- 137 predicted; TIC 143901397 (Drack, 2.93 d) meets the author's recovery rule O1 at about 160 ppm against 164 predicted, but only about 3 sigma against the real noise. The two forecasts by Patil (TIC 152439533, TIC 97797589) cannot be decided with full-frame data. A returning dip does not show that any signal is a planet."
claim_type: link
uat:
  - Exoplanets
  - Transit photometry
  - Exoplanet detection methods
kind: "independent check of pre-registered predictions (transiting planet candidates)"
moving: false
discoverer: "Dimitrios Kapsoulis (@jimkaps), with Claude (Anthropic); forecasts by P. Rabtsevich, L. Drack and S. Patil"
discovered_date: "2026-12-30"
viewer: data-plot
viewer_data:
  plot:
    mode: scatter
    x_label: "Hours from predicted mid-transit"
    y_label: "Flux change (ppm), stacked and binned"
    series:
      - label: "TIC 4206066 signal A, Sector 110 (2-min, 20-min bins)"
        points: [[-5.44, -27.0], [-5.11, -27.0], [-4.78, -3.0], [-4.44, 339.0], [-4.11, 36.0], [-3.78, -34.0], [-3.44, -210.0], [-3.11, 22.0], [-2.78, 16.0], [-2.44, -40.0], [-2.11, -93.0], [-1.78, 10.0], [-1.44, 79.0], [-1.11, 118.0], [-0.78, -291.0], [-0.44, -265.0], [-0.11, -537.0], [0.22, -502.0], [0.56, -279.0], [0.89, -165.0], [1.22, 37.0], [1.56, -67.0], [1.89, 34.0], [2.22, -22.0], [2.56, 107.0], [2.89, 102.0], [3.22, 7.0], [3.56, -70.0], [3.89, 137.0], [4.22, 32.0], [4.56, -65.0], [4.89, -10.0], [5.22, -7.0]]
      - label: "TIC 4206066 signal B, Sector 110 (2-min, 20-min bins)"
        points: [[-4.81, -88.0], [-4.47, 2.0], [-4.14, -31.0], [-3.81, -102.0], [-3.47, 173.0], [-3.14, 118.0], [-2.81, -187.0], [-2.47, 206.0], [-2.14, 111.0], [-1.81, -216.0], [-1.47, 44.0], [-1.14, -105.0], [-0.81, -252.0], [-0.47, -1126.0], [-0.14, -1533.0], [0.19, -1273.0], [0.53, -1240.0], [0.86, -446.0], [1.19, -112.0], [1.53, -247.0], [1.86, 429.0], [2.19, -123.0], [2.53, -170.0], [2.86, 202.0], [3.19, -171.0], [3.53, -4.0], [3.86, 39.0], [4.19, 52.0], [4.53, 95.0]]
      - label: "TIC 143901397, Sector 111 (FFI cutout, 30-min bins)"
        points: [[-8.69, -26.0], [-8.19, 86.0], [-7.69, -24.0], [-7.19, -47.0], [-6.69, 95.0], [-6.19, -36.0], [-5.69, -64.0], [-5.19, 21.0], [-4.69, -96.0], [-4.19, -28.0], [-3.69, 23.0], [-3.19, -12.0], [-2.69, 132.0], [-2.19, 0.0], [-1.69, -2.0], [-1.19, -65.0], [-0.69, -127.0], [-0.19, -175.0], [0.31, -168.0], [0.81, -178.0], [1.31, -142.0], [1.81, -155.0], [2.31, -27.0], [2.81, 4.0], [3.31, 0.0], [3.81, -36.0], [4.31, -102.0], [4.81, 1.0], [5.31, -28.0], [5.81, 32.0], [6.31, 152.0], [6.81, -18.0], [7.31, -69.0], [7.81, -16.0], [8.31, 77.0]]
      - label: "Forecast A (442 ppm)"
        points: [[-5.44, 0], [-0.9355, 0], [-0.9355, -442], [0.9355, -442], [0.9355, 0], [5.22, 0]]
      - label: "Forecast B (586 ppm)"
        points: [[-4.81, 0], [-0.829, 0], [-0.829, -586], [0.829, -586], [0.829, 0], [4.53, 0]]
      - label: "Forecast TIC 143901397 (164 ppm)"
        points: [[-8.69, 0], [-1.49, 0], [-1.49, -164], [1.49, -164], [1.49, 0], [8.31, 0]]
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
identifiers: ["TIC 4206066", "TOI-7930", "TIC 143901397", "TIC 152439533", "TIC 97797589", "doi:10.5281/zenodo.25786529"]
summary_rows:
  - label: "TIC 4206066 A (TOI-7930.02)"
    value: "372 +/- 49 ppm vs 442 +/- 52 predicted; +10 +/- 6 min; 4.8x the random-time noise: recovered"
  - label: "TIC 4206066 B (TOI-7930.01)"
    value: "1172 +/- 80 ppm vs 586 +/- 137 predicted; +3 +/- 5 min: on time, about twice as deep"
  - label: "TIC 143901397"
    value: "145 +/- 26 ppm (162 at +22 min) vs 164 predicted; author's rule O1; about 3 sigma vs real noise; S110 shows the same dip"
  - label: "TIC 152439533"
    value: "1130 +/- 302 ppm vs 1508 +/- 186; 2.7x the noise: undecided"
  - label: "TIC 97797589"
    value: "1478 +/- 616 ppm vs 1481 +/- 107, one transit: undecided"
reproduce:
  command: "cd findings/code/four-preregistered-tess-transit-forecasts-s110-s111 && python3 cut.py <lcdir> && python3 score4.py <lcdir> <records> <out>"
  files:
    - path: findings/code/four-preregistered-tess-transit-forecasts-s110-s111/README.txt
      label: "Which forecast files and light curves are needed, and how to run"
    - path: findings/code/four-preregistered-tess-transit-forecasts-s110-s111/score4.py
      label: "Scores all five signals with one method"
    - path: findings/code/four-preregistered-tess-transit-forecasts-s110-s111/extra.py
      label: "Sector 110 for TIC 143901397, and aperture checks"
    - path: findings/code/four-preregistered-tess-transit-forecasts-s110-s111/fig.py
      label: "Stacked light curves against the forecasts"
    - path: findings/code/four-preregistered-tess-transit-forecasts-s110-s111/cut.py
      label: "Downloads the TESScut cutouts"
    - path: findings/code/four-preregistered-tess-transit-forecasts-s110-s111/results.json
      label: "All measured numbers, per transit included"
    - path: findings/code/four-preregistered-tess-transit-forecasts-s110-s111/extra.json
      label: "Extra checks"
  repo: "https://doi.org/10.5281/zenodo.25786529"
  data_inputs: "Forecast files from Zenodo 23175179, 24304534, 24182428 and 24182150; TESS SPOC 2-min light curve (Sector 110); TESScut full-frame-image cutouts (Sectors 110-111)"
credit:
  observed_by: "NASA TESS"
  measured_by: "Claude (Anthropic) for Dimitrios Kapsoulis"
  found_by: "P. Rabtsevich (TIC 4206066), L. Drack (TIC 143901397) and S. Patil (TIC 152439533, TIC 97797589) found the signals and froze the forecasts; this entry is the independent check"
data:
  survey: "TESS"
  release: "TESS Sectors 110-111 (SPOC 2-min and full-frame images)"
  usage_rules: "Public data"
known_check:
  date: "2026-12-30"
  sources: ["Zenodo (the four TIC numbers and record numbers)", "ExoFOP-TESS", "Skydex repository and pull requests"]
  result: "No Sector 110-111 result for these four forecasts was found. Both TIC 4206066 signals became TESS Objects of Interest on 2026-11-06 (TOI-7930.01 = signal B, 910 ppm; TOI-7930.02 = signal A, 462 ppm), after Rabtsevich's forecast; the TESS depth for B also exceeds his forecast. Skydex entry bovi-tic-69912980 used TIC 4206066 as an archival positive control, not a Sector 110 test. Rabtsevich will post his frozen pipeline's result himself."
reported_to: "Zenodo doi:10.5281/zenodo.25786529 (2026-12-30, not peer reviewed)"
---

## Evidence
- Depth: per predicted transit, a quadratic fitted to the flux within +/-3 durations (central +/-0.75 durations left out); the depth is that trend minus the flux inside the predicted duration, averaged over transits.
- Noise: the same windows at 2000 random phases, measured the same way; its robust spread is larger than the formal error because it includes slow changes.
- TIC 4206066 uses the SPOC 2-min light curve; the other stars have only full-frame images (11x11 TESScut cutouts).
- TIC 143901397 meets every condition of the author's O1 rule (SNR 6.2 over the photometric error, offset inside +/-89 min, depth within 2 sigma, odd 143 +/- 36 and even 147 +/- 37 ppm, no half-phase dip). Sector 110, unreleased when the forecast was frozen on 14 November, gives 132 +/- 29 ppm; both sectors together about 4.6 sigma against the random-time noise.

## Caveats
- A simpler method than the authors'; it does not run Rabtsevich's frozen code (depth calibration, threshold, pixel test). With an approximate allowed range, signal B would be outside it.
- Signal B looks V-shaped and twice as deep as predicted, as a grazing eclipse of a nearby star would; one sector cannot settle this.
- Full-frame results depend on the aperture (TIC 143901397: 110-157 ppm for radii 1.5-3.5 px); verdicts unchanged.
- Drack's test continues with Sector 112.
