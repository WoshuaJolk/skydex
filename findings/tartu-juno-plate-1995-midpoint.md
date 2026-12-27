---
id: tartu-juno-plate-1995-midpoint
name: Juno dates the second exposure of Tartu plate 1995
short_description: "Juno puts a Tartu plate exposure on the previous evening"
claim: "The scanned position of (3) Juno supports a candidate midpoint of 1980-03-08 near 19:00 UTC for APPLAUSE DR4 exposure 84889. The catalog midpoint is 1980-03-09 06:33:30 UTC, about 11 hours 34 minutes later."
claim_type: correction
kind: archival plate timing correction
uat: [Astrometry, Main belt asteroids]
hunt: misdated-historical-images
moving: true
discoverer: "Kris E (@krisengeman)"
discovered_date: "2026-12-27"
viewer: data-plot
coords:
  ra_deg: 107.257544860
  dec_deg: 10.491002586
  epoch_mjd: 44306.7916667
identifiers: ["APPLAUSE DR4 plate 50534", "APPLAUSE DR4 exposure 84889", "Tartu plate 1995", "(3) Juno"]
images:
  cutouts:
    - src: findings/assets/tartu-juno-plate-1995-midpoint/exposure-1.png
      label: "APPLAUSE Tartu · exposure 1"
      crosshair: [0.50, 0.50]
    - src: findings/assets/tartu-juno-plate-1995-midpoint/exposure-2.png
      label: "APPLAUSE Tartu · exposure 2"
      crosshair: [0.50, 0.50]
  fov_arcsec: 96
  scale_label: "96 arcseconds across"
summary_rows:
  - label: "APPLAUSE midpoint"
    value: "1980-03-09 06:33:30 UTC"
  - label: "Midpoint from Juno"
    value: "1980-03-08 about 19:00 UTC"
    dim: "Several minutes of uncertainty"
  - label: "Displaced tracks at least as strong"
    value: "0 of 16 per exposure"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Minutes after 18:00 UTC on 1980-03-08"
    y_label: "Aperture contrast / local pixel scatter"
    series:
      - label: Exposure 1
        points: [[-10, 5.787], [-5, 10.465], [0, 10.465], [5, 12.217], [10, 12.982], [15, 12.982], [20, 10.686], [25, 10.686], [30, 7.009], [35, 5.449], [40, 3.173], [45, 2.796], [50, 2.796], [55, 1.841], [60, 1.328], [65, 0.826], [70, 0.826], [75, 0.626], [80, 0.348], [85, 0.442], [90, 0.399]]
      - label: Exposure 2
        points: [[-10, 0.085], [-5, 0.085], [0, 0.784], [5, 0.784], [10, 1.452], [15, 1.689], [20, 1.689], [25, 3.218], [30, 3.218], [35, 5.069], [40, 5.452], [45, 5.452], [50, 7.142], [55, 7.304], [60, 8.63], [65, 8.166], [70, 8.166], [75, 7.335], [80, 6.758], [85, 4.795], [90, 4.795]]
credit:
  observed_by: "Tartu Old Observatory"
  measured_by: "Kris E with OpenAI Codex"
  found_by: "Kris E with OpenAI Codex"
data:
  survey: "APPLAUSE"
  release: "DR4"
  usage_rules: "Public CC0 plate scan and APPLAUSE archive metadata."
known_check:
  date: "2026-12-27"
  sources: ["Skydex misdated historical images hunt and findings index", "APPLAUSE DR4 exposure errata", "Damian Faye's APPLAUSE plate clocks", "Minor Planet Center observations API", "Gaia DR3", "JPL Horizons"]
  result: "Juno is a known asteroid used as a clock. The MPC returned no March 1980 Juno observations from Tartu, and the earlier APPLAUSE clock audit did not attempt plate 50534. No prior midpoint correction for exposure 84889 was found in the sources checked."
reported_to: "not yet"
reproduce:
  command: >-
    python3 findings/code/tartu-juno-plate-1995-midpoint/fetch_plate_audit.py &&
    python3 findings/code/tartu-juno-plate-1995-midpoint/audit_plate_dates.py &&
    python3 findings/code/tartu-juno-plate-1995-midpoint/check_juno_pixels.py --fetch
  data_inputs: "Public APPLAUSE DR4 tables and plate scan ranges, Gaia DR3, JPL Horizons and MPC observations."
  files:
    - path: findings/code/tartu-juno-plate-1995-midpoint/fetch_plate_audit.py
      label: Fetch archive metadata, ephemeris and catalog controls
    - path: findings/code/tartu-juno-plate-1995-midpoint/audit_plate_dates.py
      label: Screen the Tartu archive and replay the clock benchmark
    - path: findings/code/tartu-juno-plate-1995-midpoint/check_juno_plate.py
      label: Parse Horizons and check the calibrated source table
    - path: findings/code/tartu-juno-plate-1995-midpoint/check_juno_pixels.py
      label: Measure the scan, run displaced controls and generate cutouts
    - path: findings/code/tartu-juno-plate-1995-midpoint/timing-scores.csv
      label: Measured aperture contrasts for the March 8 track
    - path: findings/code/tartu-juno-plate-1995-midpoint/plate-audit-protocol.md
      label: Search protocol and control design
---

## Plain-language summary

An old photograph from Tartu Observatory shows the asteroid Juno twice. Juno's location places the second exposure near 7 p.m. UTC on March 8, 1980, while the archive puts it the following morning.

## Introduction

A screen of 2,839 exposures on 2,275 Tartu plates in APPLAUSE DR4 found three catalog durations over 23 hours with midpoints in daylight. The catalog rolled the end of exposure 84889 into the next day after the transcribed clock end of 21:12 preceded the start of 21:55. [APPLAUSE exposure table](https://doi.org/10.17876/plate/dr.4/2) · [Tartu plate 1995](https://www.plate-archive.org/objects/dr.4/plates/301_50534/)

## Methods

We traced JPL Horizons positions for observatory 075 through both astrometric solutions on the original scan. We searched each predicted track on a five-minute grid and used nearby Gaia stars to check the sky-to-pixel conversion and measure how far a source centroid could shift. We compared aperture contrast on each track with 16 tracks displaced 30 to 100 arcseconds and used the first exposure's recorded midpoint to check the timing recovered from the image. [JPL Horizons](https://ssd-api.jpl.nasa.gov/doc/horizons.html) · [APPLAUSE astrometric solutions](https://doi.org/10.17876/plate/dr.4/11)

## Results

The image places the first exposure near 18:09 UTC, consistent with the recorded 18:08:30 UTC midpoint, and the second near 19:00 UTC on March 8. None of the displaced tracks matched either March 8 detection as well, and the closest Gaia source to the second predicted position was 9.4 arcseconds away at G = 17.7. At the catalog's next-morning time, Juno was below the horizon.

## Discussion

The second midpoint is approximate. Juno moved one pixel in about nine minutes, and nearby stellar centroid residuals were about half a pixel. The track on the following evening lacked usable coverage, and no linked Tartu logbook page or MPC measurement for that night was available. The original observing record could resolve the exact start and end times.
