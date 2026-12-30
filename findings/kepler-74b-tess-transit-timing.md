---
id: kepler-74b-tess-transit-timing
name: "Kepler-74 b"
short_description: "Known planet now crosses its star 24 to 43 minutes earlier than its Kepler schedule predicts; the gap is growing."
claim: "In a preliminary, non-peer-reviewed analysis posted 2026-12-22, TESS transits of Kepler-74 b were measured earlier than a Kepler-only linear ephemeris predicts, by 24.1±4.0 min in 2021, 33.8±3.8 min in 2022 and 43.3±2.5 min in 2024 (separate-check values); the cause is unknown."
claim_type: measurement
status: finding
kind: exoplanet
uat:
  - Exoplanets
  - Transit timing variation method
moving: false
discoverer: "Nicholas Hernandez (@nichher)"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 293.092528
  dec_deg: 41.355510
  epoch_mjd: null
identifiers:
  - "Kepler-74 b"
  - "KOI-200.01"
  - "KIC 6046540"
  - "TIC 137903329"
summary_rows:
  - label: Offset, 2021
    value: "24.1 ± 4.0 min early"
    dim: "8 transits, TESS sectors 40 and 41"
  - label: Offset, 2022
    value: "33.8 ± 3.8 min early"
    dim: "6 transits, sectors 54 and 55"
  - label: Offset, 2024
    value: "43.3 ± 2.5 min early"
    dim: "12 transits, sectors 74, 75, 81 and 82"
  - label: Growth, 2021 to 2024
    value: "19.2 ± 4.7 min"
    dim: "Step by step only 1.8 sigma (2021 to 2022) and 2.1 sigma (2022 to 2024). All of this assumes the reference schedule is exact; its uncertainties are not published"
  - label: Reference schedule
    value: "BJD_TDB = 2454833 + 134.345774 + 7.34071420 E"
    dim: "Our own straight-line fit to the Kepler transits only"
  - label: Same data, other measurements
    value: "20.9 ± 4.5, 31.5 ± 3.5, 43.4 ± 2.2 min early"
    dim: "Our first code on the same TESS data. NASA's own pipeline times give about 28, 33 and 43 min early, without errors. These are not independent detections"
  - label: Earlier TESS work
    value: "Wang et al. 2026 (arXiv:2611.07427)"
    dim: "They measured TESS transits of this planet first; their combined fit favours a constant period. Their single times were not public, so the two sets have not been compared"
reproduce:
  command: "cd timing/kepler-74b && python get_pixels.py && python measure_times.py   # the separate check, kept as run; expects a k74pix/ folder of downloaded pixels; needs NumPy, SciPy, batman, Astropy"
  files:
    - path: findings/code/kepler-74b-tess-transit-timing/season_offsets.csv
      label: The three season offsets shown in the chart
  repo: "https://github.com/nichher/kepler-searched-again/tree/c60578c5325bcc1818b1688f91b39fdec57250e4/timing/kepler-74b"
  data_inputs: "TESS target pixel files and light curves at MAST for TIC 137903329, sectors 40, 41, 54, 55, 74, 75, 81 and 82; Kepler transit times for the reference schedule"
credit:
  observed_by: "NASA TESS and Kepler missions"
  measured_by: "Transit times fitted by Claude (Anthropic) from the TESS data, twice with separate code; NASA SPOC times used for comparison"
  found_by: "Nicholas Hernandez, using Claude (Anthropic)"
data:
  survey: "TESS"
  release: "TESS sectors 40 to 82; Kepler DR25"
  usage_rules: "Public data from the Mikulski Archive for Space Telescopes (MAST)."
known_check:
  date: "2026-12-30"
  sources: ["arXiv", "NASA Exoplanet Archive", "ExoFOP-TESS", "Skydex"]
  result: "Kepler-74 b is a confirmed planet; this entry is about its transit times only. Wang et al. (2026, arXiv:2611.07427) measured TESS transits of this planet before us, and their combined fit, which includes simulated future transits, favours a constant period. We found no earlier report of a growing early offset, and no entry for Kepler-74 on Skydex. This is not a claim of priority. Not done: a search for an eclipsing star or another signal with the same, half or double period within 20 arcminutes."
reported_to: "not yet. In our public repository since 2026-12-22 (github.com/nichher/kepler-searched-again, folder timing/kepler-74b)."
viewer_data:
  plot:
    made_from: {"file": "findings/code/kepler-74b-tess-transit-timing/season_offsets.csv", "x": "epoch_mean", "y": ["oc_offset_min"], "err": "oc_offset_err_min"}
    mode: "scatter"
    x_label: "Mean transit number E"
    y_label: "Offset from the Kepler-only schedule (minutes; negative = early)"
    series:
      - label: "Offset from the Kepler-only schedule (minutes; negative = early)"
        style: points
        points:
          [[606.5, -24.1, 4], [658.33, -33.8, 3.8], [747.17, -43.3, 2.5]]
---

## Plain-language summary

TESS transits of Kepler-74 b were measured earlier than a schedule fitted only to Kepler transits predicted. The average early offset grew from 24.1±4.0 minutes in 2021 to 43.3±2.5 minutes in 2024, a growth of 19.2±4.7 minutes. This preliminary result does not show why the timing changed.

## Methods

We fitted a straight-line schedule to the transits that Kepler saw, then measured each transit in the TESS data against it. Single TESS transits are noisy, with errors of 4 to 16 minutes, so the result rests on the average of each observing season. The chart shows those three season values from our second, separately written measurement; negative means early, and the bars are the quoted season errors. The zero line is what the Kepler-only schedule predicts.

## Discussion

Offsets use the authors' Kepler-only ephemeris BJD_TDB = 2454833 + 134.345774 + 7.34071420E: 8 transits, sectors 40,41 (2021); 6, sectors 54,55 (2022); 12, sectors 74,75,81,82 (2024). Adjacent growth is only 1.8σ then 2.1σ; 2024–2021 growth is 19.2±4.7 min, assuming an exact ephemeris (uncertainties unpublished). The reported TOI epoch, about 17 min later than its cited SPOC file, is unexplained and not a correction. No tidal decay, companion, period derivative, or mechanism is claimed. Wang et al. 2026 measured TESS first; their combined fit favours constant period, and time sets are uncompared. Preliminary, non-peer-reviewed; no discovery priority. Prepared with an AI assistant (Claude); no astronomer has reviewed it.
